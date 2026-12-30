# Phase 1b report, AEV Q1 study

- Run by: Muhammad Arshad
- Date: 2026-12-16 09:33:46
- Python 3.13.18, numpy 2.4.6, pandas 2.2.3, scipy 1.16.3
- Written automatically by the notebook from the files in `AEV_Q1/results`.

## Summary

| Check | Result |
| --- | --- |
| Gate 2 per car (mean of 5 seeds) | **PASS** |
| Leaf 10 | PASS: total 3.45%, median 7.88%, seeds passing 5 of 5 |
| Leaf 455 | PASS: total 3.88%, median 8.79%, seeds passing 5 of 5 |
| Comparison with expected values | 15 of 15 match, 0 differ |
| Fixes made to the notebook | 0 |

## Run log

| time | step | status | note |
| --- | --- | --- | --- |
| 2026-12-16 09:17:05 | 0 Drive and setup | DONE | run by Muhammad Arshad |
| 2026-12-16 09:19:16 | 1 Load Phase 1 files | DONE | 476308 rows |
| 2026-12-16 09:19:56 | 2 Trip table and car profile | DONE | 292 trips used (121, 171) |
| 2026-12-16 09:28:38 | 3 Per-car calibration and Gate 2 | PASS | Leaf 10: total 3.45%, median 7.88%; Leaf 455: total 3.88%, median 8.79% |
| 2026-12-16 09:31:01 | 4 Robustness checks | DONE | time split, temperature and length bands, figure |
| 2026-12-16 09:33:09 | 5 Final parameters per car | DONE | Leaf 10 at bound: none; Leaf 455 at bound: eta_drive |
| 2026-12-16 09:33:46 | 6 Report | DONE |  |

## Car profile (Step 2)

| car | trips | distance_km | measured_Wh_per_km | km_per_pct_charge | accel_intensity | mean_temp_C | heater_ac_share_pct |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Leaf 10 | 121 | 624.082 | 190.821 | 0.911 | 222.623 | 12.28 | 14.538 |
| Leaf 455 | 171 | 1305.994 | 143.758 | 1.084 | 181.131 | 11.867 | 14.931 |

## Gate 2 per car (Step 3)

Rule: for each car, averaged over 5 seeds, |total error| <= 10% and median trip error <= 15% on a random 30% of trips balanced by temperature.

| car | mean_abs_total_err_pct | mean_median_abs_err_pct | worst_abs_total_err_pct | worst_median_abs_err_pct | seeds_passing | passed |
| --- | --- | --- | --- | --- | --- | --- |
| Leaf 10 | 3.45 | 7.88 | 6.03 | 10.29 | 5 of 5 | True |
| Leaf 455 | 3.88 | 8.79 | 7.75 | 11.21 | 5 of 5 | True |

### Every seed

| car | seed | train_trips | test_trips | total_err_pct | median_abs_err_pct | p90_abs_err_pct | within_15_pct | within_25_pct | at_bound |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 10 | 0 | 85 | 36 | -1.03 | 5.97 | 20.11 | 72.22 | 97.22 | base_aux_W |
| 10 | 1 | 85 | 36 | -3.61 | 8.39 | 22.97 | 75.0 | 91.67 |  |
| 10 | 2 | 85 | 36 | -4.25 | 8.26 | 25.87 | 72.22 | 86.11 |  |
| 10 | 3 | 85 | 36 | -6.03 | 10.29 | 37.17 | 61.11 | 86.11 |  |
| 10 | 4 | 85 | 36 | -2.33 | 6.47 | 18.05 | 80.56 | 94.44 |  |
| 455 | 0 | 119 | 52 | -5.01 | 9.51 | 20.72 | 76.92 | 94.23 | eta_drive |
| 455 | 1 | 119 | 52 | -2.5 | 7.14 | 19.87 | 80.77 | 94.23 | eta_drive |
| 455 | 2 | 119 | 52 | 1.82 | 7.03 | 33.35 | 71.15 | 84.62 | eta_drive |
| 455 | 3 | 119 | 52 | 7.75 | 11.21 | 52.32 | 61.54 | 76.92 | eta_drive |
| 455 | 4 | 119 | 52 | -2.32 | 9.06 | 22.79 | 78.85 | 90.38 | base_aux_W |

## Robustness (Step 4, not part of the gate)

### Time split (earliest 70% -> latest 30%)

| car | test_trips | total_err_pct | median_abs_err_pct | at_bound |
| --- | --- | --- | --- | --- |
| Leaf 10 | 36 | -5.21 | 15.05 | [] |
| Leaf 455 | 52 | -4.26 | 8.23 | ['base_aux_W'] |

### By temperature and trip length

See `results/p1b_robustness.json`. Figure: `figures/p1b_validation.png`.

## Final parameters for Phase 2 (Step 5)

| car | eta_drive | eta_regen | base_aux_W | cold_aux_W_per_C | at_bound |
| --- | --- | --- | --- | --- | --- |
| Leaf 10 | 0.752 | 0.749 | 177.907 | 55.028 | none |
| Leaf 455 | 0.95 | 0.626 | 32.791 | 55.91 | eta_drive |

## Comparison with the expected values

| item | value | expected | tolerance | result |
| --- | --- | --- | --- | --- |
| leaf_rows | 476308.0 | 476308.0 | 0.0 | matches |
| trips_10 | 121.0 | 121.0 | 0.0 | matches |
| Whkm_10 | 190.821 | 190.82 | 0.5 | matches |
| km_per_pct_10 | 0.911 | 0.911 | 0.01 | matches |
| trips_455 | 171.0 | 171.0 | 0.0 | matches |
| Whkm_455 | 143.758 | 143.76 | 0.5 | matches |
| km_per_pct_455 | 1.084 | 1.084 | 0.01 | matches |
| gate_total_10 | 3.451 | 3.45 | 0.3 | matches |
| gate_median_10 | 7.877 | 7.88 | 0.3 | matches |
| gate_total_455 | 3.877 | 3.88 | 0.3 | matches |
| gate_median_455 | 8.79 | 8.79 | 0.3 | matches |
| time_total_10 | -5.212 | -5.21 | 0.3 | matches |
| time_total_455 | -4.263 | -4.26 | 0.3 | matches |
| final_eta_drive_10 | 0.752 | 0.752 | 0.01 | matches |
| final_eta_drive_455 | 0.95 | 0.95 | 0.01 | matches |

## Fixes and notes

None.
