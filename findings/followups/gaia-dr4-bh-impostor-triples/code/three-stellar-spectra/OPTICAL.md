# Two predicted absorption features in TIC 445479192

I used three [LAMOST DR8 v1.0](https://www.lamost.org/dr8/v1.0/doc/mr-data-production-description) visits to test the interpretation of Gaia spectra of source 505476629519002112. The [binary catalogue](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJS/258/26) already indicated possible multiplicity. Some blended velocities and binary indicators from the same observations were known. I fixed the forecasts and criteria before retrieving the individual spectra. I found the full match to the Han table afterward. Visit 1 was diagnostic near conjunction. Visits 2 and 3 sampled the same sign of the inner orbital sine.

| Visit and predicted isolated star | Predicted velocities in km/s | Coefficient ± block error | Peak offset in km/s | Positive blocks |
| --- | --- | --- | --- | --- |
| 2, B | +143.12, +143.88, +144.29 | 0.12551 ± 0.00764 | +20 | 31/33 |
| 3, C | −178.66, −172.96, −167.55 | 0.17092 ± 0.01858 | 0 | 29/33 |

[Wang et al.](https://doi.org/10.3847/1538-4365/adf2a0) measured two velocities per combined visit. [Han et al., corrected table 3](https://doi.org/10.3847/1538-4365/aeac2d) already measured both isolated features in their double-line source G16869845133045. Both studies predate this analysis. I identified that overlap after the fits. [PRIOR.md](PRIOR.md) explains why I assign these features to different stars.

Both tests passed. These detections on separate visits support two short-period spectra in addition to the dominant star A. The optical measurements alone cannot establish physical binding, precise absolute velocities or apsidal motion.

## Replay

I tested Python 3.12 and NumPy 2.3.5. FITS replay adds SciPy 1.17.0 and Astropy 8.0.3. Downloads use Requests 2.34.2.

```bash
python optical.py
python optical.py --spectra ./spectra --download
python optical.py --spectra ./spectra --download --atmospheres
```

The first command verifies the tables offline and repeats the forecast, block and simulation decision checks. The second remeasures the observations and repeats both solar-template simulations. The third adds the [PHOENIX atmosphere](https://arxiv.org/abs/1303.5632) challenge. Omit `--download` for local files. Only missing files in `optical_inputs.csv` are retrieved. SHA-256 and length must match. Existing files are never replaced. Allow 12.65 MB for three `dr8_v1.0_<id>.fits.gz` files and the [IAG solar atlas](https://doi.org/10.5281/zenodo.3598136), or 56.65 MB including optional models.

## Measurement

I checked pointing, plate, fibre and exposure identifiers. I reversed descending wavelength arrays together with the corresponding data and corrected vacuum heliocentric velocities by RVabs minus RVobs per arm. In `optical_forecast.csv` I treated BJDmid as TDB and converted to TCB days since JD 2455197.5. I combined the 1.148316-day eclipse sine and Gaia orbit with an illustrative 0.1227-day outer period difference from earlier timing data. Omitting that difference also recovers both features.

I used 20 Å blocks in 5030–5330, 6350–6530 and 6590–6770 Å. I normalized by block median flux and capped inverse variance at twice its block median. I broadened the solar template with a Gaussian dispersion of 32 km/s. For each block and exposure I projected out a quadratic continuum and templates for A and the blended component at predicted velocities and offsets of ±25 km/s. I checked the central fits using pivoted QR and reversed pixels.

`optical_blocks.csv` pools exposures by wavelength. S is the weighted inner product of projected absorption and template. F is the weighted squared norm of the projected template. At zero offset the coefficient is ΣS/ΣF. I required positive coefficients in each arm and after every block deletion, a ratio to jackknife error of at least 3.5 and a one-sided sign tail at most .0025. A peak in ΣS/√ΣF farther than 35 km/s from the forecast in a ±100 km/s scan would veto detection.

Both tails reached .000005 in 199,999 sign draws plus the observation. The six-test family bound at threshold is .015 under independent symmetric block errors. This assumption can fail for correlated mismatch. With 100 Å groups even the minimum tail of 1/128 fails. Catalogue selection lies outside these probabilities.

## Checks and figures

- `optical_checks.csv` and `optical_subsets.csv` cover clock, intercept, width, continuum, zero point, near-stationary absorption, arm, exposure and magnesium-region checks. Only the primary fits determine acceptance.
- `optical_trials.csv` gives 128 paired trials per case. On the observed grid red-only and doubled-frequency controls passed visit 2 alone in 94 and 27 trials. No null family passed both. All grids met the required ≤2% empirical false detections of absent signals per family and ≥70% paired recovery at strength .25. Zero in 128 leaves a 95% upper limit of 2.31% under that simulation. Recovery at strengths .04, .08 and .15 was 62, 122 and 128 pairs, falling to 1, 61 and 128 with atmosphere mismatch. These strengths need not equal light fractions. A value of 1 in `p_or_one` also marks skipped tests after another failure.
- For figures I use `raw` and `ccf_minus_A` in `optical_profiles.csv`. These correlate the continuum-adjusted template with data before and after removing A. The latter peaks at +38, +162 and −172 km/s. `ccf_residual` also removes the overlap. Partial correlations `minus_A` and `residual` project the template too. The `minus_A` peaks are +30, +164 and −174 km/s. Both become unstable where the retained template norm fractions approach zero. `optical_lines.csv` contains measured flux ratios around magnesium with separate 20 Å medians.
- `optical_changes.csv` tracks local peaks in three exposures per visit after projecting one or two spectra. I selected these windows after inspection. The visit 3 residual after removing A moved +10.77 ± 3.52 km/s against +11.11 predicted. The visit 1 arms disagree and visit 2 is inconclusive.

I used [LAMOST data](https://cstr.cn/31118.02.LAMOST) and the [Göttingen library](https://phoenix.astro.physik.uni-goettingen.de/). Publications require the [standard LAMOST acknowledgement](https://www.lamost.org/data). Source data retain their respective terms.
