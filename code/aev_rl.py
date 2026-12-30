"""AEV Q1 study, Phase 6: deep reinforcement-learning follower (PPO), the gradient-based learned baseline.

Controller (the actor): the same inputs as the fuzzy follower (gap position in the envelope, speed difference, trend of
the shared plan), plus its own speed, how much of the plan it holds, the road friction, its present acceleration and its
last decision (N_OBS = 8). It decides every HOLD simulation steps (0.5 s). In the form used in the study
('residual_acc') its output is a correction of at most acc[4] m/s2 added to a plain gap-and-speed law
kp (gap - (d0 + h v)) + kv (lead speed - v), recomputed every 0.1 s (residual reinforcement learning; Silver et al., 2018;
Johannink et al., 2019). The command then passes through the same safety filter, friction limits and actuator lag as
the fuzzy follower. Two other action forms ('direct', 'filter_share') are kept for the record of the design tests.

Training (Stable-Baselines3 PPO; Schulman et al., 2017): many copies of the car are simulated together in one compiled
loop (make_vec_env). The critic, which only scores states during training, also sees the lead's and the reference
follower's speeds over the next 30 s (asymmetric actor-critic; Pinto et al., 2018). The actor never sees them.

Reward per decision (0.5 s), for the car drawn for the episode (one of the two calibrated Leafs):
    - W_E x (battery energy of the follower - battery energy of the reference follower), Wh. The reference follower is
      the tuned ACC driven over the same trace from its start, computed once before training.
    - W_V x mean over the 5 simulation steps of (metres outside the envelope beyond 0.4 m)
    - W_C on a collision (gap <= 0.5 m), which ends the episode
    - W_F x mean over the 5 simulation steps of (acceleration the safety filter cut)^2 (0 in the study)
    + potential-based shaping: W_E x (gamma x Phi(next) - Phi(now)), Phi = kinetic energy above the reference's, Wh
The reference's energy does not depend on the follower's actions, and shaping of this form leaves the best policy
unchanged (Ng, Harada and Russell, 1999); both only make the reward less noisy.
The envelope is the one used in every phase: safety bound 3 + 1.0 v + braking-distance difference, upper bound 7 + 2.0 v.
Written to Drive by the Phase 6 notebook.
"""
import numpy as np
from numba import njit
import aev_sim, aev_bench, aev_fuzzy

G = 9.81
FS = aev_sim.FRONT_SHARE
DT = aev_sim.DT
HOLD = 5                       # simulation steps per decision (0.5 s)
A_LO, A_HI = -3.0, 2.5         # command range, m/s2 (same as the fuzzy rules)
N_OBS = 8                      # inputs of the actor (the controller)
HZ = np.array([10, 20, 30, 50, 70, 100, 150, 200, 300], dtype=np.int64)   # look-ahead of the critic, simulation steps
N_CRIT = 2 * len(HZ) + 3       # extra inputs of the critic during training only
EPISODE_DECISIONS = 400        # decisions per training episode (200 s)
GAMMA_RL = 0.99                # discount factor of the learner, also used in the shaping term
TOL_PEN = 0.4                  # metres outside the envelope that cost nothing (same as the fuzzy training objective)
CRASH_GAP = 0.5                # m; a gap at or below this ends a training episode as a collision


def _consts():
    E = aev_bench.ENV
    return (aev_fuzzy.GAMMA, aev_fuzzy.FILTER_MARGIN, aev_fuzzy.UNC_GAP_S, E['D_STOP'], E['T_REACT'], E['D_UP'], E['H_UP'],
            aev_sim.DEFAULTS['tau'])


def car_array(p, T_C=20.0):
    """The car parameters the compiled code needs, in a fixed order."""
    rho = 101325.0 / (287.05 * (T_C + 273.15))
    return np.array([p['mass_kg'], p['rot_factor'], p['Crr'], 0.5 * rho * p['CdA_m2'], p['eta_drive'], p['eta_regen'],
                     p['regen_max_kW'] * 1000.0])


@njit(cache=False)
def _power(v, a, mu, cp):
    """Battery power without the constant auxiliary load (W): same physics as aev_sim.battery_energy."""
    m = cp[0]
    F = m * cp[1] * a + cp[3] * v * v
    if v > 0.1:
        F += m * G * cp[2]
    if F >= 0.0:
        return F * v / cp[4]
    Fr = F
    if Fr < -mu * m * G * FS:
        Fr = -mu * m * G * FS
    P = Fr * v * cp[5]
    if P < -cp[6]:
        P = -cp[6]
    return P


RAW_MAX = 3.0                  # the raw policy output is clipped to +-RAW_MAX and squashed by tanh


@njit(cache=False)
def _squash(x, clip_raw):
    """Raw policy output to u in -1..1 (tanh). PPO: raw output clipped to +-RAW_MAX first. TD3: its actor ends in tanh."""
    if x > clip_raw: x = clip_raw
    if x < -clip_raw: x = -clip_raw
    return np.tanh(x)


@njit(cache=False)
def _act_map(u):
    """u in -1..1 to an acceleration command (0 maps to 0)."""
    return A_HI * u if u >= 0.0 else -A_LO * u


@njit(cache=False)
def _a_safe(k, v, a, d, avail, vl, mu, gamma, margin, unc_gap, d_stop, t_react, tau):
    """The safety filter's upper limit on the command at step k (same formula as in _advance)."""
    vp = v + a * tau
    if vp < 0.0: vp = 0.0
    dp = d + (vl[k] - 0.5 * (v + vp)) * tau
    glo_p = d_stop + (t_react + unc_gap * (1.0 - avail)) * vp
    den = t_react
    if vp > vl[k]:
        glo_p += (vp * vp - vl[k] * vl[k]) / (2.0 * mu * G)
        den += vp / (mu * G)
    return ((vl[k] - vp) + gamma * (dp - glo_p - margin)) / den


FORMS = {'direct': 0, 'filter_share': 1, 'residual_acc': 2}


@njit(cache=False)
def _command(u, form, acc, k, v, a, d, avail, vl, mu, gamma, margin, unc_gap, d_stop, t_react, tau):
    """Acceleration command from u (before the safety filter).
    form 0 (direct): u maps to A_LO..A_HI.
    form 1 (filter_share): u is a share of the range the safety filter allows now (-1 = A_LO, +1 = the filter's limit).
    form 2 (residual_acc): the tuned ACC law, kp (gap - (d0 + h v)) + kv (lead speed - v), plus a correction of at most
    acc[4] m/s2 (residual reinforcement learning; acc = h, d0, kp, kv, largest correction)."""
    if form == 0:
        return _act_map(u)
    if form == 2:
        return acc[2] * (d - (acc[1] + acc[0] * v)) + acc[3] * (vl[k] - v) + acc[4] * u
    hi = _a_safe(k, v, a, d, avail, vl, mu, gamma, margin, unc_gap, d_stop, t_react, tau)
    if hi > A_HI: hi = A_HI
    if hi <= A_LO:
        return hi
    return A_LO + 0.5 * (u + 1.0) * (hi - A_LO)


@njit(cache=False)
def _observe(k, v, a, d, last, vl, S, mu, ps, hs, unc_gap, d_stop, t_react, d_up, h_up, u_prev, o):
    """Fill o with the inputs at step k; returns the share of the shared plan in hand (0..1)."""
    n = len(vl); e = k
    if last >= 0:
        e = min(k + hs, last + ps, n - 1)
    avail = (e - k) / hs
    if avail < 0.0: avail = 0.0
    glo = d_stop + (t_react + unc_gap * (1.0 - avail)) * v
    if v > vl[k]:
        glo += (v * v - vl[k] * vl[k]) / (2.0 * mu * G)
    width = d_up + h_up * v - glo
    if width < 1.0: width = 1.0
    x1 = 2.0 * (d - glo) / width - 1.0
    trend = 0.0
    if e > k:
        trend = ((S[e + 1] - S[k + 1]) / (e - k) - vl[k]) * ((e - k) / hs)
    o[0] = min(3.0, max(-3.0, x1)); o[1] = min(3.0, max(-3.0, (vl[k] - v) / 2.0)); o[2] = min(3.0, max(-3.0, trend / 2.0))
    o[3] = v / 30.0; o[4] = avail; o[5] = mu; o[6] = a / 3.0; o[7] = u_prev
    return avail


@njit(cache=False)
def _critic(k, v, vl, vr, ar, end, span, o):
    """Training-only inputs of the critic: future lead and reference speeds relative to the car, reference now, time left."""
    n = len(vl)
    for j in range(len(HZ)):
        kk = min(k + HZ[j], n - 1)
        o[N_OBS + j] = (vl[kk] - v) / 10.0
        o[N_OBS + len(HZ) + j] = (vr[kk] - v) / 10.0
    o[N_OBS + 2 * len(HZ)] = (vr[k] - v) / 10.0
    o[N_OBS + 2 * len(HZ) + 1] = ar[k] / 3.0
    o[N_OBS + 2 * len(HZ) + 2] = (end - k) / span


@njit(cache=False)
def _advance(k, v, a, d, a_des, avail, vl, mu, gamma, margin, unc_gap, d_stop, t_react, tau, dt):
    """One simulation step: safety filter (same as the fuzzy follower), friction limits, actuator lag.
    Also returns how much the safety filter cut from the command (m/s2), which only the training reward uses."""
    vp = v + a * tau
    if vp < 0.0: vp = 0.0
    dp = d + (vl[k] - 0.5 * (v + vp)) * tau
    glo_p = d_stop + (t_react + unc_gap * (1.0 - avail)) * vp
    den = t_react
    if vp > vl[k]:
        glo_p += (vp * vp - vl[k] * vl[k]) / (2.0 * mu * G)
        den += vp / (mu * G)
    a_safe = ((vl[k] - vp) + gamma * (dp - glo_p - margin)) / den
    cut = 0.0
    if a_des > a_safe:
        cut = a_des - a_safe
        a_des = a_safe
    if a_des > mu * G * FS: a_des = mu * G * FS
    if a_des < -mu * G: a_des = -mu * G
    a += dt / tau * (a_des - a)
    v_new = v + a * dt
    if v_new < 0.0:
        v_new = 0.0; a = (v_new - v) / dt
    d += (vl[k] - 0.5 * (v + v_new)) * dt
    return v_new, a, d, cut


@njit(cache=False)
def _mlp(o, W1, b1, W2, b2, W3, b3):
    """Deterministic PPO actor: two tanh layers, linear output (the mean of the action distribution)."""
    h1 = np.empty(W1.shape[0])
    for i in range(W1.shape[0]):
        s = b1[i]
        for j in range(W1.shape[1]): s += W1[i, j] * o[j]
        h1[i] = np.tanh(s)
    h2 = np.empty(W2.shape[0])
    for i in range(W2.shape[0]):
        s = b2[i]
        for j in range(W2.shape[1]): s += W2[i, j] * h1[j]
        h2[i] = np.tanh(s)
    s = b3[0]
    for j in range(W3.shape[1]): s += W3[0, j] * h2[j]
    return s


@njit(cache=False)
def _sim(vl, S, mu, lost, delay_steps, ps, hs, W1, b1, W2, b2, W3, b3, form, acc, clip_raw, gamma, margin, unc_gap,
         d_stop, t_react, d_up, h_up, tau, d0c, hc, dt):
    n = len(vl); v = vl[0]; a = 0.0; d = d0c + hc * v; last = -1; a_des = 0.0; u = 0.0
    V = np.empty(n); A = np.empty(n); D = np.empty(n); o = np.empty(N_OBS)
    for k in range(n):
        ks = k - delay_steps
        if ks >= 0 and not lost[ks]:
            last = ks
        avail = _observe(k, v, a, d, last, vl, S, mu, ps, hs, unc_gap, d_stop, t_react, d_up, h_up, u, o)
        if k % HOLD == 0:
            u = _squash(_mlp(o, W1, b1, W2, b2, W3, b3), clip_raw)
        a_des = _command(u, form, acc, k, v, a, d, avail, vl, mu, gamma, margin, unc_gap, d_stop, t_react, tau)
        v, a, d, _ = _advance(k, v, a, d, a_des, avail, vl, mu, gamma, margin, unc_gap, d_stop, t_react, tau, dt)
        V[k] = v; A[k] = a; D[k] = d
    return V, A, D


def _weights(w):
    return [np.asarray(w[k], dtype=np.float64) for k in ('W1', 'b1', 'W2', 'b2', 'W3', 'b3')]


def follow(vl, mu, weights, lost=None, delay_s=0.0, dt=DT):
    """Simulate the learned follower (deterministic actor). weights: dict W1, b1, W2, b2, W3, b3, algo, form, acc."""
    form = FORMS[weights.get('form', 'direct')]
    acc = np.asarray(weights.get('acc', [0.0] * 5), dtype=np.float64)
    clip_raw = RAW_MAX if weights.get('algo', 'PPO') == 'PPO' else 1e9
    n = len(vl)
    if lost is None:
        lost = np.zeros(n, dtype=np.bool_)
    S = np.concatenate([[0.0], np.cumsum(vl)]); ps = int(round(aev_fuzzy.PLAN_S / dt))
    return _sim(np.asarray(vl, dtype=np.float64), S, mu, np.asarray(lost, dtype=np.bool_), int(round(delay_s / dt)), ps, ps,
                *_weights(weights), form, acc, clip_raw, *_consts(), aev_bench.CENTRE['d0'], aev_bench.CENTRE['h'], dt)


def export_actor(model):
    """Weights of the deterministic actor (PPO or TD3 from Stable-Baselines3, tanh hidden layers) as plain lists."""
    sd = {k: v.detach().cpu().numpy().astype(float) for k, v in model.policy.state_dict().items()}
    if 'actor.mu.0.weight' in sd:
        return dict(algo='TD3', W1=sd['actor.mu.0.weight'].tolist(), b1=sd['actor.mu.0.bias'].tolist(),
                    W2=sd['actor.mu.2.weight'].tolist(), b2=sd['actor.mu.2.bias'].tolist(),
                    W3=sd['actor.mu.4.weight'].tolist(), b3=sd['actor.mu.4.bias'].tolist())
    return dict(algo='PPO', W1=sd['mlp_extractor.policy_net.0.weight'].tolist(), b1=sd['mlp_extractor.policy_net.0.bias'].tolist(),
                W2=sd['mlp_extractor.policy_net.2.weight'].tolist(), b2=sd['mlp_extractor.policy_net.2.bias'].tolist(),
                W3=sd['action_net.weight'].tolist(), b3=sd['action_net.bias'].tolist())


# ----------------------------------------------------------------------------------------------- training environment

@njit(cache=False)
def _batch_step(U, LV, SS, RV, RA, OFF, LEN, tr, mu_e, car_e, k_e, end_e, v_e, a_e, d_e, last_e, u_e, delay_e, LOST, CP,
                w_e, w_v, w_c, w_f, gamma_rl, form, acc, squash, gamma, margin, unc_gap, d_stop, t_react, d_up, h_up, tau, dt, ps, hs,
                span, OBS, REW, TERM, TRUNC):
    N = len(U)
    o = np.empty(N_OBS + N_CRIT)
    for i in range(N):
        s = tr[i]; off = OFF[s]; n = LEN[s]
        vl = LV[off:off + n]; S = SS[off + s:off + s + n + 1]
        mu = mu_e[i]; cp = CP[car_e[i]]
        k = k_e[i]; v = v_e[i]; a = a_e[i]; d = d_e[i]; last = last_e[i]; delay = delay_e[i]
        if squash:
            u = _squash(U[i], RAW_MAX)
        else:
            u = min(1.0, max(-1.0, U[i]))
        vr = RV[off:off + n]; ar = RA[off:off + n]
        m_rot = cp[0] * cp[1]
        phi0 = 0.5 * m_rot * (v * v - vr[k] * vr[k]) / 3600.0
        e = 0.0; pen = 0.0; shield = 0.0; failed = False
        for _ in range(HOLD):
            if k >= end_e[i]:
                break
            ks = k - delay
            if ks >= 0 and not LOST[i, ks]:
                last = ks
            ee = k
            if last >= 0:
                ee = min(k + hs, last + ps, n - 1)
            avail = (ee - k) / hs
            if avail < 0.0: avail = 0.0
            a_des = _command(u, form, acc, k, v, a, d, avail, vl, mu, gamma, margin, unc_gap, d_stop, t_react, tau)
            v, a, d, cut = _advance(k, v, a, d, a_des, avail, vl, mu, gamma, margin, unc_gap, d_stop, t_react, tau, dt)
            shield += cut * cut
            e += (_power(v, a, mu, cp) - _power(vr[k], ar[k], mu, cp)) * dt / 3600.0
            glo = d_stop + t_react * v
            if v > vl[k]:
                glo += (v * v - vl[k] * vl[k]) / (2.0 * mu * G)
            viol = glo - d
            up = d - (d_up + h_up * v)
            if up > viol: viol = up
            if viol > TOL_PEN:
                pen += viol - TOL_PEN
            k += 1
            if d <= CRASH_GAP:
                failed = True
                break
        r = -w_e * e - w_v * pen / HOLD - w_f * shield / HOLD
        kk = min(k, n - 1)
        if failed:
            r -= w_c
            r -= w_e * phi0
        else:
            phi1 = 0.5 * m_rot * (v * v - vr[kk] * vr[kk]) / 3600.0
            r += w_e * (gamma_rl * phi1 - phi0)
        REW[i] = r
        TERM[i] = failed
        TRUNC[i] = (not failed) and k >= end_e[i]
        ks = kk - delay
        if ks >= 0 and not LOST[i, ks]:
            last = ks
        k_e[i] = k; v_e[i] = v; a_e[i] = a; d_e[i] = d; last_e[i] = last; u_e[i] = u
        _observe(kk, v, a, d, last, vl, S, mu, ps, hs, unc_gap, d_stop, t_react, d_up, h_up, u, o)
        _critic(kk, v, vl, vr, ar, end_e[i], span, o)
        for j in range(N_OBS + N_CRIT):
            OBS[i, j] = o[j]


@njit(cache=False)
def _one_obs(i, LV, SS, RV, RA, OFF, LEN, tr, mu_e, k_e, end_e, v_e, a_e, d_e, last_e, u_e, delay_e, LOST, unc_gap, d_stop,
             t_react, d_up, h_up, ps, hs, span, OBS):
    s = tr[i]; off = OFF[s]; n = LEN[s]
    vl = LV[off:off + n]; S = SS[off + s:off + s + n + 1]; vr = RV[off:off + n]; ar = RA[off:off + n]
    k = k_e[i]
    ks = k - delay_e[i]
    if ks >= 0 and not LOST[i, ks]:
        last_e[i] = ks
    o = np.empty(N_OBS + N_CRIT)
    _observe(k, v_e[i], a_e[i], d_e[i], last_e[i], vl, S, mu_e[i], ps, hs, unc_gap, d_stop, t_react, d_up, h_up, u_e[i], o)
    _critic(k, v_e[i], vl, vr, ar, end_e[i], span, o)
    for j in range(N_OBS + N_CRIT):
        OBS[i, j] = o[j]


def make_vec_env(traces, refs, cars, n_envs, seed, w_e=10.0, w_v=50.0, w_c=200.0, w_f=0.0, form='direct', acc=None, algo='PPO',
                 v2v_modes=('ideal', 'outage5', 'outage10')):
    """Training environment for Stable-Baselines3: n_envs cars driven together in one compiled loop.

    traces: dict mu -> list of lead speed arrays already limited for friction (the training traces).
    refs: dict mu -> list of (speed, acceleration) arrays of the reference follower on the same traces.
    cars: list of car parameter dicts; one is drawn per episode. Each episode: a 200 s window of a trace drawn in
    proportion to its length, its friction level, a random V2V condition, and a start gap in the middle of the envelope."""
    from stable_baselines3.common.vec_env import VecEnv
    import gymnasium as gym

    segs = [(mu, np.asarray(t, dtype=np.float64)) for mu in traces for t in traces[mu]]
    RV = np.concatenate([np.asarray(r[0], dtype=np.float64) for mu in traces for r in refs[mu]])
    RA = np.concatenate([np.asarray(r[1], dtype=np.float64) for mu in traces for r in refs[mu]])
    LEN = np.array([len(t) for _, t in segs], dtype=np.int64)
    OFF = np.concatenate([[0], np.cumsum(LEN)[:-1]]).astype(np.int64)
    LV = np.concatenate([t for _, t in segs])
    SS = np.concatenate([np.concatenate([[0.0], np.cumsum(t)]) for _, t in segs])     # segment s starts at OFF[s] + s
    SEG_MU = np.array([mu for mu, _ in segs])
    P_SEG = LEN / LEN.sum()
    CP = np.stack([car_array(p) for p in cars])
    cst = _consts(); ps = int(round(aev_fuzzy.PLAN_S / DT))
    span = EPISODE_DECISIONS * HOLD
    squash = algo == 'PPO'                       # PPO: raw output squashed here; TD3: the actor already ends in tanh
    form_i = FORMS[form]; acc_a = np.asarray(acc if acc is not None else [0.0] * 5, dtype=np.float64)
    amax = RAW_MAX if squash else 1.0

    class BatchFollowEnv(VecEnv):
        def __init__(self):
            super().__init__(n_envs, gym.spaces.Box(-10.0, 10.0, (N_OBS + N_CRIT,), np.float32), gym.spaces.Box(-amax, amax, (1,), np.float32))
            self.rng = np.random.default_rng(seed)
            self.tr = np.zeros(n_envs, np.int64); self.mu = np.zeros(n_envs); self.car = np.zeros(n_envs, np.int64)
            self.k = np.zeros(n_envs, np.int64); self.end = np.zeros(n_envs, np.int64)
            self.v = np.zeros(n_envs); self.a = np.zeros(n_envs); self.d = np.zeros(n_envs)
            self.last = np.full(n_envs, -1, np.int64); self.u = np.zeros(n_envs); self.delay = np.zeros(n_envs, np.int64)
            self.LOST = np.zeros((n_envs, int(LEN.max())), dtype=np.bool_)
            self.OBS = np.zeros((n_envs, N_OBS + N_CRIT)); self.REW = np.zeros(n_envs)
            self.TERM = np.zeros(n_envs, dtype=np.bool_); self.TRUNC = np.zeros(n_envs, dtype=np.bool_)
            self.actions = None; self.ep_ret = np.zeros(n_envs); self.ep_len = np.zeros(n_envs, np.int64)
            self.crashes = 0; self.episodes = 0

        def _reset_one(self, i):
            s = int(self.rng.choice(len(LEN), p=P_SEG))
            n = int(LEN[s]); vl = LV[OFF[s]:OFF[s] + n]
            self.tr[i] = s; self.mu[i] = SEG_MU[s]; self.car[i] = int(self.rng.integers(len(CP)))
            k0 = int(self.rng.integers(0, n - 1 - span)) if n - 1 > span else 0
            self.k[i] = k0; self.end[i] = min(n - 1, k0 + span)
            mode = v2v_modes[int(self.rng.integers(len(v2v_modes)))]
            self.LOST[i, :] = False
            if mode == 'ideal':
                self.delay[i] = 0
            else:
                share, mean_s = (0.3, 5.0) if mode == 'outage5' else (0.5, 10.0)
                self.LOST[i, :n] = aev_bench.burst_loss(n, share, mean_s, int(self.rng.integers(1000, 10 ** 9)))
                self.delay[i] = 3
            v = float(vl[k0]); self.v[i] = v; self.a[i] = 0.0; self.u[i] = 0.0; self.last[i] = -1
            glo = cst[3] + cst[4] * v; gup = cst[5] + cst[6] * v
            self.d[i] = glo + float(self.rng.uniform(0.25, 0.75)) * (gup - glo)
            _one_obs(i, LV, SS, RV, RA, OFF, LEN, self.tr, self.mu, self.k, self.end, self.v, self.a, self.d, self.last, self.u,
                     self.delay, self.LOST, cst[2], cst[3], cst[4], cst[5], cst[6], ps, ps, span, self.OBS)
            self.ep_ret[i] = 0.0; self.ep_len[i] = 0

        def reset(self):
            for i in range(n_envs):
                self._reset_one(i)
            return self.OBS.astype(np.float32).copy()

        def set_episode(self, i, s, k0, d0, car=0, lost=None, delay=0):
            """Pin car i to segment s from step k0 with gap d0 (used to check the environment against the simulator)."""
            n = int(LEN[s]); vl = LV[OFF[s]:OFF[s] + n]
            self.tr[i] = s; self.mu[i] = SEG_MU[s]; self.car[i] = car; self.k[i] = k0; self.end[i] = n - 1
            self.LOST[i, :] = False
            if lost is not None:
                self.LOST[i, :n] = lost
            self.delay[i] = delay; self.v[i] = float(vl[k0]); self.a[i] = 0.0; self.u[i] = 0.0; self.last[i] = -1
            self.d[i] = d0
            _one_obs(i, LV, SS, RV, RA, OFF, LEN, self.tr, self.mu, self.k, self.end, self.v, self.a, self.d, self.last, self.u,
                     self.delay, self.LOST, cst[2], cst[3], cst[4], cst[5], cst[6], ps, ps, span, self.OBS)
            return self.OBS[i].copy()

        def step_async(self, actions):
            self.actions = np.asarray(actions, dtype=np.float64).reshape(n_envs)

        def step_wait(self):
            _batch_step(self.actions, LV, SS, RV, RA, OFF, LEN, self.tr, self.mu, self.car, self.k, self.end, self.v, self.a, self.d,
                        self.last, self.u, self.delay, self.LOST, CP, w_e, w_v, w_c, w_f, GAMMA_RL, form_i, acc_a, squash,
                        cst[0], cst[1], cst[2], cst[3], cst[4], cst[5], cst[6], cst[7], DT, ps, ps,
                        span, self.OBS, self.REW, self.TERM, self.TRUNC)
            obs = self.OBS.astype(np.float32).copy(); rew = self.REW.astype(np.float32).copy()
            done = self.TERM | self.TRUNC; infos = [{} for _ in range(n_envs)]
            self.ep_ret += self.REW; self.ep_len += 1
            for i in np.flatnonzero(done):
                infos[i]['terminal_observation'] = obs[i].copy()
                infos[i]['TimeLimit.truncated'] = bool(self.TRUNC[i])
                self.episodes += 1; self.crashes += int(self.TERM[i])
                self._reset_one(i)
                obs[i] = self.OBS[i].astype(np.float32)
            return obs, rew, done, infos

        def close(self): pass
        def get_attr(self, attr_name, indices=None): return [getattr(self, attr_name, None)] * n_envs
        def set_attr(self, attr_name, value, indices=None): setattr(self, attr_name, value)
        def env_method(self, method_name, *a, indices=None, **kw): return [None] * n_envs
        def env_is_wrapped(self, wrapper_class, indices=None): return [False] * n_envs
        def seed(self, seed=None): return [None] * n_envs

    return BatchFollowEnv()


def asymmetric_policy():
    """Stable-Baselines3 policy whose actor sees only the first N_OBS inputs and whose critic sees all of them."""
    import torch.nn as nn
    from stable_baselines3.common.policies import ActorCriticPolicy
    from stable_baselines3.common.torch_layers import BaseFeaturesExtractor

    class Slice(BaseFeaturesExtractor):
        def __init__(self, observation_space, n):
            super().__init__(observation_space, n); self.n = n
        def forward(self, obs):
            return obs[:, :self.n]

    class AsymMlp(nn.Module):
        def __init__(self, d_pi, d_vf, width):
            super().__init__()
            self.policy_net = nn.Sequential(nn.Linear(d_pi, width), nn.Tanh(), nn.Linear(width, width), nn.Tanh())
            self.value_net = nn.Sequential(nn.Linear(d_vf, width), nn.Tanh(), nn.Linear(width, width), nn.Tanh())
            self.latent_dim_pi = width; self.latent_dim_vf = width
        def forward(self, features):
            return self.forward_actor(features), self.forward_critic(features)
        def forward_actor(self, f): return self.policy_net(f)
        def forward_critic(self, f): return self.value_net(f)

    class AsymPolicy(ActorCriticPolicy):
        def __init__(self, *args, width=64, **kwargs):
            self._width = width; self._made = 0
            kwargs['share_features_extractor'] = False
            super().__init__(*args, **kwargs)
        def make_features_extractor(self):
            self._made += 1
            n = N_OBS if self._made == 1 else self.observation_space.shape[0]
            return Slice(self.observation_space, n)
        def _build_mlp_extractor(self):
            self.mlp_extractor = AsymMlp(N_OBS, self.observation_space.shape[0], self._width)

    return AsymPolicy


def asymmetric_td3_policy():
    """Stable-Baselines3 TD3 policy whose actor sees only the first N_OBS inputs and whose critics see all of them."""
    from stable_baselines3.td3.policies import TD3Policy
    from stable_baselines3.common.torch_layers import BaseFeaturesExtractor

    class Slice(BaseFeaturesExtractor):
        def __init__(self, observation_space, n):
            super().__init__(observation_space, n); self.n = n
        def forward(self, obs):
            return obs[:, :self.n]

    class AsymTD3Policy(TD3Policy):
        def make_actor(self, features_extractor=None):
            return super().make_actor(Slice(self.observation_space, N_OBS))

    return AsymTD3Policy
