# A prediction for TIC 445479192

The orbital period in Gaia's single-line solution is 44.764 d. The eclipses repeat every 1.1483 d. Their timing changes much faster near the closest approach of the third star. A simple model using the catalogue period and orientation did poorly in an initial test on TESS sector 58. I used that season for training thereafter. I let the interval between closest approaches differ slightly from the period associated with returning to the same direction. I tested a new prediction on sector 85.

## Test

I measured 81 eclipses in sectors 18 and 58. I fitted a quadratic baseline and a Gaussian dip to each event within 0.235 d of conjunction. I required coverage of both wings and both sides of the baseline. A constant period fitted to the accepted events leaves 227 s RMS. A model including the changing speed of the close pair and the changing path length to the observer leaves 26 s. My approximation uses the coplanar timing term in [Hajdu et al. 2019, equations 7–10](https://real.mtak.hu/93101/1/MNRAS-2019-Hajdu-485.2562_stz592.pdf). I added a fitted period offset, regularized the eccentricity and mass ratio, and allowed a common period correction and different intercepts for the two eclipses.

I saved 45 predictions for sector 85 before requesting its light curve. Of those, 29 events passed the coverage and fit cuts, 15 of one eclipse and 14 of the other. The gap near closest approach removes the central part of the predicted bend. There were 19 accepted events before and 10 after. One initial fit could not start because its minimum lay outside the search bounds. I logged the exception before scoring. Clipped and centered starts both failed the wing checks on that event. It stays out.

| RMS error in seconds | Predicted | Straight line | Catalogue model | Fixed longer period |
|---|---:|---:|---:|---:|
| Original timestamps | 97.55 | 504.24 | 529.46 | 63.82 |
| Reconstructed timestamps | 30.04 | 577.09 | 530.23 | 41.64 |

The forecast passed on the unmodified timestamps. Afterwards, subtracting the TESSCut time correction and independently projecting the TESS position from [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/) showed that the QLP timestamps needed a different correction after the data gap. Median adjustments were about −2 s and +122 s in the two intervals. These changes do not use the eclipse fit. A [separate pixel analysis](PIXELS.md) reproduces the bend. These calculations do not identify a cause of the timing discrepancy. The competing longer-period model does better on the original times. The data support interaction between the three stars but do not establish apsidal motion or one exact orbit.

## Replay

Run `python dynamic.py` from this directory. The script refits the timing terms and checks the primary prediction and both reductions of sector 85. The training sample contains no sector 85 observations. The `prev` column is the prediction with two periods. The `fixed_long` column holds the comparison with no change of orientation. The separate `past_elements.csv` file describes a later three-body fit to all 110 accepted event centers, used to predict archival observations from the ground. It played no part in the sector 85 test.

For the full replay save the three QLP files in `dynamic_inputs.csv` in a directory called `qlp`. The last URL in that manifest identifies the JPL query used to obtain `dynamic_vectors.csv`. The seven columns are Julian day in TDB, the barycentric ICRF position of TESS in km and its velocity in km/s. The TESSCut ZIP in `cutouts` is the same one used for the pixel test.

```bash
python dynamic.py --qlp qlp --pixels cutouts
```

The [TESS Quick-Look Pipeline](https://archive.stsci.edu/hlsp/qlp) products are from the MIT QLP team via MAST. The [TESSCut service](https://mast.stsci.edu/tesscut/) provides the mission full-frame image cutouts. Funding for the TESS mission is provided by NASA's Science Mission Directorate.

## The 2007 eclipse test

The 2007 eclipses occurred **about 15 minutes early** relative to the line fitted to 110 TESS events. A model fitted to modern observations anticipated that shift. The smaller predicted changes during the season have weaker support.

## Replay

Use Python 3 with NumPy, pandas, SciPy and Astropy. Run from this directory. The first command retrieves nine public [SuperWASP DR1](https://wasp.cerit-sc.cz/form) FITS files into `wasp_data`. With a local cache, replace `--fetch` with `--fits DIR`.

```sh
python3 past_wasp.py --fetch
python3 past_wasp.py --stress --wild 2047
python3 past_orbit.py
```

The last two commands take several CPU minutes. The manifest `past_inputs.csv` pins the inputs and original source digests. The timing tables contain selected columns from the frozen files. In both, `pred` is the reference epoch in BJD(TCB) minus 2455197.5. Timing offsets are seconds. In `past_modern.csv`, `seconds` and `calc` give measured and modeled offsets for sectors 18, 58 and 85. In `past_forecast.csv`, `bestline` and `three` are the fixed TESS line and three-body forecast. The orbital check propagates the supplied trial elements independently. It does not refit the modern observations.

## What survives

The independent replay uses [HJD(UTC)](https://exoplanetarchive.ipac.caltech.edu/docs/SuperWASPProcessing.html), [flag 32](https://arxiv.org/abs/1009.5306), camera 148, eight field references and a robust fit to 1,520 frames on 36 nights. The common shift is −895 ± 64 s, conditional on the specified line. The fixed forecast lowers the loss by 313.53 relative to that line and by 14.99 relative to a new line fitted to WASP. The latter allows separate primary and secondary intercepts.

The fitted response to the nonlinear forecast is 0.889 ± 0.180 by night clustering, with jackknife error 0.302. Three partial eclipses carry 72% of its information. Removing all three cuts the fixed forecast's gain over the local line to 0.32. Flexible shapes and nightly slopes leave weak evidence in raw differential flux.

Under the fitted local line, night-sign trials reached the observed signed gain of 17.81 in 3 of 2,047 cases. Inflating residuals for leverage raised this to 37, and to 205 with three-day blocks. Block boundaries matter. These are sensitivity tests, with no calibrated Gaussian significance. A cubic and a free-phase 44.88-day sinusoid fit similarly. The archive alone cannot identify a unique waveform, orbit or companion.
