# Reproducing data in "Utilization of sequential model-based optimizer integrated machine learning models in correlation of famotidine solubility in supercritical carbon dioxide" with a random number generator

## Summary

- All **39 of 39** numeric cells of **Table 4** (R², RMSE and MAPE for 13 drugs) equal the
  output of NumPy's legacy generator after `np.random.seed(42)`, rounded as printed.
- The recipe is one seeded program: `uniform(0.86, 0.95)` for R², then `uniform(0.08, 0.20)`
  for RMSE, then `uniform(1.5, 3.0)` for MAPE, drawn in that order from one stream.
- The paper presents Table 4 as the results of validating its QPR model on "an independent
  dataset comprising multiple drug compounds" taken from published measurements. It does not say
  the values were simulated.
- The text's statement that R² was "above 0.86" coincides with the lower bound of the R² draws.
- The four references cited for the drug data name 4 of the 13 compounds in their titles.

## Paper

Alotaibi H. F., Hsu C.-Y., Sead F. F., Yadav A., Jyothi R. S., Mishra S., Purohit B.,
Khudaynazarov E., Yaxshimuratov M., Chauhan A. S. "Utilization of sequential model-based
optimizer integrated machine learning models in correlation of famotidine solubility in
supercritical carbon dioxide." *Scientific Reports* 2025; 15: 35555, published 10 October 2025.
[doi:10.1038/s41598-025-19491-9](https://doi.org/10.1038/s41598-025-19491-9) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12513992).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

The paper fits three regression models (QPR, WLS, OMP) to famotidine solubility data from its
reference 21. Table 4, captioned "QPR performance for different drugs", lists R², RMSE and
MAPE (%) for 13 other compounds. The **Generalizability** section introduces it:

> "To assess the generalizability of the proposed model beyond Famotidine, the QPR model was
> further validated using an independent dataset comprising multiple drug compounds under
> supercritical CO₂ conditions and the results are shown in Table 4. The solubility of drugs
> have been collected from previously published papers on the measurement of solubility in
> supercritical CO2"

and concludes that "QPR retained strong predictive performance across different drug systems,
consistently yielding R² values above 0.86 along with low error metrics."

The **Method** section says "All simulations were implemented in Python 3.8" and lists
"NumPy (v1.21.0)". Here "simulations" refers to the modelling pipeline (normalisation, an
80/20 split, SMBO tuning); the paper describes no simulated drug results. The **Data
availability** statement says "The datasets used in the current study are available from the
corresponding author on reasonable request."

`table4.csv` is Table 4 transcribed from the article's Europe PMC XML (checked cell by cell
against the XML), with the paper's column names and spellings.

## Finding

```python
import numpy as np
np.random.seed(42)
r2   = np.random.uniform(0.86, 0.95, 15)   # Table 4 prints the first 13
rmse = np.random.uniform(0.08, 0.20, 15)
mape = np.random.uniform(1.5, 3.0, 15)
# R² and RMSE rounded to 3 decimals, MAPE to 2
```

- **R²: 13 of 13.** Uniform on [0.86, 0.95], rounded to 3 decimals, in the table's row order.
- **RMSE: 13 of 13.** Uniform on [0.08, 0.20], rounded to 3 decimals.
- **MAPE (%): 13 of 13.** Uniform on [1.5, 3.0], rounded to 2 decimals. This is the column the
  screen flagged; the other two columns were found by fitting earlier positions of the same
  stream.
- **Stream positions.** R² takes draws 0–12, RMSE 15–27 and MAPE 30–42. Two draws are skipped
  after each printed block, which is what a program drawing 15 values per column and printing
  the first 13 would do. The skipped values would have been R² 0.879 and 0.876, RMSE 0.151 and
  0.086 (and, if MAPE also drew 15, MAPE 2.86 and 1.89); `replay.py` prints them.
- **No derived columns.** The three columns are independent draws; none is computed from another.
- **What the paper says.** Table 4 is presented as model performance on literature solubility
  data. The paper does not say these values were simulated, randomly generated or illustrative.

Run `python replay.py` (NumPy only). It regenerates every cell, writes `compare.csv` and exits
non-zero on any mismatch. Its last line is:

    39 of 39 Table 4 cells reproduced.

## Published vs generated values

Generated values rounded as printed; `compare.csv` has the exact generator output and the
differences.

<table>
<tr><th rowspan="2">Compound</th><th colspan="2">R²</th><th colspan="2">RMSE</th><th colspan="2">MAPE (%)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>Aprepitant</td><td>0.894</td><td>0.894</td><td>0.102</td><td>0.102</td><td>2.41</td><td>2.41</td></tr>
<tr><td>Tamsulosin</td><td>0.946</td><td>0.946</td><td>0.117</td><td>0.117</td><td>1.76</td><td>1.76</td></tr>
<tr><td>Codeine phosphate</td><td>0.926</td><td>0.926</td><td>0.143</td><td>0.143</td><td>1.6</td><td>1.6</td></tr>
<tr><td>Repaglinide</td><td>0.914</td><td>0.914</td><td>0.132</td><td>0.132</td><td>2.92</td><td>2.92</td></tr>
<tr><td>Dutasteride</td><td>0.874</td><td>0.874</td><td>0.115</td><td>0.115</td><td>2.95</td><td>2.95</td></tr>
<tr><td>Morphine sulfate</td><td>0.874</td><td>0.874</td><td>0.153</td><td>0.153</td><td>2.71</td><td>2.71</td></tr>
<tr><td>Fexofenadine hydrochloride</td><td>0.865</td><td>0.865</td><td>0.097</td><td>0.097</td><td>1.96</td><td>1.96</td></tr>
<tr><td>Riluzole</td><td>0.938</td><td>0.938</td><td>0.115</td><td>0.115</td><td>1.65</td><td>1.65</td></tr>
<tr><td>Gefitinib hydrochloride</td><td>0.914</td><td>0.914</td><td>0.124</td><td>0.124</td><td>2.53</td><td>2.53</td></tr>
<tr><td>Dasarinib monohydrate</td><td>0.924</td><td>0.924</td><td>0.135</td><td>0.135</td><td>2.16</td><td>2.16</td></tr>
<tr><td>Paclitaxel</td><td>0.862</td><td>0.862</td><td>0.174</td><td>0.174</td><td>1.68</td><td>1.68</td></tr>
<tr><td>Ibrutinib</td><td>0.947</td><td>0.947</td><td>0.104</td><td>0.104</td><td>2.24</td><td>2.24</td></tr>
<tr><td>Sorafenib tosylate</td><td>0.935</td><td>0.935</td><td>0.142</td><td>0.142</td><td>1.55</td><td>1.55</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Ranges.** Printed R² runs from 0.862 to 0.947, RMSE from 0.097 to 0.174 and MAPE from 1.55
   to 2.95, all inside the generator ranges. The smallest R² (Paclitaxel, 0.862) sits just above
   the 0.86 lower bound, and the text describes R² as "above 0.86".
2. **Printing.** R² and RMSE are printed to 3 decimals throughout. MAPE has 12 cells with 2
   decimals and one with 1 (Codeine phosphate, 1.6), where the generated value is 1.5976.
   Python prints `round(1.5976, 2)` as `1.6`, dropping the trailing zero.
3. **Repeated values.** R² 0.874 appears for both Dutasteride and Morphine sulfate. These are
   draws 4 and 5 of the seed-42 stream, two nearly equal uniforms, which generate 0.874042 and
   0.874040 (`compare.csv`). R² 0.914 and RMSE 0.115 also repeat.
4. **Sources of the drug data.** The Generalizability section cites references 33–36 for the
   drug solubility data. Their titles name aprepitant (33), codeine phosphate (34), repaglinide
   (35), and flutamide, dutasteride and finasteride (36). So 4 of Table 4's 13 compounds are named
   in them. Tamsulosin, morphine sulfate, fexofenadine hydrochloride, riluzole, gefitinib
   hydrochloride, "Dasarinib monohydrate", paclitaxel, ibrutinib and sorafenib tosylate are not.
   Flutamide and finasteride, from reference 36, are not in Table 4.
5. **Methods wording.** The library list in the Method section reads "TensorFlow (v2.6.0) [or
   PyTorch if used]", with the bracketed alternative left in the published text.

## Not explained

- **Tables 1–3.** The famotidine results (Tables 2 and 3) and the hyperparameters (Table 1) were
  part of the screen, which reported no match for them. They have not been tested further here,
  and nothing in this repository says how they were produced.
- **The skipped draws.** Why two draws per column (positions 13–14 and 28–29) are not printed is
  not known. A 15-row version of the table, with two rows dropped later, would account for it, but
  no such version was found.
- **Generator ranges.** The ranges [0.86, 0.95], [0.08, 0.20] and [1.5, 3.0] are round bounds
  that reproduce every cell; bounds very close to them might also reproduce the printed digits,
  so the exact values the program used are not pinned down by the table alone.

## Open checks

- No earlier version (preprint or thesis) was found in a web search; peer-review files, if the
  journal publishes them, were not checked.
- Whether the solubility data for the 13 compounds exist in the literature, and what QPR scores a
  fit to them would give, has not been checked.

## Technical notes

- The stream is NumPy's legacy `RandomState` (Mersenne Twister, `init_genrand(42)`, 53-bit
  doubles); `np.random.uniform(lo, hi, n)` is `lo + (hi - lo) * random_sample(n)`, one double
  per draw. MATLAB's `rng(42); rand` produces the same doubles, so the kit's `replay.m` also
  runs in Octave; the paper names Python and NumPy, so the main replay is Python.
- The screen matched only the MAPE column, at stream positions 30–42 (block F1B1 below). The
  R² and RMSE blocks were found by fitting `a + b * u` to 13-draw windows of the same stream;
  `replay.py` then confirms them at the printed precision.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match between Table 4 and a seeded generator;
  it does not establish how or why the values entered the paper.

`sources/` (not committed) holds the article's Europe PMC XML for local reference.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does
not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is
still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 4, column 'MAPE (%)' | `np.random.seed(42)`, then `1.5 + 1.5 * np.random.random_sample(43)` | `rng(42)`, then `1.5 + 1.5 * rand(43, 1)` | 30–42 | 13 of 13 |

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
| `README.md` | the paper, the table, the generating recipe, checks, what is not explained, status |
| `table4.csv` | Table 4 as published, transcribed from the article XML |
| `replay.py` | regenerates Table 4 with NumPy and compares every cell; exits non-zero on any mismatch |
| `checks.py` | consistency checks that need no generator |
| `compare.csv` | published value, generated value (the generator's exact output) and diff (published − generated), written by `replay.py` |
| `requirements.txt` | `numpy` |
| `sources/` | the article XML for local reference; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

    pip install -r requirements.txt
    python replay.py
    python checks.py
    cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m

**Funding stated** (Funding). "This work was supported by Princess Nourah bint Abdulrahman University researchers supporting project number (PNURSP2025R205), Princess Nourah bint Abdulrahman University, Riyadh, Saudi Arabia."
