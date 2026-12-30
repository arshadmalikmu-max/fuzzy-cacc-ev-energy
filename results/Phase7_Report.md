# Phase 7 report, AEV Q1 study

- Run by: Muhammad Arshad
- Date: 2026-12-26 09:22:42
- Python 3.13.18, packages {'numpy': '2.4.6', 'pandas': '2.2.3', 'scipy': '1.16.3', 'numba': '0.64.0', 'osqp': '1.1.3'}
- Processor: Intel(R) Xeon(R) CPU @ 2.20GHz, 2 virtual cores
- Written automatically by the notebook from the files in `AEV_Q1/results`.

## Summary

| Check | Result |
| --- | --- |
| MPC setting chosen on the selection trips | mpc_22: {'w_g': 0.002, 'w_da': 0.1, 'margin': 3.0, 'fallback_h': 1.75} |
| Three-input network chosen on the selection trips | nn3_p05_s1 |
| Collisions on the final test | 0 |
| Comparison with expected values | 139 of 139 match, 0 differ |
| Fixes made to the notebook | 0 |

## Timing on this machine (Step 9)

| item | value |
| --- | --- |
| fuzzy_us_per_step | 0.076 |
| network_us_per_step | 0.0904 |
| mpc_ms_per_plan_median | 0.249 |
| mpc_ms_per_plan_p95_worst | 8.9601 |
| dp_s_per_run | 4.1586 |

## MPC candidates on the 60 selection trips (Step 6)

| trips_break_over_0p5m_pct | trips_break_over_2m_pct | break_max_m | upper_break_max_m | min_ttc_s | collisions | saving_ideal | saving_outage10 | setting | w_g | w_da | margin | fallback_h | energy | metres_outside | collisions_train | cost_p20 | cost_p05 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1.6667 | 0.0 | 0.6916 | 0.7846 | 3.0247 | 0 | 2.6577 | -0.2501 | 4 | 0.0005 | 0.1 | 3.0 | 1.75 | 0.9885 | 0.2263 | 0 | 1.0337 | 0.9998 |
| 48.3333 | 30.0 | 5.8931 | 0.2784 | 3.1233 | 0 | 3.2835 | 0.9711 | 18 | 0.002 | 0.1 | 1.5 | 1.5 | 0.9768 | 0.7944 | 0 | 1.1357 | 1.0166 |
| 1.6667 | 0.0 | 0.6874 | 0.7466 | 3.0263 | 0 | 2.821 | -0.2391 | 22 | 0.002 | 0.1 | 3.0 | 1.75 | 0.9881 | 0.2252 | 0 | 1.0331 | 0.9993 |
| 1.6667 | 0.0 | 0.6875 | 0.7512 | 3.0258 | 0 | 2.7702 | -0.3159 | 28 | 0.002 | 0.5 | 3.0 | 1.75 | 0.9884 | 0.2256 | 0 | 1.0336 | 0.9997 |
| 1.6667 | 0.0 | 0.6868 | 0.7597 | 3.0248 | 0 | 2.6216 | -0.5018 | 34 | 0.002 | 2.0 | 3.0 | 1.75 | 0.9895 | 0.2327 | 0 | 1.0361 | 1.0012 |
| 0.0 | 0.0 | 0.0 | 0.6698 | 3.031 | 0 | 2.0527 | -0.8683 | 40 | 0.008 | 0.1 | 3.0 | 1.75 | 0.9933 | 0.1881 | 0 | 1.0309 | 1.0027 |
| 0.0 | 0.0 | 0.0 | 0.6725 | 3.0295 | 0 | 2.0958 | -0.8741 | 46 | 0.008 | 0.5 | 3.0 | 1.75 | 0.9931 | 0.1906 | 0 | 1.0312 | 1.0026 |
| 0.0 | 0.0 | 0.0 | 0.6803 | 3.0274 | 0 | 2.1766 | -0.8942 | 52 | 0.008 | 2.0 | 3.0 | 1.75 | 0.9928 | 0.1983 | 0 | 1.0324 | 1.0027 |

## Three-input network candidates on the 60 selection trips (Step 7)

| candidate | trips_break_over_0p5m_pct | trips_break_over_2m_pct | break_max_m | upper_break_max_m | min_ttc_s | collisions | saving_ideal | saving_outage10 | cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| nn3_p05_s0 | 3.333 | 0.0 | 0.967 | 0.695 | 2.881 | 0 | 4.901 | 1.925 | 0.972 |
| nn3_p05_s1 | 0.0 | 0.0 | 0.344 | 0.405 | 2.962 | 0 | 4.715 | 1.733 | 0.973 |
| nn3_p20_s0 | 0.0 | 0.0 | 0.0 | 0.361 | 2.615 | 0 | 4.574 | 1.791 | 0.986 |
| nn3_p20_s1 | 3.333 | 0.0 | 0.914 | 0.665 | 3.271 | 0 | 4.253 | 1.36 | 0.988 |

## Final test, new controllers (200 trips, Step 9)

| ctrl | v2v | trips | saving_10_mean | saving_10_ci_low | saving_10_ci_high | trips_saving_10_pct | saving_455_mean | saving_455_ci_low | saving_455_ci_high | trips_saving_455_pct | trips_break_over_0p5m_pct | trips_break_over_2m_pct | break_max_m | trips_upper_over_0p5m_pct | upper_break_max_m | min_ttc_s | collisions | rms_jerk |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| MPC_retuned | ideal | 200 | 3.15 | 2.97 | 3.33 | 100.0 | 3.07 | 2.9 | 3.25 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.01 | 3.04 | 0 | 0.15 |
| MPC_retuned | outage10 | 200 | 0.19 | 0.04 | 0.34 | 59.0 | 0.17 | 0.03 | 0.32 | 58.5 | 1.5 | 0.0 | 1.13 | 8.5 | 1.47 | 3.03 | 0 | 0.2 |
| MPC_retuned | outage5 | 200 | 1.65 | 1.48 | 1.83 | 93.0 | 1.6 | 1.44 | 1.78 | 92.5 | 1.0 | 0.0 | 1.13 | 3.0 | 0.79 | 3.03 | 0 | 0.18 |
| NN3 | ideal | 200 | 5.3 | 5.09 | 5.52 | 100.0 | 5.23 | 5.01 | 5.44 | 100.0 | 1.0 | 0.5 | 2.61 | 0.5 | 1.82 | 2.73 | 0 | 0.19 |
| NN3 | outage10 | 200 | 2.23 | 2.11 | 2.35 | 99.5 | 2.2 | 2.08 | 2.32 | 99.5 | 0.0 | 0.0 | 0.47 | 1.0 | 2.19 | 2.81 | 0 | 0.25 |
| NN3 | outage5 | 200 | 3.53 | 3.37 | 3.7 | 100.0 | 3.49 | 3.32 | 3.65 | 100.0 | 0.5 | 0.5 | 2.43 | 0.5 | 1.9 | 2.75 | 0 | 0.25 |

## Paired differences in saving on the final test (Leaf 455)

| comparison | v2v | trips | mean_difference_pct | ci_low | ci_high | trips_first_better |
| --- | --- | --- | --- | --- | --- | --- |
| FUZZY_v2 minus MPC_retuned | ideal | 200 | 1.45 | 1.31 | 1.58 | 188 |
| NN minus MPC_retuned | ideal | 200 | 2.05 | 1.9 | 2.21 | 194 |
| PPO minus MPC_retuned | ideal | 200 | 0.05 | -0.09 | 0.19 | 89 |
| MPC_retuned minus MPC_tuned_c | ideal | 200 | -0.53 | -0.59 | -0.48 | 9 |
| FUZZY_v2 minus NN3 | ideal | 200 | -0.71 | -0.8 | -0.61 | 27 |
| NN minus NN3 | ideal | 200 | -0.11 | -0.15 | -0.06 | 63 |
| FUZZY_v2 minus MPC_retuned | outage5 | 200 | 1.79 | 1.68 | 1.9 | 197 |
| NN minus MPC_retuned | outage5 | 200 | 2.12 | 2.0 | 2.24 | 198 |
| PPO minus MPC_retuned | outage5 | 200 | 0.86 | 0.74 | 0.97 | 175 |
| FUZZY_v2 minus NN3 | outage5 | 200 | -0.09 | -0.16 | -0.02 | 92 |
| NN minus NN3 | outage5 | 200 | 0.24 | 0.2 | 0.28 | 161 |
| FUZZY_v2 minus MPC_retuned | outage10 | 200 | 2.03 | 1.95 | 2.12 | 199 |
| NN minus MPC_retuned | outage10 | 200 | 2.34 | 2.25 | 2.43 | 199 |
| PPO minus MPC_retuned | outage10 | 200 | 1.57 | 1.46 | 1.68 | 195 |
| MPC_retuned minus MPC_tuned_c | outage10 | 200 | -1.08 | -1.23 | -0.93 | 27 |
| FUZZY_v2 minus NN3 | outage10 | 200 | 0.01 | -0.04 | 0.06 | 109 |
| NN minus NN3 | outage10 | 200 | 0.31 | 0.28 | 0.35 | 184 |

## By friction level (Leaf 455)

| ctrl | v2v | mu | saving_pct | share_over_0p5m_pct |
| --- | --- | --- | --- | --- |
| MPC_retuned | ideal | 0.3 | 3.06 | 0.0 |
| MPC_retuned | ideal | 0.5 | 3.07 | 0.0 |
| MPC_retuned | ideal | 0.9 | 3.08 | 0.0 |
| MPC_retuned | outage10 | 0.3 | 0.16 | 1.5 |
| MPC_retuned | outage10 | 0.5 | 0.19 | 0.0 |
| MPC_retuned | outage10 | 0.9 | 0.18 | 0.0 |
| MPC_retuned | outage5 | 0.3 | 1.62 | 1.0 |
| MPC_retuned | outage5 | 0.5 | 1.6 | 0.0 |
| MPC_retuned | outage5 | 0.9 | 1.59 | 0.0 |
| NN3 | ideal | 0.3 | 5.21 | 0.5 |
| NN3 | ideal | 0.5 | 5.22 | 0.5 |
| NN3 | ideal | 0.9 | 5.24 | 0.0 |
| NN3 | outage10 | 0.3 | 2.19 | 0.0 |
| NN3 | outage10 | 0.5 | 2.19 | 0.0 |
| NN3 | outage10 | 0.9 | 2.21 | 0.0 |
| NN3 | outage5 | 0.3 | 3.47 | 0.0 |
| NN3 | outage5 | 0.5 | 3.48 | 0.5 |
| NN3 | outage5 | 0.9 | 3.51 | 0.0 |

## Share of the headroom captured (%), 16 held-out Leaf trips

| ctrl | ideal | outage5 | outage10 |
| --- | --- | --- | --- |
| CACC_tuned | 7.1 | -7.0 | -13.1 |
| FUZZY | 69.1 | 51.3 | 30.7 |
| FUZZY_v2 | 58.5 | 44.2 | 28.1 |
| MPC_retuned | 37.7 | 22.1 | 6.5 |
| NN | 64.0 | 46.5 | 30.5 |
| NN3 | 64.0 | 43.4 | 26.1 |
| PPO | 40.0 | 31.6 | 22.6 |

## Run log

| time | step | status | note |
| --- | --- | --- | --- |
| 2026-12-26 04:13:25 | 0 Drive and setup | DONE | run by Muhammad Arshad |
| 2026-12-26 04:14:12 | 1 Files, code and real trips | DONE | 16 test trips, 91.7 km |
| 2026-12-26 04:15:05 | 2 Tuning on the wider grid | DONE | ACC {'h': 1.95, 'kp': 1.6, 'kv': 1.4}, CACC {'h': 1.95, 'kp': 0.4, 'kv': 0.35, 'kff': 0.6}, 33 s |
| 2026-12-26 04:15:30 | 3 Large test set | DONE | 200 trips, 1031 km |
| 2026-12-26 04:16:01 | 4 Trip sets from other vehicles | DONE | 17495 trips in the pool; 8 training, 60 selection, 200 final-test trips |
| 2026-12-26 04:16:24 | 5a Phase 5 rules reloaded | DONE | costs 0.97882, 0.97892, 1.00071, 0.99190 |
| 2026-12-26 04:16:29 | 5b Phase 5 rule choice repeated | DONE | v2_p05_s1 |
| 2026-12-26 04:16:37 | 5c Phase 5 network reloaded | DONE | costs 0.98349, 0.98592, 0.97309, 0.97441; chosen nn_p20_s0 |
| 2026-12-26 05:40:31 | 6 MPC retuned | DONE | mpc_22 {'w_g': 0.002, 'w_da': 0.1, 'margin': 3.0, 'fallback_h': 1.75}, 5008 s |
| 2026-12-26 06:14:01 | 7 Three-input network | DONE | nn3_p05_s1, 1693 s |
| 2026-12-26 07:33:49 | 8 Final test | DONE | 18144 rows, 4765 s |
| 2026-12-26 07:40:14 | 9 Findings | DONE |  |
| 2026-12-26 09:18:10 | 0 Drive and setup | DONE | run by Muhammad Arshad |
| 2026-12-26 09:19:07 | 1 Files, code and real trips | DONE | 16 test trips, 91.7 km |
| 2026-12-26 09:19:59 | 2 Tuning on the wider grid | DONE | ACC {'h': 1.95, 'kp': 1.6, 'kv': 1.4}, CACC {'h': 1.95, 'kp': 0.4, 'kv': 0.35, 'kff': 0.6}, 34 s |
| 2026-12-26 09:20:11 | 3 Large test set | DONE | 200 trips, 1031 km |
| 2026-12-26 09:20:26 | 4 Trip sets from other vehicles | DONE | 17495 trips in the pool; 8 training, 60 selection, 200 final-test trips |
| 2026-12-26 09:20:32 | 5a Phase 5 rules reloaded | DONE | costs 0.97882, 0.97892, 1.00071, 0.99190 |
| 2026-12-26 09:20:38 | 5b Phase 5 rule choice repeated | DONE | v2_p05_s1 |
| 2026-12-26 09:20:44 | 5c Phase 5 network reloaded | DONE | costs 0.98349, 0.98592, 0.97309, 0.97441; chosen nn_p20_s0 |
| 2026-12-26 09:20:45 | 6 MPC retuned | DONE | mpc_22 {'w_g': 0.002, 'w_da': 0.1, 'margin': 3.0, 'fallback_h': 1.75}, 1 s |
| 2026-12-26 09:20:57 | 7 Three-input network | DONE | nn3_p05_s1, 5 s |
| 2026-12-26 09:21:02 | 8 Final test | DONE | 18144 rows, 1 s |
| 2026-12-26 09:22:34 | 9 Findings | DONE |  |
| 2026-12-26 09:22:42 | 10 Report | DONE |  |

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
| mpc_chosen | 22.0 | 22.0 | 0.001 | matches |
| mpc_shortlist | 7.0 | 7.0 | 0.001 | matches |
| mpc_safe | 7.0 | 7.0 | 0.001 | matches |
| mpc_cost_p20_min | 1.031 | 1.0309 | 0.01 | matches |
| mpc_cost_p05_min | 0.999 | 0.9993 | 0.01 | matches |
| select_share_mpc_04 | 1.667 | 1.6667 | 3.0 | matches |
| select_saving_mpc_04 | 2.658 | 2.6577 | 0.3 | matches |
| select_share_mpc_18 | 48.333 | 48.3333 | 3.0 | matches |
| select_saving_mpc_18 | 3.284 | 3.2835 | 0.3 | matches |
| select_share_mpc_22 | 1.667 | 1.6667 | 3.0 | matches |
| select_saving_mpc_22 | 2.821 | 2.821 | 0.3 | matches |
| select_share_mpc_28 | 1.667 | 1.6667 | 3.0 | matches |
| select_saving_mpc_28 | 2.77 | 2.7702 | 0.3 | matches |
| select_share_mpc_34 | 1.667 | 1.6667 | 3.0 | matches |
| select_saving_mpc_34 | 2.622 | 2.6216 | 0.3 | matches |
| select_share_mpc_40 | 0.0 | 0.0 | 3.0 | matches |
| select_saving_mpc_40 | 2.053 | 2.0527 | 0.3 | matches |
| select_share_mpc_46 | 0.0 | 0.0 | 3.0 | matches |
| select_saving_mpc_46 | 2.096 | 2.0958 | 0.3 | matches |
| select_share_mpc_52 | 0.0 | 0.0 | 3.0 | matches |
| select_saving_mpc_52 | 2.177 | 2.1766 | 0.3 | matches |
| nn3_chosen | 1.0 | 1.0 | 0.001 | matches |
| nn3_safe | 2.0 | 2.0 | 0.001 | matches |
| cost_nn3_p05_s0 | 0.972 | 0.9721 | 0.003 | matches |
| select_share_nn3_p05_s0 | 3.333 | 3.3333 | 2.0 | matches |
| select_saving_nn3_p05_s0 | 4.901 | 4.9012 | 0.3 | matches |
| cost_nn3_p05_s1 | 0.973 | 0.9735 | 0.003 | matches |
| select_share_nn3_p05_s1 | 0.0 | 0.0 | 2.0 | matches |
| select_saving_nn3_p05_s1 | 4.715 | 4.7154 | 0.3 | matches |
| cost_nn3_p20_s0 | 0.986 | 0.9858 | 0.003 | matches |
| select_share_nn3_p20_s0 | 0.0 | 0.0 | 2.0 | matches |
| select_saving_nn3_p20_s0 | 4.574 | 4.574 | 0.3 | matches |
| cost_nn3_p20_s1 | 0.988 | 0.9881 | 0.003 | matches |
| select_share_nn3_p20_s1 | 3.333 | 3.3333 | 2.0 | matches |
| select_saving_nn3_p20_s1 | 4.253 | 4.2528 | 0.3 | matches |
| runs_new_rows | 18144.0 | 18144.0 | 0.001 | matches |
| final_saving_MPC_retuned_ideal | 3.067 | 3.0675 | 0.3 | matches |
| final_share_MPC_retuned_ideal | 0.0 | 0.0 | 3.0 | matches |
| final_max_MPC_retuned_ideal | 0.0 | 0.0 | 0.5 | matches |
| final_ttc_MPC_retuned_ideal | 3.038 | 3.0379 | 0.2 | matches |
| final_saving_MPC_retuned_outage10 | 0.174 | 0.1742 | 0.3 | matches |
| final_share_MPC_retuned_outage10 | 1.5 | 1.5 | 3.0 | matches |
| final_max_MPC_retuned_outage10 | 1.13 | 1.1305 | 0.5 | matches |
| final_ttc_MPC_retuned_outage10 | 3.034 | 3.0342 | 0.2 | matches |
| final_saving_MPC_retuned_outage5 | 1.604 | 1.6044 | 0.3 | matches |
| final_share_MPC_retuned_outage5 | 1.0 | 1.0 | 3.0 | matches |
| final_max_MPC_retuned_outage5 | 1.13 | 1.1305 | 0.5 | matches |
| final_ttc_MPC_retuned_outage5 | 3.032 | 3.0316 | 0.2 | matches |
| final_saving_NN3_ideal | 5.226 | 5.2261 | 0.3 | matches |
| final_share_NN3_ideal | 1.0 | 1.0 | 2.0 | matches |
| final_max_NN3_ideal | 2.606 | 2.606 | 0.5 | matches |
| final_ttc_NN3_ideal | 2.735 | 2.735 | 0.2 | matches |
| final_saving_NN3_outage10 | 2.198 | 2.1977 | 0.3 | matches |
| final_share_NN3_outage10 | 0.0 | 0.0 | 2.0 | matches |
| final_max_NN3_outage10 | 0.466 | 0.4657 | 0.5 | matches |
| final_ttc_NN3_outage10 | 2.813 | 2.813 | 0.2 | matches |
| final_saving_NN3_outage5 | 3.486 | 3.4859 | 0.3 | matches |
| final_share_NN3_outage5 | 0.5 | 0.5 | 2.0 | matches |
| final_max_NN3_outage5 | 2.428 | 2.428 | 0.5 | matches |
| final_ttc_NN3_outage5 | 2.752 | 2.7517 | 0.2 | matches |
| paired_FUZZY_v2_minus_MPC_retuned_ideal | 1.45 | 1.4498 | 0.3 | matches |
| paired_NN_minus_MPC_retuned_ideal | 2.05 | 2.0504 | 0.3 | matches |
| paired_PPO_minus_MPC_retuned_ideal | 0.048 | 0.0485 | 0.3 | matches |
| paired_MPC_retuned_minus_MPC_tuned_c_ideal | -0.535 | -0.5345 | 0.3 | matches |
| paired_FUZZY_v2_minus_NN3_ideal | -0.709 | -0.7088 | 0.3 | matches |
| paired_NN_minus_NN3_ideal | -0.108 | -0.1082 | 0.3 | matches |
| paired_FUZZY_v2_minus_MPC_retuned_outage5 | 1.792 | 1.7917 | 0.3 | matches |
| paired_NN_minus_MPC_retuned_outage5 | 2.122 | 2.1221 | 0.3 | matches |
| paired_PPO_minus_MPC_retuned_outage5 | 0.857 | 0.8572 | 0.3 | matches |
| paired_FUZZY_v2_minus_NN3_outage5 | -0.09 | -0.0898 | 0.3 | matches |
| paired_NN_minus_NN3_outage5 | 0.241 | 0.2406 | 0.3 | matches |
| paired_FUZZY_v2_minus_MPC_retuned_outage10 | 2.034 | 2.0343 | 0.3 | matches |
| paired_NN_minus_MPC_retuned_outage10 | 2.338 | 2.3382 | 0.3 | matches |
| paired_PPO_minus_MPC_retuned_outage10 | 1.569 | 1.5692 | 0.3 | matches |
| paired_MPC_retuned_minus_MPC_tuned_c_outage10 | -1.081 | -1.0809 | 0.3 | matches |
| paired_FUZZY_v2_minus_NN3_outage10 | 0.011 | 0.0109 | 0.3 | matches |
| paired_NN_minus_NN3_outage10 | 0.315 | 0.3147 | 0.3 | matches |
| captured_MPC_retuned_ideal | 37.696 | 37.6958 | 6.0 | matches |
| captured_MPC_retuned_outage5 | 22.141 | 22.1415 | 6.0 | matches |
| captured_MPC_retuned_outage10 | 6.456 | 6.4555 | 6.0 | matches |
| captured_NN3_ideal | 64.012 | 64.0118 | 3.0 | matches |
| captured_NN3_outage5 | 43.418 | 43.4178 | 3.0 | matches |
| captured_NN3_outage10 | 26.093 | 26.093 | 3.0 | matches |
| final_collisions | 0.0 | 0.0 | 0.001 | matches |

## Fixes and notes

None.
