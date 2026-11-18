# Reproducing data in "Bedside functional monitoring of the dynamic brain connectivity in human neonates" with a random number generator

**Summary**

- One column of the paper's Source Data file, "TR-TL" for "Preterm Neonate #6" on the sheet "Figure 4 - Preterm Neonates" (291 cells, F1525:F1815), equals the output of a seeded random-number generator: all 291 of 291 cells are identical, to the last digit, to `1 - 0.1*u`, where `u` are the uniform draws of NumPy's legacy Mersenne Twister (MATLAB's default stream, seed 5489), after the first 100 draws.
- The sheet's own caption (Source Data file) describes the values as the "Cosine of the instantaneous phase-shift between the different cerebral areas", and the paper describes them as phase shifts of fUS cerebral-blood-volume signals; it does not say that any value was simulated or generated.
- In the same neonate, the TR and TL versions of every other pair of columns agree to about 1e-13, which for real phases implies identical TR and TL phases and a TR-TL cosine of 1, whereas the published TR-TL lies between 0.900092 and 0.999537.
- In the paper's Figure 2 c-d source data, the "TR" and "TL" areas of this neonate are blank ("non-visible areas").
- The other 14 columns of this neonate are not reproduced by any generator searched (saved screen in `screen/`; neonates #1-#5 were covered only by the original whole-workbook screen).

## Paper

Baranger J., Demene C., Frerot A., Faure F., Delanoë C., Serroune H., Houdouin A., Mairesse J., Biran V., Baud O., Tanter M. "Bedside functional monitoring of the dynamic brain connectivity in human neonates." *Nature Communications* 2021; 12: 1080. [doi:10.1038/s41467-021-21387-x](https://doi.org/10.1038/s41467-021-21387-x) · [Europe PMC](https://europepmc.org/article/PMC/PMC7889933).

## Dataset

The paper studies resting-state functional connectivity in neonates with functional ultrasound (fUS). The Source Data file (`41467_2021_21387_MOESM10_ESM.xlsx`, kept in `sources/`) has four sheets. The sheet "Figure 4 - Preterm Neonates" has the caption "Cosine of the instantaneous phase-shift between the different cerebral areas labelled in top row. N = 6 preterm neonates. The vertical axis correspond to time, with a step of 1 second between each line". It holds one block of 15 columns (one per pair of the areas FLR, CGR, TR, TL, CGL, FLL) for each of six neonates; each row is one second. `Nature-Communications-2021-PMC7889933-10.1038--s41467-021-21387-x-neonatal-fus-connectivity.csv` transcribes all six blocks (1791 rows); the paper's column names are kept.

What the paper says about these values (Results, "Dynamic connectivity"): "For two given CBV signals, their phase shift was assessed (via the cosine of their phase difference) every 1s, and reported in the so-called phase matrix." The Methods ("Dynamic connectivity: phase matrices and clustering") define the coefficient as cos(φp(t) − φq(t)) and add: "Typically, a coefficient of one meant that the regions were in-phase, and 0 that they were out-of phase." The Data availability statement says "Source data are provided with this paper." Nothing in the article describes simulated, synthetic or randomly generated values for these data; the only mention of random numbers concerns the k-means clustering ("random initialization").

## Finding

The recipe, in MATLAB (the paper says processing was done in Matlab; the stream is MATLAB's default):

```matlab
rng('default');              % Mersenne Twister, seed 5489 (a fresh MATLAB session)
rand(100, 1);                % the first 100 draws are not used by this column
u     = rand(291, 1);
TR_TL = 1 - 0.1 * u;         % Preterm Neonate #6, rows 1525-1815 of the sheet
```

The same in NumPy: `np.random.seed(5489); u = np.random.random_sample(391)[100:]; 1 - 0.1*u`.

- The values are uniform on [0.9, 1) (counts per tenth of the interval: 31, 26, 21, 29, 29, 35, 27, 28, 39, 26; minimum 0.900092, maximum 0.999537).
- The match is exact: each of the 291 published numbers is identical to the generated one, bit for bit (largest difference 0). The cells hold 16-digit values, not rounded ones.
- The block starts at draw 100 of the stream; the first 100 draws are not found in this sheet.
- The other 14 columns of this neonate are not reproduced by this stream or by any other generator in the screen's index (see "Not explained"). The original screen of the whole workbook (2,991 sequences) reported only this column; its run record is in `screen/original_run_meta.json`.
- The paper does not say that these values were generated.

`python replay.py` regenerates the cells with NumPy only, writes `compare.csv` and exits non-zero on any mismatch. It prints:

    291 of 291 cells reproduced.

`octave --no-gui --quiet replay.m` (or MATLAB) prints `291 of 291 cells reproduced in MATLAB/Octave.`

## Published vs generated values

All values are printed in full; `diff` is published − generated.

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2">time (s)</th><th colspan="3">TR-TL (Preterm Neonate #6)</th></tr>
<tr><th>published</th><th>generated</th><th>diff</th></tr>
<tr><td>1525</td><td>0</td><td>0.9837817691806757</td><td>0.9837817691806757</td><td>0</td></tr>
<tr><td>1526</td><td>1</td><td>0.9205715459316093</td><td>0.9205715459316093</td><td>0</td></tr>
<tr><td>1527</td><td>2</td><td>0.9688784957955195</td><td>0.9688784957955195</td><td>0</td></tr>
<tr><td>1528</td><td>3</td><td>0.9471466864493787</td><td>0.9471466864493787</td><td>0</td></tr>
<tr><td>1529</td><td>4</td><td>0.9834351270500219</td><td>0.9834351270500219</td><td>0</td></tr>
<tr><td>1530</td><td>5</td><td>0.9398018058598363</td><td>0.9398018058598363</td><td>0</td></tr>
<tr><td colspan="5">… 282 more rows in <code>compare.csv</code> …</td></tr>
<tr><td>1813</td><td>288</td><td>0.9415930666721548</td><td>0.9415930666721548</td><td>0</td></tr>
<tr><td>1814</td><td>289</td><td>0.9892230984756257</td><td>0.9892230984756257</td><td>0</td></tr>
<tr><td>1815</td><td>290</td><td>0.9093691849350267</td><td>0.9093691849350267</td><td>0</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Length.** The Methods state "Nt = 300 seconds" per acquisition. Preterm neonates #1-#5 have 300 rows each; #6 has 291.
2. **Range.** The published TR-TL of #6 lies between 0.900092 and 0.999537; none of the 291 values is 1 or above 0.9996. In neonates #1-#5 the same column ranges from about −0.99 to 1.0000.
3. **TR and TL carry the same phase in #6.** For the pairs FLR-TR/FLR-TL, CGR-TR/CGR-TL, TR-CGL/TL-CGL and TR-FLL/TL-FLL the two columns differ by at most 9.95e-14 in #6, against 1.94-2.00 in #1-#5. For real phases this essentially requires identical TR and TL phases, whose cosine is 1 ("a coefficient of one meant that the regions were in-phase"). The published TR-TL is at most 0.999537, at least 4.63e-04 below 1.
4. **Areas not visible.** In the "Figure 2 c-d" sheet (Pearson matrices; "Blank cell corresponds to non-visible areas forthis patient" [sic], in the Source Data file) the rows and columns TR, TL, LNR, SNR, B, SNL and LNL of "Preterm neonate #6" are blank. For the other blocks of that sheet the TR row is filled. Yet the "Figure 4" sheet has TR and TL columns with values for #6.
5. **Phase-shift steps (descriptive).** The median second-to-second change of arccos(FLR-TR) is 0.294 rad in #6 and 0.086-0.151 rad in #1-#5; 43% of the steps in #6 fall between 0.25 and 0.40 rad (9-15% in #1-#5). This is not interpreted.

## Not explained

- Why the first 100 draws of the stream are not found in the sheet.
- Why the sheet has TR and TL columns for #6 when those areas are blank in Figure 2 c-d, and why TR and TL columns of #6 coincide in every pair except TR-TL. I do not know whether these columns were derived, copied or filled in another way, and the other columns that involve TR or TL were not reproduced.
- The other 14 columns of #6 are not reproduced by any indexed generator and seed: `rngdetect screen --deep` on this block (CPU, `screen/neonate6_block.csv`; output in `screen/out/`) tested 306 sequences and returned one hit, TR-TL. The original screen of the whole workbook reported only the same column (`screen/original_run_meta.json`). Neonates #1-#5 and the other sheets were not screened again here.
- The occurrence rates reported in the paper for the four connectivity states (e.g. "43 ± 9%" and "68 ± 10%") come from k-means clustering with random initialisation (500 trials) on the full stack of these phase matrices. They cannot be recomputed exactly from the sheet here, so it is not known how, or whether, the #6 TR-TL column enters them. The text of Figure 4 uses six areas (including the thalamus) for six preterm neonates; the Methods describe a four-parcel analysis with "five acquisitions on preterm". How the sheet's blocks map to those analyses was not checked.
- The sheet "Figure 2 c-d" has two blocks titled "Preterm neonate #1" (rows 4 and 20) and no "#2" before the one at row 36; this does not affect the reproduced column.

## Open checks

- Whether an earlier version (a preprint, a thesis or a conference paper by the same authors) contains this neonate's data. None was looked for online.
- Whether the authors' raw fUS recordings and the analysis code ("available from the corresponding authors upon reasonable request") give a TR-TL column for #6 that differs from the published one.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-14).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- `np.random.seed(5489)` seeds the legacy MT19937 generator; `random_sample` returns 53-bit doubles built from two 32-bit words each, so the block starts after 200 words. MATLAB's `rand` gives the same doubles after `rng('default')`; Octave reproduces this only after loading the state saved in `mt19937_seed5489_state.txt` (the state of `RandomState(5489)` followed by position 1).
- Mapping: `1 - 0.1*u`. The detector fitted `a = 1.0`, `b = -0.1` (largest residual 1.1e-16 of the value range); computed in floating point the result is bit-identical to the published cells.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2021_21387_MOESM10_ESM.xlsx [Figure 4 - Preterm Neonates], column 'TR-TL' | `np.random.seed(5489)`, then `1 + -0.1 * np.random.random_sample(391)` | `rng('default')`, then `1 + -0.1 * rand(391, 1)` | 100–390 | 291 of 291 |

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
| `Nature-Communications-2021-PMC7889933-10.1038--s41467-021-21387-x-neonatal-fus-connectivity.csv` | transcription of the sheet "Figure 4 - Preterm Neonates" (six neonates, 15 columns each, plus the sheet row) |
| `figure2_connectivity_matrices.csv` | transcription of the Pearson matrices of the sheet "Figure 2 c-d" |
| `replay.py` | regenerates the 291 cells with NumPy, writes `compare.csv`, exits non-zero on a mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same in MATLAB / GNU Octave |
| `checks.py` | the supporting observations above |
| `compare.csv` | published, generated, diff for every cell |
| `screen/` | input and saved output of the `rngdetect screen` run on the neonate #6 block |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements). "This research received funding from the Premup Foundation, the Chiesi Foundation Onlus and the European Union’s Seventh Framework Program (FP7/2007-2013)/ERC Advanced Grant Agreement 339244-FUSIMAGINE."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
