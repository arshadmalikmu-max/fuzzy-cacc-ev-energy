# Phase 2a report, AEV Q1 study

- Run by: Muhammad Arshad
- Date: 2026-12-18 06:29:37
- Python 3.13.18, numpy 2.4.6, pandas 2.2.3, numba 0.64.0
- Written automatically by the notebook from the files in `AEV_Q1/results`.

## Summary

| Check | Result |
| --- | --- |
| Simulator sanity (Step 2) | **PASS** |
| Direction gate: headroom >= 3% with gap float <= 20 m (Step 5) | **PASS** |
| Reactive CACC saving below 1.5% on both cars | True |
| Simulations run | 588 |
| Collisions | 0 |
| Comparison with expected values | 22 of 22 match, 0 differ |
| Fixes made to the notebook | 0 |

## Run log

| time | step | status | note |
| --- | --- | --- | --- |
| 2026-12-18 06:24:27 | 0 Drive and setup | DONE | run by Muhammad Arshad |
| 2026-12-18 06:25:12 | 1 Load cycles and cars | DONE | 4 cycles, cars: Leaf 10, Leaf 455 |
| 2026-12-18 06:26:14 | 2 Simulator written and tested | PASS | energy diff 0.000%, min gap 5.00 m |
| 2026-12-18 06:26:49 | 3 Baseline grid | DONE | 588 simulations, 0 collisions |
| 2026-12-18 06:28:14 | 4 Headroom test | DONE | windows [0, 4, 8, 12, 20, 30] s |
| 2026-12-18 06:28:56 | 5 Findings and direction gate | PASS | reactive CACC saving below 1.5%: True |
| 2026-12-18 06:29:37 | 6 Report | DONE |  |

## Simulator sanity (Step 2)

| S1_energy_vs_phase1_model_max_diff_pct | S2_min_gap_m_ACC_dry | S3_distance_diff_pct_ACC_dry | passed |
| --- | --- | --- | --- |
| 0.0003 | 5.0 | 0.0093 | True |

## Findings (Step 5)

| car | friction | F1 CACC saving vs ACC (%) | F2 worst V2V penalty (%) | F2b saving left at worst V2V (%) | F4 headroom, float <= 20 m (%) |
| --- | --- | --- | --- | --- | --- |
| Leaf 10 | 0.9 | 1.0 | 0.82 | 0.19 | 4.65 |
| Leaf 10 | 0.5 | 1.01 | 0.82 | 0.19 | 4.68 |
| Leaf 10 | 0.3 | 0.97 | 0.93 | 0.05 | 4.63 |
| Leaf 455 | 0.9 | 1.0 | 0.76 | 0.24 | 4.45 |
| Leaf 455 | 0.5 | 1.01 | 0.77 | 0.25 | 4.47 |
| Leaf 455 | 0.3 | 0.98 | 0.88 | 0.11 | 4.49 |

| car | F3 ACC energy change, friction 0.9 -> 0.3 (%) | F3b share of braking energy sent to regen at 0.3 |
| --- | --- | --- |
| Leaf 10 | -0.24 | 0.99 |
| Leaf 455 | -0.18 | 0.991 |

## Safety by friction level (all controllers and conditions)

| mu | collisions | min_gap_m | min_ttc_s |
| --- | --- | --- | --- |
| 0.3 | 0.0 | 5.0 | 3.46 |
| 0.5 | 0.0 | 5.0 | 3.59 |
| 0.9 | 0.0 | 5.0 | 3.59 |

## Headroom (Step 4), Leaf 455

| mu | window_s | Wh_per_km | saving_vs_ACC_pct | gap_float_m |
| --- | --- | --- | --- | --- |
| 0.9 | 0 | 119.6 | -1.14 | 0.0 |
| 0.9 | 4 | 117.57 | 0.57 | 2.3 |
| 0.9 | 8 | 115.26 | 2.52 | 7.14 |
| 0.9 | 12 | 112.99 | 4.45 | 14.95 |
| 0.9 | 20 | 109.38 | 7.5 | 33.85 |
| 0.9 | 30 | 105.78 | 10.54 | 61.63 |
| 0.5 | 0 | 119.62 | -1.16 | 0.0 |
| 0.5 | 4 | 117.58 | 0.57 | 2.3 |
| 0.5 | 8 | 115.24 | 2.55 | 6.8 |
| 0.5 | 12 | 112.97 | 4.47 | 13.81 |
| 0.5 | 20 | 109.36 | 7.52 | 32.59 |
| 0.5 | 30 | 105.8 | 10.53 | 60.37 |
| 0.3 | 0 | 119.66 | -1.38 | 0.0 |
| 0.3 | 4 | 117.32 | 0.61 | 2.3 |
| 0.3 | 8 | 114.92 | 2.64 | 6.02 |
| 0.3 | 12 | 112.74 | 4.49 | 12.63 |
| 0.3 | 20 | 109.22 | 7.47 | 28.99 |
| 0.3 | 30 | 105.85 | 10.32 | 55.24 |

## Controller settings used

| h | d0 | kp | kv | kff | tau | timeout_s | lead_frac |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1.5 | 5.0 | 0.2 | 0.7 | 0.8 | 0.5 | 0.5 | 0.7 |

Full tables: `results/p2a_baseline_summary.csv`, `results/p2a_runs.csv`, `results/p2a_headroom.csv`. Figures: `figures/p2a_baseline.png`, `figures/p2a_headroom.png`.

## Comparison with the expected values

| item | value | expected | tolerance | result |
| --- | --- | --- | --- | --- |
| eta_drive_10 | 0.752 | 0.752 | 0.01 | matches |
| eta_drive_455 | 0.95 | 0.95 | 0.01 | matches |
| S1_energy_diff | 0.0 | 0.0 | 0.2 | matches |
| S2_min_gap | 5.0 | 5.0 | 0.2 | matches |
| n_sims | 588.0 | 588.0 | 0.0 | matches |
| ACC_dry_10 | 153.662 | 153.66 | 0.3 | matches |
| CACC_dry_10 | 152.132 | 152.13 | 0.3 | matches |
| ACC_dry_455 | 118.246 | 118.25 | 0.3 | matches |
| CACC_dry_455 | 117.067 | 117.07 | 0.3 | matches |
| collisions | 0.0 | 0.0 | 0.0 | matches |
| headroom12_10 | 4.652 | 4.65 | 0.2 | matches |
| float12_10 | 14.949 | 14.95 | 0.5 | matches |
| headroom12_455 | 4.445 | 4.45 | 0.2 | matches |
| float12_455 | 14.949 | 14.95 | 0.5 | matches |
| F1_dry_10 | 0.995 | 1.0 | 0.15 | matches |
| F2_dry_10 | 0.816 | 0.82 | 0.15 | matches |
| F3_10 | -0.242 | -0.24 | 0.15 | matches |
| F4_dry_10 | 4.652 | 4.65 | 0.2 | matches |
| F1_dry_455 | 0.997 | 1.0 | 0.15 | matches |
| F2_dry_455 | 0.76 | 0.76 | 0.15 | matches |
| F3_455 | -0.178 | -0.18 | 0.15 | matches |
| F4_dry_455 | 4.445 | 4.45 | 0.2 | matches |

## Fixes and notes

None.
