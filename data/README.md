# Data sources

The MIT licence of this repository covers the code and the result files. The data in this folder comes from other projects and keeps their licences.

| File | Content | Source |
| --- | --- | --- |
| `VED/leaf_raw.parquet` | Trips of the Nissan Leaf cars, extracted from the Vehicle Energy Dataset | [VED](https://github.com/gsoh/VED), Apache License 2.0 |
| `VED/p5_trip_sets.json` | Speed traces of the training, selection and final-test trips, split by vehicle, derived from VED | [VED](https://github.com/gsoh/VED), Apache License 2.0 |
| `cycles/*.csv` | UDDS, HWFET, US06 and WLTC class 3b speed traces | [NREL FASTSim](https://github.com/NREL/fastsim), see its licence |

The trips were filtered and resampled, and the GPS columns were removed because the study does not use them. The original VED files are not included. If you use the trips, please cite:

> Oh, G.; LeBlanc, D.J.; Peng, H. Vehicle Energy Dataset (VED), A Large-scale Dataset for Vehicle Energy Consumption Research. *IEEE Transactions on Intelligent Transportation Systems*. https://doi.org/10.1109/TITS.2020.3035596
