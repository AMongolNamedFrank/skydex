# Infrared check of HD 333425

**The changing eclipse times predicted from optical observations also fit infrared images taken between 2010 and 2024.** This strengthens the case for a varying clock in the 2.85-day eclipsing pair. It leaves open whether the bright, slowly moving star shares its orbit.

[Anton Wilhelm Doos, SkyDex](https://skydex.org/gaia-dr4-bh-impostor-triples) identified this candidate, Gaia 2029399505107197952, TIC 244286141. His table links the short eclipses and a 2,278-day single-lined orbit. A fixed timing test at that orbit and an earlier test of opposite radial motion failed. The W85 catalogue-photometry test also failed its quality cuts. IR85 is a separate measurement from individual images. The forecast used TESS timing and Gaia flux and astrometry. It fixed a 3,287.381252-day model before the infrared test. The IR85 plan was sealed on 2027-01-01 at 08:27:50 UTC, SHA-256 `99d46e15309f8820a539e4c8ac9ddb8f39c8ffb3d69d28490c7a8fb989afc4a2`. The first confirmation request followed at 08:28:10 UTC.

## Offline replay

Keep the four files together. Run `python ir_check.py` with NumPy installed. Use `--json` for every comparison, group omission and control score. The calculation reads the fitted photometry and forecasts. Repeating the image extraction requires the original FITS products and separate reduction code.

Each clock predicts the shape and timing of two eclipse types. The fit learns a coefficient for each type in each band, leaving out one entire observing visit at a time. Within each visit it removes a fitted constant. The same image weights apply to every clock, with fractional floors of 0.021 in W1 and 0.026 in W2. The score averages the bands’ weighted squared prediction errors. Positive gains favour the locked model. The numerical gate and the additional sample and control conditions are explicit in `pair` and `evaluate`.

| Comparison | Mean gain | W1 | W2 |
|---|---:|---:|---:|
| Linear ephemeris | 26.86 | 35.43 | 18.29 |
| Quadratic | 175.49 | 246.75 | 104.24 |
| Cubic | 63.44 | 123.73 | 3.15 |
| Quartic | 96.45 | 189.09 | 3.82 |
| Quintic | 105.76 | 206.12 | 5.40 |
| Unshifted eclipse ephemeris | 64.34 | 75.98 | 52.71 |
| Minimal orbital fit | 15.67 | 28.30 | 3.04 |

The primary sample has 298 W1 and 274 W2 measurements across 315 distinct times. All registered conditions pass. None of six comparison stars passes unmodified, and four pass with artificial eclipses. The bright red neighbour has absolute eclipse coefficients below 0.023. Gates use fractional depth coefficients, which include partial occultation through the model. The reported paired sign fractions condition on fitted nuisance parameters and symmetric visit errors. They cannot establish a search-wide false-alarm probability. The control and injection trials concern the numerical clock gate before the additional vetoes.

**Important limits.** The red source 5.9 arcseconds away contributes about half as much infrared light as HD 333425. Fading moves the catalogue centre. Only 4 of 23 deep predicted NEOWISE measurements in a wider position query lie within 2 arcseconds, versus 199 of 321 others. Requiring that distance leaves 198 W1 and 174 W2 points. Its mean gain over the line is only +0.16, with W1 at −0.86 and W2 at +1.17. This subset meets only the required positive mean sign and fails the full clock test. A 10-arcsecond extension gives +29.36. The wider query still depends on catalogue detection. Dropping both 2010 visits in an additional check preserves +24.02 over linear but leaves just +2.66 over the minimal fit and +5.11 to +6.14 over the cubic through quintic models. Neighbouring orbital solutions score within 0.61 of the locked clock. This test cannot determine a unique period, rule out a superposition, or identify another star by itself.

## Archive and tables

The [IRSA WISE archive](https://irsa.ipac.caltech.edu/ibe/docs/wise/neowiser/p1bm_frm/) supplied 675 sets of single-exposure intensity, pixel mask and uncertainty products. The 2,025 files total 122,257,811 bytes. Use `--urls` to print the exact source addresses without contacting IRSA. Each image uses a 160-pixel cutout centred on 300.938532353°, +29.343309672°. Local PSF fits use up to 26 reference stars and a joint scene of 2MASS positions updated with Gaia DR3 astrometry. Nonzero-mask pixels are excluded. [NEOWISE timing corrections](https://irsa.ipac.caltech.edu/data/WISE/docs/release/NEOWISE/faq.html) enter the optical forecasts.

- **ir_schedule.csv** contains the 379 original and 39 additional dates. A frame ID joins the scan and three-digit frame number. The first 2014 visit, group 2, was reserved for development. The singleton group −1 is excluded. `extra` marks the extension. The catalogue fields give frame quality, South Atlantic Anomaly distance, contamination and photometric flags. `valid` encodes W1 and W2 in bits 0 and 1. `sep` is the blended offset in arcseconds. `mjd` is the archive date, `time` the corrected barycentric TCB day less JD 2455197.5. `kind` is 0 for primary and 1 for secondary. `x` and the clock columns are offsets in seconds. The unshifted clock is zero. `noG` omits Gaia brightness, `out` omits in-eclipse positions, `timing` uses timing and photometry without the sky orbit, and `minimal` uses out-of-eclipse astrometry and TESS timing.
- **ir_photometry.csv** has one row per fitted frame and band. `utc` gives the intensity request time on 2027-01-01. The byte counts and SHA-256 refer to the three consecutive downloaded payloads in intensity, mask and uncertainty order. `--archive DIRECTORY` verifies their stored bytes under the names ending in `.fits.gz` for all three products. Servers can change the compression.
- `f` and `e` give calibrated flux and residual-scaled error in units of a Vega magnitude 10 source. Bits 0–7 in `ok` identify accepted measurements of the target, red neighbour and six checks. Their field indices are 0, 1, 56, 93, 152, 287, 443 and 602. Only the target is needed in the extra and diffraction-flag trials. Blank fields are unavailable. `cx,cy` are fitted target offsets in arcseconds, `chi,chic` the overall and core residual statistics, `cov,core` the PSF sum and squared norm. `mad,zp,nc` describe the scatter, relative frame correction and number of reference stars. `zp10,ok10` use the expanded set. `alt` adds two Gaia-only neighbours, while `near,far` give fitted neighbour fluxes from the target-centred scene. All 2010 W2 exposures carry a diffraction flag and enter only the sensitivity test.

## Which eclipse is nearest?

The input table assigns each visit to the nearest eclipse under the reference clock. A high-order polynomial extrapolation can shift the fitted event so far that the neighbouring eclipse is a better comparison. In [adjacent.py](adjacent.py) I reconstruct each smooth comparison curve from the recorded predictions alone. I evaluate both kinds of eclipse over 12 cycles on each side, take the nearest shifted event and use its profile. This changes one accepted HD 333425 band measurement by more than 0.0001 in normalized eclipse fraction for the quintic. Its mean loss disadvantage rises from 105.76 to 107.07. The numerical decision is unchanged. The table above preserves the original predictions.
