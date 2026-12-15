"""Consistency checks on Rabbits_Raw.xlsx (Data S1) that need no claim about how the values were made.

Run after replay.py and make_overlays.py (reads compare.csv and figure_comparison.csv).
"""
import csv
import json

import numpy as np
from scipy import stats

raw = list(csv.DictReader(open("rabbits_raw.csv")))
names = [f"Rabbit{i}" for i in range(1, 18)]
V = np.array([[float(r[n]) for n in names] for r in raw])
U = np.random.RandomState(5489).random_sample(5197)        # MATLAB rng('default'); rand
START = {"Rabbit2": 576, "Rabbit9": 864, "Rabbit14": 1440, "Rabbit17": 1728, "Rabbit1": 3181,
         "Rabbit7": 3469, "Rabbit8": 3757, "Rabbit10": 4045, "Rabbit11": 4333, "Rabbit13": 4621,
         "Rabbit15": 4909}
K = {"Rabbit2": 0.1, "Rabbit14": 0.2, "Rabbit15": 0.2}
others = [n for n in names if n not in START]
levels = list(csv.DictReader(open("levels.csv")))


def on_grid(v, u, k, dec):
    r = v - k * u
    return np.abs(r - np.round(r, dec)) <= 1e-13


print("1. Value minus k * rand lands on a short-decimal grid in every cell of the 11 columns, and")
print("   in at most one cell of the other 6 columns at any stream position.")
for n, s in START.items():
    dec = max(len(l["level"].split(".")[1].rstrip("0")) if "." in l["level"] else 0
              for l in levels if l["column"] == n)
    hit = on_grid(V[:, names.index(n)], U[s:s + 288], K.get(n, 1.0), dec).sum()
    p = 2e-13 * 10 ** dec
    print(f"   {n:9} draws {s}-{s + 287}: {hit} of 288 cells within 1e-13 of a {dec}-decimal level "
          f"(chance per cell for an unrelated number: {p:.0e})")
for n in others:
    v = V[:, names.index(n)]
    best = (0, 0, 0)
    for s in range(0, 5197 - 287):
        for k in (1.0, 0.2, 0.1):
            c = int(on_grid(v, U[s:s + 288], k, 6).sum())
            if c > best[0]:
                best = (c, s, k)
    print(f"   {n:9} best over all {5197 - 287} positions and k = 1, 0.2, 0.1: {best[0]} of 288 cells "
          f"on a 6-decimal grid")

print("\n2. Stream layout. The first draws of the 11 columns, as multiples of 288:")
for n, s in sorted(START.items(), key=lambda x: x[1]):
    print(f"   {n:9} {s:5} = 288 x {s // 288} + {s % 288}")
used = sorted(START.values())
print("   288-draw blocks with no column found: starting at 0, 288, 1152 (first group) and")
print("   2029, 2317, 2605, 2893 (second group, after 13 single draws at 2016-2028).")

print("\n3. Last digits. The sheet stores 15 significant digits.")
tot_plain = tot_256 = 0
for n, s in START.items():
    v = V[:, names.index(n)]
    k = K.get(n, 1.0)
    lev = np.full(288, np.nan)
    for l in levels:
        if l["column"] == n:
            lev[int(l["first_sheet_row"]) - 2:int(l["last_sheet_row"]) - 1] = float(l["level"])
    u = U[s:s + 288]
    plain = sum(float(f"{x:.15g}") == y for x, y in zip(lev + k * u, v))
    shifted = sum(float(f"{x:.15g}") == y for x, y in zip(((k * u + 256) - 256) + lev, v))
    tot_plain += plain
    tot_256 += max(plain, shifted)
    print(f"   {n:9} identical at 15 digits: level + k*u {plain:3} of 288; "
          f"level + ((k*u + 256) - 256) {shifted:3} of 288; largest |diff| "
          f"{np.abs(lev + k * u - v).max():.1e}")
print(f"   all cells within 1e-13 (replay.py); identical at 15 digits: {tot_plain} of 3168 with the plain "
      f"formula, {tot_256} taking the better of the two per column")

print("\n4. The levels (levels.csv): step-shaped series on which the noise sits.")
for n in START:
    ls = [l for l in levels if l["column"] == n]
    vals = [float(l["level"]) for l in ls]
    print(f"   {n:9} {len(set(vals)):3} distinct levels in {len(ls):3} runs; first {vals[0]:g}, last {vals[-1]:g}; "
          f"noise k = {K.get(n, 1.0):g}")

lv2 = np.full(288, np.nan)
for l in levels:
    if l["column"] == "Rabbit2":
        lv2[int(l["first_sheet_row"]) - 2:int(l["last_sheet_row"]) - 1] = float(l["level"])
i = np.arange(1, 287, 2)
print(f"   Rabbit2: at the odd sheet rows 3-287 the level is the mean of the two neighbouring levels in "
      f"{int(np.sum(np.abs(lv2[i] - (lv2[i - 1] + lv2[i + 1]) / 2) < 1e-9))} of {len(i)} rows")

print("\n5. The paper's statistics, recomputed from the sheet (change from the first sample;")
print("   rabbits 1-14 experimental, 15-17 control; hour h = sample 12h, sheet row 12h + 1).")
D = V - V[0]
E, C = D[:, :14], D[:, 14:]
print(f"   24 h, experimental: sheet {E[-1].mean():.2f} +/- {E[-1].std(ddof=1):.2f}; paper \"15.66 +/- 2.41\"")
print(f"   24 h, control:      sheet {C[-1].mean():.2f} +/- {C[-1].std(ddof=1):.2f}; paper \"0.78 +/- 0.47\"")
print(f"   24 h change per experimental rabbit, sheet: {', '.join(f'{x:.1f}' for x in E[-1])}")
paper = {1: (4.39, 5.83, 12.34), 6: (4.29, 6.26, 13.19), 12: (3.78, 7.32, 15.23),
         18: (3.15, 8.81, 17.95), 24: (2.75, 10.00, 19.93)}
print("   Table 2       paper: F     t   t(unequal)   sheet: F     t   t(unequal)")
for h, (f, t1, t2) in paper.items():
    i = 12 * h - 1
    lev_ = stats.levene(E[i], C[i], center="mean").statistic
    a = stats.ttest_ind(E[i], C[i]).statistic
    b = stats.ttest_ind(E[i], C[i], equal_var=False).statistic
    print(f"   {h:2} h        {f:9.2f} {t1:5.2f} {t2:8.2f}          {lev_:8.2f} {a:5.2f} {b:8.2f}")

print("\n6. Figures (make_overlays.py; figure_comparison.csv and figure_12b_hourly.csv).")
for r in csv.DictReader(open("figure_comparison.csv")):
    print(f"   {r['panel']:9} {r['plotted']}: {r['n_agree']} of {r['n_plotted']} agree with {r['file_values']} "
          f"({r['tolerance']})")
hb = list(csv.DictReader(open("figure_12b_hourly.csv")))
print(f"   Fig. 12B at 24 h: experimental marker read at {hb[-1]['fig12b_experimental_mean_read']}, "
      f"sheet mean {hb[-1]['sheet_experimental_mean']}; control marker {hb[-1]['fig12b_control_mean_read']}, "
      f"sheet {hb[-1]['sheet_control_mean']}")
ratio = [float(r["sheet_experimental_mean"]) / float(r["fig12b_experimental_mean_read"]) for r in hb]
print(f"   sheet / plotted experimental mean, hours 1-24: {min(ratio):.2f} to {max(ratio):.2f}")

print("\n7. The six columns no generator reproduces.")
for n in others:
    v = V[:, names.index(n)]
    sig = int(np.median([len(r[n].lstrip("-").replace(".", "").lstrip("0")) for r in raw]))
    print(f"   {n:9} typically {sig} significant digits; first {v[0]:.4f}, last {v[-1]:.4f}")
v5 = V[:, names.index("Rabbit5")]
print(f"   Rabbit5: {int(np.sum(np.abs(v5 * 23 - np.round(v5 * 23)) < 1e-9))} of 288 values are whole multiples of 1/23")
scr = json.load(open("screen/rabbits_unmatched_screen.json"))
print(f"   rngdetect screen of these six columns (screen/): {len(scr['hits'])} hits over "
      f"{scr['n_sequences']} columns, {len(scr['provenance']['index']['stream_specs'])} generator streams")

print("\n8. The screen's 454 cells (replay kit) are all inside the 3,168 reproduced cells.")
cmp_ = {(r["column"], int(r["sheet_row"])): r for r in csv.DictReader(open("compare.csv"))}
kit = list(csv.DictReader(open("rngdetect_replay_kit/published_values.csv"))) if \
    __import__("os").path.exists("rngdetect_replay_kit/published_values.csv") else []
if kit:
    import re
    inside = 0
    for r in kit:
        cell = re.search(r"\] ([A-Z]+)(\d+)", r["location"])
        col = names[ord(cell.group(1)) - 65]
        inside += (col, int(cell.group(2))) in cmp_
    print(f"   {inside} of {len(kit)} kit cells are in compare.csv")
else:
    print("   (rngdetect_replay_kit/ not present yet)")
