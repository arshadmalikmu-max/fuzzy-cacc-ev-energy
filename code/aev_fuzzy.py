"""AEV Q1 study, Phase 3: energy-aware fuzzy follower.

27 rules (3 inputs x 3 fuzzy sets), zero-order Sugeno. Written to Drive by the Phase 3 notebook.
Inputs:
  1. where the gap sits inside the envelope (0 = on the safety bound, 1 = on the upper bound);
     the safety bound depends on road friction, so this input is friction-aware
  2. lead speed minus own speed
  3. trend: mean lead speed over the next PLAN_S seconds (from the plan shared over V2V) minus the lead speed now.
     When the plan runs out during a V2V outage this input fades to zero, so the same rules keep working
     as a radar-only follower. There is no switch to a second controller.
Output: acceleration command. A safety filter then caps it so the gap cannot fall through the safety bound.
The filter looks one actuator lag ahead and keeps FILTER_MARGIN metres in reserve.
Caution under uncertainty: as the shared plan runs out, the safety bound used by input 1 and by the filter is raised
by UNC_GAP_S seconds of travel, so the follower backs away from the lead car early in an outage.
"""
import numpy as np
from numba import njit
import aev_sim, aev_bench

G = 9.81
FS = aev_sim.FRONT_SHARE
DT = aev_sim.DT
PLAN_S = 10.0          # length of the shared speed plan and of the trend window, s
GAMMA = 0.5            # safety filter: how fast the gap may approach the safety bound, 1/s
FILTER_MARGIN = 4.0    # m kept above the safety bound by the filter
UNC_GAP_S = 0.3        # s of extra time gap required when no shared plan is available
SETS = [['near safety bound', 'middle', 'near upper bound'], ['lead slower', 'same speed', 'lead faster'],
        ['lead will slow', 'lead holds', 'lead will speed up']]
DEFAULT_SCALES = (2.0, 2.0)   # m/s: input 2 and input 3 are divided by these before the fuzzy sets


@njit(cache=False)
def _mf3(x):
    """Memberships of x in three triangular sets centred at -1, 0, 1 (shoulders outside)."""
    if x < -1.0: x = -1.0
    if x > 1.0: x = 1.0
    if x < 0.0:
        return -x, 1.0 + x, 0.0
    return 0.0, 1.0 - x, x


@njit(cache=False)
def _sim(vl, S, mu, lost, delay_steps, plan_steps, hs, c, s2, s3, use_filter, gamma, margin, unc_gap,
         d_stop, t_react, d_up, h_up, d0c, hc, tau, dt):
    n = len(vl); a_trac = mu * G * FS; a_brake = mu * G
    v = vl[0]; a = 0.0; d = d0c + hc * v; last = -1
    V = np.empty(n); A = np.empty(n); D = np.empty(n)
    for k in range(n):
        ks = k - delay_steps
        if ks >= 0 and not lost[ks]:
            last = ks
        e = k
        if last >= 0:
            e = min(k + hs, last + plan_steps, n - 1)
        avail = (e - k) / hs                      # 1 = full plan in hand, 0 = no plan
        if avail < 0.0: avail = 0.0
        glo = d_stop + (t_react + unc_gap * (1.0 - avail)) * v
        if v > vl[k]:
            glo += (v * v - vl[k] * vl[k]) / (2.0 * mu * G)
        gup = d_up + h_up * v
        width = gup - glo
        if width < 1.0: width = 1.0
        x1 = 2.0 * (d - glo) / width - 1.0
        x2 = (vl[k] - v) / s2
        trend = 0.0
        if e > k:
            trend = ((S[e + 1] - S[k + 1]) / (e - k) - vl[k]) * ((e - k) / hs)
        x3 = trend / s3
        m1 = _mf3(x1); m2 = _mf3(x2); m3 = _mf3(x3)
        a_des = 0.0
        for i in range(3):
            for j in range(3):
                for l in range(3):
                    a_des += m1[i] * m2[j] * m3[l] * c[i * 9 + j * 3 + l]
        if use_filter:
            # look one actuator lag ahead: where speed and gap will be if the present acceleration continues
            vp = v + a * tau
            if vp < 0.0: vp = 0.0
            dp = d + (vl[k] - 0.5 * (v + vp)) * tau
            glo_p = d_stop + (t_react + unc_gap * (1.0 - avail)) * vp
            den = t_react
            if vp > vl[k]:
                glo_p += (vp * vp - vl[k] * vl[k]) / (2.0 * mu * G)
                den += vp / (mu * G)
            a_safe = ((vl[k] - vp) + gamma * (dp - glo_p - margin)) / den
            if a_des > a_safe: a_des = a_safe
        if a_des > a_trac: a_des = a_trac
        if a_des < -a_brake: a_des = -a_brake
        a += dt / tau * (a_des - a)
        v_new = v + a * dt
        if v_new < 0.0:
            v_new = 0.0; a = (v_new - v) / dt
        d += (vl[k] - 0.5 * (v + v_new)) * dt
        v = v_new
        V[k] = v; A[k] = a; D[k] = d
    return V, A, D


def follow(vl, mu, c, scales=DEFAULT_SCALES, lost=None, delay_s=0.0, use_filter=True, unc_gap=None, dt=DT):
    """Simulate the fuzzy follower. c: 27 rule outputs (m/s2). lost: True where a V2V message is lost."""
    n = len(vl); E = aev_bench.ENV
    if lost is None:
        lost = np.zeros(n, dtype=np.bool_)
    S = np.concatenate([[0.0], np.cumsum(vl)])
    return _sim(vl, S, mu, np.asarray(lost, dtype=np.bool_), int(round(delay_s / dt)), int(round(PLAN_S / dt)),
                int(round(PLAN_S / dt)), np.asarray(c, dtype=np.float64), float(scales[0]), float(scales[1]), use_filter, GAMMA,
                FILTER_MARGIN, UNC_GAP_S if unc_gap is None else float(unc_gap),
                E['D_STOP'], E['T_REACT'], E['D_UP'], E['H_UP'], aev_bench.CENTRE['d0'], aev_bench.CENTRE['h'],
                aev_sim.DEFAULTS['tau'], dt)


def rule_weights(V, D, vl, mu, scales=DEFAULT_SCALES, dt=DT):
    """Firing strength of each of the 27 rules along a given trajectory (rows: time, columns: rules), ideal V2V."""
    n = len(V); vl = vl[:n]; E = aev_bench.ENV; hs = int(round(PLAN_S / dt))
    glo = aev_bench.gap_low(V, vl, mu); gup = aev_bench.gap_up(V)
    x1 = 2.0 * (D - glo) / np.maximum(gup - glo, 1.0) - 1.0
    x2 = (vl - V) / scales[0]
    S = np.concatenate([[0.0], np.cumsum(vl)]); k = np.arange(n); e = np.minimum(k + hs, n - 1)
    m = np.maximum(e - k, 1)
    x3 = np.where(e > k, ((S[e + 1] - S[k + 1]) / m - vl) * (m / hs), 0.0) / scales[1]
    def mf(x):
        x = np.clip(x, -1.0, 1.0)
        return np.stack([np.maximum(-x, 0.0), 1.0 - np.abs(x), np.maximum(x, 0.0)], axis=1)
    m1, m2, m3 = mf(x1), mf(x2), mf(x3)
    return (m1[:, :, None, None] * m2[:, None, :, None] * m3[:, None, None, :]).reshape(n, 27)


def fit_rules(trajs, scales=DEFAULT_SCALES, ridge=1e-3):
    """Least-squares rule outputs that best reproduce the accelerations of given trajectories.

    trajs: list of (V, A, D, vl, mu), here the DP optimum on the training cycles."""
    P = np.concatenate([rule_weights(V, D, vl, mu, scales) for V, A, D, vl, mu in trajs])
    y = np.concatenate([A for V, A, D, vl, mu in trajs])
    c = np.linalg.solve(P.T @ P + ridge * len(y) * np.eye(27), P.T @ y)
    return c, P.mean(axis=0)


def rule_table(c):
    """The 27 rules as readable rows."""
    rows = []
    for i in range(3):
        for j in range(3):
            for l in range(3):
                rows.append(dict(gap=SETS[0][i], speed_difference=SETS[1][j], trend=SETS[2][l],
                                 acceleration_m_s2=round(float(c[i * 9 + j * 3 + l]), 3)))
    return rows
