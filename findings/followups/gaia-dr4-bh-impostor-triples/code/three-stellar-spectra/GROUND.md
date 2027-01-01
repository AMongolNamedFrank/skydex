# Do the eclipse times agree with independent observations from the ground?

I calculated a time for every expected eclipse of three targets before requesting their ASAS-SN V3 photometry. A third star moving around an eclipsing pair changes how far the light from the pair travels. In a compact triple the third star also changes the motion of the pair itself. These are predictions of a changing clock. They cannot count spectra or show that an object is gravitationally bound on their own.

| Source | In-window measurements | Nights | Measured fraction of predicted change | Gain over a fitted straight line | Gain over a quadratic | Verdict |
|---|---:|---:|---:|---:|---:|---|
| HD 333425 | 2400 | 664 | 1.002 ± 0.017 | 1312.45 | 769.53 | Pass |
| TIC 445479192 | 1693 | 589 | 0.976 ± 0.081 | 101.87 | 101.65 | Pass |
| TIC 368334842 | 738 | 258 | 0.717 ± 0.231 | 7.54 | 6.13 | Fail |

The primary measurements are reconstructed difference fluxes. The labels “Pass” and “Fail” refer to this forecast only. The comparison uses a fixed clock for each target, with no free timing shift. The separate amplitude test allows the period, epoch and separation of the two kinds of eclipse to vary. An amplitude of zero means constant period. One means the predicted nonlinear change. Errors use the largest of four cluster estimates. Neither these ratios nor the differences in robust loss are Gaussian significances.

## Replay

From this directory run

```bash
python ground.py
python ground_predict.py
```

The first command reads the normalized measurements, recomputes all nine fits and compares them with the saved scores. The second reconstructs the clock for each selected epoch. It propagates the compact system with a separate three-body integrator. It uses saved orbital elements without refitting. Use `--skip-integration` to check just the two light travel time calculations.

For an archive replay save the six responses listed in `ground_sources.csv` with the names in its file column and run `python ground.py --raw DIR`. The online service combines a fixed release with more recent provisional images. Future downloads may differ. The script compares the selected measurements with the archived snapshot before it fits anything.

The last digits of regenerated timestamps can vary. The raw replay checks parity explicitly because the date interval has a secondary eclipse first for all three stars. An initial join failed because a column of archive metadata and a forecast both used the name `curve`. Renaming the metadata column left the original HD 333425 result unchanged.

## Measurements and tests

I matched each exact Gaia identifier to one Sky Patrol V3 star. In the file names, 30110733 is HD 333425, 9016652 is TIC 445479192 and 9872439 is TIC 368334842. The index values 85, 84 and 0 in the score table refer to these stars in that order. The table columns t and epoch are BJD(TCB) minus 2455197.5 days, converted from mid-exposure BJD(TDB) for the survey data. Epoch is the nominal conjunction, j is 0 for primary and 1 for secondary, and ix is a lookup key rounded to a thousandth of a day. Calculations use the full time, never that key. Clock is the predicted delay in seconds. The parameter file holds periods in days, angle in degrees, speeds in km/s, epoch and type corrections in seconds and slope in seconds per thousand days relative to day 4400.

I used the survey apertures (2 pixels for TIC 368334842, 3 pixels for the others), good images and zero native flags for the primary test. The second reduction uses the [survey's default Q5 mask](https://asassn-v3.ifa.hawaii.edu/docs/flags.html) and detections. They share images. For each camera, field and year I divided flux and its uncertainty by the median flux outside the eclipse windows. I required 12 points for that median or 22 when pooled across years. I retained relative flux y from 0.4 to 1.4 and relative error sig from 0.0001 to 0.05. Model weights include a 0.016 floor in quadrature.

I used fixed eclipse shapes, with a separate depth and baseline for each band and each kind of eclipse. The loss is twice the SciPy soft-L1 cost with scale 1.5 in units of the adopted error. The four uncertainty groups are nights, years, cameras and camera-field-years. For each primary test I required a gain of at least 12 over the modern constant period, 8 over a new fitted line and 6 over a new fitted quadratic, a fitted scale between 0.5 and 1.6 with a ratio to its error of at least 3, and a timing adjustment under 415 seconds RMS. Positive results also require both kinds of eclipse and checks with the other reduction and template. See `guard` and `replay` for the full selection. A separate preference test requires a gain of at least 6 against the named competing prediction and a positive gain on the other reduction.

- HD 333425 passed with a revised 3287-day light travel orbit found after the original test of the catalogue period failed. Its challenge was a shorter 3009-day trial solution. Nearby alternatives perform almost equally well. The data do not establish an exact outer period.
- TIC 445479192 passed with three-body motion against an analytic unadjusted Gaia orbit. Other clocks with a small period correction give similar scores. The signal does not identify a unique cause of the period correction.
- TIC 368334842 missed the gain of 8 against a fitted line. It also failed to distinguish the 1538-day TESS-based prediction from an alternative using the Gaia orbit. The default reduction and alternate template did better. I retain the failed primary result.

## Survey credit

[ASAS-SN Sky Patrol V3](https://asassn-v3.ifa.hawaii.edu/docs/citation.html), Shappee et al. in preparation, [Kochanek et al. 2017](https://doi.org/10.1088/1538-3873/aa80d9), [Shappee et al. 2014](https://doi.org/10.1088/0004-637X/788/1/48). The reconstructed product is release `545c5a6c6a4598b7`, serve ID `323dcb2d955c0a18`. The default product is release `85548276addd484b`, serve ID `59a069d24cd114b7`.

ASAS-SN is supported by the Gordon and Betty Moore Foundation through grants GBMF5490 and GBMF10501, by the Alfred P. Sloan Foundation through grants G-2021-14192 and G-2026-79678, and by the U.S. National Science Foundation through grant AST-2407205.

## How sensitive is the HD 333425 period?

After the primary tests, I fitted the two ASAS-SN products separately using a local timing fit with free orbital elements starting near the prediction. Run `python ground_orbit.py` to repeat these checks. The best periods in the neighborhood of that fit were 3308 and 3276 days. The inferred velocity amplitude of the eclipsing pair was about 9.35 km/s. Fitting only primary or only secondary eclipses in the first reduction gave 3214 and 3359 days. Omitting one year at a time gave 3260–3323 days. These exploratory fits used the same images as the forecast test. They constrain the scale of the variation, with residual model and sampling uncertainty. Some fixed-period fits at the extremes of the grid reach their bounds. They are unsuitable for confidence limits.

## A weaker check on TIC 368334842

After the ASAS-SN miss I saved the same timing predictions for a check on separate infrared observations. Run `python wise_visits.py` to repeat the infrared comparison using `wise_visits.csv`. The inputs are from the [AllWISE multiepoch catalogue](https://irsa.ipac.caltech.edu/Missions/wise.html) and NEOWISE single-exposure catalogue at IRSA within 3″ of the Gaia position. Use tables `allwise_p3as_mep` and `neowiser_p1bs_psd`. I kept centroids within 2″, an unflagged band, positive frame quality, separation from the South Atlantic Anomaly above 5 degrees, reduced chi-square below 5, and reported uncertainties between 0 and 0.12 mag. For NEOWISE I also required photometric grade A or B.

The two bands provided 427 and 442 accepted measurements in 23 visits each. I held each visit out of the depth fit in turn, removed the separate visit mean from both model and measurements and compared weighted residuals. The two bands share visits. Their average gain over a constant period was 6.40, above the required 5. Dropping one visit at a time gave 4.36–7.54. The gain against the other timing model was only 1.48. This is limited support and cannot identify the correct outer period.

Run [adjacent.py](adjacent.py) to check which eclipse is closest after extrapolating the higher-order polynomial comparisons. The quartic comparison for TIC 368334842 changes by more than 0.0001 in normalized eclipse fraction on 30 band measurements. Its loss disadvantage increases from 605.41 to 659.94. This diagnostic has no part in the decision for the primary clock. The quadratic comparison and the gains of 6.40 and 1.48 above are unchanged.
