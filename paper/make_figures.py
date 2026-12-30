"""All six figures of the Energies paper (AEV fuzzy follower).

Usage:  python paper/make_figures.py .      (from the root of this repository)
The argument is the folder that holds code/, data/ and results/.
Writes vector PDF and 600 dpi PNG files into ./figures next to this script.
"""
import sys, json
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm
from matplotlib.patches import Patch

BASE = Path(sys.argv[1]); R = BASE / 'results'
OUT = Path(__file__).resolve().parent / 'figures'; OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(BASE / 'code'))
import aev_sim, aev_bench, aev_fuzzy, aev_model

plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['DejaVu Sans'], 'font.size': 8, 'axes.labelsize': 8, 'axes.titlesize': 8, 'legend.fontsize': 7,
                     'xtick.labelsize': 7, 'ytick.labelsize': 7, 'axes.spines.top': False, 'axes.spines.right': False,
                     'legend.frameon': False, 'pdf.fonttype': 42, 'savefig.bbox': 'tight'})
COL = {'CACC_tuned': '#8C8C8C', 'MPC_retuned': '#4C6A8C', 'MPC_tuned_c': '#86A0BC', 'PPO': '#8E6BAF', 'NN': '#2A8C82', 'FUZZY_v2': '#D55E00'}
def letter(ax, s): ax.text(-0.12, 1.02, s, transform=ax.transAxes, fontweight='bold', fontsize=9, va='bottom')
def save(fig, name):
    fig.savefig(OUT / f'{name}.pdf'); fig.savefig(OUT / f'{name}.png', dpi=600); plt.close(fig)

# ---------------- Figure 2: example trace on UDDS, friction 0.3, Leaf 455 ----------------
p = json.load(open(R / 'p1b_calibrated_vehicles.json'))['Leaf 455']['params']
sel = json.load(open(R / 'p6_selected.json'))
cyc = pd.read_csv(BASE / 'data/cycles/udds.csv', encoding='utf-8-sig')
mu, G, dt, FS = 0.3, 9.81, aev_sim.DT, aev_sim.FRONT_SHARE
t, vl = aev_sim.lead_trace(cyc.cycSecs.values.astype(float), cyc.cycMps.values.astype(float), mu)
Va, Aa, Da = aev_sim.follow(vl, mu, 'ACC', h=1.95, kp=1.6, kv=1.4)
Vf, Af, Df = aev_fuzzy.follow(vl, mu, np.array(sel['rules']), sel['scales'])
Vd, Ad, Dd = aev_bench.dp_optimum(vl, mu, p)[:3]
def cum_energy(v, a):
    m = p['mass_kg']; F = m*p['rot_factor']*a + m*G*p['Crr']*(v > 0.1) + 0.5*aev_model.air_density(20.0)*p['CdA_m2']*v**2
    Fr = np.where(F < 0, np.maximum(F, -mu*m*G*FS), 0.0)
    P = np.where(F >= 0, F*v/p['eta_drive'], 0.0) + np.maximum(Fr*v*p['eta_regen'], -p['regen_max_kW']*1000.0) + p['base_aux_W']
    return np.cumsum(P)*dt/3600
Ea, Ef, Ed = cum_energy(Va, Aa), cum_energy(Vf, Af), cum_energy(Vd, Ad)
n = len(Vd); w = t <= 700; wd = w[:n]
fig, axs = plt.subplots(3, 1, figsize=(5.1, 4.6), sharex=True, gridspec_kw=dict(height_ratios=[1.1, 1.0, 0.8], hspace=0.12))
ax = axs[0]
ax.plot(t[w], 3.6*vl[w], color='#9A9A9A', lw=1.6, label='Lead car')
ax.plot(t[w], 3.6*Va[w], color='#4C6A8C', lw=0.9, label='Tuned ACC')
ax.plot(t[w], 3.6*Vf[w], color='#D55E00', lw=1.0, label='Fuzzy follower')
ax.plot(t[:n][wd], 3.6*Vd[wd], color='#111111', lw=0.8, ls=(0, (3, 1.5)), label='DP optimum')
ax.set_ylabel('Speed (km/h)'); ax.legend(loc='upper left', ncol=4, bbox_to_anchor=(0, 1.18)); letter(ax, 'a')
ax = axs[1]
low = 3.0 + Vf + np.maximum(0, Vf**2 - vl**2)/(2*mu*G); up = 7.0 + 2.0*Vf
ax.fill_between(t[w], low[w], up[w], color='#D55E00', alpha=0.12, lw=0)
ax.plot(t[w], low[w], color='#6B6B6B', lw=0.6); ax.plot(t[w], up[w], color='#6B6B6B', lw=0.6, ls=':')
ax.plot(t[w], Da[w], color='#4C6A8C', lw=0.9); ax.plot(t[w], Df[w], color='#D55E00', lw=1.0)
ax.text(705, up[w][-1] + 2, 'upper', color='#6B6B6B', fontsize=7, va='center')
ax.text(705, low[w][-1] - 3, 'safety', color='#6B6B6B', fontsize=7, va='center')
ax.set_ylabel('Gap (m)'); letter(ax, 'b')
ax = axs[2]
ax.plot(t[w], (Ea - Ef)[w], color='#D55E00', lw=1.0)
ax.plot(t[:n][wd], (Ea[:n] - Ed)[wd], color='#111111', lw=0.8, ls=(0, (3, 1.5)))
ax.axhline(0, color='#BBBBBB', lw=0.6)
for y, c in [((Ea - Ef)[w][-1], '#D55E00'), ((Ea[:n] - Ed)[wd][-1], '#111111')]:
    ax.text(705, y, f'{y:.0f} Wh', color=c, fontsize=7, va='center')
ax.set_ylabel('Saved vs ACC (Wh)'); ax.set_xlabel('Time (s)'); letter(ax, 'c')
axs[2].set_xlim(0, 760)
save(fig, 'fig2_example')

# ---------------- Figure 3: share of DP headroom captured, 16 held-out Leaf trips ----------------
rm6 = pd.read_csv(R / 'p6_runs_main.csv'); rm4 = pd.read_csv(R / 'p4_runs_main.csv'); dp = pd.read_csv(R / 'p3_runs_dp.csv'); rm7 = pd.read_csv(R / 'p7_runs_new.csv')
def whkm(df, car, mu, ctrl, v2v):
    s = df[(df.set == 'trips') & (df.ctrl == ctrl) & (df.v2v == v2v) & (df.car == car) & (df.mu == mu)]
    g = s.groupby('trace')[['Wh', 'km']].mean(); return g.Wh.sum()/g.km.sum()
def captured(df, ctrl, v2v):
    out = []
    for car in ['Leaf 10', 'Leaf 455']:
        for m in [0.3, 0.5, 0.9]:
            a = whkm(rm6, car, m, 'ACC_tuned', 'ideal')
            s = dp[(dp.set == 'trips') & (dp.car == car) & (dp.mu == m)]; d = s.Wh.sum()/s.km.sum()
            out.append(100*(a - whkm(df, car, m, ctrl, v2v))/(a - d))
    return np.mean(out)
V3 = ['ideal', 'outage5', 'outage10']
H = {c: [captured(rm6, c, v) for v in V3] for c in ['CACC_tuned', 'FUZZY_v2', 'NN', 'PPO']}
H['MPC_tuned_c'] = [captured(rm4, 'MPC_tuned_c', v) for v in V3]; H['MPC_retuned'] = [captured(rm7, 'MPC_retuned', v) for v in V3]
print('headroom', {k: np.round(v, 1) for k, v in H.items()})
NAME = {'CACC_tuned': 'CACC', 'MPC_retuned': 'Preview MPC', 'MPC_tuned_c': 'Cycle-tuned MPC', 'PPO': 'PPO', 'NN': 'Neural network', 'FUZZY_v2': 'Fuzzy follower'}
MK = {'CACC_tuned': 'v', 'MPC_retuned': 's', 'MPC_tuned_c': 's', 'PPO': 'D', 'NN': '^', 'FUZZY_v2': 'o'}
NUDGE = {'NN': 3.5, 'FUZZY_v2': 0, 'PPO': -3.5, 'MPC_tuned_c': 0, 'MPC_retuned': 0, 'CACC_tuned': 0}
fig, ax = plt.subplots(figsize=(5.1, 2.7))
for c in ['FUZZY_v2', 'NN', 'MPC_retuned', 'MPC_tuned_c', 'PPO', 'CACC_tuned']:
    ax.plot(range(3), H[c], color=COL[c], marker=MK[c], ms=4.5, lw=1.6 if c == 'FUZZY_v2' else 1.0, ls=(0, (3, 1.5)) if c == 'MPC_tuned_c' else '-', mfc='white' if c == 'MPC_tuned_c' else COL[c])
    ax.text(2.08, H[c][-1] + NUDGE[c], f'{NAME[c]}  {H[c][-1]:.1f}'.replace('-13', '\u221213'), color={'CACC_tuned': '#6B6B6B', 'MPC_tuned_c': '#5B7896'}.get(c, COL[c]), fontsize=7, va='center')
ax.axhline(0, color='#BBBBBB', lw=0.7, zorder=1)
ax.set_xticks(range(3), ['Ideal V2V', '5 s outages', '10 s outages']); ax.set_xlim(-0.15, 3.05); ax.set_ylim(-20, 72)
ax.set_ylabel('Share of DP headroom captured (%)')
ax.text(0.02, 0.97, '\u2191 higher = better', transform=ax.transAxes, color='#6B6B6B', fontsize=7, va='top')
save(fig, 'fig3_headroom')

# ---------------- Figure 4: final test on 200 trips from unseen vehicles, Leaf 455 ----------------
rf = pd.concat([pd.read_csv(R / 'p6_runs_final.csv'), pd.read_csv(R / 'p7_runs_new.csv').query("set == 'final'")], ignore_index=True); car = 'Leaf 455'; s = rf[rf.car == car]
acc = s[(s.ctrl == 'ACC_tuned') & (s.v2v == 'ideal')].groupby(['trace', 'mu']).Wh.mean().groupby('trace').sum()
def saving(c, v):
    e = s[(s.ctrl == c) & (s.v2v == v)].groupby(['trace', 'mu']).Wh.mean().groupby('trace').sum()
    return (100*(acc - e)/acc).dropna().values
def breaks(c, v):
    b = s[(s.ctrl == c) & (s.v2v == v)].groupby('trace').low_break_m.max(); return 100*(b > 0.5).mean()
order = ['CACC_tuned', 'MPC_tuned_c', 'MPC_retuned', 'PPO', 'FUZZY_v2', 'NN']
LAB = ['CACC', 'Cycle-tuned\nMPC', 'Preview\nMPC', 'PPO', 'Fuzzy\nfollower', 'Neural\nnetwork']
fig, (a1, a2) = plt.subplots(2, 1, figsize=(5.1, 4.4), gridspec_kw=dict(height_ratios=[1.35, 1], hspace=0.45))
data, pos, sty = [], [], []
for i, c in enumerate(order):
    for j, v in enumerate(['ideal', 'outage10']):
        data.append(saving(c, v)); pos.append(i + (-0.18 if j == 0 else 0.18)); sty.append((COL[c], j))
bp = a1.boxplot(data, positions=pos, widths=0.3, patch_artist=True, flierprops=dict(marker='.', ms=2, mec='#888888', mfc='#888888'),
                medianprops=dict(color='black', lw=0.9), whiskerprops=dict(lw=0.7), capprops=dict(lw=0.7))
for patch, (cc, j) in zip(bp['boxes'], sty):
    patch.set_edgecolor(cc); patch.set_facecolor(cc if j == 0 else 'white'); patch.set_linewidth(0.9)
    if j == 1: patch.set_hatch('////')
a1.axhline(0, color='#BBBBBB', lw=0.7, zorder=0); a1.set_xticks(range(6), LAB); a1.set_ylim(-3.8, 12)
a1.set_ylabel('Saving vs tuned ACC (%)')
a1.legend(handles=[Patch(facecolor='#777777', edgecolor='#777777', label='Ideal V2V'),
                   Patch(facecolor='white', edgecolor='#777777', hatch='////', label='10 s outages')], loc='upper left', ncol=2, bbox_to_anchor=(0, 1.13))
a1.text(0.98, 0.97, '\u2191 higher = better', transform=a1.transAxes, color='#6B6B6B', fontsize=7, va='top', ha='right'); letter(a1, 'a')
for i, c in enumerate(order):
    for j, v in enumerate(['ideal', 'outage10']):
        y = breaks(c, v); x = i + (-0.18 if j == 0 else 0.18)
        a2.bar(x, y, 0.36, color=COL[c] if j == 0 else 'white', edgecolor=COL[c], hatch=None if j == 0 else '////', lw=0.8)
        a2.text(x, y + 0.8, f'{y:.1f}', ha='center', va='bottom', fontsize=7)
a2.set_xticks(range(6), LAB); a2.set_ylim(0, 42); a2.set_ylabel('Trips > 0.5 m below\nsafety bound (%)')
a2.text(0.98, 0.97, '\u2193 lower = better', transform=a2.transAxes, color='#6B6B6B', fontsize=7, va='top', ha='right'); letter(a2, 'b')
save(fig, 'fig4_final')

# ---------------- Figure 6: the 27 rules of the chosen fuzzy follower ----------------
ru = pd.read_csv(R / 'p6_fuzzy_v2_rules.csv')
gaps = ['near safety bound', 'middle', 'near upper bound']; spd = ['lead slower', 'same speed', 'lead faster']
trends = ['lead will slow', 'lead holds', 'lead will speed up']
fig, axs = plt.subplots(1, 3, figsize=(5.1, 2.2), sharey=True, gridspec_kw=dict(wspace=0.08))
norm = TwoSlopeNorm(vmin=-3.0, vcenter=0.0, vmax=2.5)
for ax, tr in zip(axs, trends):
    M = np.array([[ru[(ru.gap == g) & (ru.speed_difference == sp) & (ru.trend == tr)].acceleration_m_s2.iloc[0] for sp in spd] for g in gaps])
    im = ax.imshow(M, cmap='RdBu_r', norm=norm, aspect='auto')
    for i in range(3):
        for j in range(3):
            ax.text(j, i, f'{M[i, j]:.1f}', ha='center', va='center', fontsize=7, color='white' if abs(M[i, j]) > 1.5 else 'black')
    ax.set_xticks(range(3), ['Slower', 'Same', 'Faster']); ax.set_title(tr[0].upper() + tr[1:], loc='left')
    ax.tick_params(length=0); [sp_.set_visible(False) for sp_ in ax.spines.values()]
axs[0].set_yticks(range(3), ['Near safety\nbound', 'Middle', 'Near upper\nbound'])
axs[1].set_xlabel('Lead speed relative to own speed')
cb = fig.colorbar(im, ax=axs, fraction=0.035, pad=0.02, ticks=[-3, -2, -1, 0, 1, 2]); cb.set_label('Command (m/s$^2$)'); cb.outline.set_visible(False)
save(fig, 'fig6_rules')

# ---------------- Figure 1, methodology: a flow of the study's steps, drawn in millimetres at the printed width ----------------
from matplotlib.patches import Rectangle, FancyArrowPatch, FancyBboxPatch, Circle, Polygon
GREY, ORANGE, BLUE, TEAL, PURPLE, DARK = '#6B6B6B', '#D55E00', '#4C6A8C', '#2A8C82', '#8E6BAF', '#333333'
def car_top(ax, front_x, y, color, length=4.45, width=1.8, z=5):
    """Car seen from above, to scale in x; front bumper at front_x, driving to the right."""
    r = 0.2*width; ax.add_patch(FancyBboxPatch((front_x - length + r, y - width/2 + r), length - 2*r, width - 2*r, boxstyle=f'round,pad={r}',
                                fc=color, ec='none', zorder=z))
    ax.add_patch(Rectangle((front_x - 0.38*length, y - 0.36*width), 0.13*length, 0.72*width, fc='white', ec='none', alpha=0.85, zorder=z+1))
    ax.add_patch(Rectangle((front_x - 0.87*length, y - 0.33*width), 0.08*length, 0.66*width, fc='white', ec='none', alpha=0.6, zorder=z+1))

trip_sets = json.load(open(BASE / 'data/VED/p5_trip_sets.json')); vs = trip_sets['vehicles']
W_, H_ = 180.0, 98.0
fig = plt.figure(figsize=(W_/25.4, H_/25.4)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W_); ax.set_ylim(0, H_); ax.axis('off')
def step(x, y, n, s):
    ax.add_patch(Circle((x + 2.1, y), 2.1, fc=DARK, ec='none', zorder=6)); ax.text(x + 2.1, y - 0.08, n, color='white', fontsize=8, fontweight='bold', ha='center', va='center', zorder=7)
    ax.text(x + 5.6, y, s, fontsize=8, fontweight='bold', va='center', color=DARK)
def note(x, y, s, color=GREY, ha='center', va='center', **k): return ax.text(x, y, s, fontsize=7, color=color, ha=ha, va=va, linespacing=1.15, **k)
def flow(pts, color=DARK, lw=1.3, ls='-'):
    """Polyline with rounded look and an arrow head on the last piece."""
    pts = np.array(pts, float)
    if len(pts) > 2: ax.plot(pts[:-1, 0], pts[:-1, 1], color=color, lw=lw, ls=ls, solid_capstyle='round', solid_joinstyle='round', zorder=3)
    ax.add_patch(FancyArrowPatch(pts[-2], pts[-1], arrowstyle='-|>', mutation_scale=9, lw=lw, color=color, ls=ls, shrinkA=0, shrinkB=0, zorder=3))
def tiles(x, y, s, color, on=True, gap=0.18):
    """A 3 x 3 tile, one layer of the rule base."""
    for i in range(3):
        for j in range(3): ax.add_patch(Rectangle((x + i*s, y + j*s), s*(1 - gap), s*(1 - gap), fc=color if on else 'white', ec=color, lw=0.7, zorder=5))
def dots(x, y, n, rows, color, d=1.32):
    i = np.arange(n); ax.scatter(x + (i // rows)*d, y - (i % rows)*d, s=2.6, color=color, lw=0, zorder=5); return x + ((n - 1) // rows)*d

# 1 energy model
step(2, 94, '1', 'Calibrate the energy model')
car_top(ax, 14.5, 84.5, BLUE, 9.5, 4.0); car_top(ax, 26.5, 84.5, ORANGE, 9.5, 4.0); note(15.8, 79.2, '2 Nissan Leaf cars'); flow([(30, 84.5), (55, 84.5)]); note(42, 87.2, '292 logged trips')
ax.add_patch(FancyBboxPatch((58.6, 82.1), 13.0, 4.8, boxstyle='round,pad=0.6', fc='white', ec=DARK, lw=1.2, zorder=4)); ax.add_patch(Rectangle((72.5, 83.3), 1.2, 2.4, fc=DARK, ec='none', zorder=4))
for i in range(4): ax.add_patch(Rectangle((58.9 + 3.2*i, 82.4), 2.6, 4.2, fc=TEAL if i < 3 else '#DDE9E7', ec='none', zorder=5))
note(66, 79.2, 'battery energy model')
flow([(75.5, 84.5), (173.5, 84.5), (173.5, 32.8)]); note(124, 87.2, 'energy used by every follower')

# 2 follow
step(2, 73, '2', 'Follow the lead car')
yr = 58.5; ax.add_patch(Rectangle((2, yr - 4.2), 76, 8.4, fc='#EDEDED', ec='none', zorder=0))
for q in (-4.2, 4.2): ax.plot([2, 78], [yr + q]*2, color='#BDBDBD', lw=0.8, zorder=1)
ax.add_patch(Rectangle((14, yr - 4.2), 27, 8.4, fc=ORANGE, alpha=0.17, ec='none', zorder=1))
car_top(ax, 76, yr, GREY, 10.5, 4.4); car_top(ax, 29.5, yr, ORANGE, 10.5, 4.4)
ax.plot([41, 41], [yr - 4.2, yr + 4.2], color=DARK, lw=1.2, zorder=2); ax.plot([14, 14], [yr - 4.2, yr + 4.2], color=DARK, lw=1.0, ls=':', zorder=2)
note(41, yr - 6.3, 'safety bound'); note(14, yr - 6.3, 'upper bound'); note(70.7, yr - 6.3, 'lead car')
ax.annotate('', (65.3, yr), (29.8, yr), arrowprops=dict(arrowstyle='<->', lw=0.9, color=DARK, shrinkA=0, shrinkB=0)); note(53, yr + 1.8, 'gap', DARK)
ax.add_patch(FancyArrowPatch((69.5, yr + 3.2), (26.5, yr + 3.2), connectionstyle='arc3,rad=0.20', arrowstyle='-|>', mutation_scale=9, lw=1.3, color=TEAL, ls=(0, (4, 2)), zorder=6))
note(48, yr + 9.9, '10 s speed plan over V2V', TEAL)

# 3 decide
step(88, 73, '3', 'Decide the acceleration')
flow([(79.5, yr), (86.5, yr)])
for k, (yy, s) in enumerate([(yr + 6.2, 'gap'), (yr, 'speed\ndifference'), (yr - 6.2, 'plan trend')]):
    ax.add_patch(Circle((89.6, yy), 1.5, fc=[ORANGE, GREY, TEAL][k], ec='none', zorder=5)); note(92.3, yy, s, DARK, ha='left')
    flow([(106.5, yy), (113.2, yr + (yy - yr)*0.45)], lw=0.9)
for q in (2, 1, 0): tiles(115 + 1.5*q, yr - 5.2 + 1.5*q, 3.0, ['#D55E00', '#E58B48', '#F2BE97'][q])
note(121, yr - 8.0, '27 rules', DARK); flow([(128.8, yr), (138.5, yr)])
sh = np.array([(0, 5.2), (4.3, 3.7), (4.3, -0.4), (2.6, -3.6), (0, -5.4), (-2.6, -3.6), (-4.3, -0.4), (-4.3, 3.7)]); ax.add_patch(Polygon(sh + [144, yr], closed=True, fc='white', ec=DARK, lw=1.4, zorder=5, joinstyle='round'))
ax.plot([142.0, 143.5, 146.3], [yr + 0.1, yr - 1.7, yr + 2.0], color=TEAL, lw=1.8, zorder=6, solid_capstyle='round', solid_joinstyle='round'); note(144, yr - 8.0, 'safety filter', DARK)
flow([(149.5, yr), (157.5, yr), (157.5, 45.2), (24.5, 45.2), (24.5, yr - 4.6)]); note(70, 47.0, 'acceleration command, ten times a second')

# 4 train and select
step(2, 38.5, '4', 'Train and choose the rules'); note(2.4, 33.6, f"{sum(vs.values())} other cars, split by car", ha='left')
y1, y2, y3 = 29.6, 19.6, 9.6
x1 = dots(3.2, y1, vs['train'], 5, BLUE); x2 = dots(3.2, y2, vs['select'], 5, PURPLE); x3 = dots(3.2, y3, vs['final'], 7, DARK)
note(24.8, y1 - 2.6, f"{vs['train']} for training", BLUE, ha='left'); note(24.8, y2 - 2.6, f"{vs['select']} for selection", PURPLE, ha='left')
for i in range(4): tiles(72 + 9.5*i, y1 - 5.6, 2.1, ORANGE, on=(i == 3))
flow([(45, y1 - 2.6), (69.5, y1 - 2.6)], BLUE); note(57.3, y1 + 0.2, 'evolution strategy', BLUE)
note(89.2, y1 + 2.5, '4 candidate rule sets', DARK)
flow([(47, y2 - 2.6), (103.4, y2 - 2.6), (103.4, y1 - 6.6)], PURPLE); note(76, y2 - 5.0, 'highest saving among the safe ones', PURPLE)
ax.add_patch(Rectangle((119.4, 44.4), 3.2, 1.6, fc='white', ec='none', zorder=3.5))      # gap in the command line where the two lines cross
flow([(107.9, y1 - 2.6), (121, y1 - 2.6), (121, yr - 10.4)], ORANGE)
ax.plot([121, 121], [43.5, 46.8], color=ORANGE, lw=1.3, zorder=4)

# 5 test
step(128, 38.5, '5', 'Test on unseen cars')
flow([(x3 + 2, y3 - 4.0), (127, y3 - 4.0), (127, 18.3), (132.6, 18.3)]); note(84, y3 - 1.7, f"{vs['final']} for the final test, 200 trips", DARK)
gx, gy, g = 140.0, 9.6, 6.0
for i, (lk, tl) in enumerate([('ideal', 1.0), ('5 s', 0.7), ('10 s', 0.5)]):
    note(gx + g*i + g*0.45, gy + 3*g + 1.2, lk)
    for j, (rc, rn) in enumerate([('#DCE7EF', 'snow'), ('#A9BED0', 'wet'), ('#7C7C7C', 'dry')]):
        ax.add_patch(Rectangle((gx + g*i, gy + g*j), g*0.9, g*0.9, fc=rc, ec='none', zorder=4)); car_top(ax, gx + g*i + 4.4, gy + g*j + g*0.45, ORANGE, 3.4, 1.7)
        if i == 0: note(gx - 1.0, gy + g*j + g*0.45, rn, ha='right')
note(gx + 1.5*g, gy + 3*g + 4.4, 'V2V outages', TEAL); note(gx + 1.5*g - 2, gy - 2.6, 'against ACC, CACC, MPC,\nneural network, PPO and DP', DARK, va='top')
flow([(159.6, 18.3), (164.2, 18.3)])
for yy, s in [(28.6, 'energy\nsaving'), (18.3, 'safety\nbreaks'), (8.4, 'time to\ncollision')]: note(172.6, yy, s, DARK)
save(fig, 'fig1_methodology')

# ---------------- Figure 5, simulation: a V2V outage while the lead car brakes to a stop on snow ----------------
rf_ = rf; mu_ = 0.3; rules, scales = np.array(sel['rules']), sel['scales']
q_ = rf_[(rf_.v2v == 'outage10') & (rf_.seed == 0) & (rf_.mu == mu_) & (rf_.car == 'Leaf 455')].pivot(index='trace', columns='ctrl', values='low_break_m')
bad = q_[q_.MPC_tuned_c > 0.5].sort_values('MPC_tuned_c'); trip = bad.index[len(bad)//2]     # rule: the median MPC break
mpc_set = json.load(open(R / 'p4_mpc_tuned.json'))['settings']; new_set = dict(json.load(open(R / 'p7_mpc_selected.json'))['settings']); h_fb = new_set.pop('fallback_h')
CAUT = dict(unc_gap=aev_fuzzy.UNC_GAP_S, margin=aev_fuzzy.FILTER_MARGIN, gamma=aev_fuzzy.GAMMA)
v1 = np.array(trip_sets['traces']['final'][trip], float); ts_, vL = aev_sim.lead_trace(np.arange(len(v1), dtype=float), v1, mu_)
lost = aev_bench.burst_loss(len(vL), 0.5, 10.0, 0)
runs = {'CACC': aev_bench.cacc_follow(vL, mu_, lost, 0.3, h=1.95, kp=0.4, kv=0.35, kff=0.6),
        'Cycle-tuned MPC': aev_bench.mpc_follow(vL, mu_, 10, delay_s=0.3, lost=lost, fallback=dict(h=1.5, kp=0.2, kv=0.7), caution=CAUT, **mpc_set)[:3],
        'Preview MPC': aev_bench.mpc_follow(vL, mu_, 10, delay_s=0.3, lost=lost, fallback=dict(h=h_fb, kp=0.2, kv=0.7), caution=CAUT, **new_set)[:3],
        'Fuzzy follower': aev_fuzzy.follow(vL, mu_, rules, scales, lost=lost, delay_s=0.3)}
CC = {'CACC': '#7A7A7A', 'Cycle-tuned MPC': '#6F8DAD', 'Preview MPC': '#2F4A6B', 'Fuzzy follower': ORANGE}; LS = {'CACC': (0, (4, 1.5)), 'Cycle-tuned MPC': (0, (3, 1)), 'Preview MPC': '-', 'Fuzzy follower': '-'}
low = {k: aev_bench.gap_low(r_[0], vL, mu_) for k, r_ in runs.items()}
for k, c in [('CACC', 'CACC_tuned'), ('Cycle-tuned MPC', 'MPC_tuned_c'), ('Preview MPC', 'MPC_retuned'), ('Fuzzy follower', 'FUZZY_v2')]:
    assert abs(max(0, (low[k] - runs[k][2]).max()) - q_.loc[trip, c]) < 1e-3                  # same run as in the final test
ed = np.flatnonzero(np.diff(lost.astype(int))); i0 = int(np.argmax(low['Cycle-tuned MPC'] - runs['Cycle-tuned MPC'][2]))
t_out = ts_[ed[ed < i0][-1] + 1]; snaps = [t_out - 3, t_out + 7, ts_[i0], t_out + 22]
print('trip', trip, 'of', len(bad), '| outage from', t_out, '| worst MPC moment', ts_[i0], '| snapshots', np.round(snaps, 1))
fig = plt.figure(figsize=(7.1, 5.5)); L0, RW = 0.125, 0.865
gs = fig.add_gridspec(4, 4, left=L0, right=L0 + RW, top=0.925, bottom=0.555, hspace=0.12, wspace=0.05)
for i, (k, (V, A, D)) in enumerate(runs.items()):
    for j, tq in enumerate(snaps):
        a = fig.add_subplot(gs[i, j]); n0 = int(round(tq/dt)); d_, l_ = D[n0], low[k][n0]
        a.set_xlim(-39, 6); a.set_ylim(-2.6, 2.6); a.set_xticks([]); a.set_yticks([]); a.set_facecolor('#F1F1F1'); [s_.set_visible(False) for s_ in a.spines.values()]
        broke = d_ < l_ - 0.5
        a.add_patch(Rectangle((-l_, -2.6), l_, 5.2, fc='#B03A2E' if broke else '#9FC5B8', alpha=0.45, ec='none'))
        car_top(a, 4.45, 0, '#444444', width=1.05); car_top(a, -d_, 0, CC[k], width=1.05)
        a.text(-38, 1.5, f'{3.6*V[n0]:.0f} km/h', fontsize=7, va='center', ha='left')
        if i == 0: a.set_title(f'{tq - t_out:+.0f} s'.replace('-', '\u2212'), fontsize=8, pad=3)
        if j == 0: a.text(-0.04, 0.5, k.replace(' ', '\n'), transform=a.transAxes, fontsize=8, color=CC[k] if k != 'CACC' else GREY, ha='right', va='center')
fig.text(0.008, 0.965, 'a', fontweight='bold', fontsize=9, va='center')
fig.text(L0 + RW/2, 0.985, 'Time since the V2V link dropped', fontsize=8, ha='center', va='center')
fig.text(L0, 0.525, 'Shaded: safety bound at that moment, red where the gap is more than 0.5 m below it', fontsize=7, color=GREY, va='center')
rel = ts_ - t_out; w_ = (rel >= -20) & (rel <= 30)
b1 = fig.add_axes([L0, 0.30, 0.755, 0.175]); b2 = fig.add_axes([L0, 0.075, 0.755, 0.185])
for a in (b1, b2):
    for e0, e1 in zip(*[np.flatnonzero(np.diff(np.concatenate([[0], lost.astype(int), [0]])))[s::2] for s in (0, 1)]):
        x0, x1 = rel[e0], rel[min(e1, len(rel) - 1)]
        if x1 > -20 and x0 < 30: a.axvspan(max(x0, -20), min(x1, 30), color='#EFE6D2', lw=0, zorder=0)
    a.set_xlim(-20, 30); a.margins(y=0.06)
    for tq in snaps: a.axvline(tq - t_out, color='#AAAAAA', lw=0.5, ls=':', zorder=1)
b1.plot(rel[w_], 3.6*vL[w_], color='#444444', lw=1.6)
for k, (V, A, D) in runs.items():
    b1.plot(rel[w_], 3.6*V[w_], color=CC[k], lw=1.0, ls=LS[k]); b2.plot(rel[w_], (D - low[k])[w_], color=CC[k], lw=1.3, ls=LS[k])
b1.set_ylabel('Speed (km/h)'); b1.set_xticklabels([]); b1.text(16, 22, 'lead car', fontsize=7, color='#444444'); b1.annotate('', (13.4, 21), (15.8, 23.5), arrowprops=dict(arrowstyle='-', lw=0.6, color='#444444'))
b1.text(0.6, 4, 'V2V link down', fontsize=7, color='#7A6536', va='center')
b2.axhline(0, color='black', lw=0.8); m = runs['Cycle-tuned MPC'][2] - low['Cycle-tuned MPC']
b2.fill_between(rel[w_], m[w_], 0, where=m[w_] < 0, color='#B03A2E', alpha=0.6, lw=0)
b2.annotate(f'Cycle-tuned MPC, {m[i0]:.1f} m'.replace(' -', ' \u2212'), (rel[i0], m[i0]), (rel[i0] - 3.4, m[i0] - 0.6), fontsize=7, color='#B03A2E', ha='right', va='center', arrowprops=dict(arrowstyle='-', lw=0.6, color='#B03A2E'))
b2.set_ylim(-3.4, 17.5); b2.set_ylabel('Gap above\nsafety bound (m)'); b2.set_xlabel('Time since the V2V link dropped (s)')
end = {k: (runs[k][2] - low[k])[w_][-1] for k in runs}
for k, yy in [('Fuzzy follower', end['Fuzzy follower'] + 2.5), ('Preview MPC', end['Preview MPC'] - 0.1), ('CACC', end['CACC'] - 0.7)]:
    b2.text(30.6, yy, k, fontsize=7, color=CC[k] if k != 'CACC' else GREY, va='center')
fig.text(0.008, 0.475, 'b', fontweight='bold', fontsize=9, va='center'); fig.text(0.008, 0.262, 'c', fontweight='bold', fontsize=9, va='center')
save(fig, 'fig5_outage')

print('Figures written to', OUT)
