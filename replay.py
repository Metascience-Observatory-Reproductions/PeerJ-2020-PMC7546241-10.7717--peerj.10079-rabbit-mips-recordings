"""Regenerate the eleven reproduced columns of Rabbits_Raw.xlsx (Data S1) and compare every cell.

The stream is MATLAB's default generator (Mersenne Twister, seed 5489), whose rand() doubles
equal NumPy's legacy RandomState(5489).random_sample(). One session draws, in order:
  7 columns of 288 (draws 0-2015), 13 single draws (2016-2028), 11 columns of 288 (2029-5196).
Each reproduced cell = level + k * u, with the level and k from levels.csv.

A cell counts as reproduced when |published - generated| <= 1e-13. The sheet stores 15
significant digits, so for the two-digit values that make up most of the sheet this is
agreement to the last stored decimal (13 decimal places).
Writes compare.csv; exits 1 on any mismatch.
"""
import csv
import sys

import numpy as np

TOL = 1e-13

# --- the draws, in the order one MATLAB session makes them -------------------------------
rs = np.random.RandomState(5489)                  # rng('default')
A = rs.random_sample(288 * 7).reshape(7, 288).T   # rand(288,7): columns A(:,1) .. A(:,7)
extra = rs.random_sample(13)                      # rand(13,1): 13 draws, used by no cell found
B = rs.random_sample(288 * 11).reshape(11, 288).T # rand(288,11): columns B(:,1) .. B(:,11)

# column -> (draws for its 288 rows, k); draw numbers are 0-based
DRAWS = {
    "Rabbit2": (A[:, 2], 0.1), "Rabbit9": (A[:, 3], 1.0), "Rabbit14": (A[:, 5], 0.2),
    "Rabbit17": (A[:, 6], 1.0),
    "Rabbit1": (B[:, 4], 1.0), "Rabbit7": (B[:, 5], 1.0), "Rabbit8": (B[:, 6], 1.0),
    "Rabbit10": (B[:, 7], 1.0), "Rabbit11": (B[:, 8], 1.0), "Rabbit13": (B[:, 9], 1.0),
    "Rabbit15": (B[:, 10], 0.2),
}
FIRST_DRAW = {"Rabbit2": 576, "Rabbit9": 864, "Rabbit14": 1440, "Rabbit17": 1728,
              "Rabbit1": 3181, "Rabbit7": 3469, "Rabbit8": 3757, "Rabbit10": 4045,
              "Rabbit11": 4333, "Rabbit13": 4621, "Rabbit15": 4909}

published = list(csv.DictReader(open("rabbits_raw.csv")))
levels = {c: np.full(288, np.nan) for c in DRAWS}
for r in csv.DictReader(open("levels.csv")):
    col = r["column"]
    assert float(r["k"]) == DRAWS[col][1]
    levels[col][int(r["first_sheet_row"]) - 2:int(r["last_sheet_row"]) - 1] = float(r["level"])

out = []
ok_total = 0
n_total = 0
exact15 = 0
worst = 0.0
for col, (u, k) in DRAWS.items():
    lev = levels[col]
    assert not np.isnan(lev).any(), col
    gen = lev + k * u
    ok = 0
    for i in range(288):
        pub = float(published[i][col])
        g = float(gen[i])
        d = pub - g
        worst = max(worst, abs(d))
        ok += abs(d) <= TOL
        exact15 += float(f"{g:.15g}") == pub
        out.append([published[i]["sheet_row"], col, FIRST_DRAW[col] + i, repr(float(lev[i])), k,
                    repr(pub), repr(g), "0" if d == 0 else f"{d:.2e}"])
    print(f"{col:9} draws {FIRST_DRAW[col]}-{FIRST_DRAW[col] + 287}  level + {k:g} * u   "
          f"{ok} of 288 reproduced")
    ok_total += ok
    n_total += 288

with open("compare.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["sheet_row", "column", "draw", "level", "k", "published", "generated", "diff"])
    w.writerows(out)

print(f"largest |published - generated|: {worst:.1e}; identical at 15 significant digits: "
      f"{exact15} of {n_total}")
print(f"{ok_total} of {n_total} cells reproduced (|published - generated| <= 1e-13).")
sys.exit(0 if ok_total == n_total else 1)
