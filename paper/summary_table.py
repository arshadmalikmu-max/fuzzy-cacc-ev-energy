"""Print the main results table (final test, 200 trips, Leaf 455) from the saved result files.

Usage:  python paper/summary_table.py .      (from the root of this repository)
"""
import sys
from pathlib import Path
import pandas as pd

R = Path(sys.argv[1] if len(sys.argv) > 1 else '.') / 'results'
df = pd.concat([pd.read_csv(R / 'p6_final_stats.csv'), pd.read_csv(R / 'p7_final_stats.csv')], ignore_index=True)
names = {'CACC_tuned': 'CACC', 'MPC_retuned': 'Preview MPC', 'MPC_tuned_c': 'Cycle-tuned MPC', 'PPO': 'PPO',
         'NN': 'Neural network', 'NN3': 'Three-input network', 'FUZZY_v2': 'Fuzzy follower'}
print(f"{'Controller':<21}{'V2V':<10}{'Saving % (95% CI)':<24}{'Trips >0.5 m below bound %':<28}{'Collisions'}")
for key, name in names.items():
    for v2v in ('ideal', 'outage10'):
        for r in df[(df.ctrl == key) & (df.v2v == v2v)].itertuples():
            ci = f'{r.saving_455_mean:.2f} ({r.saving_455_ci_low:.2f} to {r.saving_455_ci_high:.2f})'
            print(f'{name:<21}{v2v:<10}{ci:<24}{r.trips_break_over_0p5m_pct:<28.1f}{r.collisions}')
