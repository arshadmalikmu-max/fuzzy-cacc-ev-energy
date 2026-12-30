"""AEV Q1 study, Phase 2b: common safety envelope, metrics, tuning rule, DP optimum and preview MPC.

Written to Drive by the Phase 2b notebook. Needs aev_model.py and aev_sim.py in the same folder.
Units: speed m/s, gap m, acceleration m/s2, energy Wh.
"""
import time
import numpy as np
from numba import njit, prange
import aev_model, aev_sim

G = 9.81
FS = aev_sim.FRONT_SHARE
DT = aev_sim.DT

# Common gap envelope, the same for every controller:
#   lower bound (safety):   gap >= D_STOP + T_REACT*v + max(0, v^2 - v_lead^2) / (2*mu*G)
#   upper bound (capacity): gap <= D_UP + H_UP*v
# The lower bound is the distance needed to stop behind a lead car that brakes at the friction limit.
ENV = dict(D_STOP=3.0, T_REACT=1.0, D_UP=7.0, H_UP=2.0)
CENTRE = dict(d0=5.0, h=1.5)        # the gap the Phase 2a followers aim for
TOL = 0.5                           # m; a bound counts as broken only beyond this


def gap_low(v, vl, mu):
    return ENV['D_STOP'] + ENV['T_REACT'] * v + np.maximum(0.0, v ** 2 - vl ** 2) / (2 * mu * G)


def gap_up(v):
    return ENV['D_UP'] + ENV['H_UP'] * v


def metrics(V, A, D, vl, mu, dt=DT):
    """Safety and envelope numbers of one run (V, A, D: follower speed, acceleration, gap; vl: lead speed)."""
    n = len(V); vl = vl[:n]
    low = gap_low(V, vl, mu) - D
    up = D - gap_up(V)
    closing = (V - vl > 0.1) & (V > 0.5)
    ttc = np.where(closing, D / np.maximum(V - vl, 1e-9), np.inf)
    return dict(km=float(V.sum() * dt / 1000), min_gap_m=float(D.min()), min_ttc_s=float(ttc.min()),
                collision=int(D.min() <= 0),
                low_break_m=float(max(0.0, low.max())), up_break_m=float(max(0.0, up.max())),
                low_time_pct=float(100 * np.mean(low > TOL)), up_time_pct=float(100 * np.mean(up > TOL)),
                in_envelope=bool(low.max() <= TOL and up.max() <= TOL),
                float_m=float(np.abs(D - (CENTRE['d0'] + CENTRE['h'] * V)).max()),
                rms_jerk=float(np.sqrt(np.mean(np.gradient(A, dt) ** 2))))


def peak_gain(h, kp, kv, kff=0.0, tau=0.5, delay=0.0):
    """Largest amplification of a lead speed change by the follower (1.0 or less = string stable)."""
    s = 1j * np.logspace(-3, 1.5, 4000)
    Gs = (kff * s ** 2 * np.exp(-s * delay) + kv * s + kp) / (tau * s ** 3 + s ** 2 + (kv + kp * h) * s + kp)
    return float(np.abs(Gs).max())


# ------------------------------------------------------------------------------------------------
# DP optimum: lowest battery energy inside the envelope when the whole lead trace is known in advance.
# Ideal actuator (no lag), 1 s steps, speed grid 0.25 m/s, gap grid 0.5 m. It is a lower bound on energy.
# ------------------------------------------------------------------------------------------------
DP = dict(dv=0.25, dg=0.5, a_min=-4.0, a_max=3.5, v_max=38.0, W=50.0, W_end=1000.0, big=1.0e6, margin=0.3)


def _energy_table(p, mu):
    """Battery energy (Wh) of a 1 s step that starts at speed v and uses acceleration a. inf = not allowed."""
    dv = DP['dv']
    v = np.arange(0.0, DP['v_max'] + 1e-9, dv)[:, None]
    a = np.arange(DP['a_min'], DP['a_max'] + 1e-9, dv)[None, :]
    v2 = v + a; vm = 0.5 * (v + v2); m = p['mass_kg']
    F = m * p['rot_factor'] * a + m * G * p['Crr'] * (vm > 0.1) + 0.5 * aev_model.air_density(20.0) * p['CdA_m2'] * vm ** 2
    F_regen = np.where(F < 0, np.maximum(F, -mu * m * G * FS), 0.0)
    P = np.where(F >= 0, F * vm / p['eta_drive'], np.maximum(F_regen * vm * p['eta_regen'], -p['regen_max_kW'] * 1000.0))
    E = (P + p['base_aux_W']) / 3600.0
    bad = (v2 < 0) | (v2 > DP['v_max']) | (a > mu * G * FS + 1e-9) | (a < -mu * G - 1e-9)
    return np.where(bad, np.inf, E), int(round(-DP['a_min'] / dv))


@njit(cache=False)
def _best(k, iv, g, vl2, dsl_k, mu, E, ia0, dv, dg, ng, d_stop, t_react, d_up, h_up, W, big, Jn):
    nv, na = E.shape
    v = iv * dv; best = big; best_ia = ia0
    for ia in range(na):
        e = E[iv, ia]
        if e == np.inf:
            continue
        iv2 = iv + ia - ia0
        if iv2 < 0 or iv2 >= nv:
            continue
        v2 = iv2 * dv
        g2 = g + dsl_k - 0.5 * (v + v2)
        if g2 < 0.5:
            continue
        low2 = d_stop + t_react * v2
        if v2 > vl2:
            low2 += (v2 * v2 - vl2 * vl2) / (2 * mu * 9.81)
        pen = 0.0
        if g2 < low2:
            pen += W * (low2 - g2)
        up2 = d_up + h_up * v2
        if g2 > up2:
            pen += W * (g2 - up2)
        x = g2 / dg
        i0 = int(x)
        if i0 > ng - 2:
            i0 = ng - 2
        f = x - i0
        if f > 1.0:
            f = 1.0
        c = e + pen + Jn[iv2, i0] * (1.0 - f) + Jn[iv2, i0 + 1] * f
        if c < best:
            best = c; best_ia = ia
    return best, best_ia


@njit(parallel=True, cache=False)
def _dp_backward(vl, dsl, mu, E, ia0, dv, dg, ng, d_stop, t_react, d_up, h_up, W, W_end, big, J):
    K = len(dsl); nv = E.shape[0]
    for iv in range(nv):
        for ig in range(ng):
            J[K, iv, ig] = W_end * iv * dv
    for k in range(K - 1, -1, -1):
        Jn = J[k + 1]
        for iv in prange(nv):
            v = iv * dv
            glo = d_stop + t_react * v - 3.0
            ghi = d_up + h_up * v + 3.0
            for ig in range(ng):
                g = ig * dg
                if g < glo or g > ghi:
                    J[k, iv, ig] = big
                else:
                    b, _ = _best(k, iv, g, vl[k + 1], dsl[k], mu, E, ia0, dv, dg, ng, d_stop, t_react, d_up, h_up, W, big, Jn)
                    J[k, iv, ig] = b


@njit(cache=False)
def _dp_forward(vl, dsl, mu, E, ia0, dv, dg, ng, d_stop, t_react, d_up, h_up, W, big, J, iv, g):
    K = len(dsl); acc = np.empty(K)
    for k in range(K):
        _, ia = _best(k, iv, g, vl[k + 1], dsl[k], mu, E, ia0, dv, dg, ng, d_stop, t_react, d_up, h_up, W, big, J[k + 1])
        a = (ia - ia0) * dv
        v = iv * dv; iv = iv + ia - ia0; v2 = iv * dv
        g = g + dsl[k] - 0.5 * (v + v2)
        acc[k] = a
    return acc


def dp_optimum(vl, mu, p, dt=DT):
    """Energy-optimal follower for the lead trace vl (sampled at dt). Returns V, A, D at dt and the run time."""
    t0 = time.time()
    sub = int(round(1.0 / dt)); K = len(vl) // sub
    vl = vl[:K * sub + 1] if len(vl) > K * sub else np.append(vl[:K * sub], vl[K * sub - 1])
    dsl = vl[:K * sub].reshape(K, sub).sum(axis=1) * dt
    vl_k = vl[::sub][:K + 1]
    E, ia0 = _energy_table(p, mu)
    ng = int(round((ENV['D_UP'] + ENV['H_UP'] * DP['v_max'] + 4.0) / DP['dg'])) + 1
    J = np.empty((K + 1, E.shape[0], ng), dtype=np.float32)
    args = (ENV['D_STOP'] + DP['margin'], ENV['T_REACT'], ENV['D_UP'] - DP['margin'], ENV['H_UP'], DP['W'])
    _dp_backward(vl_k, dsl, mu, E, ia0, DP['dv'], DP['dg'], ng, *args, DP['W_end'], DP['big'], J)
    iv0 = int(round(vl_k[0] / DP['dv'])); g0 = CENTRE['d0'] + CENTRE['h'] * iv0 * DP['dv']
    acc = _dp_forward(vl_k, dsl, mu, E, ia0, DP['dv'], DP['dg'], ng, *args, DP['big'], J, iv0, g0)
    A = np.repeat(acc, sub)
    V = iv0 * DP['dv'] + np.cumsum(A) * dt
    V = np.maximum(V, 0.0)
    Vprev = np.concatenate([[iv0 * DP['dv']], V[:-1]])
    D = g0 + np.cumsum((vl[:K * sub] - 0.5 * (Vprev + V)) * dt)
    return V, A, D, time.time() - t0


# ------------------------------------------------------------------------------------------------
# Preview MPC: every 0.5 s it plans the next H seconds from the lead's shared speed plan and applies
# the first acceleration. Quadratic programme solved with OSQP. Cost: acceleration, change of acceleration
# and distance from the centre gap. The envelope enters as soft constraints.
# ------------------------------------------------------------------------------------------------
MPC = dict(w_a=1.0, w_da=0.5, w_g=0.002, w_s=50.0, margin=1.5, step_s=0.5, dtp=1.0, tau=0.5, min_plan_s=2.0)


class PreviewMPC:
    def __init__(self, H, mu, **over):
        import osqp
        from scipy import sparse
        self.c = dict(MPC, **over); c = self.c
        self.N = N = int(round(H / c['dtp'])); self.mu = mu; dtp = c['dtp']
        ia, iv, ig, isl = (lambda j: j), (lambda j: N + j), (lambda j: 2 * N + j), (lambda j: 3 * N + j)
        n = 4 * N
        Pm = np.zeros((n, n))
        for j in range(N):
            Pm[ia(j), ia(j)] += c['w_a'] + c['w_da']
            if j > 0:
                Pm[ia(j - 1), ia(j - 1)] += c['w_da']; Pm[ia(j), ia(j - 1)] -= c['w_da']; Pm[ia(j - 1), ia(j)] -= c['w_da']
            Pm[ig(j), ig(j)] += c['w_g']; Pm[iv(j), iv(j)] += c['w_g'] * CENTRE['h'] ** 2
            Pm[ig(j), iv(j)] -= c['w_g'] * CENTRE['h']; Pm[iv(j), ig(j)] -= c['w_g'] * CENTRE['h']
            Pm[isl(j), isl(j)] += c['w_s']
        self.P = sparse.csc_matrix(np.triu(2 * Pm))
        rows, cols, vals = [], [], []; self.mark = []
        def add(r, cidx, val): rows.append(r); cols.append(cidx); vals.append(val)
        r = 0
        for j in range(N):                       # speed: v_{j+1} - v_j - a_j*dtp = 0
            add(r, iv(j), 1.0); add(r, ia(j), -dtp)
            if j > 0: add(r, iv(j - 1), -1.0)
            r += 1
        for j in range(N):                       # gap: g_{j+1} - g_j + v_j*dtp + a_j*dtp^2/2 = lead distance
            add(r, ig(j), 1.0); add(r, ia(j), 0.5 * dtp ** 2)
            if j > 0: add(r, ig(j - 1), -1.0); add(r, iv(j - 1), dtp)
            r += 1
        for j in range(N):                       # lower bound, equal speeds
            add(r, ig(j), 1.0); add(r, iv(j), -ENV['T_REACT']); add(r, isl(j), 1.0); r += 1
        for j in range(N):                       # lower bound with the closing-speed term (coefficient updated each solve)
            add(r, ig(j), 1.0); add(r, iv(j), -(ENV['T_REACT'] + 1000.0 + j)); self.mark.append(len(vals) - 1)
            add(r, isl(j), 1.0); r += 1
        for j in range(N):                       # upper bound
            add(r, ig(j), 1.0); add(r, iv(j), -ENV['H_UP']); add(r, isl(j), -1.0); r += 1
        for j in range(N): add(r, ia(j), 1.0); r += 1
        for j in range(N): add(r, iv(j), 1.0); r += 1
        for j in range(N): add(r, isl(j), 1.0); r += 1
        A = sparse.csc_matrix((vals, (rows, cols)), shape=(r, n))
        self.pos = [int(np.where(np.isclose(A.data, -(ENV['T_REACT'] + 1000.0 + j)))[0][0]) for j in range(N)]
        self.Ax = A.data.copy(); self.Ax[self.pos] = -ENV['T_REACT']
        A.data[:] = self.Ax
        inf = np.inf
        self.l = np.concatenate([np.zeros(2 * N), np.full(2 * N, ENV['D_STOP'] + c['margin']), np.full(N, -inf),
                                 np.full(N, -mu * G), np.zeros(N), np.zeros(N)])
        self.u = np.concatenate([np.zeros(2 * N), np.full(2 * N, inf), np.full(N, ENV['D_UP'] - c['margin']),
                                 np.full(N, mu * G * FS), np.full(N, inf), np.full(N, inf)])
        self.q = np.zeros(n)
        self.q[2 * N:3 * N] = -2 * c['w_g'] * CENTRE['d0']; self.q[N:2 * N] = 2 * c['w_g'] * CENTRE['d0'] * CENTRE['h']
        self.m = osqp.OSQP()
        self.m.setup(self.P, self.q, A, self.l, self.u, verbose=False, eps_abs=1e-4, eps_rel=1e-4,
                     warm_starting=True, polishing=False, max_iter=4000)

    def solve(self, v0, g0, a_prev, vl_plan, dsl_plan):
        """vl_plan[j]: lead speed at the end of planning step j; dsl_plan[j]: lead distance in step j."""
        N = self.N; c = self.c; dtp = c['dtp']
        q = self.q.copy(); q[0] -= 2 * c['w_da'] * a_prev
        l = self.l.copy(); u = self.u.copy()
        l[0] = u[0] = v0
        l[N:2 * N] = dsl_plan; l[N] += g0 - v0 * dtp
        u[N:2 * N] = l[N:2 * N]
        cj = vl_plan / (self.mu * G)
        self.Ax[self.pos] = -(ENV['T_REACT'] + cj)
        l[3 * N:4 * N] = ENV['D_STOP'] + c['margin'] - cj * vl_plan
        self.m.update(q=q, l=l, u=u, Ax=self.Ax)
        res = self.m.solve()
        return float(res.x[0]) if res.x is not None and np.isfinite(res.x[0]) else None


def mpc_follow(vl, mu, H, plan_s=None, delay_s=0.0, loss=0.0, seed=0, lost=None, fallback=None, dt=DT,
               safety_filter=False, filter_gamma=0.5, caution=None, **over):
    """Simulate the preview MPC behind the lead trace vl. Same vehicle limits and actuator lag as aev_sim.

    The lead car broadcasts its speed plan for the next plan_s seconds (default: H) every dt over V2V.
    A message arrives delay_s late and is lost with probability loss. The follower plans with the newest
    plan it has received; beyond the end of that plan it assumes the lead keeps its last planned speed.
    If the plan it holds reaches less than min_plan_s ahead (a long V2V outage), it falls back to the plain
    gap-and-speed law with the gains in fallback (h, kp, kv), as CACC falls back to ACC.
    lost: optional array, True where a message is lost (overrides loss and seed), for example from burst_loss.
    safety_filter: cap every command so the gap cannot fall through the safety bound (same filter as the fuzzy follower)."""
    ctl = PreviewMPC(H, mu, **over); c = ctl.c; N = ctl.N
    n = len(vl); sub = int(round(c['dtp'] / dt)); every = int(round(c['step_s'] / dt))
    plan_steps = int(round((H if plan_s is None else plan_s) / dt)); delay_steps = int(round(delay_s / dt))
    if lost is None:
        lost = np.random.default_rng(seed).random(n) < loss
    fb = dict(h=CENTRE['h'], kp=0.2, kv=0.7); fb.update(fallback or {})
    min_plan = int(round(c['min_plan_s'] / dt)); n_fb = 0
    a_trac, a_brake = mu * G * FS, mu * G
    v = vl[0]; a = 0.0; d = CENTRE['d0'] + CENTRE['h'] * v; a_des = 0.0; last = -1
    V = np.empty(n); A = np.empty(n); D = np.empty(n); solve_ms = []; failed = 0; ages = []
    for k in range(n):
        ks = k - delay_steps
        if ks >= 0 and not lost[ks]:
            last = ks                                         # newest plan received so far was sent at step ks
        if k % every == 0:
            reach = (last + plan_steps - k) if last >= 0 else -1      # how far ahead the newest plan still reaches
            if last >= 0:
                ages.append((k - last) * dt)
            if reach < min_plan and k + min_plan < n:
                n_fb += 1                                     # outage: plain gap-and-speed law
                x = fb['kp'] * (d - (CENTRE['d0'] + fb['h'] * v)) + fb['kv'] * (vl[k] - v)
            else:
                pred = np.full(N * sub + 1, vl[k])
                m = min(min(last + plan_steps, n - 1) - k, N * sub)
                if m >= 0:
                    pred[:m + 1] = vl[k:k + m + 1]; pred[m + 1:] = vl[k + m]
                t0 = time.perf_counter()
                x = ctl.solve(v, d, a, pred[sub::sub], pred[:N * sub].reshape(N, sub).sum(axis=1) * dt)
                solve_ms.append(1000 * (time.perf_counter() - t0))
                if x is None:
                    failed += 1; x = CENTRE_FALLBACK(d, v, vl[k])
            a_des = min(max(x, -a_brake), a_trac)
        a_cmd = a_des
        if safety_filter:
            closing = max(0.0, v * v - vl[k] * vl[k]) / (2 * mu * G)
            den = ENV['T_REACT'] + (v / (mu * G) if v > vl[k] else 0.0)
            a_cmd = max(-a_brake, min(a_cmd, ((vl[k] - v) + filter_gamma * (d - ENV['D_STOP'] - ENV['T_REACT'] * v - closing)) / den))
        if caution is not None:
            # same filter as the fuzzy follower: one actuator lag ahead, a reserve, and more time gap as the plan runs out
            avail = min(1.0, max(0.0, (last + plan_steps - k) / plan_steps)) if last >= 0 else 0.0
            vp = max(0.0, v + a * c['tau']); gp = d + (vl[k] - 0.5 * (v + vp)) * c['tau']
            glo = ENV['D_STOP'] + (ENV['T_REACT'] + caution['unc_gap'] * (1.0 - avail)) * vp; den = ENV['T_REACT']
            if vp > vl[k]:
                glo += (vp * vp - vl[k] * vl[k]) / (2 * mu * G); den += vp / (mu * G)
            a_cmd = max(-a_brake, min(a_cmd, ((vl[k] - vp) + caution['gamma'] * (gp - glo - caution['margin'])) / den))
        a += dt / c['tau'] * (a_cmd - a)
        v_new = v + a * dt
        if v_new < 0.0:
            v_new = 0.0; a = (v_new - v) / dt
        d += (vl[k] - 0.5 * (v + v_new)) * dt
        v = v_new
        V[k] = v; A[k] = a; D[k] = d
    solve_ms = solve_ms or [float('nan')]
    return V, A, D, dict(solve_ms_median=float(np.median(solve_ms)), solve_ms_p95=float(np.percentile(solve_ms, 95)),
                         solves=len(solve_ms), failed=failed, fallback_share=float(n_fb / max(1, n_fb + len(solve_ms))),
                         max_plan_age_s=float(max(ages)) if ages else float('nan'))


def CENTRE_FALLBACK(d, v, vl):
    """Plain gap-and-speed law used only if a solve fails."""
    return 0.2 * (d - (CENTRE['d0'] + CENTRE['h'] * v)) + 0.7 * (vl - v)


def burst_loss(n, share, mean_s, seed, dt=DT):
    """V2V outages: all messages are lost during an outage. share = part of the time in outage, mean_s = mean outage length."""
    rng = np.random.default_rng(seed); u = rng.random(n)
    p_end = dt / mean_s; p_start = p_end * share / (1.0 - share)
    lost = np.zeros(n, dtype=np.bool_); bad = False
    for i in range(n):
        bad = (u[i] >= p_end) if bad else (u[i] < p_start)
        lost[i] = bad
    return lost


def cacc_follow(vl, mu, lost, delay_s=0.0, dt=DT, **gains):
    """aev_sim's CACC with a given loss pattern (True = message lost)."""
    p = dict(aev_sim.DEFAULTS, **gains)
    a_lead = np.zeros(len(vl)); a_lead[1:] = np.diff(vl) / dt
    return aev_sim._follow(vl, a_lead, dt, True, mu, int(round(delay_s / dt)), np.asarray(lost, dtype=np.bool_),
                           p['h'], p['d0'], p['kp'], p['kv'], p['kff'], p['tau'], int(round(p['timeout_s'] / dt)))
