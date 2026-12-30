# Phase 5 report, AEV Q1 study

- Run by: Muhammad Arshad
- Date: 2026-12-21 11:08:30
- Python 3.13.18, packages {'numpy': '2.4.6', 'pandas': '2.2.3', 'scipy': '1.16.3', 'numba': '0.64.0', 'osqp': '1.1.3'}
- Written automatically by the notebook from the files in `AEV_Q1/results`.

## Summary: criteria on the final test (retrained fuzzy follower, 200 trips)

| criterion | result | mean_saving_pct | trips_saving_pct | worst_share_over_0p5m_pct | worst_share_over_2m_pct | worst_break_m | min_ttc_s | collisions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F1 energy: mean saving at least 3% with ideal V2V and a saving on at least 95% of trips | PASS | 4.52 | 100.0 |  |  |  |  |  |
| F2 safety: at most 2% of trips more than 0.5 m below the safety bound, none more than 2 m, no collision | FAIL |  |  | 1.0 | 0.5 | 2.12 | 2.48 | 0.0 |
| F3 robustness: saves energy on at least 95% of trips under 10 s outages | PASS | 2.21 | 99.5 |  |  |  |  |  |

| Check | Result |
| --- | --- |
| Rules chosen on the selection trips | v2_p05_s1 |
| Network chosen on the selection trips | nn_p20_s0 |
| Collisions (cycles and Phase 3 test trips / final test) | 0 / 0 |
| Comparison with expected values | 102 of 102 match, 0 differ |
| Fixes made to the notebook | 0 |

## Run log

| time | step | status | note |
| --- | --- | --- | --- |
| 2026-12-21 09:41:03 | 0 Drive and setup | DONE | run by Muhammad Arshad |
| 2026-12-21 09:42:14 | 1 Files, code and real trips | DONE | 16 test trips, 91.7 km |
| 2026-12-21 09:43:39 | 2 Tuning on the wider grid | DONE | ACC {'h': 1.95, 'kp': 1.6, 'kv': 1.4}, CACC {'h': 1.95, 'kp': 0.4, 'kv': 0.35, 'kff': 0.6}, 31 s |
| 2026-12-21 09:44:06 | 3 Large test set | DONE | 200 trips, 1031 km |
| 2026-12-21 09:46:47 | 4 Trip sets from other vehicles | DONE | 17495 trips in the pool; 8 training, 60 selection, 200 final-test trips |
| 2026-12-21 10:22:50 | 5 Fuzzy follower retrained | DONE | costs 0.97882, 0.97892, 1.00071, 0.99190 |
| 2026-12-21 10:23:25 | 6 Rules chosen by safety | DONE | v2_p05_s1 |
| 2026-12-21 10:57:24 | 7 Neural-network follower | DONE | costs 0.98349, 0.98592, 0.97309, 0.97441; chosen nn_p20_s0 |
| 2026-12-21 11:07:41 | 8 Final test | DONE | 485 s |
| 2026-12-21 11:08:02 | 9 Findings and criteria | DONE | F1 PASS, F2 FAIL, F3 PASS |
| 2026-12-21 11:08:30 | 10 Report | DONE |  |

## Trip sets from the other vehicles (Step 4)

Pool: 17495 trips from 373 vehicles. Vehicles per group: {'train': 74, 'select': 74, 'final': 225}. Eligible trips per group: {'train': 3505, 'select': 3250, 'final': 10740}.

| set | trips | km | mean_braking_p99_m_s2 |
| --- | --- | --- | --- |
| final | 200 | 1079.46 | 1.73 |
| real | 8 | 30.44 | 2.94 |
| select | 60 | 405.2 | 1.8 |

## Retraining and selection (Steps 5 and 6)

One row per candidate, on the 60 selection trips (ideal V2V and 10 s outages together). `cost` is the training cost on the cycles plus the hard-braking trips, with each candidate's own penalty weight (0.2 per metre for the Phase 3 rules and `p20`, 0.05 for `p05`), so costs compare only within the same weight.

| candidate | trips_break_over_0p5m_pct | trips_break_over_2m_pct | break_max_m | upper_break_max_m | min_ttc_s | collisions | saving_ideal | saving_outage10 | cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FUZZY (Phase 3 rules) | 5.0 | 0.0 | 1.125 | 1.102 | 2.615 | 0 | 4.824 | 2.045 | 1.684 |
| v2_p20_s0 | 1.667 | 0.0 | 0.829 | 1.422 | 2.745 | 0 | 2.71 | 1.286 | 1.001 |
| v2_p20_s1 | 0.0 | 0.0 | 0.0 | 0.842 | 2.861 | 0 | 3.771 | 1.806 | 0.992 |
| v2_p05_s0 | 3.333 | 0.0 | 0.754 | 0.904 | 2.849 | 0 | 4.116 | 1.787 | 0.979 |
| v2_p05_s1 | 0.0 | 0.0 | 0.087 | 0.794 | 2.795 | 0 | 4.053 | 1.811 | 0.979 |

## Neural-network follower (Step 7)

Same training and selection as the fuzzy rules; a network with 8 hidden units (65 parameters) in place of the 27 rules. Rows are on the 60 selection trips.

| candidate | trips_break_over_0p5m_pct | trips_break_over_2m_pct | break_max_m | upper_break_max_m | min_ttc_s | collisions | saving_ideal | saving_outage10 | cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nn_p20_s0 | 0.0 | 0.0 | 0.398 | 0.812 | 2.827 | 0 | 4.656 | 2.107 | 0.983 |
| nn_p20_s1 | 0.0 | 0.0 | 0.407 | 0.545 | 2.918 | 0 | 4.556 | 1.608 | 0.986 |
| nn_p05_s0 | 1.667 | 0.0 | 0.798 | 0.66 | 2.583 | 0 | 4.641 | 2.0 | 0.973 |
| nn_p05_s1 | 0.0 | 0.0 | 0.049 | 0.483 | 2.87 | 0 | 4.583 | 1.698 | 0.974 |

## Final test (200 trips from vehicles never used before)

Saving is per trip against the tuned ACC (three friction levels pooled, mean over seeds). Safety columns use the worst moment of each trip over friction levels and seeds. `FUZZY` = Phase 3 rules, `FUZZY_v2` = retrained and selected rules, `NN` = the neural-network follower. The MPC was run with one seed and not under `outage5`.

| ctrl | v2v | trips | trips_break_over_0p5m_pct | trips_break_over_2m_pct | break_p95_m | break_max_m | upper_break_max_m | min_ttc_s | collisions | saving_10_mean | saving_10_ci_low | saving_10_ci_high | trips_saving_10_pct | worst_trip_10_pct | saving_455_mean | saving_455_ci_low | saving_455_ci_high | trips_saving_455_pct | worst_trip_455_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ACC_tuned | ideal | 200 | 0.0 | 0.0 | 0.0 | 0.0 | 1.22 | 3.92 | 0 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |
| CACC_tuned | ideal | 200 | 0.0 | 0.0 | 0.0 | 0.0 | 1.83 | 3.65 | 0 | 0.53 | 0.48 | 0.58 | 98.0 | -0.08 | 0.51 | 0.47 | 0.56 | 98.0 | -0.08 |
| CACC_tuned | outage10 | 200 | 34.5 | 7.0 | 2.08 | 4.86 | 1.93 | 2.71 | 0 | -1.09 | -1.14 | -1.03 | 0.0 | -2.46 | -1.07 | -1.13 | -1.01 | 0.0 | -2.35 |
| CACC_tuned | outage5 | 200 | 25.5 | 4.5 | 1.81 | 4.86 | 1.94 | 2.66 | 0 | -0.66 | -0.7 | -0.62 | 0.0 | -1.77 | -0.64 | -0.68 | -0.61 | 0.0 | -1.66 |
| FUZZY | ideal | 200 | 4.0 | 1.5 | 0.37 | 3.8 | 5.52 | 2.29 | 0 | 5.44 | 5.22 | 5.66 | 100.0 | 1.82 | 5.37 | 5.15 | 5.59 | 100.0 | 1.79 |
| FUZZY | outage10 | 200 | 4.0 | 1.5 | 0.29 | 2.81 | 5.3 | 2.4 | 0 | 2.53 | 2.41 | 2.66 | 100.0 | 0.29 | 2.51 | 2.39 | 2.64 | 100.0 | 0.3 |
| FUZZY | outage5 | 200 | 3.5 | 1.5 | 0.28 | 3.53 | 5.6 | 2.3 | 0 | 4.0 | 3.83 | 4.18 | 100.0 | 1.07 | 3.96 | 3.78 | 4.13 | 100.0 | 1.11 |
| FUZZY_v2 | ideal | 200 | 1.0 | 0.5 | 0.0 | 2.12 | 2.04 | 2.53 | 0 | 4.57 | 4.39 | 4.76 | 100.0 | 1.6 | 4.52 | 4.34 | 4.7 | 100.0 | 1.56 |
| FUZZY_v2 | outage10 | 200 | 1.0 | 0.5 | 0.0 | 2.05 | 2.19 | 2.48 | 0 | 2.23 | 2.13 | 2.34 | 99.5 | -0.07 | 2.21 | 2.1 | 2.32 | 99.5 | -0.05 |
| FUZZY_v2 | outage5 | 200 | 0.5 | 0.0 | 0.0 | 1.96 | 2.07 | 2.55 | 0 | 3.44 | 3.29 | 3.59 | 100.0 | 1.02 | 3.4 | 3.25 | 3.55 | 100.0 | 1.0 |
| MPC_tuned_c | ideal | 200 | 5.0 | 0.0 | 0.4 | 1.69 | 0.03 | 3.14 | 0 | 3.68 | 3.49 | 3.87 | 100.0 | 1.04 | 3.6 | 3.42 | 3.79 | 100.0 | 0.89 |
| MPC_tuned_c | outage10 | 200 | 29.5 | 11.0 | 2.86 | 5.11 | 0.42 | 3.16 | 0 | 1.3 | 1.12 | 1.47 | 85.5 | -2.33 | 1.26 | 1.09 | 1.43 | 87.5 | -2.38 |
| NN | ideal | 200 | 0.5 | 0.5 | 0.0 | 2.25 | 1.83 | 2.65 | 0 | 5.19 | 4.98 | 5.39 | 100.0 | 1.95 | 5.12 | 4.92 | 5.32 | 100.0 | 1.75 |
| NN | outage10 | 200 | 0.0 | 0.0 | 0.0 | 0.0 | 2.19 | 2.74 | 0 | 2.55 | 2.43 | 2.67 | 100.0 | 0.1 | 2.51 | 2.39 | 2.63 | 100.0 | 0.12 |
| NN | outage5 | 200 | 0.5 | 0.5 | 0.0 | 2.02 | 1.9 | 2.67 | 0 | 3.78 | 3.63 | 3.94 | 100.0 | 1.34 | 3.73 | 3.56 | 3.89 | 100.0 | 1.18 |

## Retrained fuzzy follower against the others on the final test

Difference in saving per trip (Leaf 455), mean and bootstrap 95% interval over the trips.

| comparison | v2v | trips | mean_difference_pct | ci_low | ci_high | trips_v2_better |
| --- | --- | --- | --- | --- | --- | --- |
| FUZZY_v2 minus FUZZY | ideal | 200 | -0.85 | -0.92 | -0.79 | 3 |
| FUZZY_v2 minus NN | ideal | 200 | -0.6 | -0.67 | -0.53 | 17 |
| FUZZY_v2 minus MPC_tuned_c | ideal | 200 | 0.92 | 0.79 | 1.04 | 174 |
| FUZZY_v2 minus CACC_tuned | ideal | 200 | 4.01 | 3.84 | 4.17 | 200 |
| FUZZY_v2 minus FUZZY | outage10 | 200 | -0.31 | -0.35 | -0.26 | 26 |
| FUZZY_v2 minus NN | outage10 | 200 | -0.3 | -0.34 | -0.27 | 19 |
| FUZZY_v2 minus MPC_tuned_c | outage10 | 200 | 0.95 | 0.79 | 1.11 | 163 |
| FUZZY_v2 minus CACC_tuned | outage10 | 200 | 3.28 | 3.14 | 3.43 | 200 |

## Share of the headroom captured (%), cycles and the 16 Phase 3 test trips

| set | ctrl | ideal | outage5 | outage10 |
| --- | --- | --- | --- | --- |
| cycles | CACC_tuned | 5.6 | -6.4 | -13.6 |
| cycles | FUZZY | 65.5 | 49.9 | 30.2 |
| cycles | FUZZY_v2 | 53.1 | 41.2 | 26.7 |
| cycles | NN | 64.0 | 48.6 | 31.5 |
| trips | CACC_tuned | 7.1 | -7.0 | -13.1 |
| trips | FUZZY | 69.1 | 51.3 | 30.7 |
| trips | FUZZY_v2 | 58.5 | 44.2 | 28.1 |
| trips | NN | 64.0 | 46.5 | 30.5 |

## Worst case over all V2V conditions, cycles and the 16 Phase 3 test trips

| set | ctrl | safety_break_m | upper_break_m | min_ttc_s | collisions |
| --- | --- | --- | --- | --- | --- |
| cycles | CACC_tuned | 2.27 | 0.04 | 2.71 | 0 |
| cycles | FUZZY | 0.23 | 0.54 | 2.59 | 0 |
| cycles | FUZZY_v2 | 0.0 | 0.37 | 2.96 | 0 |
| cycles | NN | 0.0 | 0.36 | 2.9 | 0 |
| trips | CACC_tuned | 1.98 | 0.39 | 2.87 | 0 |
| trips | FUZZY | 0.48 | 0.67 | 2.56 | 0 |
| trips | FUZZY_v2 | 0.0 | 0.29 | 2.83 | 0 |
| trips | NN | 0.0 | 0.05 | 2.81 | 0 |

## Comparison with the expected values

| item | value | expected | tolerance | result |
| --- | --- | --- | --- | --- |
| n_trips | 16.0 | 16.0 | 0.001 | matches |
| trips_km | 91.73 | 91.73 | 0.5 | matches |
| n_candidates | 51.0 | 51.0 | 0.001 | matches |
| valid_ACC | 59.0 | 59.0 | 6.0 | matches |
| tuned_h_ACC | 1.95 | 1.95 | 0.001 | matches |
| tuned_kp_ACC | 1.6 | 1.6 | 0.001 | matches |
| tuned_score_ACC | -1.436 | -1.4364 | 0.1 | matches |
| valid_CACC | 192.0 | 192.0 | 6.0 | matches |
| tuned_h_CACC | 1.95 | 1.95 | 0.001 | matches |
| tuned_kp_CACC | 0.4 | 0.4 | 0.001 | matches |
| tuned_score_CACC | -1.704 | -1.7037 | 0.1 | matches |
| n_big | 200.0 | 200.0 | 0.001 | matches |
| big_km | 1031.22 | 1031.22 | 5.0 | matches |
| reference_cost | 0.976 | 0.976 | 0.0005 | matches |
| pool_trips | 17495.0 | 17495.0 | 0.001 | matches |
| pool_vehicles | 373.0 | 373.0 | 0.001 | matches |
| final_km | 1079.46 | 1079.46 | 1.0 | matches |
| real_braking_p99 | 2.941 | 2.9413 | 0.02 | matches |
| old_rules_cost2 | 1.684 | 1.6842 | 0.01 | matches |
| cost_v2_p20_s0 | 1.001 | 1.0007 | 0.003 | matches |
| cost_v2_p20_s1 | 0.992 | 0.9919 | 0.003 | matches |
| cost_v2_p05_s0 | 0.979 | 0.9788 | 0.003 | matches |
| cost_v2_p05_s1 | 0.979 | 0.9789 | 0.003 | matches |
| chosen_index | 3.0 | 3.0 | 0.001 | matches |
| candidates_meeting_safety | 3.0 | 3.0 | 0.001 | matches |
| select_share_FUZZY | 5.0 | 5.0 | 2.0 | matches |
| select_max_FUZZY | 1.125 | 1.1251 | 0.3 | matches |
| select_share_v2_p20_s0 | 1.667 | 1.6667 | 2.0 | matches |
| select_max_v2_p20_s0 | 0.829 | 0.8287 | 0.3 | matches |
| select_share_v2_p20_s1 | 0.0 | 0.0 | 2.0 | matches |
| select_max_v2_p20_s1 | 0.0 | 0.0 | 0.3 | matches |
| select_share_v2_p05_s0 | 3.333 | 3.3333 | 2.0 | matches |
| select_max_v2_p05_s0 | 0.754 | 0.7538 | 0.3 | matches |
| select_share_v2_p05_s1 | 0.0 | 0.0 | 2.0 | matches |
| select_max_v2_p05_s1 | 0.087 | 0.0866 | 0.3 | matches |
| hand_cost | 5.321 | 5.3215 | 0.01 | matches |
| nn_start_cost | 5.321 | 5.3215 | 0.01 | matches |
| cost_nn_p20_s0 | 0.983 | 0.9835 | 0.003 | matches |
| cost_nn_p20_s1 | 0.986 | 0.9859 | 0.003 | matches |
| cost_nn_p05_s0 | 0.973 | 0.9731 | 0.003 | matches |
| cost_nn_p05_s1 | 0.974 | 0.9744 | 0.003 | matches |
| nn_chosen_index | 0.0 | 0.0 | 0.001 | matches |
| nn_candidates_meeting_safety | 4.0 | 4.0 | 0.001 | matches |
| select_share_nn_p20_s0 | 0.0 | 0.0 | 2.0 | matches |
| select_max_nn_p20_s0 | 0.398 | 0.3979 | 0.3 | matches |
| select_saving_nn_p20_s0 | 4.656 | 4.6564 | 0.3 | matches |
| select_share_nn_p20_s1 | 0.0 | 0.0 | 2.0 | matches |
| select_max_nn_p20_s1 | 0.407 | 0.4072 | 0.3 | matches |
| select_saving_nn_p20_s1 | 4.556 | 4.5557 | 0.3 | matches |
| select_share_nn_p05_s0 | 1.667 | 1.6667 | 2.0 | matches |
| select_max_nn_p05_s0 | 0.798 | 0.7981 | 0.3 | matches |
| select_saving_nn_p05_s0 | 4.641 | 4.641 | 0.3 | matches |
| select_share_nn_p05_s1 | 0.0 | 0.0 | 2.0 | matches |
| select_max_nn_p05_s1 | 0.049 | 0.0493 | 0.3 | matches |
| select_saving_nn_p05_s1 | 4.583 | 4.5827 | 0.3 | matches |
| captured_trips_FUZZY_ideal | 69.117 | 69.1172 | 3.0 | matches |
| captured_trips_FUZZY_outage10 | 30.705 | 30.7055 | 3.0 | matches |
| captured_trips_FUZZY_v2_ideal | 58.523 | 58.5231 | 3.0 | matches |
| captured_trips_FUZZY_v2_outage10 | 28.134 | 28.1337 | 3.0 | matches |
| captured_trips_NN_ideal | 63.998 | 63.9976 | 3.0 | matches |
| captured_trips_NN_outage10 | 30.543 | 30.543 | 3.0 | matches |
| final_saving_FUZZY_ideal | 5.371 | 5.3712 | 0.3 | matches |
| final_share_FUZZY_ideal | 4.0 | 4.0 | 1.5 | matches |
| final_max_FUZZY_ideal | 3.799 | 3.7987 | 0.5 | matches |
| final_ttc_FUZZY_ideal | 2.286 | 2.2862 | 0.2 | matches |
| final_saving_FUZZY_outage10 | 2.514 | 2.5144 | 0.3 | matches |
| final_share_FUZZY_outage10 | 4.0 | 4.0 | 1.5 | matches |
| final_max_FUZZY_outage10 | 2.811 | 2.811 | 0.5 | matches |
| final_ttc_FUZZY_outage10 | 2.404 | 2.4044 | 0.2 | matches |
| final_saving_FUZZY_v2_ideal | 4.517 | 4.5173 | 0.3 | matches |
| final_share_FUZZY_v2_ideal | 1.0 | 1.0 | 1.5 | matches |
| final_max_FUZZY_v2_ideal | 2.117 | 2.1165 | 0.5 | matches |
| final_ttc_FUZZY_v2_ideal | 2.526 | 2.5262 | 0.2 | matches |
| final_saving_FUZZY_v2_outage5 | 3.396 | 3.3961 | 0.3 | matches |
| final_share_FUZZY_v2_outage5 | 0.5 | 0.5 | 1.5 | matches |
| final_max_FUZZY_v2_outage5 | 1.957 | 1.9573 | 0.5 | matches |
| final_ttc_FUZZY_v2_outage5 | 2.547 | 2.5473 | 0.2 | matches |
| final_saving_FUZZY_v2_outage10 | 2.209 | 2.2085 | 0.3 | matches |
| final_share_FUZZY_v2_outage10 | 1.0 | 1.0 | 1.5 | matches |
| final_max_FUZZY_v2_outage10 | 2.046 | 2.0461 | 0.5 | matches |
| final_ttc_FUZZY_v2_outage10 | 2.484 | 2.4836 | 0.2 | matches |
| final_saving_NN_ideal | 5.118 | 5.1179 | 0.3 | matches |
| final_share_NN_ideal | 0.5 | 0.5 | 1.5 | matches |
| final_max_NN_ideal | 2.251 | 2.2506 | 0.5 | matches |
| final_ttc_NN_ideal | 2.652 | 2.6517 | 0.2 | matches |
| final_saving_NN_outage10 | 2.512 | 2.5124 | 0.3 | matches |
| final_share_NN_outage10 | 0.0 | 0.0 | 1.5 | matches |
| final_max_NN_outage10 | 0.0 | 0.0 | 0.5 | matches |
| final_ttc_NN_outage10 | 2.736 | 2.7362 | 0.2 | matches |
| final_saving_MPC_tuned_c_ideal | 3.602 | 3.602 | 0.3 | matches |
| final_share_MPC_tuned_c_ideal | 5.0 | 5.0 | 3.0 | matches |
| final_max_MPC_tuned_c_ideal | 1.687 | 1.6874 | 0.5 | matches |
| final_ttc_MPC_tuned_c_ideal | 3.137 | 3.137 | 0.2 | matches |
| final_saving_MPC_tuned_c_outage10 | 1.255 | 1.2552 | 0.3 | matches |
| final_share_MPC_tuned_c_outage10 | 29.5 | 29.5 | 3.0 | matches |
| final_max_MPC_tuned_c_outage10 | 5.111 | 5.1107 | 0.5 | matches |
| final_ttc_MPC_tuned_c_outage10 | 3.16 | 3.1598 | 0.2 | matches |
| final_saving_CACC_tuned_outage10 | -1.071 | -1.0715 | 0.3 | matches |
| final_share_CACC_tuned_outage10 | 34.5 | 34.5 | 1.5 | matches |
| final_max_CACC_tuned_outage10 | 4.86 | 4.8601 | 0.5 | matches |
| final_ttc_CACC_tuned_outage10 | 2.706 | 2.7058 | 0.2 | matches |
| final_collisions | 0.0 | 0.0 | 0.001 | matches |

## Fixes and notes

None.
