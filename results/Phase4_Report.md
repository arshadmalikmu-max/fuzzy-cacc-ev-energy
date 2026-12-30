# Phase 4 report, AEV Q1 study

- Run by: Muhammad Arshad
- Date: 2026-12-21 06:28:26
- Python 3.13.18, packages {'numpy': '2.4.6', 'pandas': '2.2.3', 'scipy': '1.16.3', 'numba': '0.64.0', 'osqp': '1.1.3'}
- Written automatically by the notebook from the files in `AEV_Q1/results`.

## Summary

| Check | Result |
| --- | --- |
| Large test set | 200 trips, 1031 km |
| Collisions (cycles and test trips / large test set / tight envelope) | 0 / 0 / 0 |
| Comparison with expected values | 63 of 63 match, 0 differ |
| Fixes made to the notebook | 0 |

## Run log

| time | step | status | note |
| --- | --- | --- | --- |
| 2026-12-21 05:09:09 | 0 Drive and setup | DONE | run by Muhammad Arshad |
| 2026-12-21 05:10:16 | 1 Files, code and real trips | DONE | 16 test trips, 91.7 km |
| 2026-12-21 05:11:53 | 2 Tuning on the wider grid | DONE | ACC {'h': 1.95, 'kp': 1.6, 'kv': 1.4}, CACC {'h': 1.95, 'kp': 0.4, 'kv': 0.35, 'kff': 0.6}, 33 s |
| 2026-12-21 05:12:19 | 3 Large test set | DONE | 200 trips, 1031 km |
| 2026-12-21 05:37:38 | 4 Six trainings | DONE | seed costs 0.97584 to 0.97679 |
| 2026-12-21 05:48:04 | 5 MPC tuned | DONE | {'w_g': 0.002, 'w_da': 0.1, 'margin': 1.5}, cost 1.06788, 569 s |
| 2026-12-21 05:55:36 | 6 Cycles and test trips | DONE | 6000 rows, 206 s |
| 2026-12-21 06:18:08 | 7 Large test set | DONE | 28800 rows, 484 s |
| 2026-12-21 06:25:52 | 8 Tight envelope | DONE | 1080 rows |
| 2026-12-21 06:26:14 | 9 Findings | DONE |  |
| 2026-12-21 06:28:26 | 10 Report | DONE |  |

## Trainings (Step 4)

Cost of the Phase 3 rules (seed 0): 0.97603. Lower is better.

| variant | cost | seconds |
| --- | --- | --- |
| s1 | 0.97584 | 250 |
| s2 | 0.9766 | 250 |
| s3 | 0.97679 | 247 |
| s4 | 0.97592 | 246 |
| strict | 0.97716 | 251 |
| tight | 0.98489 | 243 |

Tight envelope: {'T_REACT': 1.2, 'H_UP': 1.8}; ACC tuned for it: {'h': 1.8, 'kp': 1.6, 'kv': 1.4} (1 valid settings).

## MPC tuned with the same objective (Step 5)

Chosen settings {'w_g': 0.002, 'w_da': 0.1, 'margin': 1.5}: cost 1.06788. Phase 3 MPC settings with the caution filter: 1.06837. Fuzzy follower: 0.97603.

| w_g | w_da | margin | cost |
| --- | --- | --- | --- |
| 0.002 | 0.1 | 1.5 | 1.06788 |
| 0.002 | 0.1 | 3.0 | 1.06807 |
| 0.002 | 0.5 | 3.0 | 1.06835 |
| 0.002 | 0.5 | 1.5 | 1.06837 |
| 0.002 | 2.0 | 3.0 | 1.06917 |
| 0.002 | 2.0 | 1.5 | 1.06963 |
| 0.0005 | 0.1 | 3.0 | 1.07077 |
| 0.008 | 2.0 | 3.0 | 1.071 |
| 0.0005 | 0.1 | 1.5 | 1.07134 |
| 0.008 | 0.5 | 3.0 | 1.07137 |
| 0.0005 | 0.5 | 3.0 | 1.07143 |
| 0.008 | 0.1 | 3.0 | 1.07158 |
| 0.008 | 2.0 | 1.5 | 1.07164 |
| 0.008 | 0.5 | 1.5 | 1.07192 |
| 0.008 | 0.1 | 1.5 | 1.07208 |
| 0.0005 | 0.5 | 1.5 | 1.07223 |
| 0.0005 | 2.0 | 3.0 | 1.07312 |
| 0.0005 | 2.0 | 1.5 | 1.07445 |

## Share of the headroom captured (%), cycles and the 16 test trips

Mean of both cars and three friction levels. `FUZZY` is the Phase 3 follower (training seed 0). `MPC_tuned_c` is the tuned MPC with the caution filter.

| set | ctrl | ideal | outage5 | outage10 |
| --- | --- | --- | --- | --- |
| cycles | FUZZY | 65.5 | 49.9 | 30.2 |
| cycles | FUZZY_s1 | 65.4 | 49.5 | 29.3 |
| cycles | FUZZY_s2 | 63.4 | 48.4 | 28.9 |
| cycles | FUZZY_s3 | 62.6 | 48.0 | 30.4 |
| cycles | FUZZY_s4 | 66.0 | 51.0 | 31.6 |
| cycles | FUZZY_strict | 61.6 | 47.7 | 29.6 |
| cycles | MPC_tuned_c | 45.7 | 35.5 | 14.9 |
| trips | FUZZY | 69.1 | 51.3 | 30.7 |
| trips | FUZZY_s1 | 68.5 | 49.9 | 29.2 |
| trips | FUZZY_s2 | 67.3 | 49.6 | 28.5 |
| trips | FUZZY_s3 | 65.5 | 50.1 | 30.6 |
| trips | FUZZY_s4 | 69.3 | 52.1 | 31.9 |
| trips | FUZZY_strict | 63.9 | 48.1 | 28.5 |
| trips | MPC_tuned_c | 45.2 | 32.3 | 14.1 |

## Worst case over all V2V conditions, cycles and the 16 test trips

| set | ctrl | safety_break_m | upper_break_m | min_ttc_s | collisions |
| --- | --- | --- | --- | --- | --- |
| cycles | FUZZY | 0.23 | 0.54 | 2.59 | 0 |
| cycles | FUZZY_s1 | 0.83 | 0.75 | 2.47 | 0 |
| cycles | FUZZY_s2 | 1.2 | 9.39 | 2.42 | 0 |
| cycles | FUZZY_s3 | 0.0 | 0.47 | 2.42 | 0 |
| cycles | FUZZY_s4 | 4.23 | 5.57 | 2.18 | 0 |
| cycles | FUZZY_strict | 0.96 | 0.95 | 2.34 | 0 |
| cycles | MPC_tuned_c | 3.64 | 0.57 | 3.07 | 0 |
| trips | FUZZY | 0.48 | 0.67 | 2.56 | 0 |
| trips | FUZZY_s1 | 1.47 | 0.7 | 2.5 | 0 |
| trips | FUZZY_s2 | 1.76 | 0.6 | 2.39 | 0 |
| trips | FUZZY_s3 | 0.75 | 0.42 | 2.36 | 0 |
| trips | FUZZY_s4 | 4.77 | 0.65 | 2.22 | 0 |
| trips | FUZZY_strict | 2.68 | 0.1 | 2.3 | 0 |
| trips | MPC_tuned_c | 4.19 | 0.29 | 3.05 | 0 |

## Five training seeds on the 16 test trips

| training_seed | cost | captured_ideal | captured_outage10 | worst_safety_break_m | worst_upper_break_m |
| --- | --- | --- | --- | --- | --- |
| 0 | 0.976 | 69.117 | 30.705 | 0.479 | 0.667 |
| 1 | 0.976 | 68.496 | 29.159 | 1.468 | 0.695 |
| 2 | 0.977 | 67.314 | 28.493 | 1.757 | 0.596 |
| 3 | 0.977 | 65.478 | 30.642 | 0.745 | 0.423 |
| 4 | 0.976 | 69.288 | 31.86 | 4.772 | 0.649 |

## Fuzzy against the tuned MPC on the 16 test trips

Saving against the tuned ACC per trip (three friction levels pooled), mean and bootstrap 95% interval over the trips.

| car | ctrl | v2v | trips | mean_saving_pct | ci_low | ci_high | trips_positive |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Leaf 10 | FUZZY | ideal | 16 | 6.68 | 5.99 | 7.31 | 16 |
| Leaf 10 | MPC_tuned_c | ideal | 16 | 4.41 | 3.76 | 5.01 | 16 |
| Leaf 10 | FUZZY minus MPC_tuned_c | ideal | 16 | 2.27 | 1.94 | 2.63 | 16 |
| Leaf 10 | FUZZY | outage10 | 16 | 2.98 | 2.68 | 3.31 | 16 |
| Leaf 10 | MPC_tuned_c | outage10 | 16 | 1.4 | 1.01 | 1.79 | 15 |
| Leaf 10 | FUZZY minus MPC_tuned_c | outage10 | 16 | 1.58 | 1.27 | 1.92 | 16 |
| Leaf 455 | FUZZY | ideal | 16 | 6.61 | 5.96 | 7.24 | 16 |
| Leaf 455 | MPC_tuned_c | ideal | 16 | 4.35 | 3.72 | 4.92 | 16 |
| Leaf 455 | FUZZY minus MPC_tuned_c | ideal | 16 | 2.26 | 1.91 | 2.61 | 16 |
| Leaf 455 | FUZZY | outage10 | 16 | 2.96 | 2.67 | 3.27 | 16 |
| Leaf 455 | MPC_tuned_c | outage10 | 16 | 1.39 | 0.99 | 1.8 | 15 |
| Leaf 455 | FUZZY minus MPC_tuned_c | outage10 | 16 | 1.57 | 1.26 | 1.89 | 16 |

## Large test set

Saving is per trip against the tuned ACC (three friction levels pooled, mean over seeds). Safety columns use the worst moment of each trip over friction levels and seeds. The MPC was run with one seed and not under `outage5`.

| ctrl | v2v | trips | trips_break_over_0p5m_pct | trips_break_over_2m_pct | break_p95_m | break_max_m | upper_break_max_m | min_ttc_s | collisions | saving_10_mean | saving_10_ci_low | saving_10_ci_high | trips_saving_10_pct | worst_trip_10_pct | saving_455_mean | saving_455_ci_low | saving_455_ci_high | trips_saving_455_pct | worst_trip_455_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ACC_tuned | ideal | 200 | 0.0 | 0.0 | 0.0 | 0.0 | 1.23 | 3.36 | 0 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |
| CACC_tuned | ideal | 200 | 0.0 | 0.0 | 0.0 | 0.0 | 1.75 | 3.25 | 0 | 0.7 | 0.64 | 0.76 | 99.0 | -0.02 | 0.69 | 0.63 | 0.75 | 99.0 | -0.02 |
| CACC_tuned | outage10 | 200 | 34.0 | 10.0 | 3.22 | 4.96 | 1.97 | 2.2 | 0 | -1.25 | -1.31 | -1.19 | 0.0 | -2.7 | -1.24 | -1.31 | -1.18 | 0.0 | -2.76 |
| CACC_tuned | outage5 | 200 | 32.0 | 9.5 | 3.23 | 4.94 | 1.97 | 2.64 | 0 | -0.77 | -0.81 | -0.72 | 0.0 | -2.15 | -0.76 | -0.81 | -0.71 | 0.0 | -2.25 |
| FUZZY | ideal | 200 | 7.0 | 1.0 | 0.68 | 5.95 | 1.44 | 1.69 | 0 | 5.99 | 5.77 | 6.21 | 100.0 | 1.79 | 5.93 | 5.72 | 6.15 | 100.0 | 1.66 |
| FUZZY | outage10 | 200 | 4.5 | 1.0 | 0.3 | 6.56 | 1.62 | 1.65 | 0 | 2.76 | 2.63 | 2.89 | 100.0 | 0.68 | 2.74 | 2.62 | 2.87 | 100.0 | 0.63 |
| FUZZY | outage5 | 200 | 5.0 | 1.0 | 0.45 | 6.21 | 1.34 | 1.68 | 0 | 4.32 | 4.15 | 4.49 | 100.0 | 1.35 | 4.29 | 4.13 | 4.47 | 100.0 | 1.24 |
| FUZZY_strict | ideal | 200 | 9.0 | 1.0 | 0.96 | 2.68 | 0.43 | 1.81 | 0 | 5.5 | 5.3 | 5.71 | 100.0 | 1.62 | 5.46 | 5.25 | 5.66 | 100.0 | 1.54 |
| FUZZY_strict | outage10 | 200 | 19.5 | 6.5 | 2.33 | 6.46 | 3.17 | 1.8 | 0 | 2.54 | 2.43 | 2.66 | 100.0 | 0.62 | 2.52 | 2.4 | 2.64 | 100.0 | 0.59 |
| FUZZY_strict | outage5 | 200 | 13.0 | 1.0 | 1.35 | 6.25 | 2.26 | 1.8 | 0 | 4.04 | 3.88 | 4.2 | 100.0 | 1.25 | 4.01 | 3.85 | 4.16 | 100.0 | 1.18 |
| MPC_tuned_c | ideal | 200 | 6.5 | 0.0 | 0.9 | 1.71 | 0.0 | 2.67 | 0 | 4.02 | 3.82 | 4.21 | 100.0 | 1.13 | 3.95 | 3.76 | 4.14 | 100.0 | 0.96 |
| MPC_tuned_c | outage10 | 200 | 36.0 | 12.5 | 3.77 | 5.16 | 0.62 | 2.67 | 0 | 1.4 | 1.23 | 1.58 | 89.0 | -1.43 | 1.37 | 1.21 | 1.54 | 88.5 | -1.41 |

## Tight envelope

Saving is against the ACC tuned for the tight envelope. `FUZZY` = Phase 3 rules, `FUZZY_tight` = rules retrained for the tight envelope.

| set | ctrl | v2v | saving_pct | safety_break_m | upper_break_m | runs_inside_envelope_pct | collisions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cycles | FUZZY | ideal | 2.26 | 1.18 | 2.42 | 25.0 | 0 |
| cycles | FUZZY | outage10 | 1.04 | 0.91 | 3.08 | 41.67 | 0 |
| cycles | FUZZY_tight | ideal | 1.99 | 0.23 | 0.39 | 100.0 | 0 |
| cycles | FUZZY_tight | outage10 | 0.88 | 1.89 | 2.55 | 88.89 | 0 |
| trips | FUZZY | ideal | 4.21 | 0.22 | 0.89 | 33.33 | 0 |
| trips | FUZZY | outage10 | 1.74 | 0.4 | 1.53 | 58.33 | 0 |
| trips | FUZZY_tight | ideal | 3.83 | 0.41 | 0.19 | 100.0 | 0 |
| trips | FUZZY_tight | outage10 | 1.45 | 3.85 | 1.23 | 93.06 | 0 |

## Comparison with the expected values

| item | value | expected | tolerance | result |
| --- | --- | --- | --- | --- |
| n_trips | 16.0 | 16.0 | 0.001 | matches |
| trips_km | 91.73 | 91.73 | 0.5 | matches |
| n_candidates | 51.0 | 51.0 | 0.001 | matches |
| valid_ACC | 59.0 | 59.0 | 6.0 | matches |
| tuned_h_ACC | 1.95 | 1.95 | 0.001 | matches |
| tuned_kp_ACC | 1.6 | 1.6 | 0.001 | matches |
| tuned_score_ACC | -1.436 | -1.43642 | 0.1 | matches |
| valid_CACC | 192.0 | 192.0 | 6.0 | matches |
| tuned_h_CACC | 1.95 | 1.95 | 0.001 | matches |
| tuned_kp_CACC | 0.4 | 0.4 | 0.001 | matches |
| tuned_score_CACC | -1.704 | -1.70372 | 0.1 | matches |
| n_big | 200.0 | 200.0 | 0.001 | matches |
| big_km | 1031.22 | 1031.22 | 5.0 | matches |
| reference_cost | 0.976 | 0.97603 | 0.0005 | matches |
| cost_s1 | 0.976 | 0.97584 | 0.003 | matches |
| cost_s2 | 0.977 | 0.9766 | 0.003 | matches |
| cost_s3 | 0.977 | 0.97679 | 0.003 | matches |
| cost_s4 | 0.976 | 0.97592 | 0.003 | matches |
| cost_strict | 0.977 | 0.97716 | 0.003 | matches |
| cost_tight | 0.985 | 0.98489 | 0.003 | matches |
| mpc_tuned_cost | 1.068 | 1.06788 | 0.01 | matches |
| mpc_tuned_w_g | 0.002 | 0.002 | 1e-06 | matches |
| mpc_default_cost | 1.068 | 1.06837 | 0.01 | matches |
| captured_trips_FUZZY_ideal | 69.117 | 69.12 | 3.0 | matches |
| captured_trips_FUZZY_outage10 | 30.705 | 30.71 | 3.0 | matches |
| worst_safety_trips_FUZZY | 0.479 | 0.47946 | 0.3 | matches |
| worst_upper_trips_FUZZY | 0.667 | 0.66725 | 0.3 | matches |
| captured_trips_FUZZY_strict_ideal | 63.896 | 63.9 | 3.0 | matches |
| captured_trips_FUZZY_strict_outage10 | 28.475 | 28.47 | 3.0 | matches |
| worst_safety_trips_FUZZY_strict | 2.679 | 2.67918 | 0.3 | matches |
| worst_upper_trips_FUZZY_strict | 0.098 | 0.0978 | 0.3 | matches |
| captured_trips_MPC_tuned_c_ideal | 45.196 | 45.2 | 6.0 | matches |
| captured_trips_MPC_tuned_c_outage10 | 14.074 | 14.07 | 6.0 | matches |
| worst_safety_trips_MPC_tuned_c | 4.188 | 4.18779 | 0.3 | matches |
| worst_upper_trips_MPC_tuned_c | 0.292 | 0.29219 | 0.3 | matches |
| seeds_captured_ideal_min | 65.478 | 65.48 | 3.0 | matches |
| seeds_captured_ideal_max | 69.288 | 69.29 | 3.0 | matches |
| seeds_captured_outage10_min | 28.493 | 28.49 | 3.0 | matches |
| seeds_worst_safety_max | 4.772 | 4.77249 | 0.5 | matches |
| big_saving_FUZZY_ideal | 5.935 | 5.93452 | 0.3 | matches |
| big_break_max_FUZZY_ideal | 5.951 | 5.95139 | 0.5 | matches |
| big_break_share_FUZZY_ideal | 7.0 | 7.0 | 3.0 | matches |
| big_saving_FUZZY_outage10 | 2.745 | 2.74486 | 0.3 | matches |
| big_break_max_FUZZY_outage10 | 6.565 | 6.56496 | 0.5 | matches |
| big_break_share_FUZZY_outage10 | 4.5 | 4.5 | 3.0 | matches |
| big_saving_FUZZY_strict_ideal | 5.456 | 5.45552 | 0.3 | matches |
| big_break_max_FUZZY_strict_ideal | 2.676 | 2.6756 | 0.5 | matches |
| big_break_share_FUZZY_strict_ideal | 9.0 | 9.0 | 3.0 | matches |
| big_saving_MPC_tuned_c_ideal | 3.95 | 3.94974 | 0.3 | matches |
| big_break_max_MPC_tuned_c_ideal | 1.713 | 1.71322 | 0.5 | matches |
| big_break_share_MPC_tuned_c_ideal | 6.5 | 6.5 | 3.0 | matches |
| big_saving_MPC_tuned_c_outage10 | 1.373 | 1.37348 | 0.3 | matches |
| big_break_max_MPC_tuned_c_outage10 | 5.16 | 5.16014 | 0.5 | matches |
| big_break_share_MPC_tuned_c_outage10 | 36.0 | 36.0 | 3.0 | matches |
| big_saving_CACC_tuned_outage10 | -1.244 | -1.24412 | 0.3 | matches |
| big_break_max_CACC_tuned_outage10 | 4.964 | 4.96379 | 0.5 | matches |
| big_break_share_CACC_tuned_outage10 | 34.0 | 34.0 | 3.0 | matches |
| big_trips_saving_FUZZY_ideal | 100.0 | 100.0 | 2.0 | matches |
| big_collisions | 0.0 | 0.0 | 0.001 | matches |
| tight_saving_FUZZY | 4.209 | 4.20904 | 0.3 | matches |
| tight_inside_FUZZY | 33.333 | 33.33 | 5.0 | matches |
| tight_saving_FUZZY_tight | 3.83 | 3.82989 | 0.3 | matches |
| tight_inside_FUZZY_tight | 100.0 | 100.0 | 5.0 | matches |

## Fixes and notes

None.
