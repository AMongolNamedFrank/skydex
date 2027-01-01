# TESS pixel checks for TIC 445479192

I used the same exposures as the Quick Look Pipeline (QLP). This tests the extraction, timestamps and eclipse location. It adds no independent observing season.

## Replay

I used Python 3.12 with NumPy, pandas, SciPy and Astropy. Keep the pixel files beside `forecast_main.csv`. Put the three archived ZIPs in `cutouts` and run

```sh
python pixel_replay.py --pixels cutouts --out pixel_results
```

Add `--download` to retrieve missing ZIPs from MAST TESSCut. Existing inputs remain untouched. Omit `--out` for terminal summaries or name a new directory for six tables. I list public URLs, filenames and SHA-256 digests in `pixel_sources.csv` and `pixel_catalogs.csv`. Repackaging produces a warning. I stop if the image arrays, time columns or target geometry change.

I saved QLP timestamps every 16 rows and around every quality change and cadence break. This preserves the inclusion mask and cadence numbers exactly. Interpolating the delay gives at most 0.0055 s timestamp error and changes fitted clock controls by at most 0.026 s. To verify the schedule and regenerate all 109 alignment fits, add `--qlp DIRECTORY` with the three QLP FITS files under their public filenames. That replay uses every QLP timestamp.

## Timing

I subtracted TIMECORR from TIME and projected Earth’s barycentric position toward the target, omitting spacecraft motion. Native intervals agree with QLP cadence differences within 0.038 s. My initial half-cadence comparison failed on 5,353 rows in sector 85. Across QLP cadences 1034973 to 1035065 the implied delay changed by −112.77 s, exceeding my 50 s alert threshold. A later 5.13-day gap contains the predicted close approach.

I required both quality flags to be zero. I summed pixels within 1.6 pixels of the nominal target, subtracted median sky at 3–5 pixels and fitted exposure-integrated disk overlap with a quadratic baseline. Timing offsets refer to the Gaia inner ephemeris in TCB.

I required at least ten eclipses of each type and eight events on each side of the predicted turn. I recovered 29 of 45 events. The 40.36 s forecast RMS passed my 180 s limit and was below half the RMS for both a linear clock (568.88 s) and the unmodified Gaia model (529.98 s). Removing separate offsets and one common slope gave 19.85 s against a 115 s limit. A longer fixed orbit gave 42.17 s. With QLP timestamps it beat the forecast, 74.35 versus 107.94 s. I excluded six additional native-only events. The earlier sector 58 improvement of 18% still missed its 25% threshold.

## Location

I used QLP disk centers for image alignment and comparison. I subtracted median eclipse images within 0.028 days of center from interpolated flanks 0.105–0.190 days away. Labels 0, 1 and 2 mean primary, secondary and pooled. In all three sectors each sequence lies within 0.031 pixel of the dominant source by profile shift and 0.063 by first moments. I required agreement within 0.25 pixel in two sectors including 85. I resampled cycles 1,000 times with the reference fixed. Quarter-cycle controls retained small negative signals. Synthetic shifts up to half a pixel recovered within 0.019 pixel.

In sector 18 the lost-light centroid is 1.8 pixels from the nominal coordinates. Registration depends on edge stars and the nominal aperture performs poorly. For the field check I kept distinct TIC entries with finite T magnitudes within 42 arcsec or brighter than T = 17 within three arcminutes, removing repeated Gaia matches. The 27 other TIC entries within 42 arcsec total 8.6% of target T flux, below the eclipse depth. These checks cannot exclude an unresolved blend or establish gravitational binding.
