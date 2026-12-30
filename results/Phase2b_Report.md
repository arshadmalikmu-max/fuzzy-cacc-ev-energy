# Phase 2b report, AEV Q1 study

- Run by: Muhammad Arshad
- Date: 2026-12-19 06:39:46
- Python 3.13.18, packages {'numpy': '2.4.6', 'pandas': '2.2.3', 'scipy': '1.16.3', 'numba': '0.64.0', 'osqp': '1.1.3'}
- Written automatically by the notebook from the files in `AEV_Q1/results`.

## Summary

| Check | Result |
| --- | --- |
| Headroom gate: DP at least 3% below the tuned CACC, both cars, every friction level (Step 5) | **PASS** |
| DP optimum inside the envelope in every run | True |
| Controller and V2V combinations outside the envelope | 15 |
| Collisions | 0 |
| MPC plans solved / failed | 849540 / 0 |
| Comparison with expected values | 36 of 36 match, 0 differ |
| Fixes made to the notebook | 0 |

## Run log

| time | step | status | note |
| --- | --- | --- | --- |
| 2026-12-19 06:08:02 | 0 Drive and setup | DONE | run by Muhammad Arshad |
| 2026-12-19 06:08:40 | 1 Load files and benchmark code | DONE | 4 cycles, cars: Leaf 10, Leaf 455 |
| 2026-12-19 06:09:51 | 2 Tuning and reactive runs | DONE | valid settings: ACC 17/180, CACC 75/720 |
| 2026-12-19 06:15:52 | 3 DP optimum | DONE | 24 runs in 99 s, inside envelope: True |
| 2026-12-19 06:24:25 | 4 Preview MPC | DONE | 849540 plans solved, 0 failed |
| 2026-12-19 06:36:45 | 5 Findings and headroom gate | PASS | runs outside envelope: 15 |
| 2026-12-19 06:39:46 | 6 Report | DONE |  |

## The gap envelope

Every controller is judged against the same bounds (gap in m, speed in m/s, tolerance 0.5 m):

- Safety bound: gap >= 3.0 + 1.0 x speed + max(0, speed^2 - lead speed^2) / (2 x friction x 9.81)
- Upper bound: gap <= 7.0 + 2.0 x speed

## Tuning by the fixed rule (Step 2)

| controller | h | kp | kv | tested | string_stable | inside_envelope | valid | energy_vs_default_ACC_pct | kff |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ACC | 1.9 | 0.8 | 1.0 | 180 | 105 | 17 | 17 | -1.25 |  |
| CACC | 1.8 | 0.4 | 0.35 | 720 | 333 | 88 | 75 | -1.65 | 0.8 |

Default ACC (Phase 2a settings) inside the envelope everywhere: False; its worst break of the safety bound is 2.52 m.

## Energy by controller, ideal V2V (Wh/km, 4 cycles pooled)

| car | mu | LEAD | ACC_default | ACC_tuned | CACC_tuned | MPC_5 | MPC_10 | MPC_20 | DP |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Leaf 10 | 0.3 | 155.59 | 153.29 | 151.28 | 150.69 | 149.13 | 146.4 | 146.68 | 143.65 |
| Leaf 10 | 0.5 | 155.71 | 153.67 | 151.72 | 151.09 | 150.11 | 146.84 | 147.16 | 143.85 |
| Leaf 10 | 0.9 | 155.67 | 153.66 | 151.74 | 151.13 | 150.8 | 147.01 | 147.19 | 143.78 |
| Leaf 455 | 0.3 | 119.66 | 118.04 | 116.54 | 116.09 | 114.97 | 112.92 | 113.13 | 110.85 |
| Leaf 455 | 0.5 | 119.62 | 118.25 | 116.82 | 116.34 | 115.69 | 113.26 | 113.51 | 111.02 |
| Leaf 455 | 0.9 | 119.6 | 118.25 | 116.84 | 116.37 | 116.2 | 113.38 | 113.52 | 110.97 |

## Saving against the tuned ACC, ideal V2V (%)

| car | mu | ACC_default | ACC_tuned | CACC_tuned | MPC_5 | MPC_10 | MPC_20 | DP |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Leaf 10 | 0.3 | -1.33 | 0.0 | 0.39 | 1.42 | 3.23 | 3.04 | 5.05 |
| Leaf 10 | 0.5 | -1.29 | 0.0 | 0.42 | 1.06 | 3.22 | 3.01 | 5.19 |
| Leaf 10 | 0.9 | -1.27 | 0.0 | 0.4 | 0.62 | 3.12 | 3.0 | 5.25 |
| Leaf 455 | 0.3 | -1.29 | 0.0 | 0.38 | 1.35 | 3.1 | 2.93 | 4.88 |
| Leaf 455 | 0.5 | -1.22 | 0.0 | 0.41 | 0.97 | 3.05 | 2.84 | 4.97 |
| Leaf 455 | 0.9 | -1.21 | 0.0 | 0.4 | 0.54 | 2.96 | 2.84 | 5.03 |

## Share of the headroom captured, ideal V2V (%)

Headroom = tuned ACC minus DP optimum. 100 = as good as the optimum, 0 = same as the tuned ACC.

| car | mu | CACC_tuned | MPC_5 | MPC_10 | MPC_20 |
| --- | --- | --- | --- | --- | --- |
| Leaf 10 | 0.3 | 7.8 | 28.1 | 64.0 | 60.3 |
| Leaf 10 | 0.5 | 8.0 | 20.4 | 62.0 | 57.9 |
| Leaf 10 | 0.9 | 7.7 | 11.8 | 59.4 | 57.2 |
| Leaf 455 | 0.3 | 7.8 | 27.6 | 63.6 | 60.0 |
| Leaf 455 | 0.5 | 8.3 | 19.5 | 61.4 | 57.1 |
| Leaf 455 | 0.9 | 7.9 | 10.8 | 58.9 | 56.4 |

## Share of the headroom captured under degraded V2V (%)

V2V conditions: {"ideal": {"delay": 0.0, "kind": "none"}, "random": {"delay": 0.3, "kind": "random", "loss": 0.5}, "outage5": {"delay": 0.3, "kind": "burst", "share": 0.3, "mean_s": 5.0}, "outage10": {"delay": 0.3, "kind": "burst", "share": 0.5, "mean_s": 10.0}}

`MPC_10` falls back to the tuned ACC during a long outage. `MPC_10_soft` is the same controller with a gentle fallback (h 1.5, kp 0.2, kv 0.7).

| car | ctrl | mu | ideal | random | outage5 | outage10 |
| --- | --- | --- | --- | --- | --- | --- |
| Leaf 10 | CACC_tuned | 0.3 | 7.8 | -3.2 | -10.8 | -17.6 |
| Leaf 10 | CACC_tuned | 0.5 | 8.0 | -1.7 | -8.7 | -16.1 |
| Leaf 10 | CACC_tuned | 0.9 | 7.7 | -1.8 | -8.5 | -15.8 |
| Leaf 10 | MPC_10 | 0.3 | 64.0 | 63.7 | -86.4 | -221.4 |
| Leaf 10 | MPC_10 | 0.5 | 62.0 | 61.6 | -137.8 | -307.9 |
| Leaf 10 | MPC_10 | 0.9 | 59.4 | 59.2 | -185.5 | -398.3 |
| Leaf 10 | MPC_10_soft | 0.3 | 64.0 | 63.7 | 53.0 | 31.8 |
| Leaf 10 | MPC_10_soft | 0.5 | 62.0 | 61.6 | 50.9 | 30.0 |
| Leaf 10 | MPC_10_soft | 0.9 | 59.4 | 59.2 | 48.8 | 28.2 |
| Leaf 455 | CACC_tuned | 0.3 | 7.8 | -2.7 | -10.7 | -17.2 |
| Leaf 455 | CACC_tuned | 0.5 | 8.3 | -1.0 | -8.1 | -15.2 |
| Leaf 455 | CACC_tuned | 0.9 | 7.9 | -1.2 | -7.7 | -14.9 |
| Leaf 455 | MPC_10 | 0.3 | 63.6 | 63.3 | -81.7 | -212.6 |
| Leaf 455 | MPC_10 | 0.5 | 61.4 | 61.0 | -137.8 | -307.3 |
| Leaf 455 | MPC_10 | 0.9 | 58.9 | 58.7 | -188.1 | -402.5 |
| Leaf 455 | MPC_10_soft | 0.3 | 63.6 | 63.3 | 52.9 | 31.8 |
| Leaf 455 | MPC_10_soft | 0.5 | 61.4 | 61.0 | 50.6 | 30.1 |
| Leaf 455 | MPC_10_soft | 0.9 | 58.9 | 58.7 | 48.6 | 28.4 |

| v2v | time on the fallback (%) |
| --- | --- |
| ideal | 0.0 |
| random | 0.1 |
| outage5 | 6.4 |
| outage10 | 20.9 |

## Safety and envelope by controller

| mu | ctrl | v2v | in_envelope | safety_break_m | upper_break_m | time_below_safety_pct | min_ttc_s | collisions | gap_float_m |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.3 | ACC_default | ideal | False | 2.52 | 0.0 | 2.53 | 3.46 | 0 | 1.24 |
| 0.3 | ACC_tuned | ideal | True | 0.0 | 0.12 | 0.0 | 3.92 | 0 | 14.54 |
| 0.3 | CACC_tuned | ideal | True | 0.0 | 0.0 | 0.0 | 3.85 | 0 | 11.31 |
| 0.3 | CACC_tuned | outage10 | False | 4.22 | 0.18 | 2.8 | 2.41 | 0 | 11.24 |
| 0.3 | CACC_tuned | outage5 | False | 4.86 | 0.41 | 1.58 | 2.57 | 0 | 11.25 |
| 0.3 | CACC_tuned | random | True | 0.0 | 0.11 | 0.0 | 3.79 | 0 | 11.38 |
| 0.3 | DP | ideal | True | 0.05 | 0.0 | 0.0 | 2.64 | 0 | 18.94 |
| 0.3 | MPC_10 | ideal | True | 0.02 | 0.0 | 0.0 | 3.02 | 0 | 9.29 |
| 0.3 | MPC_10 | outage10 | False | 0.19 | 4.91 | 0.0 | 3.01 | 0 | 17.88 |
| 0.3 | MPC_10 | outage5 | False | 0.15 | 1.1 | 0.0 | 3.01 | 0 | 15.8 |
| 0.3 | MPC_10 | random | True | 0.02 | 0.0 | 0.0 | 3.02 | 0 | 9.38 |
| 0.3 | MPC_10_soft | ideal | True | 0.02 | 0.0 | 0.0 | 3.02 | 0 | 9.29 |
| 0.3 | MPC_10_soft | outage10 | False | 7.64 | 0.42 | 1.7 | 3.02 | 0 | 9.65 |
| 0.3 | MPC_10_soft | outage5 | False | 4.65 | 0.42 | 0.4 | 3.02 | 0 | 9.45 |
| 0.3 | MPC_10_soft | random | True | 0.02 | 0.0 | 0.0 | 3.02 | 0 | 9.38 |
| 0.3 | MPC_20 | ideal | True | 0.0 | 0.0 | 0.0 | 3.02 | 0 | 8.33 |
| 0.3 | MPC_5 | ideal | True | 0.0 | 0.0 | 0.0 | 3.07 | 0 | 13.96 |
| 0.5 | ACC_default | ideal | True | 0.0 | 0.0 | 0.0 | 3.59 | 0 | 1.41 |
| 0.5 | ACC_tuned | ideal | True | 0.0 | 0.37 | 0.0 | 4.11 | 0 | 14.54 |
| 0.5 | CACC_tuned | ideal | True | 0.0 | 0.0 | 0.0 | 3.64 | 0 | 11.31 |
| 0.5 | CACC_tuned | outage10 | True | 0.0 | 0.29 | 0.0 | 2.56 | 0 | 11.24 |
| 0.5 | CACC_tuned | outage5 | True | 0.0 | 0.48 | 0.0 | 2.78 | 0 | 11.25 |
| 0.5 | CACC_tuned | random | False | 0.0 | 0.7 | 0.0 | 3.79 | 0 | 11.38 |
| 0.5 | DP | ideal | True | 0.04 | 0.0 | 0.0 | 3.11 | 0 | 19.13 |
| 0.5 | MPC_10 | ideal | True | 0.0 | 0.0 | 0.0 | 2.89 | 0 | 9.92 |
| 0.5 | MPC_10 | outage10 | False | 0.0 | 1.19 | 0.0 | 2.89 | 0 | 16.93 |
| 0.5 | MPC_10 | outage5 | False | 0.0 | 1.19 | 0.0 | 2.89 | 0 | 17.49 |
| 0.5 | MPC_10 | random | True | 0.0 | 0.0 | 0.0 | 2.89 | 0 | 9.95 |
| 0.5 | MPC_10_soft | ideal | True | 0.0 | 0.0 | 0.0 | 2.89 | 0 | 9.92 |
| 0.5 | MPC_10_soft | outage10 | False | 0.49 | 0.56 | 0.0 | 2.89 | 0 | 10.54 |
| 0.5 | MPC_10_soft | outage5 | True | 0.0 | 0.0 | 0.0 | 2.89 | 0 | 10.05 |
| 0.5 | MPC_10_soft | random | True | 0.0 | 0.0 | 0.0 | 2.89 | 0 | 9.95 |
| 0.5 | MPC_20 | ideal | True | 0.0 | 0.0 | 0.0 | 2.89 | 0 | 8.52 |
| 0.5 | MPC_5 | ideal | True | 0.0 | 0.0 | 0.0 | 2.98 | 0 | 14.03 |
| 0.9 | ACC_default | ideal | True | 0.0 | 0.0 | 0.0 | 3.59 | 0 | 1.51 |
| 0.9 | ACC_tuned | ideal | True | 0.0 | 0.38 | 0.0 | 4.11 | 0 | 14.54 |
| 0.9 | CACC_tuned | ideal | True | 0.0 | 0.0 | 0.0 | 3.64 | 0 | 11.31 |
| 0.9 | CACC_tuned | outage10 | True | 0.0 | 0.29 | 0.0 | 2.56 | 0 | 11.24 |
| 0.9 | CACC_tuned | outage5 | True | 0.0 | 0.48 | 0.0 | 2.78 | 0 | 11.25 |
| 0.9 | CACC_tuned | random | False | 0.0 | 0.7 | 0.0 | 3.79 | 0 | 11.38 |
| 0.9 | DP | ideal | True | 0.0 | 0.0 | 0.0 | 2.79 | 0 | 19.34 |
| 0.9 | MPC_10 | ideal | True | 0.0 | 0.0 | 0.0 | 2.89 | 0 | 10.52 |
| 0.9 | MPC_10 | outage10 | False | 0.0 | 2.49 | 0.0 | 2.89 | 0 | 19.4 |
| 0.9 | MPC_10 | outage5 | False | 0.0 | 2.24 | 0.0 | 2.89 | 0 | 19.27 |
| 0.9 | MPC_10 | random | True | 0.0 | 0.0 | 0.0 | 2.89 | 0 | 10.53 |
| 0.9 | MPC_10_soft | ideal | True | 0.0 | 0.0 | 0.0 | 2.89 | 0 | 10.52 |
| 0.9 | MPC_10_soft | outage10 | False | 0.0 | 0.56 | 0.0 | 2.89 | 0 | 10.9 |
| 0.9 | MPC_10_soft | outage5 | True | 0.0 | 0.0 | 0.0 | 2.89 | 0 | 10.57 |
| 0.9 | MPC_10_soft | random | True | 0.0 | 0.0 | 0.0 | 2.89 | 0 | 10.53 |
| 0.9 | MPC_20 | ideal | True | 0.0 | 0.0 | 0.0 | 2.89 | 0 | 8.59 |
| 0.9 | MPC_5 | ideal | True | 0.0 | 0.0 | 0.0 | 2.97 | 0 | 14.06 |

## Controller timing

- DP optimum: 99 s for 24 runs (offline benchmark, not a real-time controller).
- MPC time per plan (ms), median: {'5': 0.14003500007220282, '10': 0.20187424996720438, '20': 0.38621200008037704}; worst 95th percentile: {'5': 0.5509279999387218, '10': 1.5514383998493033, '20': 3.212726900028426}. The controller re-plans every 500 ms.

Full tables: `results/p2b_summary.csv`, `results/p2b_tuning.csv`, `results/p2b_runs_reactive.csv`, `results/p2b_runs_dp.csv`, `results/p2b_runs_mpc.csv`. Figures: `figures/p2b_ladder.png`, `figures/p2b_v2v.png`, `figures/p2b_example.png`.

## Comparison with the expected values

| item | value | expected | tolerance | result |
| --- | --- | --- | --- | --- |
| ACC0_dry_455 | 118.246 | 118.246 | 0.05 | matches |
| valid_ACC | 17.0 | 17.0 | 2.0 | matches |
| tuned_h_ACC | 1.9 | 1.9 | 0.001 | matches |
| tuned_score_ACC | -1.25 | -1.25 | 0.1 | matches |
| valid_CACC | 75.0 | 75.0 | 4.0 | matches |
| tuned_h_CACC | 1.8 | 1.8 | 0.001 | matches |
| tuned_score_CACC | -1.645 | -1.65 | 0.1 | matches |
| ACC_tuned_dry_10 | 151.742 | 151.74 | 0.3 | matches |
| CACC_tuned_dry_10 | 151.129 | 151.13 | 0.3 | matches |
| ACC_tuned_dry_455 | 116.837 | 116.84 | 0.3 | matches |
| CACC_tuned_dry_455 | 116.373 | 116.37 | 0.3 | matches |
| DP_dry_10 | 143.776 | 143.78 | 0.3 | matches |
| DP_snow_10 | 143.645 | 143.64 | 0.3 | matches |
| DP_dry_455 | 110.966 | 110.97 | 0.3 | matches |
| DP_snow_455 | 110.853 | 110.85 | 0.3 | matches |
| DP_in_envelope | 1.0 | 1.0 | 0.0 | matches |
| MPC10_dry_10 | 147.007 | 147.01 | 0.5 | matches |
| MPC10_dry_455 | 113.376 | 113.38 | 0.5 | matches |
| mpc_failed | 0.0 | 0.0 | 0.0 | matches |
| H1_dry_10 | 5.249 | 5.25 | 0.3 | matches |
| H1_snow_10 | 5.046 | 5.05 | 0.3 | matches |
| H2_MPC10_dry_10 | 59.446 | 59.4 | 5.0 | matches |
| H2_CACC_dry_10 | 7.69 | 7.7 | 3.0 | matches |
| H3_MPC10_outage10_dry_10 | -398.293 | -398.0 | 40.0 | matches |
| H3_CACC_outage10_dry_10 | -15.825 | -15.8 | 5.0 | matches |
| H3_MPC10soft_outage5_dry_10 | 48.815 | 48.8 | 8.0 | matches |
| H3_MPC10soft_outage10_dry_10 | 28.215 | 28.2 | 8.0 | matches |
| H1_dry_455 | 5.025 | 5.03 | 0.3 | matches |
| H1_snow_455 | 4.879 | 4.88 | 0.3 | matches |
| H2_MPC10_dry_455 | 58.949 | 58.9 | 5.0 | matches |
| H2_CACC_dry_455 | 7.903 | 7.9 | 3.0 | matches |
| H3_MPC10_outage10_dry_455 | -402.477 | -402.0 | 40.0 | matches |
| H3_CACC_outage10_dry_455 | -14.932 | -14.9 | 5.0 | matches |
| H3_MPC10soft_outage5_dry_455 | 48.566 | 48.6 | 8.0 | matches |
| H3_MPC10soft_outage10_dry_455 | 28.419 | 28.4 | 8.0 | matches |
| collisions | 0.0 | 0.0 | 0.0 | matches |

## Fixes and notes

None.
