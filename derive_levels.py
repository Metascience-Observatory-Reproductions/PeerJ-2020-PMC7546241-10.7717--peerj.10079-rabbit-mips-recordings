"""Read the "level" under every cell of the eleven reproduced columns and write levels.csv.

For each column, published value - k * u (u = the column's MATLAB rand draws) is computed and
rounded to the fewest decimals (0 to 6) that leave every cell within 1e-13. That rounded number
is the cell's level. Consecutive cells with the same level are written as one run:
column, k, first_draw, first_sheet_row, last_sheet_row, level.

replay.py, replay.m and generate.m use levels.csv as the only input taken from the sheet; the
digits beyond the level's last decimal come from the generator alone.
"""
import csv

import numpy as np

STREAM = np.random.RandomState(5489).random_sample(5197)   # MATLAB rng('default'); rand

# column: (first draw, 0-based, scale k)
COLUMNS = {
    "Rabbit2": (576, 0.1), "Rabbit9": (864, 1.0), "Rabbit14": (1440, 0.2), "Rabbit17": (1728, 1.0),
    "Rabbit1": (3181, 1.0), "Rabbit7": (3469, 1.0), "Rabbit8": (3757, 1.0), "Rabbit10": (4045, 1.0),
    "Rabbit11": (4333, 1.0), "Rabbit13": (4621, 1.0), "Rabbit15": (4909, 0.2),
}

rows = list(csv.DictReader(open("rabbits_raw.csv")))
out = []
print(f"{'column':9} {'k':>4} {'draws':>10} {'decimals':>8} {'distinct levels':>15} {'runs':>5}")
for col, (start, k) in COLUMNS.items():
    v = np.array([float(r[col]) for r in rows])
    u = STREAM[start:start + 288]
    resid = v - k * u
    for dec in range(7):
        level = np.round(resid, dec)
        if np.all(np.abs(resid - level) <= 1e-13):
            break
    else:
        raise SystemExit(f"{col}: no level grid up to 6 decimals")
    i = 0
    nruns = 0
    while i < 288:
        j = i
        while j + 1 < 288 and level[j + 1] == level[i]:
            j += 1
        out.append([col, k, start + i, i + 2, j + 2, f"{level[i]:.{dec}f}"])
        nruns += 1
        i = j + 1
    print(f"{col:9} {k:>4} {start:>5}-{start + 287:<5} {dec:>8} {len(set(level)):>15} {nruns:>5}")

with open("levels.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["column", "k", "first_draw", "first_sheet_row", "last_sheet_row", "level"])
    w.writerows(out)
print(f"{len(out)} runs written to levels.csv")
