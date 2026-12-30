# Phase 3 report, AEV Q1 study

- Run by: Muhammad Arshad
- Date: 2026-12-19 10:03:43
- Python 3.13.18, packages {'numpy': '2.4.6', 'pandas': '2.2.3', 'scipy': '1.16.3', 'numba': '0.64.0', 'osqp': '1.1.3'}
- Written automatically by the notebook from the files in `AEV_Q1/results`.

## Summary

| gate | result | lowest_saving_pct | worst_safety_break_m | worst_time_below_safety_pct | min_ttc_s | worst_upper_break_m |
| --- | --- | --- | --- | --- | --- | --- |
| G1 energy: fuzzy saves at least 3% against the tuned ACC with ideal V2V, both cars, every friction level | PASS | 6.49 |  |  |  |  |
| G2 safety: fuzzy never goes more than 0.5 m below the safety bound in any run, no collision | PASS |  | 0.48 | 0.0 | 2.56 | 0.67 |
| G3 robustness: fuzzy still beats the tuned ACC under 10 s outages | PASS | 2.86 |  |  |  |  |

| Check | Result |
| --- | --- |
| Fuzzy rules used | reference rules from the test run |
| Collisions, all controllers except the no-filter ablation | 0 |
| Collisions in the ablation without the safety filter | 2 |
| Controller and V2V combinations outside the envelope (ablation excluded) | 33 |
| MPC plans solved / failed | 1064472 / 0 |
| Comparison with expected values | 43 of 43 match, 0 differ |
| Fixes made to the notebook | 0 |

## Run log

| time | step | status | note |
| --- | --- | --- | --- |
| 2026-12-19 09:15:25 | 0 Drive and setup | DONE | run by Muhammad Arshad |
| 2026-12-19 09:19:03 | 1 Files, code and real trips | DONE | 16 test trips, 91.7 km |
| 2026-12-19 09:30:04 | 2 Tuning on the wider grid | DONE | ACC {'h': 1.95, 'kp': 1.6, 'kv': 1.4}, CACC {'h': 1.95, 'kp': 0.4, 'kv': 0.35, 'kff': 0.6}, 29 s |
| 2026-12-19 09:35:32 | 3 DP optimum | DONE | 120 runs in 309 s, inside envelope: True |
| 2026-12-19 09:42:46 | 4 Fuzzy follower trained | DONE | cost 0.97603; using reference rules from the test run |
| 2026-12-19 09:45:50 | 5 Fast controllers | DONE | 5616 rows |
| 2026-12-19 09:54:07 | 6 Preview MPC | DONE | 1064472 plans solved, 0 failed, 372 s |
| 2026-12-19 10:01:35 | 7 Sensitivity | DONE | 159 s |
| 2026-12-19 10:03:05 | 8 Findings and gates | DONE | G1 PASS, G2 PASS, G3 PASS |
| 2026-12-19 10:03:43 | 9 Report | DONE |  |

## Real trips (Step 1)

The 16 development trips (`dev`) were used once, to set the caution margin and the safety filter of the fuzzy follower. The 16 test trips (`trips`) were never used for any choice. All gates and statistics use the test trips.

| set | trip | duration_s | km | mean_kmh | max_kmh |
| --- | --- | --- | --- | --- | --- |
| dev | 10_1638 | 523 | 3.55 | 24.41 | 66.94 |
| dev | 10_1761 | 872 | 5.19 | 21.42 | 65.68 |
| dev | 10_1928 | 987 | 5.37 | 19.58 | 58.79 |
| dev | 10_2107 | 561 | 4.93 | 31.59 | 74.05 |
| dev | 455_1310 | 859 | 8.21 | 34.37 | 62.07 |
| dev | 455_1384 | 368 | 4.86 | 47.4 | 73.08 |
| dev | 455_1402 | 449 | 4.7 | 37.6 | 70.33 |
| dev | 455_2007 | 909 | 15.01 | 59.38 | 93.32 |
| dev | 455_2339 | 1222 | 11.32 | 33.32 | 77.15 |
| dev | 455_2356 | 561 | 4.28 | 27.43 | 62.48 |
| dev | 455_603 | 343 | 3.5 | 36.67 | 63.46 |
| dev | 455_736 | 921 | 10.3 | 40.2 | 80.34 |
| dev | 455_792 | 478 | 3.62 | 27.24 | 71.79 |
| dev | 455_808 | 393 | 3.42 | 31.24 | 72.28 |
| dev | 455_869 | 602 | 5.94 | 35.48 | 70.62 |
| dev | 455_956 | 961 | 10.53 | 39.4 | 71.32 |
| trips | 10_1737 | 700 | 5.0 | 25.66 | 77.15 |
| trips | 10_1778 | 419 | 3.41 | 29.24 | 64.03 |
| trips | 10_1871 | 765 | 6.24 | 29.34 | 63.41 |
| trips | 10_2265 | 718 | 6.07 | 30.42 | 73.51 |
| trips | 10_3072 | 591 | 5.45 | 33.14 | 82.87 |
| trips | 10_3211 | 538 | 5.59 | 37.33 | 66.77 |
| trips | 10_3271 | 454 | 4.35 | 34.41 | 71.38 |
| trips | 455_1009 | 456 | 4.86 | 38.26 | 72.44 |
| trips | 455_1304 | 1204 | 12.07 | 36.05 | 72.06 |
| trips | 455_1306 | 704 | 6.55 | 33.47 | 87.27 |
| trips | 455_1604 | 736 | 9.55 | 46.65 | 80.8 |
| trips | 455_757 | 362 | 4.94 | 48.97 | 66.36 |
| trips | 455_887 | 1051 | 6.04 | 20.65 | 47.11 |
| trips | 455_896 | 555 | 4.01 | 25.93 | 63.13 |
| trips | 455_916 | 605 | 3.42 | 20.31 | 73.9 |
| trips | 455_941 | 346 | 4.18 | 43.33 | 71.9 |

## Tuning on the wider grid (Step 2)

| controller | h | kp | kv | tested | valid | on_grid_edge | energy_vs_default_ACC_pct | kff |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ACC | 1.95 | 1.6 | 1.4 | 294 | 59 | h, kp | -1.44 |  |
| CACC | 1.95 | 0.4 | 0.35 | 1176 | 192 | h, kv | -1.7 | 0.6 |

## Fuzzy follower (Step 4)

- Training (cycles only): {'generations': 200, 'candidates': 24, 'seed': 0, 'penalty_per_m': 0.2, 'outage_seed': 100, 'seconds': 227.7143633365631}
- Cost of the rules trained in this run: 0.97603; cost of the rules used: 0.97603
- Input scales used (m/s): [3.092, 3.469]
- Rules fitted directly to the optimum (imitation) left the envelope by 21996 m in closed loop, so they are not used.
- The 27 rules are in `results/p3_fuzzy_rules.csv` and `figures/p3_rules.png`.

## Energy saving against the tuned ACC, ideal V2V (%)

| set | car | mu | CACC_tuned | FUZZY_no_V2V | FUZZY | MPC_10_soft | MPC_10_soft_f | DP |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cycles | Leaf 10 | 0.3 | 0.28 | -1.05 | 3.23 | 3.03 | 2.94 | 4.86 |
| cycles | Leaf 10 | 0.5 | 0.28 | -1.11 | 3.28 | 3.03 | 2.92 | 5.0 |
| cycles | Leaf 10 | 0.9 | 0.27 | -1.07 | 3.29 | 2.93 | 2.85 | 5.06 |
| cycles | Leaf 455 | 0.3 | 0.27 | -0.98 | 3.12 | 2.92 | 2.82 | 4.7 |
| cycles | Leaf 455 | 0.5 | 0.27 | -1.01 | 3.13 | 2.88 | 2.78 | 4.8 |
| cycles | Leaf 455 | 0.9 | 0.26 | -1.01 | 3.13 | 2.79 | 2.71 | 4.86 |
| trips | Leaf 10 | 0.3 | 0.69 | -2.29 | 6.56 | 6.37 | 6.0 | 9.29 |
| trips | Leaf 10 | 0.5 | 0.67 | -2.34 | 6.6 | 6.36 | 5.98 | 9.57 |
| trips | Leaf 10 | 0.9 | 0.67 | -2.35 | 6.63 | 6.35 | 6.05 | 9.75 |
| trips | Leaf 455 | 0.3 | 0.68 | -2.26 | 6.49 | 6.31 | 5.94 | 9.21 |
| trips | Leaf 455 | 0.5 | 0.66 | -2.27 | 6.52 | 6.28 | 5.9 | 9.47 |
| trips | Leaf 455 | 0.9 | 0.66 | -2.31 | 6.54 | 6.27 | 5.97 | 9.65 |

## Share of the headroom captured (%), mean of both cars and three friction levels

Headroom = tuned ACC minus DP optimum. 100 = as good as the optimum, 0 = same as the tuned ACC. MPC was not run under `random`.

| set | ctrl | ideal | random | outage5 | outage10 |
| --- | --- | --- | --- | --- | --- |
| cycles | CACC_tuned | 5.6 | -1.5 | -6.4 | -13.6 |
| cycles | FUZZY | 65.5 | 65.4 | 49.9 | 30.2 |
| cycles | MPC_10_soft | 60.1 |  | 48.1 | 22.6 |
| cycles | MPC_10_soft_f | 58.1 |  | 46.5 | 21.6 |
| trips | CACC_tuned | 7.1 | 0.3 | -7.0 | -13.1 |
| trips | FUZZY | 69.1 | 69.6 | 51.3 | 30.7 |
| trips | MPC_10_soft | 66.7 |  | 50.6 | 26.4 |
| trips | MPC_10_soft_f | 62.9 |  | 47.5 | 24.3 |

## Fuzzy follower by friction level and V2V condition

| set | mu | v2v | saving_pct | in_envelope | safety_break_m | upper_break_m | min_ttc_s |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cycles | 0.3 | ideal | 3.18 | True | 0.23 | 0.39 | 2.97 |
| cycles | 0.3 | outage10 | 1.5 | True | 0.13 | 0.35 | 2.97 |
| cycles | 0.3 | outage5 | 2.43 | True | 0.13 | 0.38 | 2.97 |
| cycles | 0.3 | random | 3.17 | True | 0.11 | 0.32 | 2.97 |
| cycles | 0.5 | ideal | 3.2 | True | 0.0 | 0.39 | 2.86 |
| cycles | 0.5 | outage10 | 1.46 | False | 0.0 | 0.54 | 2.77 |
| cycles | 0.5 | outage5 | 2.43 | True | 0.0 | 0.38 | 2.77 |
| cycles | 0.5 | random | 3.19 | True | 0.0 | 0.32 | 2.86 |
| cycles | 0.9 | ideal | 3.21 | True | 0.0 | 0.39 | 2.59 |
| cycles | 0.9 | outage10 | 1.47 | True | 0.0 | 0.33 | 2.62 |
| cycles | 0.9 | outage5 | 2.44 | True | 0.0 | 0.38 | 2.6 |
| cycles | 0.9 | random | 3.21 | True | 0.0 | 0.32 | 2.61 |
| dev | 0.3 | ideal | 5.63 | False | 0.07 | 0.81 | 2.69 |
| dev | 0.3 | outage10 | 2.51 | False | 0.0 | 0.64 | 2.71 |
| dev | 0.3 | outage5 | 4.06 | False | 0.26 | 0.7 | 2.71 |
| dev | 0.3 | random | 5.69 | False | 0.0 | 0.62 | 2.71 |
| dev | 0.5 | ideal | 5.64 | False | 2.26 | 0.82 | 2.54 |
| dev | 0.5 | outage10 | 2.55 | False | 1.9 | 0.68 | 2.56 |
| dev | 0.5 | outage5 | 4.09 | False | 1.89 | 0.72 | 2.56 |
| dev | 0.5 | random | 5.71 | False | 1.85 | 0.69 | 2.56 |
| dev | 0.9 | ideal | 5.64 | False | 0.0 | 0.81 | 2.57 |
| dev | 0.9 | outage10 | 2.56 | False | 0.0 | 0.68 | 2.58 |
| dev | 0.9 | outage5 | 4.1 | False | 0.0 | 0.71 | 2.58 |
| dev | 0.9 | random | 5.72 | False | 0.0 | 0.69 | 2.58 |
| trips | 0.3 | ideal | 6.53 | False | 0.48 | 0.66 | 2.78 |
| trips | 0.3 | outage10 | 2.87 | False | 0.23 | 0.55 | 2.8 |
| trips | 0.3 | outage5 | 4.81 | False | 0.32 | 0.55 | 2.8 |
| trips | 0.3 | random | 6.56 | False | 0.25 | 0.53 | 2.81 |
| trips | 0.5 | ideal | 6.56 | False | 0.0 | 0.66 | 2.66 |
| trips | 0.5 | outage10 | 2.92 | False | 0.0 | 0.56 | 2.67 |
| trips | 0.5 | outage5 | 4.87 | False | 0.0 | 0.56 | 2.68 |
| trips | 0.5 | random | 6.6 | False | 0.0 | 0.53 | 2.68 |
| trips | 0.9 | ideal | 6.59 | False | 0.0 | 0.67 | 2.56 |
| trips | 0.9 | outage10 | 2.95 | False | 0.0 | 0.56 | 2.58 |
| trips | 0.9 | outage5 | 4.91 | False | 0.0 | 0.56 | 2.58 |
| trips | 0.9 | random | 6.63 | False | 0.0 | 0.54 | 2.58 |

## Ablations of the fuzzy follower

| set | ctrl | v2v | captured_pct | worst_safety_break_m | worst_upper_break_m |
| --- | --- | --- | --- | --- | --- |
| cycles | FUZZY | ideal | 65.5 | 0.23 | 0.39 |
| cycles | FUZZY | outage10 | 30.23 | 0.13 | 0.54 |
| cycles | FUZZY_no_V2V | ideal | -21.24 | 0.0 | 0.0 |
| cycles | FUZZY_no_filter | ideal | 76.09 | 6.77 | 7.74 |
| cycles | FUZZY_no_filter | outage10 | 36.28 | 6.96 | 4.91 |
| dev | FUZZY | ideal | nan | 2.26 | 0.82 |
| dev | FUZZY | outage10 | nan | 1.9 | 0.68 |
| dev | FUZZY_no_V2V | ideal | nan | 0.0 | 0.0 |
| dev | FUZZY_no_filter | ideal | nan | 8.55 | 2.75 |
| dev | FUZZY_no_filter | outage10 | nan | 7.95 | 0.68 |
| trips | FUZZY | ideal | 69.12 | 0.48 | 0.67 |
| trips | FUZZY | outage10 | 30.71 | 0.23 | 0.56 |
| trips | FUZZY_no_V2V | ideal | -24.28 | 0.0 | 0.0 |
| trips | FUZZY_no_filter | ideal | 83.18 | 6.33 | 0.66 |
| trips | FUZZY_no_filter | outage10 | 39.14 | 6.02 | 0.55 |

## Paired statistics on the test trips

Saving against the tuned ACC per trip (three friction levels pooled), mean and bootstrap 95% interval over the 16 trips. Rows named "FUZZY minus X" are the difference in saving between the fuzzy follower and controller X.

| car | ctrl | v2v | trips | mean_saving_pct | ci_low | ci_high | trips_positive |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Leaf 10 | CACC_tuned | ideal | 16 | 0.72 | 0.55 | 0.88 | 16 |
| Leaf 10 | CACC_tuned | outage10 | 16 | -1.31 | -1.53 | -1.08 | 0 |
| Leaf 10 | CACC_tuned | outage5 | 16 | -0.69 | -0.8 | -0.58 | 0 |
| Leaf 10 | CACC_tuned | random | 16 | 0.03 | -0.02 | 0.09 | 9 |
| Leaf 10 | DP | ideal | 16 | 9.76 | 8.42 | 11.02 | 16 |
| Leaf 10 | FUZZY | ideal | 16 | 6.68 | 6.02 | 7.29 | 16 |
| Leaf 10 | FUZZY | outage10 | 16 | 2.98 | 2.67 | 3.31 | 16 |
| Leaf 10 | FUZZY | outage5 | 16 | 4.91 | 4.36 | 5.4 | 16 |
| Leaf 10 | FUZZY | random | 16 | 6.71 | 6.02 | 7.34 | 16 |
| Leaf 10 | FUZZY_no_V2V | ideal | 16 | -2.42 | -2.88 | -1.98 | 0 |
| Leaf 10 | FUZZY_no_filter | ideal | 16 | 8.06 | 7.15 | 8.91 | 16 |
| Leaf 10 | FUZZY_no_filter | outage10 | 16 | 3.8 | 3.38 | 4.22 | 16 |
| Leaf 10 | MPC_10_soft | ideal | 16 | 6.54 | 5.46 | 7.54 | 16 |
| Leaf 10 | MPC_10_soft | outage10 | 16 | 2.6 | 2.05 | 3.21 | 16 |
| Leaf 10 | MPC_10_soft | outage5 | 16 | 4.93 | 4.14 | 5.65 | 16 |
| Leaf 10 | MPC_10_soft_f | ideal | 16 | 6.16 | 5.21 | 7.06 | 16 |
| Leaf 10 | MPC_10_soft_f | outage10 | 16 | 2.39 | 1.87 | 2.9 | 16 |
| Leaf 10 | MPC_10_soft_f | outage5 | 16 | 4.62 | 3.9 | 5.27 | 16 |
| Leaf 455 | CACC_tuned | ideal | 16 | 0.7 | 0.54 | 0.87 | 16 |
| Leaf 455 | CACC_tuned | outage10 | 16 | -1.29 | -1.51 | -1.07 | 0 |
| Leaf 455 | CACC_tuned | outage5 | 16 | -0.69 | -0.81 | -0.58 | 0 |
| Leaf 455 | CACC_tuned | random | 16 | 0.03 | -0.02 | 0.09 | 9 |
| Leaf 455 | DP | ideal | 16 | 9.68 | 8.33 | 10.93 | 16 |
| Leaf 455 | FUZZY | ideal | 16 | 6.61 | 5.97 | 7.22 | 16 |
| Leaf 455 | FUZZY | outage10 | 16 | 2.96 | 2.67 | 3.28 | 16 |
| Leaf 455 | FUZZY | outage5 | 16 | 4.86 | 4.33 | 5.35 | 16 |
| Leaf 455 | FUZZY | random | 16 | 6.65 | 5.99 | 7.27 | 16 |
| Leaf 455 | FUZZY_no_V2V | ideal | 16 | -2.38 | -2.84 | -1.94 | 0 |
| Leaf 455 | FUZZY_no_filter | ideal | 16 | 8.0 | 7.11 | 8.83 | 16 |
| Leaf 455 | FUZZY_no_filter | outage10 | 16 | 3.78 | 3.38 | 4.21 | 16 |
| Leaf 455 | MPC_10_soft | ideal | 16 | 6.48 | 5.45 | 7.49 | 16 |
| Leaf 455 | MPC_10_soft | outage10 | 16 | 2.59 | 2.03 | 3.2 | 16 |
| Leaf 455 | MPC_10_soft | outage5 | 16 | 4.89 | 4.08 | 5.57 | 16 |
| Leaf 455 | MPC_10_soft_f | ideal | 16 | 6.1 | 5.14 | 6.99 | 16 |
| Leaf 455 | MPC_10_soft_f | outage10 | 16 | 2.38 | 1.87 | 2.89 | 16 |
| Leaf 455 | MPC_10_soft_f | outage5 | 16 | 4.58 | 3.85 | 5.21 | 16 |
| Leaf 10 | FUZZY minus MPC_10_soft | ideal | 16 | 0.13 | -0.42 | 0.65 | 10 |
| Leaf 10 | FUZZY minus MPC_10_soft_f | ideal | 16 | 0.52 | 0.06 | 0.95 | 11 |
| Leaf 10 | FUZZY minus CACC_tuned | ideal | 16 | 5.96 | 5.4 | 6.5 | 16 |
| Leaf 10 | FUZZY minus MPC_10_soft | outage10 | 16 | 0.38 | -0.07 | 0.79 | 11 |
| Leaf 10 | FUZZY minus MPC_10_soft_f | outage10 | 16 | 0.59 | 0.21 | 0.95 | 12 |
| Leaf 10 | FUZZY minus CACC_tuned | outage10 | 16 | 4.28 | 3.81 | 4.75 | 16 |
| Leaf 455 | FUZZY minus MPC_10_soft | ideal | 16 | 0.13 | -0.4 | 0.65 | 10 |
| Leaf 455 | FUZZY minus MPC_10_soft_f | ideal | 16 | 0.51 | 0.06 | 0.92 | 11 |
| Leaf 455 | FUZZY minus CACC_tuned | ideal | 16 | 5.91 | 5.36 | 6.44 | 16 |
| Leaf 455 | FUZZY minus MPC_10_soft | outage10 | 16 | 0.37 | -0.07 | 0.77 | 11 |
| Leaf 455 | FUZZY minus MPC_10_soft_f | outage10 | 16 | 0.58 | 0.2 | 0.93 | 13 |
| Leaf 455 | FUZZY minus CACC_tuned | outage10 | 16 | 4.25 | 3.8 | 4.72 | 16 |

## Runs outside the envelope (tolerance 0.5 m)

| set | mu | ctrl | v2v | safety_break_m | upper_break_m | time_below_safety_pct |
| --- | --- | --- | --- | --- | --- | --- |
| cycles | 0.3 | CACC_tuned | outage10 | 2.18 | 0.0 | 1.2 |
| cycles | 0.3 | CACC_tuned | outage5 | 2.27 | 0.0 | 0.6 |
| cycles | 0.3 | MPC_10_soft | outage10 | 7.64 | 0.42 | 1.7 |
| cycles | 0.3 | MPC_10_soft | outage5 | 4.65 | 0.42 | 0.28 |
| cycles | 0.3 | MPC_10_soft_f | outage10 | 6.58 | 0.42 | 1.68 |
| cycles | 0.3 | MPC_10_soft_f | outage5 | 3.82 | 0.42 | 0.28 |
| cycles | 0.5 | FUZZY | outage10 | 0.0 | 0.54 | 0.0 |
| cycles | 0.5 | MPC_10_soft | outage10 | 0.0 | 0.56 | 0.0 |
| cycles | 0.5 | MPC_10_soft_f | outage10 | 0.0 | 0.56 | 0.0 |
| cycles | 0.9 | MPC_10_soft | outage10 | 0.0 | 0.56 | 0.0 |
| cycles | 0.9 | MPC_10_soft_f | outage10 | 0.0 | 0.56 | 0.0 |
| trips | 0.3 | CACC_tuned | outage10 | 1.98 | 0.0 | 0.59 |
| trips | 0.3 | CACC_tuned | outage5 | 1.84 | 0.0 | 0.83 |
| trips | 0.3 | FUZZY | ideal | 0.48 | 0.66 | 0.0 |
| trips | 0.3 | FUZZY | outage10 | 0.23 | 0.55 | 0.0 |
| trips | 0.3 | FUZZY | outage5 | 0.32 | 0.55 | 0.0 |
| trips | 0.3 | FUZZY | random | 0.25 | 0.53 | 0.0 |
| trips | 0.3 | MPC_10_soft | ideal | 0.59 | 0.0 | 0.02 |
| trips | 0.3 | MPC_10_soft | outage10 | 6.55 | 0.0 | 0.94 |
| trips | 0.3 | MPC_10_soft | outage5 | 4.15 | 0.29 | 0.58 |
| trips | 0.3 | MPC_10_soft_f | ideal | 0.55 | 0.0 | 0.01 |
| trips | 0.3 | MPC_10_soft_f | outage10 | 6.03 | 0.0 | 0.86 |
| trips | 0.3 | MPC_10_soft_f | outage5 | 4.15 | 0.29 | 0.58 |
| trips | 0.5 | FUZZY | ideal | 0.0 | 0.66 | 0.0 |
| trips | 0.5 | FUZZY | outage10 | 0.0 | 0.56 | 0.0 |
| trips | 0.5 | FUZZY | outage5 | 0.0 | 0.56 | 0.0 |
| trips | 0.5 | FUZZY | random | 0.0 | 0.53 | 0.0 |
| trips | 0.5 | MPC_10_soft | outage10 | 0.72 | 0.0 | 0.12 |
| trips | 0.5 | MPC_10_soft_f | outage10 | 0.7 | 0.0 | 0.1 |
| trips | 0.9 | FUZZY | ideal | 0.0 | 0.67 | 0.0 |
| trips | 0.9 | FUZZY | outage10 | 0.0 | 0.56 | 0.0 |
| trips | 0.9 | FUZZY | outage5 | 0.0 | 0.56 | 0.0 |
| trips | 0.9 | FUZZY | random | 0.0 | 0.54 | 0.0 |

## Sensitivity to the envelope (cycles, Leaf 455)

| envelope | T_REACT | H_UP | mu | valid_ACC_settings | headroom_pct | fuzzy_saving_pct | fuzzy_captured_pct | fuzzy_in_envelope |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base | 1.0 | 2.0 | 0.9 | 59 | 4.86 | 3.13 | 64.52 | True |
| base | 1.0 | 2.0 | 0.5 | 59 | 4.8 | 3.13 | 65.1 | True |
| base | 1.0 | 2.0 | 0.3 | 59 | 4.7 | 3.12 | 66.52 | True |
| tight | 1.2 | 1.8 | 0.9 | 1 | 3.91 | 2.23 | 57.14 | False |
| tight | 1.2 | 1.8 | 0.5 | 1 | 3.81 | 2.23 | 58.51 | False |
| tight | 1.2 | 1.8 | 0.3 | 1 | 3.65 | 2.2 | 60.18 | False |
| loose | 0.8 | 2.2 | 0.9 | 110 | 5.75 | 3.81 | 66.15 | True |
| loose | 0.8 | 2.2 | 0.5 | 110 | 5.69 | 3.8 | 66.81 | True |
| loose | 0.8 | 2.2 | 0.3 | 110 | 5.62 | 3.83 | 68.16 | True |

## Sensitivity to the outage length (cycles, share of headroom captured, %)

| mean_outage_s | mu | ctrl | captured_pct | in_envelope |
| --- | --- | --- | --- | --- |
| 2.0 | 0.9 | FUZZY | 51.5 | True |
| 2.0 | 0.9 | CACC_tuned | -10.5 | True |
| 2.0 | 0.5 | FUZZY | 51.7 | True |
| 2.0 | 0.5 | CACC_tuned | -11.0 | True |
| 2.0 | 0.3 | FUZZY | 52.9 | True |
| 2.0 | 0.3 | CACC_tuned | -12.5 | False |
| 5.0 | 0.9 | FUZZY | 40.7 | True |
| 5.0 | 0.9 | CACC_tuned | -11.6 | True |
| 5.0 | 0.5 | FUZZY | 40.8 | True |
| 5.0 | 0.5 | CACC_tuned | -11.9 | True |
| 5.0 | 0.3 | FUZZY | 41.8 | True |
| 5.0 | 0.3 | CACC_tuned | -13.9 | False |
| 10.0 | 0.9 | FUZZY | 29.5 | True |
| 10.0 | 0.9 | CACC_tuned | -13.1 | True |
| 10.0 | 0.5 | FUZZY | 29.7 | False |
| 10.0 | 0.5 | CACC_tuned | -13.3 | True |
| 10.0 | 0.3 | FUZZY | 31.3 | True |
| 10.0 | 0.3 | CACC_tuned | -14.4 | False |
| 20.0 | 0.9 | FUZZY | 28.9 | True |
| 20.0 | 0.9 | CACC_tuned | -10.2 | True |
| 20.0 | 0.5 | FUZZY | 29.3 | True |
| 20.0 | 0.5 | CACC_tuned | -10.3 | True |
| 20.0 | 0.3 | FUZZY | 30.5 | True |
| 20.0 | 0.3 | CACC_tuned | -11.9 | False |

## Controller timing

- Fuzzy follower: 0.08 microseconds per control step (10 steps per second).
- MPC: 0.204 ms per plan (median), worst 95th percentile 3.300 ms (2 plans per second).
- DP optimum: 308 s for 120 runs, offline.

## Comparison with the expected values

| item | value | expected | tolerance | result |
| --- | --- | --- | --- | --- |
| n_trips | 16.0 | 16.0 | 0.0 | matches |
| trips_km | 91.73 | 91.7 | 0.5 | matches |
| n_candidates | 51.0 | 51.0 | 0.0 | matches |
| valid_ACC | 59.0 | 59.0 | 6.0 | matches |
| tuned_h_ACC | 1.95 | 1.95 | 0.001 | matches |
| tuned_kp_ACC | 1.6 | 1.6 | 0.001 | matches |
| tuned_score_ACC | -1.436 | -1.44 | 0.1 | matches |
| valid_CACC | 192.0 | 192.0 | 6.0 | matches |
| tuned_h_CACC | 1.95 | 1.95 | 0.001 | matches |
| tuned_kp_CACC | 0.4 | 0.4 | 0.001 | matches |
| tuned_score_CACC | -1.704 | -1.7 | 0.1 | matches |
| DP_cycles_dry_10 | 143.776 | 143.78 | 0.3 | matches |
| DP_trips_dry_10 | 110.397 | 110.4 | 0.3 | matches |
| DP_cycles_dry_455 | 110.966 | 110.97 | 0.3 | matches |
| DP_trips_dry_455 | 82.789 | 82.79 | 0.3 | matches |
| DP_in_envelope | 1.0 | 1.0 | 0.0 | matches |
| train_cost | 0.976 | 0.97603 | 0.003 | matches |
| reference_cost | 0.976 | 0.97603 | 0.0005 | matches |
| rule_difference | 0.0 | 0.0 | 0.3 | matches |
| fuzzy_train_captured_ideal_dry | 64.718 | 65.0 | 2.0 | matches |
| fuzzy_train_captured_outage_dry | 31.59 | 32.0 | 2.0 | matches |
| mpc_failed | 0.0 | 0.0 | 0.0 | matches |
| headroom_tight_dry | 3.91 | 3.91 | 0.3 | matches |
| headroom_loose_dry | 5.753 | 5.75 | 0.3 | matches |
| fuzzy_outage20_dry | 28.914 | 28.9 | 3.0 | matches |
| captured_cycles_FUZZY_ideal | 65.496 | 65.5 | 3.0 | matches |
| captured_cycles_FUZZY_outage10 | 30.231 | 30.2 | 3.0 | matches |
| captured_cycles_MPC_10_soft_f_ideal | 58.118 | 58.1 | 6.0 | matches |
| captured_cycles_MPC_10_soft_f_outage10 | 21.591 | 21.6 | 6.0 | matches |
| captured_cycles_CACC_tuned_ideal | 5.559 | 5.6 | 3.0 | matches |
| captured_cycles_CACC_tuned_outage10 | -13.598 | -13.6 | 3.0 | matches |
| headroom_cycles_dry_455 | 4.859 | 4.86 | 0.3 | matches |
| captured_trips_FUZZY_ideal | 69.117 | 69.1 | 3.0 | matches |
| captured_trips_FUZZY_outage10 | 30.705 | 30.7 | 3.0 | matches |
| captured_trips_MPC_10_soft_f_ideal | 62.947 | 62.9 | 6.0 | matches |
| captured_trips_MPC_10_soft_f_outage10 | 24.342 | 24.3 | 6.0 | matches |
| captured_trips_CACC_tuned_ideal | 7.073 | 7.1 | 3.0 | matches |
| captured_trips_CACC_tuned_outage10 | -13.09 | -13.1 | 3.0 | matches |
| headroom_trips_dry_455 | 9.646 | 9.65 | 0.3 | matches |
| G1_lowest_saving | 6.495 | 6.49 | 0.3 | matches |
| G3_lowest_saving | 2.856 | 2.86 | 0.3 | matches |
| G2_worst_safety_break | 0.479 | 0.48 | 0.3 | matches |
| collisions | 2.0 | 2.0 | 0.0 | matches |

## Fixes and notes

None.
