# Energy-Efficient Car Following for Electric Vehicles: Interpretable Fuzzy Control under V2V Outages

Python code, Google Colab notebooks and result files for an **interpretable fuzzy car-following controller for electric vehicles (EVs)**. The controller has 27 readable rules. It uses the speed plan that the car ahead shares over **vehicle-to-vehicle (V2V)** messages, and it keeps saving battery energy when that link drops.

On 200 real trips from 100 vehicles never used in its design, the fuzzy follower used **4.52% less battery energy** than a tuned adaptive cruise control (ACC) with an ideal V2V link, and **2.21% less** when the link dropped for 10 s at a time. No controller caused a collision in the final test.

![Method: energy model, car following, control rules, training and final test](docs/assets/fig1_methodology.png)

## Main results

Final test on 200 trips, Nissan Leaf energy model, three road-friction levels (0.9, 0.5 and 0.3). Savings are against the tuned ACC.

| Controller | Saving, ideal V2V | Saving, 10 s outages | Trips more than 0.5 m below the safety bound (ideal / outages) |
| --- | --- | --- | --- |
| Tuned cooperative adaptive cruise control | 0.51% | −1.07% | 0% / 34.5% |
| Model predictive control, tuned like the fuzzy follower | 3.07% | 0.17% | 0% / 1.5% |
| Model predictive control, tuned on drive cycles only | 3.60% | 1.26% | 5% / 29.5% |
| Deep reinforcement learning (PPO) | 3.12% | 1.74% | 6.5% / 5.5% |
| Neural network, six inputs | 5.12% | 2.51% | 0.5% / 0% |
| Neural network, three inputs | 5.23% | 2.20% | 1% / 0% |
| **Fuzzy follower (this work), 27 readable rules** | 4.52% | 2.21% | 1% / 1% |

![Energy saving per trip and safety on the final test](docs/assets/fig4_final.png)

The largest break of the safety bound by the fuzzy follower was 2.1 m, on one trip. The follower is simulated behind speed traces from real vehicles. It has not been tested on a real car.

## What is in this repository

| Folder | Content |
| --- | --- |
| `notebooks/` | Nine Google Colab notebooks, in running order |
| `code/` | Energy model, car-following simulator, fuzzy follower, neural networks, MPC, dynamic programming and PPO |
| `data/` | Drive cycles and trips from the Vehicle Energy Dataset, see [data/README.md](data/README.md) |
| `results/` | All result tables, per-trip runs, run logs and one report per phase |
| `figures/` | Plots made by the notebooks |
| `paper/` | Script and files for the six figures of the paper, and a script that prints the main table |
| `docs/` | Project web page |

| Notebook | What it does |
| --- | --- |
| `01_vehicle_energy_model` | Builds the EV energy model and checks it against NREL FASTSim |
| `02_calibration_per_vehicle` | Calibrates two Nissan Leaf cars on logged trips |
| `03_simulator_and_direction_test` | Builds the car-following simulator with road friction and V2V loss |
| `04_envelope_dp_and_mpc` | Adds the safety envelope, the dynamic-programming optimum and the preview MPC |
| `05_fuzzy_follower` | Trains the fuzzy rules |
| `06_robustness_and_large_test` | Repeats training with new seeds and tests 200 more trips |
| `07_retraining_nn_and_final_test` | Retrains on hard-braking trips, adds a neural network, runs the final test |
| `08_ppo_baseline` | Adds a deep reinforcement-learning baseline (PPO) |
| `09_fair_mpc_and_three_input_network` | Tunes the MPC like the fuzzy follower and tests a three-input network |

## Quick start

Clone the repository into a folder named `AEV_Q1`, because the notebooks look for that name:

```bash
git clone https://github.com/arshadmalikmu-max/fuzzy-cacc-ev-energy.git AEV_Q1
cd AEV_Q1
pip install -r requirements.txt
python paper/summary_table.py .     # prints the main results table
python paper/make_figures.py .      # redraws the six figures of the paper
```

**To rerun the notebooks on Google Colab:** copy `code/`, `data/`, `results/` and `figures/` into a folder named `AEV_Q1` in your Google Drive, open a notebook in Colab with a CPU runtime, and run the cells from top to bottom.

**To rerun them on your own computer:** start Jupyter in the folder that contains `AEV_Q1`.

Each notebook compares its numbers with a reference run and reports any difference. Notebook 05 trains the rules again. Notebooks 06 to 09 reuse finished trainings found in `results/`. To train again from the start, work in a copy without the result files of that phase. PPO training does not repeat exactly on another machine, so notebook 08 also tests the stored reference agents.

## Frequently asked questions

**What is an energy-efficient car-following controller?**
It decides how a car accelerates and brakes behind another car so that it keeps a safe gap and wastes little battery energy. Most of the saving comes from easing off early instead of braking late, because energy that goes through regenerative braking comes back with losses.

**How is this different from adaptive cruise control (ACC) and cooperative adaptive cruise control (CACC)?**
ACC uses only its own radar. CACC adds the lead car's present motion over V2V. This controller also uses the lead car's planned speed for the next 10 s, and it lets the gap move inside a safety envelope that depends on road friction.

**What happens when the V2V connection is lost?**
The rule input that carries the shared plan fades to zero and the same 27 rules go on as a radar-only follower. A safety filter becomes more careful as the plan runs out. With 10 s outages the controller still saved 2.21%, while the tuned CACC used 1.07% more energy than ACC.

**Is fuzzy control better than model predictive control (MPC) here?**
In this test, yes. The fuzzy follower saved 1.45 percentage points more than an equally tuned preview MPC with ideal V2V, and 2.03 points more under 10 s outages. The MPC had no trip more than 0.5 m below the safety bound with ideal V2V, so it was slightly safer there.

**Do neural networks save more energy than fuzzy rules?**
Slightly. A neural network with the same three inputs saved 0.71 points more with ideal V2V, and the same amount under 10 s outages. The fuzzy rules can be read one by one, the network cannot.

**Does road friction change EV energy use?**
Very little in this study. Savings changed by less than 0.3 points between dry road and snow. Friction matters for safety, because braking distances grow.

**Which dataset is used?**
Real trips from the public Vehicle Energy Dataset (VED), and the UDDS, HWFET, US06 and WLTC drive cycles.

## Authors and contributions

This is the joint work of a research group. Roles follow the CRediT taxonomy.

| Author | Affiliation | Contribution |
| --- | --- | --- |
| Muhammad Arshad ([ORCID](https://orcid.org/0009-0008-9617-2056)) | The University of Lahore, Pakistan | Conceptualization, methodology, investigation, validation, original draft |
| [Muhammad Ahmad Zia](https://www.ahmadzia.com/) ([research](https://www.ahmadzia.com/research/), [ORCID](https://orcid.org/0000-0002-3208-6246)) | The University of Lahore, Pakistan | Conceptualization, methodology, formal analysis, project administration, original draft |
| Atif Ikram ([ORCID](https://orcid.org/0000-0003-0784-0558)) | The University of Lahore, Pakistan, and Universiti Malaysia Terengganu, Malaysia | Methodology, software, investigation, data curation, review and editing |
| Muhammad Naeem | Mälardalen University, Sweden | Supervision, formal analysis, validation, resources, review and editing |
| Imran Riaz Hasrat | The University of Lahore, Pakistan | Software, data curation, visualization, project administration, review and editing |
| Mouiad Fadeil Alawneh | Ajloun National University, Jordan | Data curation, resources, visualization, review and editing |
| Moad Imad Alshalout | Zarqa University, Jordan | Software, investigation, visualization, review and editing |
| Asef Mohammad Ali Al Khateeb | Jerash University, Jordan | Formal analysis, validation, resources, review and editing |

## Citation

Please cite this repository with the **Cite this repository** button, which reads [CITATION.cff](CITATION.cff). The link to the paper will be added after publication.

## Licence

The code and result files are under the [MIT licence](LICENSE). The data keeps the licences of its sources, see [data/README.md](data/README.md).
