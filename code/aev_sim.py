
"""Car-following simulator for the AEV Q1 study (Phase 2a).

An ego electric car follows a lead car whose speed comes from a drive cycle.
  mode 'ACC'  : radar only (gap and relative speed, no delay)
  mode 'CACC' : ACC plus the lead car's acceleration received over V2V at 10 Hz,
                with a delay and random packet loss; if nothing arrives for
                timeout_s the controller falls back to ACC.
Road friction mu limits traction (front-wheel drive), braking, and regenerative braking.
"""
import numpy as np
import aev_model
try:
    from numba import njit
except Exception:                                   # numba missing: run as plain Python
    def njit(f):
        return f

G = 9.81
FRONT_SHARE = 0.59     # share of the car's weight on the driven front axle (2016 Leaf value in NREL FASTSim)
DT = 0.1               # simulation step, s (V2V messages are sent every step = 10 Hz)
DEFAULTS = dict(
    h=1.5,             # time headway, s (same for every controller)
    d0=5.0,            # standstill gap, m
    kp=0.2, kv=0.7,    # feedback gains on gap error (1/s2) and relative speed (1/s): starting values
    kff=0.8,           # feed-forward gain on the lead acceleration received over V2V
    tau=0.5,           # actuator lag, s
    timeout_s=0.5,     # CACC falls back to ACC if no message arrived for this long
    lead_frac=0.7,     # the lead car uses at most this share of the available friction
)

def lead_trace(t, v, mu, dt=DT, frac=DEFAULTS['lead_frac']):
    """Drive cycle resampled to dt, with acceleration and braking limited to what friction mu allows."""
    tt = np.arange(0.0, t[-1] + 1e-9, dt)
    raw = np.interp(tt, t, v)
    out = np.empty_like(raw); out[0] = raw[0]
    up = frac * mu * G * FRONT_SHARE * dt
    down = frac * mu * G * dt
    for k in range(1, len(raw)):
        out[k] = min(max(raw[k], out[k - 1] - down), out[k - 1] + up)
    return tt, out

@njit
def _follow(v_lead, a_lead, dt, use_v2v, mu, delay_steps, lost, h, d0, kp, kv, kff, tau, timeout_steps):
    n = len(v_lead)
    a_trac = mu * G * FRONT_SHARE          # traction limit, front-wheel drive
    a_brake = mu * G                       # braking limit, all four wheels
    v = v_lead[0]; a = 0.0; d = d0 + h * v
    V = np.empty(n); A = np.empty(n); D = np.empty(n)
    rx = 0.0; age = 1000000
    for k in range(n):
        if use_v2v:
            age += 1
            ks = k - delay_steps           # the message arriving now was sent delay_steps ago
            if ks >= 0 and not lost[ks]:
                rx = a_lead[ks]; age = 0
        a_des = kp * (d - (d0 + h * v)) + kv * (v_lead[k] - v)
        if use_v2v and age <= timeout_steps:
            a_des += kff * rx
        if a_des > a_trac: a_des = a_trac
        if a_des < -a_brake: a_des = -a_brake
        a += dt / tau * (a_des - a)
        v_new = v + a * dt
        if v_new < 0.0:
            v_new = 0.0; a = (v_new - v) / dt
        d += (v_lead[k] - 0.5 * (v + v_new)) * dt
        v = v_new
        V[k] = v; A[k] = a; D[k] = d
    return V, A, D

def follow(v_lead, mu, mode, delay_s=0.0, loss=0.0, seed=0, dt=DT, **overrides):
    """Simulate the ego car. Returns speed, acceleration and gap arrays."""
    p = dict(DEFAULTS, **overrides)
    n = len(v_lead)
    a_lead = np.zeros(n); a_lead[1:] = np.diff(v_lead) / dt
    lost = np.random.default_rng(seed).random(n) < loss
    return _follow(v_lead, a_lead, dt, mode == 'CACC', mu, int(round(delay_s / dt)), lost,
                   p['h'], p['d0'], p['kp'], p['kv'], p['kff'], p['tau'], int(round(p['timeout_s'] / dt)))

def battery_energy(v, a, p, mu, dt=DT, T_C=20.0):
    """Battery energy (Wh) with regenerative braking limited by friction on the front axle.

    Same physics as aev_model (Phase 1), flat road, no heater or A/C. Returns a dict."""
    m = p['mass_kg']
    F = m * p['rot_factor'] * a + m * G * p['Crr'] * (v > 0.1) + 0.5 * aev_model.air_density(T_C) * p['CdA_m2'] * v ** 2
    F_regen = np.where(F < 0, np.maximum(F, -mu * m * G * FRONT_SHARE), 0.0)
    P_regen = np.maximum(F_regen * v * p['eta_regen'], -p['regen_max_kW'] * 1000.0)
    P_drive = np.where(F >= 0, F * v / p['eta_drive'], 0.0)
    P_aux = p['base_aux_W'] + p['cold_aux_W_per_C'] * max(0.0, p['T_ref_C'] - T_C)
    brake_wheel = -np.sum(np.where(F < 0, F * v, 0.0)) * dt / 3600.0
    regen_batt = -np.sum(P_regen) * dt / 3600.0
    return dict(E_Wh=float(np.sum(P_drive + P_regen + P_aux) * dt / 3600.0),
                brake_wheel_Wh=float(brake_wheel), regen_batt_Wh=float(regen_batt),
                regen_share=float(regen_batt / p['eta_regen'] / brake_wheel) if brake_wheel > 0 else float('nan'))

def preview_follower(v_lead, window_s, dt=DT):
    """A follower that drives the lead speed averaged over window_s seconds centred on now.

    It needs to know the lead speed window_s/2 ahead (perfect preview). Used only to measure headroom."""
    n = int(round(window_s / dt))
    if n < 2:
        return v_lead.copy()
    pad = np.concatenate([np.full(n // 2, v_lead[0]), v_lead, np.full(n - n // 2 - 1, v_lead[-1])])
    return np.convolve(pad, np.ones(n) / n, mode='valid')[:len(v_lead)]
