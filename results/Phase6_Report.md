# Phase 6 report, AEV Q1 study

- Run by: Muhammad Arshad
- Date: 2026-12-22 06:14:38
- Python 3.13.18, packages {'numpy': '2.4.6', 'pandas': '2.2.3', 'scipy': '1.16.3', 'numba': '0.64.0', 'osqp': '1.1.3'}
- Written automatically by the notebook from the files in `AEV_Q1/results`.

## Summary

| Check | Result |
| --- | --- |
| PPO network chosen on the selection trips | ppo_w50_s1 (reference networks from the test run) |
| The same rule on the networks trained on this machine would choose | ppo_w200_s0 |
| Collisions (cycles and Phase 3 test trips / final test) | 0 / 0 |
| Comparison with expected values | 111 of 111 match, 0 differ |
| Fixes made to the notebook | 0 |

## Phase 5 criteria for the three learned controllers (final test, 200 trips)

| controller | F1 energy | F2 safety | F3 robustness | mean saving ideal (%) | mean saving outage10 (%) | worst share > 0.5 m (%) | worst break (m) | collisions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FUZZY_v2 | True | False | True | 4.51730168194627 | 2.20854155172009 | 1.0 | 2.116523393699829 | 0 |
| NN | True | False | True | 5.117894856779656 | 2.5124006901666434 | 0.5 | 2.2506197361865183 | 0 |
| PPO | True | False | True | 3.1159265109096275 | 1.7434368153338462 | 6.5 | 1.9529024239321335 | 0 |

## Run log

| time | step | status | note |
| --- | --- | --- | --- |
| 2026-12-22 05:01:35 | 0 Drive and setup | DONE | run by Muhammad Arshad |
| 2026-12-22 05:03:05 | 1 Files, code and real trips | DONE | 16 test trips, 91.7 km |
| 2026-12-22 05:03:57 | 2 Tuning on the wider grid | DONE | ACC {'h': 1.95, 'kp': 1.6, 'kv': 1.4}, CACC {'h': 1.95, 'kp': 0.4, 'kv': 0.35, 'kff': 0.6}, 30 s |
| 2026-12-22 05:04:39 | 3 Large test set | DONE | 200 trips, 1031 km |
| 2026-12-22 05:05:27 | 4 Trip sets from other vehicles | DONE | 17495 trips in the pool; 8 training, 60 selection, 200 final-test trips |
| 2026-12-22 05:05:51 | 5a Phase 5 rules reloaded | DONE | costs 0.97882, 0.97892, 1.00071, 0.99190 |
| 2026-12-22 05:05:58 | 5b Phase 5 rule choice repeated | DONE | v2_p05_s1 |
| 2026-12-22 05:06:03 | 5c Phase 5 network reloaded | DONE | costs 0.98349, 0.98592, 0.97309, 0.97441; chosen nn_p20_s0 |
| 2026-12-22 06:08:09 | 6 PPO follower | DONE | chosen ppo_w50_s1 (reference); here the rule would choose ppo_w200_s0 |
| 2026-12-22 06:13:06 | 7 Final test for PPO | DONE | 74 s |
| 2026-12-22 06:13:30 | 8 Findings | DONE | PPO saves 3.12% (ideal), 1.74% (10 s outages) |
| 2026-12-22 06:14:37 | 9 Report | DONE |  |

## PPO trainings on this machine (Step 6)

| run | seconds | training_episodes | collisions_in_training | torch | stable_baselines3 |
| --- | --- | --- | --- | --- | --- |
| ppo_w50_s0 | 887 | 12512 | 0 | 2.14.1+cpu | 2.9.2 |
| ppo_w50_s1 | 868 | 12512 | 0 | 2.14.1+cpu | 2.9.2 |
| ppo_w200_s0 | 876 | 12512 | 0 | 2.14.1+cpu | 2.9.2 |
| ppo_w200_s1 | 874 | 12512 | 0 | 2.14.1+cpu | 2.9.2 |

## PPO candidates on the 60 selection trips (Step 6)

`network` says whose weights were scored: the reference networks from the test run (used in the later steps) or the networks trained on this machine. `cost` is the training cost of the Phase 5 objective (penalty 0.2 per metre).

| candidate | trips_break_over_0p5m_pct | trips_break_over_2m_pct | break_max_m | upper_break_max_m | min_ttc_s | collisions | saving_ideal | saving_outage10 | cost | network |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ppo_w50_s0 | 21.667 | 3.333 | 3.293 | 1.043 | 3.256 | 0 | 2.776 | 1.482 | 1.094 | reference |
| ppo_w50_s1 | 15.0 | 3.333 | 3.966 | 1.483 | 3.206 | 0 | 2.684 | 1.374 | 1.136 | reference |
| ppo_w200_s0 | 16.667 | 1.667 | 3.948 | 0.883 | 3.403 | 0 | 2.18 | 1.121 | 1.058 | reference |
| ppo_w200_s1 | 23.333 | 1.667 | 2.495 | 0.537 | 2.883 | 0 | 1.793 | 0.783 | 1.049 | reference |
| base law alone (no correction) | 71.667 | 25.0 | 5.537 | 0.02 | 3.449 | 0 | -2.665 | -2.692 | 1.631 | - |
| ppo_w50_s0 | 18.333 | 1.667 | 2.721 | 1.85 | 3.099 | 0 | 3.118 | 1.671 | 1.209 | this machine |
| ppo_w50_s1 | 16.667 | 1.667 | 2.597 | 1.459 | 2.989 | 0 | 2.007 | 1.017 | 1.116 | this machine |
| ppo_w200_s0 | 6.667 | 1.667 | 2.976 | 0.641 | 3.36 | 0 | 2.132 | 1.072 | 1.016 | this machine |
| ppo_w200_s1 | 21.667 | 1.667 | 2.041 | 0.562 | 2.931 | 0 | 1.784 | 0.749 | 1.038 | this machine |

## Final test (200 trips from vehicles never used before)

Saving is per trip against the tuned ACC (three friction levels pooled, mean over seeds). Safety columns use the worst moment of each trip over friction levels and seeds.

| ctrl | v2v | trips | trips_break_over_0p5m_pct | trips_break_over_2m_pct | break_p95_m | break_max_m | upper_break_max_m | min_ttc_s | collisions | rms_jerk | saving_10_mean | saving_10_ci_low | saving_10_ci_high | trips_saving_10_pct | worst_trip_10_pct | saving_455_mean | saving_455_ci_low | saving_455_ci_high | trips_saving_455_pct | worst_trip_455_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ACC_tuned | ideal | 200 | 0.0 | 0.0 | 0.0 | 0.0 | 1.22 | 3.92 | 0 | 0.18 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |
| CACC_tuned | ideal | 200 | 0.0 | 0.0 | 0.0 | 0.0 | 1.83 | 3.65 | 0 | 0.19 | 0.53 | 0.48 | 0.58 | 98.0 | -0.08 | 0.51 | 0.47 | 0.56 | 98.0 | -0.08 |
| CACC_tuned | outage10 | 200 | 34.5 | 7.0 | 2.08 | 4.86 | 1.93 | 2.71 | 0 | 0.23 | -1.09 | -1.14 | -1.03 | 0.0 | -2.46 | -1.07 | -1.13 | -1.01 | 0.0 | -2.35 |
| CACC_tuned | outage5 | 200 | 25.5 | 4.5 | 1.81 | 4.86 | 1.94 | 2.66 | 0 | 0.24 | -0.66 | -0.7 | -0.62 | 0.0 | -1.77 | -0.64 | -0.68 | -0.61 | 0.0 | -1.66 |
| FUZZY | ideal | 200 | 4.0 | 1.5 | 0.37 | 3.8 | 5.52 | 2.29 | 0 | 0.18 | 5.44 | 5.22 | 5.66 | 100.0 | 1.82 | 5.37 | 5.15 | 5.59 | 100.0 | 1.79 |
| FUZZY | outage10 | 200 | 4.0 | 1.5 | 0.29 | 2.81 | 5.3 | 2.4 | 0 | 0.21 | 2.53 | 2.41 | 2.66 | 100.0 | 0.29 | 2.51 | 2.39 | 2.64 | 100.0 | 0.3 |
| FUZZY | outage5 | 200 | 3.5 | 1.5 | 0.28 | 3.53 | 5.6 | 2.3 | 0 | 0.2 | 4.0 | 3.83 | 4.18 | 100.0 | 1.07 | 3.96 | 3.78 | 4.13 | 100.0 | 1.11 |
| FUZZY_v2 | ideal | 200 | 1.0 | 0.5 | 0.0 | 2.12 | 2.04 | 2.53 | 0 | 0.19 | 4.57 | 4.39 | 4.76 | 100.0 | 1.6 | 4.52 | 4.34 | 4.7 | 100.0 | 1.56 |
| FUZZY_v2 | outage10 | 200 | 1.0 | 0.5 | 0.0 | 2.05 | 2.19 | 2.48 | 0 | 0.22 | 2.23 | 2.13 | 2.34 | 99.5 | -0.07 | 2.21 | 2.1 | 2.32 | 99.5 | -0.05 |
| FUZZY_v2 | outage5 | 200 | 0.5 | 0.0 | 0.0 | 1.96 | 2.07 | 2.55 | 0 | 0.21 | 3.44 | 3.29 | 3.59 | 100.0 | 1.02 | 3.4 | 3.25 | 3.55 | 100.0 | 1.0 |
| MPC_tuned_c | ideal | 200 | 5.0 | 0.0 | 0.4 | 1.69 | 0.03 | 3.14 | 0 | 0.14 | 3.68 | 3.49 | 3.87 | 100.0 | 1.04 | 3.6 | 3.42 | 3.79 | 100.0 | 0.89 |
| MPC_tuned_c | outage10 | 200 | 29.5 | 11.0 | 2.86 | 5.11 | 0.42 | 3.16 | 0 | 0.19 | 1.3 | 1.12 | 1.47 | 85.5 | -2.33 | 1.26 | 1.09 | 1.43 | 87.5 | -2.38 |
| NN | ideal | 200 | 0.5 | 0.5 | 0.0 | 2.25 | 1.83 | 2.65 | 0 | 0.19 | 5.19 | 4.98 | 5.39 | 100.0 | 1.95 | 5.12 | 4.92 | 5.32 | 100.0 | 1.75 |
| NN | outage10 | 200 | 0.0 | 0.0 | 0.0 | 0.0 | 2.19 | 2.74 | 0 | 0.23 | 2.55 | 2.43 | 2.67 | 100.0 | 0.1 | 2.51 | 2.39 | 2.63 | 100.0 | 0.12 |
| NN | outage5 | 200 | 0.5 | 0.5 | 0.0 | 2.02 | 1.9 | 2.67 | 0 | 0.23 | 3.78 | 3.63 | 3.94 | 100.0 | 1.34 | 3.73 | 3.56 | 3.89 | 100.0 | 1.18 |
| PPO | ideal | 200 | 6.5 | 0.0 | 0.82 | 1.95 | 1.59 | 3.12 | 0 | 0.17 | 3.15 | 2.96 | 3.34 | 100.0 | 0.21 | 3.12 | 2.92 | 3.3 | 100.0 | 0.37 |
| PPO | outage10 | 200 | 5.5 | 0.0 | 0.63 | 1.86 | 1.67 | 2.99 | 0 | 0.19 | 1.76 | 1.64 | 1.89 | 99.5 | -0.01 | 1.74 | 1.62 | 1.87 | 100.0 | 0.09 |
| PPO | outage5 | 200 | 6.0 | 0.0 | 0.72 | 1.77 | 1.61 | 3.17 | 0 | 0.18 | 2.49 | 2.33 | 2.66 | 100.0 | 0.05 | 2.46 | 2.31 | 2.62 | 100.0 | 0.22 |

## Paired differences in saving on the final test

Difference in saving per trip (Leaf 455), mean and bootstrap 95% interval over the trips. `trips_first_better` counts the trips on which the first controller saves more.

| comparison | v2v | trips | mean_difference_pct | ci_low | ci_high | trips_first_better |
| --- | --- | --- | --- | --- | --- | --- |
| FUZZY_v2 minus PPO | ideal | 200 | 1.4 | 1.3 | 1.5 | 192 |
| NN minus PPO | ideal | 200 | 2.0 | 1.87 | 2.14 | 198 |
| PPO minus MPC_tuned_c | ideal | 200 | -0.49 | -0.61 | -0.36 | 46 |
| PPO minus CACC_tuned | ideal | 200 | 2.6 | 2.44 | 2.77 | 200 |
| FUZZY_v2 minus PPO | outage10 | 200 | 0.47 | 0.37 | 0.56 | 153 |
| NN minus PPO | outage10 | 200 | 0.77 | 0.66 | 0.88 | 169 |
| PPO minus MPC_tuned_c | outage10 | 200 | 0.49 | 0.32 | 0.67 | 127 |
| PPO minus CACC_tuned | outage10 | 200 | 2.81 | 2.66 | 2.98 | 200 |

## Share of the headroom captured (%), cycles and the 16 Phase 3 test trips

| set | ctrl | ideal | outage5 | outage10 |
| --- | --- | --- | --- | --- |
| cycles | CACC_tuned | 5.6 | -6.4 | -13.6 |
| cycles | FUZZY | 65.5 | 49.9 | 30.2 |
| cycles | FUZZY_v2 | 53.1 | 41.2 | 26.7 |
| cycles | NN | 64.0 | 48.6 | 31.5 |
| cycles | PPO | 30.5 | 23.6 | 15.9 |
| trips | CACC_tuned | 7.1 | -7.0 | -13.1 |
| trips | FUZZY | 69.1 | 51.3 | 30.7 |
| trips | FUZZY_v2 | 58.5 | 44.2 | 28.1 |
| trips | NN | 64.0 | 46.5 | 30.5 |
| trips | PPO | 40.0 | 31.6 | 22.6 |

## Worst case over all V2V conditions, cycles and the 16 Phase 3 test trips

| set | ctrl | safety_break_m | upper_break_m | min_ttc_s | collisions |
| --- | --- | --- | --- | --- | --- |
| cycles | CACC_tuned | 2.27 | 0.04 | 2.71 | 0 |
| cycles | FUZZY | 0.23 | 0.54 | 2.59 | 0 |
| cycles | FUZZY_v2 | 0.0 | 0.37 | 2.96 | 0 |
| cycles | NN | 0.0 | 0.36 | 2.9 | 0 |
| cycles | PPO | 0.29 | 1.0 | 3.03 | 0 |
| trips | CACC_tuned | 1.98 | 0.39 | 2.87 | 0 |
| trips | FUZZY | 0.48 | 0.67 | 2.56 | 0 |
| trips | FUZZY_v2 | 0.0 | 0.29 | 2.83 | 0 |
| trips | NN | 0.0 | 0.05 | 2.81 | 0 |
| trips | PPO | 1.49 | 1.52 | 2.99 | 0 |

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
| ppo_select_saving_ppo_w50_s0 | 2.776 | 2.7761 | 0.3 | matches |
| ppo_select_share_ppo_w50_s0 | 21.667 | 21.6667 | 2.0 | matches |
| ppo_select_max_ppo_w50_s0 | 3.293 | 3.2927 | 0.3 | matches |
| ppo_cost_ppo_w50_s0 | 1.094 | 1.0936 | 0.01 | matches |
| ppo_select_saving_ppo_w50_s1 | 2.684 | 2.6839 | 0.3 | matches |
| ppo_select_share_ppo_w50_s1 | 15.0 | 15.0 | 2.0 | matches |
| ppo_select_max_ppo_w50_s1 | 3.966 | 3.9662 | 0.3 | matches |
| ppo_cost_ppo_w50_s1 | 1.136 | 1.1361 | 0.01 | matches |
| ppo_select_saving_ppo_w200_s0 | 2.18 | 2.1805 | 0.3 | matches |
| ppo_select_share_ppo_w200_s0 | 16.667 | 16.6667 | 2.0 | matches |
| ppo_select_max_ppo_w200_s0 | 3.948 | 3.948 | 0.3 | matches |
| ppo_cost_ppo_w200_s0 | 1.058 | 1.058 | 0.01 | matches |
| ppo_select_saving_ppo_w200_s1 | 1.793 | 1.7928 | 0.3 | matches |
| ppo_select_share_ppo_w200_s1 | 23.333 | 23.3333 | 2.0 | matches |
| ppo_select_max_ppo_w200_s1 | 2.495 | 2.4951 | 0.3 | matches |
| ppo_cost_ppo_w200_s1 | 1.049 | 1.0485 | 0.01 | matches |
| ppo_base_cost | 1.631 | 1.6307 | 0.01 | matches |
| ppo_chosen_index | 1.0 | 1.0 | 0.001 | matches |
| ppo_candidates_meeting_safety | 0.0 | 0.0 | 0.001 | matches |
| runs_final_rows | 45600.0 | 45600.0 | 0.001 | matches |
| runs_main_rows | 4320.0 | 4320.0 | 0.001 | matches |
| captured_trips_FUZZY_v2_ideal | 58.523 | 58.5231 | 3.0 | matches |
| captured_trips_FUZZY_v2_outage10 | 28.134 | 28.1337 | 3.0 | matches |
| captured_trips_NN_ideal | 63.998 | 63.9976 | 3.0 | matches |
| captured_trips_NN_outage10 | 30.543 | 30.543 | 3.0 | matches |
| captured_trips_PPO_ideal | 39.964 | 39.9635 | 3.0 | matches |
| captured_trips_PPO_outage10 | 22.566 | 22.5656 | 3.0 | matches |
| final_saving_PPO_ideal | 3.116 | 3.1159 | 0.3 | matches |
| final_share_PPO_ideal | 6.5 | 6.5 | 1.5 | matches |
| final_max_PPO_ideal | 1.953 | 1.9529 | 0.5 | matches |
| final_ttc_PPO_ideal | 3.115 | 3.115 | 0.2 | matches |
| final_saving_PPO_outage5 | 2.462 | 2.4616 | 0.3 | matches |
| final_share_PPO_outage5 | 6.0 | 6.0 | 1.5 | matches |
| final_max_PPO_outage5 | 1.766 | 1.7661 | 0.5 | matches |
| final_ttc_PPO_outage5 | 3.166 | 3.1656 | 0.2 | matches |
| final_saving_PPO_outage10 | 1.743 | 1.7434 | 0.3 | matches |
| final_share_PPO_outage10 | 5.5 | 5.5 | 1.5 | matches |
| final_max_PPO_outage10 | 1.864 | 1.864 | 0.5 | matches |
| final_ttc_PPO_outage10 | 2.989 | 2.9886 | 0.2 | matches |
| final_saving_FUZZY_v2_ideal | 4.517 | 4.5173 | 0.3 | matches |
| final_share_FUZZY_v2_ideal | 1.0 | 1.0 | 1.5 | matches |
| final_max_FUZZY_v2_ideal | 2.117 | 2.1165 | 0.5 | matches |
| final_ttc_FUZZY_v2_ideal | 2.526 | 2.5262 | 0.2 | matches |
| final_saving_NN_ideal | 5.118 | 5.1179 | 0.3 | matches |
| final_share_NN_ideal | 0.5 | 0.5 | 1.5 | matches |
| final_max_NN_ideal | 2.251 | 2.2506 | 0.5 | matches |
| final_ttc_NN_ideal | 2.652 | 2.6517 | 0.2 | matches |
| paired_FUZZY_v2_minus_PPO_ideal | 1.401 | 1.4014 | 0.2 | matches |
| paired_NN_minus_PPO_ideal | 2.002 | 2.002 | 0.2 | matches |
| paired_PPO_minus_MPC_tuned_c_ideal | -0.486 | -0.486 | 0.2 | matches |
| paired_PPO_minus_CACC_tuned_ideal | 2.604 | 2.6041 | 0.2 | matches |
| paired_FUZZY_v2_minus_PPO_outage10 | 0.465 | 0.4651 | 0.2 | matches |
| paired_NN_minus_PPO_outage10 | 0.769 | 0.769 | 0.2 | matches |
| paired_PPO_minus_MPC_tuned_c_outage10 | 0.488 | 0.4883 | 0.2 | matches |
| paired_PPO_minus_CACC_tuned_outage10 | 2.815 | 2.8149 | 0.2 | matches |
| final_collisions | 0.0 | 0.0 | 0.001 | matches |

## Fixes and notes

None.
