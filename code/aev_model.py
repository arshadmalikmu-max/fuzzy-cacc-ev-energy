
"""Longitudinal energy model of a battery electric vehicle (AEV Q1 study, Phase 1)."""
import numpy as np
G = 9.81

# 2013 Nissan Leaf starting values. Step 5 calibrates the last four on real trips.
LEAF_2013 = dict(
    mass_kg=1601.0,          # 1521 kg kerb mass + 80 kg driver
    CdA_m2=0.29 * 2.27,      # drag coefficient x frontal area (m2)
    Crr=0.009,               # tyre rolling-resistance coefficient
    rot_factor=1.05,         # extra inertia of wheels and motor
    regen_max_kW=30.0,       # regenerative braking power limit
    T_ref_C=20.0,            # below this temperature the cold-weather load starts
    eta_drive=0.88,          # battery-to-wheel efficiency when driving      (calibrated)
    eta_regen=0.70,          # wheel-to-battery efficiency when braking      (calibrated)
    base_aux_W=300.0,        # always-on electrical load                     (calibrated)
    cold_aux_W_per_C=20.0,   # extra load per degree C below T_ref_C        (calibrated)
)

def air_density(T_C):
    return 101325.0 / (287.05 * (T_C + 273.15))

def battery_power_W(v, a, p, T_C=20.0, grade=0.0, aux_W=0.0):
    """Battery power in W (+ = discharge) for speed v (m/s) and acceleration a (m/s2)."""
    v = np.asarray(v, float); a = np.asarray(a, float)
    theta = np.arctan(grade)
    F = (p['mass_kg'] * p['rot_factor'] * a
         + p['mass_kg'] * G * p['Crr'] * np.cos(theta) * (v > 0.1)
         + 0.5 * air_density(T_C) * p['CdA_m2'] * v ** 2
         + p['mass_kg'] * G * np.sin(theta))
    P_wheel = F * v
    P_traction = np.where(P_wheel >= 0, P_wheel / p['eta_drive'],
                          np.maximum(P_wheel * p['eta_regen'], -p['regen_max_kW'] * 1000.0))
    P_aux = p['base_aux_W'] + p['cold_aux_W_per_C'] * max(0.0, p['T_ref_C'] - T_C) + aux_W
    return P_traction + P_aux

def trip_energy_Wh(t, v, p, T_C=20.0, grade=0.0, aux_W=0.0):
    """Battery energy in Wh over a speed trace v (m/s) sampled at times t (s)."""
    t = np.asarray(t, float); v = np.asarray(v, float)
    a = np.gradient(v, t)
    P = battery_power_W(v, a, p, T_C, grade, aux_W)
    dt = np.diff(t, append=t[-1])
    return float(np.sum(P * dt) / 3600.0)
