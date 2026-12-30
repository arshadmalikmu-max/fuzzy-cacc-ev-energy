# Phase 7 ablation: aev_nn.py with only the three fuzzy inputs (41 parameters). Made from aev_nn.py by the notebook.
"""AEV Q1 study, Phase 5: neural-network follower, the black-box learned baseline.

Same simulator loop as the fuzzy follower (aev_fuzzy._sim): same inputs, same safety filter, same friction limits and
actuator lag, one decision per simulation step. Only the function between inputs and command differs:
a small neural network (one hidden layer of 8 softsign units) instead of the 27 rules.

    command = hand-made law (the start rules of the fuzzy training) + network output

The network sees the three inputs of the fuzzy follower (gap position in the envelope, speed difference, trend of the
shared plan) plus the car's own speed, how much of the plan is in hand, and the road friction.
With all output weights at zero the follower is exactly the hand-made law, the start point of the fuzzy training too.
It is trained by the same evolution strategy and the same objective as the fuzzy rules (policy search, a form of
reinforcement learning: Salimans et al., 2017). Written to Drive by the Phase 5 notebook.
"""
import numpy as np
from numba import njit
import aev_sim, aev_bench, aev_fuzzy

G = 9.81
FS = aev_sim.FRONT_SHARE
DT = aev_sim.DT
N_IN, N_HID = 3, 8
N_PAR = N_IN * N_HID + N_HID + N_HID + 1      # 41 parameters
A_LO, A_HI = -3.0, 2.5                         # range of the command, m/s2 (same as the fuzzy rules)
S2, S3 = aev_fuzzy.DEFAULT_SCALES              # scales of the hand-made law


def start_parameters(seed=0):
    """Random first-layer weights, zero output weights: the follower starts exactly as the hand-made law."""
    th = np.zeros(N_PAR)
    th[:N_IN * N_HID] = np.random.default_rng(1000 + seed).normal(0.0, 0.5, N_IN * N_HID)
    return th


@njit(cache=False)
def _sim(vl, S, mu, lost, delay_steps, plan_steps, hs, th, gamma, margin, unc_gap,
         d_stop, t_react, d_up, h_up, d0c, hc, tau, dt):
    n = len(vl); a_trac = mu * G * FS; a_brake = mu * G
    v = vl[0]; a = 0.0; d = d0c + hc * v; last = -1
    V = np.empty(n); A = np.empty(n); D = np.empty(n); o = np.empty(N_IN)
    nw = N_IN * N_HID
    for k in range(n):
        ks = k - delay_steps
        if ks >= 0 and not lost[ks]:
            last = ks
        e = k
        if last >= 0:
            e = min(k + hs, last + plan_steps, n - 1)
        avail = (e - k) / hs
        if avail < 0.0: avail = 0.0
        glo = d_stop + (t_react + unc_gap * (1.0 - avail)) * v
        if v > vl[k]:
            glo += (v * v - vl[k] * vl[k]) / (2.0 * mu * G)
        width = d_up + h_up * v - glo
        if width < 1.0: width = 1.0
        x1 = 2.0 * (d - glo) / width - 1.0
        dv = vl[k] - v
        trend = 0.0
        if e > k:
            trend = ((S[e + 1] - S[k + 1]) / (e - k) - vl[k]) * ((e - k) / hs)
        # hand-made law (the start rules of the fuzzy training), then the network's correction
        a_des = 0.5 * min(1.0, max(-1.0, x1)) + 1.0 * min(1.0, max(-1.0, dv / S2)) + 0.5 * min(1.0, max(-1.0, trend / S3))
        o[0] = min(2.0, max(-2.0, x1)); o[1] = min(3.0, max(-3.0, dv / S2)); o[2] = min(3.0, max(-3.0, trend / S3))
        out = th[nw + 2 * N_HID]
        for i in range(N_HID):
            s = th[nw + i]
            for j in range(N_IN):
                s += th[i * N_IN + j] * o[j]
            out += th[nw + N_HID + i] * s / (1.0 + abs(s))      # softsign unit: like tanh, cheaper to compute
        a_des += out
        if a_des > A_HI: a_des = A_HI
        if a_des < A_LO: a_des = A_LO
        # safety filter, friction limits and actuator lag: identical to the fuzzy follower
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


def follow(vl, mu, th, lost=None, delay_s=0.0, dt=DT):
    """Simulate the neural-network follower. th: its 65 parameters. lost: True where a V2V message is lost."""
    n = len(vl); E = aev_bench.ENV
    if lost is None:
        lost = np.zeros(n, dtype=np.bool_)
    S = np.concatenate([[0.0], np.cumsum(vl)]); ps = int(round(aev_fuzzy.PLAN_S / dt))
    return _sim(vl, S, mu, np.asarray(lost, dtype=np.bool_), int(round(delay_s / dt)), ps, ps, np.asarray(th, dtype=np.float64),
                aev_fuzzy.GAMMA, aev_fuzzy.FILTER_MARGIN, aev_fuzzy.UNC_GAP_S, E['D_STOP'], E['T_REACT'], E['D_UP'], E['H_UP'],
                aev_bench.CENTRE['d0'], aev_bench.CENTRE['h'], aev_sim.DEFAULTS['tau'], dt)
