# HD 197906 • independent spectroscopic analysis

Three moving sets of absorption lines are visible in Gaia spectra of HD 197906. Two shift in opposite directions every 6.105 days. Their common velocity drifts against the strongest absorption spectrum. These measurements support at least three stellar spectra. Physical binding, exact masses and a unique assignment of names to the fast stars remain open.

## Offline replay

Keep the four files together. Use Python 3.10 or later with NumPy, SciPy and Astropy. Run either command with the path to a local, single-source FITS file. The second command adds the slower simulations, fits of competing models and follow-up checks.

```bash
python independent.py hd197906.fits
python independent.py hd197906.fits --full
```

The program reads local files and writes the report to standard output. Exit code 0 means the requested comparisons agree with the archived numerical results. Code 1 flags a numerical mismatch. Code 2 indicates an input or execution problem. No catalogue connection is required. The slower fits use multiple starting points and may vary across numerical libraries. A mismatch warrants inspection even if the scientific decision is unchanged.

## Data and units

The input is the Gaia DR4 DataLink FITS table for source `6454667205379624704`, product `EPOCH_SPECTRUM_RVS`, structure `DATAMODEL_GAIA`. The table contains 47 unique transits. A second delivery of the same spectra counted once. The program checks a SHA-256 digest of time-sorted science columns, ignoring changes in file headers such as delivery date. The [Gaia DR4 epoch RVS documentation](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_spectroscopy/ssec_dm_rvs_epoch_spectrum.html) gives the wavelength samples and time convention. The spectra are from ESA's Gaia mission, processed by the Gaia Data Processing and Analysis Consortium.

Each row contains 961 barycentric samples from 846 to 870 nm at 0.025 nm intervals. All use median scaling after the CCD spectra were combined. Adjacent samples can be correlated. Time is barycentric Julian date in TCB minus 2455197.5 days. Velocities are in km/s, positive for recession. The common zero point of 25 km/s is an assumption. Fitted depths measure absorption relative to the local continuum. Stellar light fractions remain unknown.

## How the forecast was fixed

The source had already been selected in a search using Gaia information. An independent blind analysis began from the raw spectra without access to the first analysis, proposed orbit or literature interpretation. The later observation times and quality flags were known. The forecast and tests were fixed before inspection of the later fluxes. This package reconstructs the independent analysis from the same observations. It adds no new observations or external expert review.

The 21 transits before day 3000 formed the training set. Consecutive observations more than two days apart start a new visit. The remaining 26 transits form 12 validation visits. The two largest visits contain nine and six transits. Validation uses equal weight per visit in the separation statistic. The external source selection prevents extrapolating its conditional probabilities to the whole survey.

Early fits tried one, two and three calcium profiles. Component labels were unstable. Squaring a separation exposed a repeat near 3.052 days. Three signed frequency scans of 101,161 points and four unsigned or profile scans of 84,245 points preceded the orbital fits. These explorations selected a local period range. The replay starts with the fixed forecast and learns the spectral templates again from the 21 early spectra. The full replay also fits the early orbit again in the selected range and repeats the 14 leave-one-visit fits. It omits the original exploratory search grids.

The early model used an eccentric slow orbit and a circular fast pair. Here A is the slow spectrum, B has the 68.25 km/s semi-amplitude and C has the 63.01 km/s semi-amplitude. B and C labels are local to this analysis. The early periods were 1246.398 days and 6.10524351 days. The visit jackknife scales were 42.36 days and 0.000172 days. The extrapolation of the longer period is less precise.

The ten forecast parameters appear in order in `independent_reference.json`. This file also holds early omissions, a covariance factor and reference results. Validation measurements are recomputed from the FITS file. The saved late values are used only for comparison. Numerical checks include all three velocities for each late transit under both phase assumptions, the visit summaries, line signs, scores and sensitivity tests. The absolute tolerance for fitted velocities is 0.002 km/s.

## Three nested tests

| Test | Fixed question and decision rule | Measured result |
|---|---|---|
| HC | Does each trajectory show absorption in the validation spectra? Each score must reach 5, with positive coefficients in at least 2 of 3 calcium lines and 5 of 7 weaker lines, and positive weak contributions in at least 8 of 12 visits. | Scores of 14.46, 8.90 and 10.85. All ten coefficients were positive for each star. Weak contributions were positive in 12, 11 and 12 visits. |
| HI | Does the fast pair recover its forecast absolute separation? Require overall RMS at most 18 km/s, at least 9 visits within 20 km/s RMS and conditional phase probability at most 0.001. | **11 of 12** visits within 20 km/s. RMS 12.84 km/s. One of 262,144 trials was as close. |
| HO | With the fast phase fixed, are the slow star and pair center moving oppositely? Require RMS at most 12 and 7 km/s, correlation at most −0.65, slope between −0.8 and −0.2, and mean contrasts across day 3300 above +18 and below −6 km/s. | RMS 1.98 and 2.20 km/s, correlation −0.964, slope −0.464 with visit jackknife scale 0.040. Earlier minus later means were +28.59 and −13.04 km/s. |

### HC • absorption features

At each of ten fixed wavelengths, fit three shifted Gaussian cores together on the original samples within 132 km/s of the common velocity. Drop any wavelength bin with missing flux in any fitted transit. Remove a per-transit affine continuum and a static spectrum. The score is the smaller of the weak-line depth divided by its reference scale and the calcium depth divided by 1.5 times its scale. The reference scale uses a pixel noise of 0.04 propagated through the linear fit. Treat this score as a scale statistic. No Gaussian significance is assumed. Weak depths were 0.0581, 0.0284 and 0.0360 with visit-cluster errors of 0.0045, 0.0026 and 0.0021. The minimum score after deleting individual visits was 7.61. Excluding two-CCD or deblended spectra retained 24 late transits and all three signals.

### HI • phase recovery

Interpolate missing values for the Fourier analysis only. Learn templates on a log wavelength grid with modes 16–185. In each late visit fit A velocity, pair center and orbital phase from eight uniformly spaced phase starts and two velocity starts. Keep amplitudes and within-visit timing fixed. Compare the measured and predicted absolute B minus C gaps for every transit, then average the squared errors within visits and across visits before taking the square root. Independent random phase shifts per visit preserve within-visit timing. Seed 145362 gives a plus-one estimate of 0.00000763. This conditional test cannot rule out every alias or quantify the full search.

The signed comparison exposes two ambiguous assignments. Day 3229.56 missed the absolute gap by 42.82 km/s. Both this visit and day 3452.22 reversed the signed order. Signed RMS was 40.40 km/s with 10 of 12 visits within 20 km/s. The results are strongest for the absolute gap. Naming both fast stars at every visit would exceed the evidence.

### HO • opposite slow motion

With the early fast phase imposed, fit A and the center afresh from five starts per visit. There is no slow-orbit prior in these visit fits. The inner and outer tests use the same spectra, so their evidence overlaps.

## Calibration and competing explanations

The full command uses 8,192 simulations per omitted spectrum, seed 19790647. Early templates and resampled residuals generate both omission and triple cases at the later times. The simulation includes orbital jackknife uncertainty, calibration shifts, changing depths and broadening. A saved factor fixes the orientation of the Gaussian draws. The modeled line windows use a complete grid. Each omission retains the other two predicted spectra. Zero simulated omission scores reached the measured scores. One reached 5 for B. All three injected spectra reached 5 together in 7,839 trials before sign conditions. Calcium alone produced 802 false scores at or above 5 for missing B. These are conditional checks against specified alternatives.

The replay also runs eight single synthetic examples with seed 19790206. An injected triple passes the line, gap and slow-motion checks. Holding A stationary still recovers the inner gap, and omitting B can still pass the slow-motion test alone. Each example tests one failure mode. Recovery frequencies cannot be inferred from those individual realizations.

A pooled geometric check uses an approximate sky position, solar direction and either scan branch per visit. It tests 16,384 starts with seed 19790. Static and linearly drifting scan models gave 12.09 and 10.61 km/s RMS versus 2.60 for the relative-velocity forecast. Actual attitude telemetry was unavailable to this test.

The planned comparison of competing models lets two independent spectral templates move freely per transit against an arbitrary stationary spectrum. A more flexible version varies depth by factors from 0.5 to 1.5 and adds Gaussian width up to 38 km/s. With seven starts some fits reached 600 iterations. Positive differences in penalized cost favor three forecast shifts. Late differences were +135.4 and +26.2. Pooled differences were +236.9 and +19.6. A separate pooled orbital refit gave periods of 6.10510 and 1238 days. Pooled fits reuse the training and validation observations. Cost gaps are sensitive to assumptions and have no direct probability interpretation.

## Negative evidence after the test

The full replay includes exploratory challenges made after access to the validation spectra. The transfer exercise uses a taper around the calcium triplet and a complementary region away from it. The latter covers more than the seven fixed HC features. Fitting nuisance velocities, widths and strengths on calcium regions and predicting other wavelengths favored **two** flexible shifts by 150.9 late cost units. One visit accounted for 111.6. Reversing the wavelength regions favored three forecast shifts by 150.1. Tying the two fast templates to a common profile with relative strengths 0.7 and 1 shifted these differences to +25.4 and +175.0. With all wavelengths used to fit nuisance parameters, omitting a visit only from template learning still favored two shifts by 284.5 late cost units. This last comparison uses parameters learned on the omitted visit. The later tests examine a weakness of the models and carry no new confirmatory weight.

Separate follow-up checks outside this replay found no independent confirmation of the inner pair from RAVE line shape or the predicted TESS brightness harmonic. The main evidence is the repeated pattern of moving absorption lines in Gaia. Priority, binding and the total number of stars beyond this lower bound require separate assessment.
