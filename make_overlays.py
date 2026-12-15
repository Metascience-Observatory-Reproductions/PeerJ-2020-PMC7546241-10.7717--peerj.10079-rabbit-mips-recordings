"""Draw the Rabbits_Raw.xlsx values on the published Figures 11 and 12, and measure the agreement.

Reads the two raster figures embedded in sources/10.7717--peerj.10079.pdf (pages 14 and 15),
rabbits_raw.csv and compare.csv. Writes overlays/figure_11_overlay.png,
overlays/figure_12_overlay.png and figure_comparison.csv.

Time axis: sample i (0-based, sheet row i + 2) is at t = (i + 1) / 12 h, one sample every
5 minutes; the figure's own trace fixes this (see Figure 11 below). Hour h is sample 12h - 1.
Figure 12 is drawn as the paper says: "the initial MIPS value of all data was normalized to 0",
so each rabbit's change is value - value at sheet row 2.
Axis calibration comes only from the figures' tick marks, measured on the embedded images:
"""
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pymupdf

PDF = "sources/10.7717--peerj.10079.pdf"

# Figure 11 (page 14 image, 2199 x 1821 px). x ticks: t = 0 h at x = 247.5, t = 24 h at x = 2161.0
# (tick marks below the axis). y ticks: 5 degrees at y = 255.5, -15 degrees at y = 1499.5.
F11_X0, F11_X24 = 247.5, 2161.0
F11_Y5, F11_YM15 = 255.5, 1499.5
# Figure 12 (page 15 image, 2801 x 1162 px). Panel A: t = 0 at x = 148.0, t = 24 at x = 1368.0;
# panel B: t = 0 at x = 1562.5, t = 24 at x = 2773.0. Both panels: 20 degrees at y = 129.0,
# 0 degrees at y = 962.0 (tick marks left of each axis).
F12A_X0, F12A_X24 = 148.0, 1368.0
F12B_X0, F12B_X24 = 1562.5, 2773.0
F12_Y20, F12_Y0 = 129.0, 962.0
PAD = 420          # white space added above Figure 12 so values above its axis stay visible


def page_image(page):
    doc = pymupdf.open(PDF)
    xref = doc[page - 1].get_images(full=True)[0][0]
    pix = pymupdf.Pixmap(doc, xref)
    if pix.n > 3:
        pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    return np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, 3).copy()


raw = list(csv.DictReader(open("rabbits_raw.csv")))
names = [f"Rabbit{i}" for i in range(1, 18)]
V = np.array([[float(r[n]) for n in names] for r in raw])          # 288 x 17
t = (np.arange(288) + 1) / 12.0
reproduced = {}
for r in csv.DictReader(open("compare.csv")):
    reproduced.setdefault(r["column"], set()).add(int(r["sheet_row"]))
gen_cols = [n for n in names if len(reproduced.get(n, ())) == 288]
os.makedirs("overlays", exist_ok=True)
rows_out = []

# ---------------- Figure 11: "MIPS of No. 9 rabbit in experiment group" -------------------------
img = page_image(14)
H, W = img.shape[:2]
fx = lambda h: F11_X0 + h / 24 * (F11_X24 - F11_X0)
fy = lambda v: F11_Y5 + (5 - v) * (F11_YM15 - F11_Y5) / 20
v9 = V[:, names.index("Rabbit9")]
red = (img[:, :, 0] > 200) & (img[:, :, 1] < 80) & (img[:, :, 2] < 80)
red[:200, :1300] = False                                          # the legend's red line
deg_per_px = 20 / (F11_YM15 - F11_Y5)
cols = np.arange(int(np.ceil(fx(1 / 12))), int(fx(24)))           # pixel columns the trace spans
n_in = 0
n_cols = 0
for x in cols:
    rr = np.where(red[:, x])[0]
    if len(rr) == 0:
        continue
    n_cols += 1
    m = np.interp((x - F11_X0) / (F11_X24 - F11_X0) * 24, t, v9)
    lo = 5 - (rr.max() - F11_Y5) * deg_per_px
    hi = 5 - (rr.min() - F11_Y5) * deg_per_px
    n_in += (lo - 0.05) <= m <= (hi + 0.05)
rows_out.append(["Fig. 11", "red trace, pixel columns", n_cols, "Rabbit9, 288 values", n_in, "0.05 degree"])

fig, ax = plt.subplots(1, 2, figsize=(14, 6.2))
for a in ax:
    a.imshow(img)
    a.set_xlim(0, W)
    a.set_ylim(H, 0)
    a.axis("off")
ax[0].set_title("Figure 11 as published", fontsize=11)
ax[1].plot(fx(t), fy(v9), "o", ms=2.6, mfc="red", mec="black", mew=0.5,
           label="Rabbits_Raw.xlsx, Rabbit9 (all 288 cells reproduced by rand)")
ax[1].legend(loc="upper left", bbox_to_anchor=(0.08, 0.86), fontsize=9)
ax[1].set_title(f"Fig. 11: the trace runs through Rabbit9's values in {n_in} of {n_cols} "
                "pixel columns (±0.05°)", fontsize=10)
fig.tight_layout()
fig.savefig("overlays/figure_11_overlay.png", dpi=110)
plt.close(fig)

# ---------------- Figure 12: hourly changes, per rabbit (A) and mean ± SD (B) -------------------
img = page_image(15)
H, W = img.shape[:2]
padded = np.full((H + PAD, W, 3), 255, np.uint8)
padded[PAD:] = img
gy = lambda v: PAD + F12_Y0 - v * (F12_Y0 - F12_Y20) / 20
ax_x = lambda h: F12A_X0 + h / 24 * (F12A_X24 - F12A_X0)
bx_x = lambda h: F12B_X0 + h / 24 * (F12B_X24 - F12B_X0)
hours = np.arange(1, 25)
idx = 12 * hours - 1
D = V - V[0]                                       # change from the first sample
exp, ctl = D[:, :14], D[:, 14:]

# read the published hourly means of panel B: centre of each square/circle marker
def marker_value(xc, colour):
    r, g, b = (img[:, :, i].astype(int) for i in range(3))
    mask = ((r > 200) & (g < 80) & (b < 80)) if colour == "red" else ((b > 180) & (r < 80) & (g < 80))
    win = mask[:, int(xc) - 14:int(xc) + 15]
    wide = np.where(win.sum(1) >= 13)[0]           # marker rows are wider than the error bar
    if len(wide) == 0:
        return np.nan
    return (F12_Y0 - np.median(wide)) * 20 / (F12_Y0 - F12_Y20)

pub_exp = np.array([marker_value(bx_x(h), "red") for h in hours])
pub_ctl = np.array([marker_value(bx_x(h), "blue") for h in hours])
with open("figure_12b_hourly.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["hour", "sheet_row", "fig12b_experimental_mean_read", "sheet_experimental_mean",
                "sheet_experimental_sd", "fig12b_control_mean_read", "sheet_control_mean", "sheet_control_sd"])
    for h, i, pe, pc in zip(hours, idx, pub_exp, pub_ctl):
        w.writerow([h, i + 2, f"{pe:.2f}", f"{exp[i].mean():.2f}", f"{exp[i].std(ddof=1):.2f}",
                    f"{pc:.2f}", f"{ctl[i].mean():.2f}", f"{ctl[i].std(ddof=1):.2f}"])
ok_e = int(np.sum(np.abs(pub_exp - exp[idx].mean(1)) <= 0.3))
ok_c = int(np.sum(np.abs(pub_ctl - ctl[idx].mean(1)) <= 0.3))
rows_out.append(["Fig. 12B", "experimental hourly means", 24, "rabbits 1-14, hourly mean", ok_e, "0.3 degree"])
rows_out.append(["Fig. 12B", "control hourly means", 24, "rabbits 15-17, hourly mean", ok_c, "0.3 degree"])
# panel A: the highest coloured (curve) pixel in the last 12 pixel columns before t = 24 h
rgb = img.astype(int)
sat = (rgb.max(2) - rgb.min(2)) > 80
top = np.where(sat[int(F12_Y20) - 60:int(F12_Y0), int(F12A_X24) - 12:int(F12A_X24)].any(1))[0].min()
top_val = (F12_Y0 - (top + int(F12_Y20) - 60)) * 20 / (F12_Y0 - F12_Y20)
n_above = int(np.sum(exp[-1] > top_val))
rows_out.append(["Fig. 12A", f"highest curve at 24 h ({top_val:.1f} degree)", 14,
                 "experimental rabbits' 24-h change in the sheet", 14 - n_above, "at or below the highest curve"])

fig, ax = plt.subplots(2, 1, figsize=(14, 12.5))
for a, im, title in ((ax[0], img, "Figure 12 as published"), (ax[1], padded, None)):
    a.imshow(im)
    a.set_xlim(0, W)
    a.set_ylim(im.shape[0], 0)
    a.axis("off")
ax[0].set_title("Figure 12 as published", fontsize=11)
for j, n in enumerate(names):
    c = "red" if n in gen_cols else "blue"
    ax[1].plot(ax_x(hours), gy(D[idx, j]), "_", color=c, ms=7, mew=1.6)
for grp, colour, lab in ((exp, "red", "experimental (rabbits 1-14)"), (ctl, "blue", "control (rabbits 15-17)")):
    m, s = grp[idx].mean(1), grp[idx].std(ddof=1, axis=1)
    ax[1].errorbar(bx_x(hours), gy(m), yerr=s * (F12_Y0 - F12_Y20) / 20, fmt="o", mfc="none",
                   mec="black", ecolor="black", ms=6, capsize=3, lw=0.8,
                   label=f"sheet hourly mean ± SD, {lab}")
ax[1].plot([], [], "_", color="red", ms=9, mew=2, label="sheet value, column reproduced by rand (11 rabbits)")
ax[1].plot([], [], "_", color="blue", ms=9, mew=2, label="sheet value, other columns (6 rabbits)")
ax[1].legend(loc="upper center", fontsize=9, ncol=2, bbox_to_anchor=(0.5, -0.01))
ax[1].set_title(f"Fig. 12: hourly means from the sheet agree with {ok_e} of 24 experimental and {ok_c} of 24 "
                f"control markers (±0.3°); at 24 h the sheet gives {exp[-1].mean():.2f} vs about "
                f"{pub_exp[-1]:.2f} plotted", fontsize=10)
fig.tight_layout()
fig.savefig("overlays/figure_12_overlay.png", dpi=90)
plt.close(fig)

with open("figure_comparison.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["panel", "plotted", "n_plotted", "file_values", "n_agree", "tolerance"])
    w.writerows(rows_out)
for r in rows_out:
    print(" | ".join(str(x) for x in r))
