# Reproducing data in "A noninvasive flexible conformal sensor for accurate real-time monitoring of local cerebral edema based on electromagnetic induction" with a random number generator

**Summary**

- 11 of the 17 rabbit columns in the paper's raw-data spreadsheet (Data S1, `Rabbits_Raw.xlsx`), all 288 time points each (3,168 cells), equal a step-shaped level plus `k × rand`, where `rand` is MATLAB's default random-number stream (Mersenne Twister, seed 5489) and `k` is 1, 0.2 or 0.1. Every cell agrees to within 1e-13.
- The 11 columns use 11 consecutive 288-draw blocks of one stream, in rabbit order, so one MATLAB session can make them all. The levels are short decimals (whole degrees for Rabbit9) and follow each recording's trend.
- The paper presents these columns as 24-hour magnetic induction phase shift (MIPS) recordings of 17 rabbits, under the data-availability statement "The raw measurements are available as a Supplemental File". It does not say that any values were simulated.
- Figure 11, "MIPS of No. 9 rabbit in experiment group as a function of time", plots the Rabbit9 column point for point. Figure 12 and the paper's 24-hour statistics do not follow from the sheet: the sheet's 24-hour mean change in the experimental group is 24.41°, against 15.66° in the text.

## Paper

Jingbo Chen, Gen Li, Mingsheng Chen, Gui Jin, Shuanglin Zhao, Zelin Bai, Jun Yang, Huayou Liang, Jia Xu, Jian Sun, Mingxin Qin. "A noninvasive flexible conformal sensor for accurate real-time monitoring of local cerebral edema based on electromagnetic induction". *PeerJ* 8, e10079 (2020). DOI: [10.7717/peerj.10079](https://doi.org/10.7717/peerj.10079). Europe PMC: [PMC7546241](https://europepmc.org/article/PMC/PMC7546241).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Download the paper's Data S1, `peerj-08-10079-s003.zip` (from PeerJ at [doi.org/10.7717/peerj.10079/supp-3](https://doi.org/10.7717/peerj.10079/supp-3), or from the PMC Open Access copy at <https://pmc-oa-opendata.s3.amazonaws.com/PMC7546241.1/peerj-08-10079-s003.zip>). Open `Results of animal experiments/Rabbits_Raw.xlsx`, sheet `Sheet1`. The reproduced cells are rows 2–289 of columns A (`Rabbit1`), B (`Rabbit2`), G (`Rabbit7`), H (`Rabbit8`), I (`Rabbit9`), J (`Rabbit10`), K (`Rabbit11`), M (`Rabbit13`), N (`Rabbit14`), O (`Rabbit15`) and Q (`Rabbit17`). `rabbits_raw.csv` in this repository is a transcription of the whole sheet (all 17 columns, with the sheet row number), so you can check it against the original.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/PeerJ-2020-PMC7546241-10.7717--peerj.10079-rabbit-mips-recordings.git
   cd PeerJ-2020-PMC7546241-10.7717--peerj.10079-rabbit-mips-recordings
   ```
3. **Install.** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState(5489).random_sample()`, whose doubles are identical to MATLAB's `rand` after `rng('default')` and have not changed between NumPy versions. `replay.m` needs GNU Octave or MATLAB.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Rabbit2   draws 576-863  level + 0.1 * u   288 of 288 reproduced
   Rabbit9   draws 864-1151  level + 1 * u   288 of 288 reproduced
   Rabbit14  draws 1440-1727  level + 0.2 * u   288 of 288 reproduced
   Rabbit17  draws 1728-2015  level + 1 * u   288 of 288 reproduced
   Rabbit1   draws 3181-3468  level + 1 * u   288 of 288 reproduced
   Rabbit7   draws 3469-3756  level + 1 * u   288 of 288 reproduced
   Rabbit8   draws 3757-4044  level + 1 * u   288 of 288 reproduced
   Rabbit10  draws 4045-4332  level + 1 * u   288 of 288 reproduced
   Rabbit11  draws 4333-4620  level + 1 * u   288 of 288 reproduced
   Rabbit13  draws 4621-4908  level + 1 * u   288 of 288 reproduced
   Rabbit15  draws 4909-5196  level + 0.2 * u   288 of 288 reproduced
   largest |published - generated|: 7.8e-14; identical at 15 significant digits: 2640 of 3168
   3168 of 3168 cells reproduced (|published - generated| <= 1e-13).
   ```
   Success is the last line `3168 of 3168 cells reproduced ...` and exit status 0. It writes `compare.csv`, with the published value, the generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** Paste into MATLAB:
   ```matlab
   rng('default')        % in GNU Octave instead: rand('state', load('mt19937_seed5489_state.txt'))
   u = rand(1152, 1);    % the first 1,152 draws of a fresh session
   level = [-15; -15; -15; -14; -13];
   x = level + u(865:869);
   fprintf('%.13f\n', x)
   ```
   Output (GNU Octave 8.4 with the state line):
   ```
   -14.9405967031417
   -14.6841885616611
   -14.2272778691371
   -13.3035670109939
   -12.8746678188908
   ```
   These equal Rabbit9 (column I) cells I2 = −14.9405967031418, I3 = −14.6841885616611, I4 = −14.2272778691371, I5 = −13.3035670109939 and I6 = −12.8746678188908; the first differs by 1 in the 13th decimal (7.8e-14, see Technical notes).
6. **The other language.** `octave --no-gui replay.m` (or `replay.m` in MATLAB) prints, as its last line, `3168 of 3168 cells reproduced in MATLAB/Octave (|published - generated| <= 1e-13).`

## Dataset

Data S1 is captioned "Raw data of physical experiments, simulation experiments and animal experiments" (Supplemental Information). Its `Rabbits_Raw.xlsx` has 17 columns, `Rabbit1` to `Rabbit17`, of 288 values each: one value every 5 minutes over 24 hours (Animal experiments: "The initial sampling rate was 12 times per hour"; Figure 11 places sample *i* at (*i* + 1)/12 h).

What the paper says about these data:

- Animal experiments: "seventeen rabbits (available from Daping Hospital, 2.0–3.0 kg) were enrolled in the animal experiments" and "The rabbits were randomly divided into experimental group ( n = 14) and control group ( n = 3)." After the edema model, "rabbits were fit on the board and monitored for 24 h while the conformal MIPS sensor was placed close to the freezing point of the head."
- Results of animal experiments: "Figure 11 shows the MIPS data at 57.7 MHz of the 9th rabbit in the experimental group. There was a clear upward trend over time. Also, it can be found that the raw data was doped with breathing, head movement and external interference".
- Data availability: "The raw measurements are available as a Supplemental File."
- Signal processing and statistical analysis: "Data processing was performed by MATLAB R2015a (MathWorks, Inc., USA)."

The paper's simulations are finite-element sensitivity maps (HFSS); no sentence describes simulated, generated or filled-in rabbit recordings.

## Finding

The 11 columns are reproduced by one MATLAB program. It draws 18 blocks of 288 uniform numbers (with 13 single draws between the 7th and the 8th block) and adds them, scaled by `k`, to a step-shaped level for each rabbit. The full program, with every level, is `generate.m` (282 lines); its first part:

```matlab
% Generates the eleven columns of Rabbits_Raw.xlsx (Data S1) that a random-number generator
% reproduces, and writes them to generated.csv (one row per 5-minute sample, sheet rows 2-289).
% Each column is a step-shaped level plus k * rand. The levels are listed below as
% [level, number of consecutive samples] pairs, in time order.

rng('default')            % a fresh MATLAB session: Mersenne Twister, seed 5489
A = rand(288, 7);         % draws 0-2015: seven columns of 288
extra = rand(13, 1);      % draws 2016-2028: thirteen draws that no published cell uses
B = rand(288, 11);        % draws 2029-5196: eleven columns of 288

% Rabbit2: level + 0.1 * A(:,3) (draws 576-863)
runs = [
  -20.0 1; -19.5 1; -19.0 3; -19.5 1; -20.0 1; -19.0 1; -18.0 1; -19.0 1;
  -20.0 1; -18.5 1; -17.0 5; -15.0 1; -13.0 1; -12.0 1; -11.0 7; -11.5 1;
  -12.0 1; -11.5 1; -11.0 1; -11.5 1; -12.0 3; -12.5 1; -13.0 1; -13.5 1;
  -14.0 1; -13.5 1; -13.0 1; -14.0 1; -15.0 1; -14.0 1; -13.0 1; -13.5 1;
  -14.0 1; -13.5 1; -13.0 1; -14.0 1; -15.0 3; -15.5 1; -16.0 1; -15.5 1;
  -15.0 3; -14.5 1; -14.0 1; -13.0 1; -12.0 1; -11.5 1; -11.0 1; -12.5 1;
  -14.0 1; -13.5 1; -13.0 1; -16.5 1; -20.0 1; -19.0 1; -18.0 1; -17.5 1;
  -17.0 1; -20.0 1; -23.0 1; -22.5 1; -22.0 1; -20.0 1; -18.0 1; -17.0 1;
  -16.0 3; -17.0 1; -18.0 1; -16.5 1; -15.0 1; -15.5 1; -16.0 1; -16.5 1;
  -17.0 1; -15.5 1; -14.0 1; -13.5 1; -13.0 1; -14.5 1; -16.0 1; -13.5 1;
  -11.0 1; -12.5 1; -14.0 1; -13.0 1; -12.0 1; -13.0 1; -14.0 1; -12.5 1;
  -11.0 1; -12.0 1; -13.0 1; -12.0 1; -11.0 3; -10.5 1; -10.0 1; -11.5 1;
  -13.0 1; -12.5 1; -12.0 1; -11.5 1; -11.0 1; -12.5 1; -14.0 1; -13.5 1;
  -13.0 1; -11.5 1; -10.0 1; -10.5 1; -11.0 1; -11.5 1; -12.0 3; -11.5 1;
  -11.0 1; -10.0 1; -9.0 1; -11.5 1; -14.0 1; -13.5 1; -13.0 3; -13.5 1;
  -14.0 1; -13.0 1; -12.0 1; -11.0 1; -10.0 1; -14.0 1; -18.0 1; -13.0 1;
  -8.0 1; -9.0 1; -10.0 1; -10.5 1; -11.0 1; -10.5 1; -10.0 1; -9.5 1;
  -9.0 1; -8.5 1; -8.0 1; -8.5 1; -9.0 1; -8.5 1; -8.0 1; -7.0 1;
  -6.0 1; -5.5 1; -5.0 3; -6.0 1; -7.0 1; -5.0 1; -3.0 1; -4.5 1;
  -6.0 1; -4.5 1; -3.0 1; -3.5 1; -4.0 1; -4.5 1; -5.0 1; -4.5 1;
  -4.0 1; -3.5 1; -3.0 1; -4.5 1; -6.0 1; -4.5 1; -3.0 1; -4.5 1;
  -6.0 1; -3.5 1; -1.0 1; -2.0 1; -3.0 1; -5.0 1; -7.0 1; -2.5 1;
  2.0 1; -0.5 1; -3.0 7; -3.5 1; -4.0 1; -2.5 1; -1.0 1; -2.0 1;
  -3.0 1; -2.0 1; -1.0 1; 0.0 1; 1.0 1; 1.5 1; 2.0 1; 1.0 1;
  0.0 1; 0.5 1; 1.0 9; 0.0 1; -1.0 1; 1.0 1; 3.0 1; 2.5 1;
  2.0 1; 1.5 1; 1.0 3; 2.0 1; 3.0 1; 2.5 1; 2.0 5; 3.0 1;
  4.0 1; 3.5 1; 3.0 1; 2.5 1; 2.0 1; 2.5 1; 3.0 1; 3.5 1;
  4.0 1; 3.5 1; 3.0 1; 3.5 1; 4.0 1; 3.0 1; 2.0 1; 2.5 1;
  3.0 3; 3.5 1; 4.0 12;
];
Rabbit2 = repelem(runs(:,1), runs(:,2)) + 0.1 * A(:,3);

% Rabbit9: level + 1 * A(:,4) (draws 864-1151)
runs = [
  -15 3; -14 1; -13 3; -12 1; -11 3; -10 1; -11 2; -10 3;
  -9 1; -8 2; -9 1; -8 22; -7 15; -6 11; -5 1; -6 5;
  -7 1; -6 11; -5 1; -6 19; -5 1; -6 1; -5 9; -4 5;
  -3 1; -4 2; -3 3; -4 1; -2 7; -3 7; -4 2; -3 8;
  -4 2; -3 2; -4 1; -3 1; -2 1; -3 1; -4 1; -3 4;
  -4 1; -3 6; -2 7; -1 2; -2 1; -1 7; 0 11; 1 13;
  2 2; 1 1; 2 3; 3 1; 2 1; 3 9; 4 1; 3 18;
  2 1; 3 4; 2 2; 3 4; 4 13; 5 2; 4 1; 5 3;
  6 1; 5 1; 6 5;
];
Rabbit9 = repelem(runs(:,1), runs(:,2)) + 1 * A(:,4);
% first 57 of 282 lines; the full program is generate.m
```

- **Noise.** Each cell is its level plus `k × rand`: `k` = 1 (uniform noise between 0 and 1°) for Rabbit1, 7, 8, 9, 10, 11, 13 and 17; `k` = 0.2 for Rabbit14 and Rabbit15; `k` = 0.1 for Rabbit2.
- **Levels.** Short decimals that change in steps: whole degrees for Rabbit9 (22 distinct values), whole or half degrees for Rabbit17 (9 values), up to 4 decimals for Rabbit1 and Rabbit13, and up to 6 decimals for Rabbit14 (191 values). `levels.csv` lists them as runs; `derive_levels.py` reads them off the sheet as published value − `k × rand`, rounded to the fewest decimals that fit all 288 cells. In Rabbit2, every second level is the mean of its two neighbours (143 of 143).
- **Stream positions** (0-based draws): Rabbit2 576–863, Rabbit9 864–1151, Rabbit14 1440–1727, Rabbit17 1728–2015; then, after 13 extra draws, Rabbit1 3181–3468, Rabbit7 3469–3756, Rabbit8 3757–4044, Rabbit10 4045–4332, Rabbit11 4333–4620, Rabbit13 4621–4908, Rabbit15 4909–5196. Both groups are in rabbit order.
- **Groups.** The last three columns, Rabbit15 to Rabbit17, stay flat over 24 hours and are taken here as the three controls (the sheet does not label the groups). Two of them, Rabbit15 and Rabbit17, are reproduced; the other nine reproduced columns are experimental animals.
- No column is derived from another. The paper does not say that any of these values were simulated.

See "How to reproduce" for running and checking it.

## Published vs generated values

The first and last cell of each reproduced column; `compare.csv` has all 3,168. "Generated" is the exact output rounded to the sheet's 15 significant digits; "diff" is published − generated before that rounding.

| column | cell | draw | level | k | published | generated | diff |
|---|---|---:|---:|---:|---:|---:|---:|
| Rabbit2 | B2 | 576 | -20 | 0.1 | -19.9231145747571 | -19.923114574757 | -6.04e-14 |
| Rabbit2 | B289 | 863 | 4 | 0.1 | 4.060985716929 | 4.06098571692902 | -2.13e-14 |
| Rabbit9 | I2 | 864 | -15 | 1 | -14.9405967031418 | -14.9405967031417 | -7.82e-14 |
| Rabbit9 | I289 | 1151 | 6 | 1 | 6.61833738362196 | 6.61833738362194 | 2.04e-14 |
| Rabbit14 | N2 | 1440 | -12.75 | 0.2 | -12.6161914819837 | -12.6161914819837 | -1.07e-14 |
| Rabbit14 | N289 | 1727 | 7.9707 | 0.2 | 8.12862874073794 | 8.12862874073794 | 1.78e-15 |
| Rabbit17 | Q2 | 1728 | -19 | 1 | -18.6357131305002 | -18.6357131305002 | 7.11e-15 |
| Rabbit17 | Q289 | 2015 | -18 | 1 | -17.6445928487321 | -17.6445928487321 | 2.13e-14 |
| Rabbit1 | A2 | 3181 | -17.3 | 1 | -16.4980880313825 | -16.4980880313825 | 0 |
| Rabbit1 | A289 | 3468 | 6.08 | 1 | 7.07038120148795 | 7.07038120148795 | -3.55e-15 |
| Rabbit7 | G2 | 3469 | -17 | 1 | -16.966308206879 | -16.966308206879 | -1.07e-14 |
| Rabbit7 | G289 | 3756 | 5.85 | 1 | 6.65629259651422 | 6.65629259651422 | 3.55e-15 |
| Rabbit8 | H2 | 3757 | -19.8 | 1 | -19.5778120700178 | -19.5778120700178 | -7.11e-15 |
| Rabbit8 | H289 | 4044 | 6.21 | 1 | 6.90106691598343 | 6.90106691598343 | 2.66e-15 |
| Rabbit10 | J2 | 4045 | -17.3 | 1 | -17.2655073802154 | -17.2655073802154 | -3.20e-14 |
| Rabbit10 | J289 | 4332 | 3.73 | 1 | 4.61343870235372 | 4.61343870235372 | -4.44e-15 |
| Rabbit11 | K2 | 4333 | -19.8 | 1 | -19.1335429879519 | -19.1335429879519 | 1.07e-14 |
| Rabbit11 | K289 | 4620 | 3.23 | 1 | 3.56807485902946 | 3.56807485902946 | -1.78e-15 |
| Rabbit13 | M2 | 4621 | -19.1 | 1 | -18.428883450469 | -18.428883450469 | 2.13e-14 |
| Rabbit13 | M289 | 4908 | 5.94 | 1 | 6.18022711912371 | 6.18022711912371 | -2.66e-15 |
| Rabbit15 | O2 | 4909 | -19.3 | 0.2 | -19.2859409677044 | -19.2859409677044 | 4.97e-14 |
| Rabbit15 | O289 | 5196 | -17.8 | 0.2 | -17.6092179246201 | -17.6092179246201 | -2.13e-14 |

## Figure 11 and Figure 12 compared with Data S1

| panel | plotted | file values | agree | tolerance |
|---|---|---|---|---|
| Fig. 11 | red trace, pixel columns (1906) | Rabbit9, 288 values | 1906 of 1906 | 0.05 degree |
| Fig. 12B | experimental hourly means (24) | rabbits 1-14, hourly mean | 0 of 24 | 0.3 degree |
| Fig. 12B | control hourly means (24) | rabbits 15-17, hourly mean | 0 of 24 | 0.3 degree |
| Fig. 12A | highest curve at 24 h (21.1 degree) (14) | experimental rabbits' 24-h change in the sheet | 1 of 14 | at or below the highest curve |

- **Figure 11** plots the Rabbit9 column, all 288 values, with sample *i* at (*i* + 1)/12 h: the red trace passes through the file's values in all 1,906 pixel columns it spans.
- **Figure 12B** plots smaller changes than the file gives. Recomputed from the sheet (change from the first sample), the experimental hourly means are 1.53 to 5.60 times the plotted means; at 24 h the sheet gives 24.41° (plotted about 15.57°; text "15.66 ± 2.41°"). The control means are also higher in the sheet (1.45° at 24 h; plotted 0.77°; text "0.78 ± 0.47°").
- **Figure 12A** shows smooth curves (the text says "the original data is processed through wavelet transform"). Its highest curve ends at 21.1° at 24 h; 13 of the 14 experimental rabbits' 24-hour changes in the sheet are higher (the sheet's range is 20.7° to 31.5°).

## Figure overlays

Figure 11: the published trace with the Rabbit9 cells (red dots, all reproduced by `rand`) drawn on top. Figure 12: on the published panels, each rabbit's hourly change from the sheet (red dash: column reproduced by `rand`; blue dash: other columns) in panel A, and the sheet's hourly mean ± SD (open circles) in panel B; white space was added above the axes so that values above 22.5° remain visible.

![Fig. 11: published, and with the Rabbits_Raw.xlsx values drawn on top](overlays/figure_11_overlay.png)

Fig. 11 of Chen et al. 2020 (CC BY 4.0), with the Rabbits_Raw.xlsx values drawn on top.

![Fig. 12: published, and with the Rabbits_Raw.xlsx values drawn on top](overlays/figure_12_overlay.png)

Fig. 12 of Chen et al. 2020 (CC BY 4.0), with the Rabbits_Raw.xlsx values drawn on top.

## Supporting observations

From `python checks.py`:

1. **Chance.** In each of the 11 columns, published value − `k × rand` lies within 1e-13 of a short decimal in all 288 cells. For an unrelated number this happens with probability about 2e-13 per cell for whole-number levels and 2e-7 per cell for 6-decimal levels. In the six other columns, the best of all 4,910 stream positions and `k` = 1, 0.2 or 0.1 puts at most 1 of 288 cells on a 6-decimal grid.
2. **One session.** The first draws are 288 × 2, 3, 5 and 6 for the first four columns and 288 × 11 to 17, plus 13, for the other seven.
3. **Last digits.** 2,640 of 3,168 cells are identical to `level + k × rand` written with 15 significant digits; the largest difference is 7.8e-14.
4. **The paper's statistics** do not follow from the sheet. 24-hour change: experimental 24.41 ± 3.07° (paper "15.66 ± 2.41°"), control 1.45 ± 0.40° (paper "0.78 ± 0.47°"). Table 2's t statistics at 1, 6, 12, 18 and 24 h are 5.83, 6.26, 7.32, 8.81 and 10.00; the sheet gives 2.12, 3.50, 5.93, 7.06 and 12.60 (equal variances).
5. **The figure comparisons** above (Figure 11: 1,906 of 1,906; Figure 12B: 0 of 24 hourly means within 0.3°).
6. **The other six columns** (Rabbit3, 4, 5, 6, 12, 16) match nothing: `rngdetect screen` of the six columns against 31 generator streams found no hits (`screen/`). Rabbit3, 4 and 6 are stored with about 12 significant digits, the other columns with 15. 189 of the 288 Rabbit5 values are whole multiples of 1/23.
7. The 454 cells the screen reported are all among the 3,168.

## Not explained

- **The levels.** Where the step-shaped levels come from is not known. In this reproduction they are read off the sheet; only the digits below each level's last decimal come from the generator.
- **The six other columns** (Rabbit3, Rabbit4, Rabbit5, Rabbit6, Rabbit12, Rabbit16). No generator or stream position reproduces them, and they may be measurements.
- **Unused draws.** No published cell uses draws 0–575, 1152–1439 or 2016–3180 (the 288-blocks at 0, 288 and 1152, the 13 single draws, and four blocks from 2029). They may have been used for values that are not in the file.
- **The last digits.** 528 cells differ from `level + k × rand` by up to 7.8e-14 instead of being identical at 15 digits (Technical notes).
- **Figure 12, the 24-hour means and Table 2.** They describe smaller changes than the sheet's values. Which numbers they were computed from is not known.

## Open checks

- Whether the authors' processing code or an earlier version of these recordings (a thesis, a conference paper, or the group's earlier MIPS rabbit studies) shows how the levels were set.
- The other files in Data S1 (`Simulation Results/S11_Phase_vs_Volume.xlsx`, `S21_vs_Position_Flat.xlsx`) were not examined.
- Whether the processed (wavelet-filtered) series behind Figure 12 are reproducible from the six unmatched columns plus the 11 reproduced ones.

## Technical notes

- The stream is MATLAB's `rand` after `rng('default')` (MT19937, seed 5489; 53-bit doubles from two 32-bit words), identical to NumPy's `RandomState(5489).random_sample()`. Draw numbers in this README are 0-based; MATLAB index = draw + 1.
- MATLAB fills `rand(288, 7)` column by column, so its seven columns are draws 0–287, 288–575, and so on.
- In Rabbit2, Rabbit9 and Rabbit17, the 15-digit agreement rises from 161, 44 and 238 to 281, 284 and 284 of 288 when the noise is first rounded as `(k*u + 256) - 256`: the noise in these columns seems to have passed through numbers between 256 and 512 (for example by adding and later subtracting an offset). The 1e-13 tolerance covers both.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-12).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `-17.8 + 0.2 * np.random.random_sample(5138)` | `rng('default')`, then `-17.8 + 0.2 * rand(5138, 1)` | 5084–5137 | 54 of 54 |
| F1B2 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `6.45 + 1 * np.random.random_sample(3746)` | `rng('default')`, then `6.45 + 1 * rand(3746, 1)` | 3715–3745 | 31 of 31 |
| F1B3 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `-8 + 1 * np.random.random_sample(907)` | `rng('default')`, then `-8 + 1 * rand(907, 1)` | 885–906 | 22 of 22 |
| F1B4 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `1.21 + 1 * np.random.random_sample(3968)` | `rng('default')`, then `1.21 + 1 * rand(3968, 1)` | 3947–3967 | 21 of 21 |
| F1B5 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `-6 + 1 * np.random.random_sample(971)` | `rng('default')`, then `-6 + 1 * rand(971, 1)` | 952–970 | 19 of 19 |
| F1B6 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `3 + 1 * np.random.random_sample(1115)` | `rng('default')`, then `3 + 1 * rand(1115, 1)` | 1097–1114 | 18 of 18 |
| F1B7 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `4.94 + 1 * np.random.random_sample(4897)` | `rng('default')`, then `4.94 + 1 * rand(4897, 1)` | 4879–4896 | 18 of 18 |
| F1B8 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `-19.2 + 0.2 * np.random.random_sample(4932)` | `rng('default')`, then `-19.2 + 0.2 * rand(4932, 1)` | 4915–4931 | 17 of 17 |
| F1B9 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `0.214 + 1 * np.random.random_sample(3947)` | `rng('default')`, then `0.214 + 1 * rand(3947, 1)` | 3930–3946 | 17 of 17 |
| F1B10 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `-7.06 + 1 * np.random.random_sample(4760)` | `rng('default')`, then `-7.06 + 1 * rand(4760, 1)` | 4743–4759 | 17 of 17 |
| F1B11 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `-18.8 + 0.2 * np.random.random_sample(4993)` | `rng('default')`, then `-18.8 + 0.2 * rand(4993, 1)` | 4977–4992 | 16 of 16 |
| F1B12 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `-16.8 + 0.2 * np.random.random_sample(5056)` | `rng('default')`, then `-16.8 + 0.2 * rand(5056, 1)` | 5040–5055 | 16 of 16 |
| F1B13 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `-7 + 1 * np.random.random_sample(922)` | `rng('default')`, then `-7 + 1 * rand(922, 1)` | 907–921 | 15 of 15 |
| F1B14 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `-19.2 + 0.2 * np.random.random_sample(4949)` | `rng('default')`, then `-19.2 + 0.2 * rand(4949, 1)` | 4934–4948 | 15 of 15 |
| F1B15 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `-18.9 + 0.2 * np.random.random_sample(4964)` | `rng('default')`, then `-18.9 + 0.2 * rand(4964, 1)` | 4949–4963 | 15 of 15 |
| F1B16 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `-10.8 + 1 * np.random.random_sample(3795)` | `rng('default')`, then `-10.8 + 1 * rand(3795, 1)` | 3780–3794 | 15 of 15 |
| F1B17 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `-9.79 + 1 * np.random.random_sample(3810)` | `rng('default')`, then `-9.79 + 1 * rand(3810, 1)` | 3795–3809 | 15 of 15 |
| F1B18 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `2.73 + 1 * np.random.random_sample(4316)` | `rng('default')`, then `2.73 + 1 * rand(4316, 1)` | 4301–4315 | 15 of 15 |
| F1B19 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `1 + 1 * np.random.random_sample(1079)` | `rng('default')`, then `1 + 1 * rand(1079, 1)` | 1066–1078 | 13 of 13 |
| F1B20 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `4 + 1 * np.random.random_sample(1139)` | `rng('default')`, then `4 + 1 * rand(1139, 1)` | 1126–1138 | 13 of 13 |
| F1B21 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `-2.77 + 1 * np.random.random_sample(4532)` | `rng('default')`, then `-2.77 + 1 * rand(4532, 1)` | 4520–4531 | 12 of 12 |
| F1B22 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `7.05 + 1 * np.random.random_sample(3650)` | `rng('default')`, then `7.05 + 1 * rand(3650, 1)` | 3638–3649 | 12 of 12 |
| F1B23 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `-0.786 + 1 * np.random.random_sample(3930)` | `rng('default')`, then `-0.786 + 1 * rand(3930, 1)` | 3918–3929 | 12 of 12 |
| F1B24 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `5.94 + 1 * np.random.random_sample(4866)` | `rng('default')`, then `5.94 + 1 * rand(4866, 1)` | 4854–4865 | 12 of 12 |
| F1B25 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `5.94 + 1 * np.random.random_sample(4879)` | `rng('default')`, then `5.94 + 1 * rand(4879, 1)` | 4867–4878 | 12 of 12 |
| F1B26 | peerj-08-10079-s003.zip, Rabbits_Raw.xlsx | `np.random.seed(5489)`, then `5.94 + 1 * np.random.random_sample(4909)` | `rng('default')`, then `5.94 + 1 * rand(4909, 1)` | 4897–4908 | 12 of 12 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `rabbits_raw.csv` | the whole sheet `Rabbits_Raw.xlsx` / `Sheet1`, transcribed, with sheet row numbers |
| `levels.csv` | the level runs of the 11 reproduced columns (written by `derive_levels.py`) |
| `derive_levels.py` | reads the levels off the sheet as published − `k × rand` |
| `replay.py` | NumPy replay of all 3,168 cells; writes `compare.csv`; exits 1 on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same in MATLAB / GNU Octave (Octave loads MATLAB's start-up state) |
| `generate.m` | the complete generating program, with every level, as shown under Finding |
| `compare.csv` | sheet row, column, draw, level, k, published, generated, diff for every cell |
| `checks.py` | the supporting observations |
| `make_overlays.py` | draws the sheet's values on Figures 11 and 12; writes `overlays/`, `figure_comparison.csv`, `figure_12b_hourly.csv` |
| `readme_table.py` | prints the "Published vs generated" table from `compare.csv` |
| `screen/` | the six unmatched columns and the `rngdetect screen` result for them |
| `requirements.txt` | Python packages |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
python make_overlays.py      # needs sources/10.7717--peerj.10079.pdf (the article PDF)
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "This study was supported by the Brain Science Collaborative Innovation Center of Army Medical University. This work was also supported by the National Natural Science Foundation of China (No. 61372065, No. 61801483, No. 51977214). The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript."
