# The wider motion of TIC 368334842

I measured eclipse times in TESS light curves, estimated a light travel time orbit from those times alone, and used its shape to predict velocity changes in Gaia spectra. The two eclipsing stars move together on the wider orbit, opposite the third visible star. The measured response agrees approximately with the eclipse prediction. I interpret this as strong evidence for an associated triple.

This is a post hoc test. The TESS light curves had been held out of a separate Gaia-only forecast. I knew that forecast had succeeded when I made this check. I fit a new timing curve and use the same archives. I preserve the earlier failed spectral tests for late well-separated epochs and velocity drift. This replay neither changes those decisions nor establishes priority for a candidate or timing detection.

## Run offline

I tested Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Astropy 8.0.3. From this directory I run

```sh
python -B recoil.py --spectra path/to/spectra --photometry path/to/photometry
```

The full run takes about two minutes on one CPU in my test. By default I compare against the [supplied reference tables](recoil_reference.json). Each JSON key is the file name used by the CSV export. Use `--output new_directory` to write fresh results. Use `--quick` to skip the broad period search and the 640 simulated cases. All filenames, public source URLs and SHA-256 digests are in [recoil_inputs.csv](recoil_inputs.csv). The scripts make no network requests.

* In the spectra directory I use `536205054631910784.csv.gz` for the target and `4345775217221821312.csv.gz` for the 18 Sco reference. Each contains the Gaia DR4 epoch RVS CSV for one source. Uncompressed files with the same names ending in `.csv` also work. Extract any CSV delivered inside a ZIP file first. The URLs request the individual sources. My spectra originally came from batched retrievals split by source ID. I hash the uncompressed CSV with its header, nonempty lines, LF line endings and a final LF.
* In the photometry directory I use the nine QLP light curves with the archive FITS names in the manifest. I use version 02 in sectors 78 and 79 and version 01 in sectors 18, 24, 25, 58, 59, 85 and 86. I hash the original FITS bytes. I use the delivered timestamps in all nine sectors.
* To rebuild [recoil_aux.csv](recoil_aux.csv), place the raw Gaia epoch photometry and astrometry CSVs in the photometry directory as `536205054631910784_epoch_photometry.csv` and `536205054631910784_epoch_astrometry.csv`. Otherwise I use the supplied transit-level attenuation and scan data. For Gaia CSVs I also accept matching bytes after keeping the header and sorting nonempty data lines in byte order with LF endings.

## Timing evidence

I convert BJD in TDB to TCB days from JD 2455197.5. I identify the two eclipse types using the published 3.54464-day clock. For each event I integrate a symmetric overlap curve over the exposures and fit a local quadratic baseline. I use the supplied SAP_FLUX values and require good samples on both wings and in the surrounding continuum. I retain 100 centers. Another 32 windows lack coverage. [recoil_events.csv](recoil_reference.json) gives both eclipse phases, centers, shifts from the input clock, best-fit residuals and predictions with the entire observing season omitted. All columns ending in `_s` use seconds.

I fit separate eclipse zero points, a common period correction and a Keplerian delay. When fitting either eclipse type alone I use one zero point and assume exact half-cycle spacing for the spectral phase. The two initial guesses come from the Gaia catalogue and the separate Gaia-only forecast. I fit the orbital parameters to the timing data. A broader scan uses 16 starts per period, every 30 days from 120 through 3,180 days. The local solution has a period near 1,538 days, eccentricity 0.48 and projected light time 688 s. The grid minimum is at 1,530 days. I convert the light time to a velocity semiamplitude by multiplying by the speed of light and 2π, then dividing by the outer period in seconds and √(1−e²). This predicts H of 11.13 km/s for the eclipsing pair.

[recoil_timing.csv](recoil_reference.json) includes alternate shapes, fluxes, eclipse types, weighting and season omissions. I group sectors as 18, 24–25, 58–59, 78–79 and 85–86. The fit allows correlated sector errors and correlated errors between same-type eclipses in a season. Five seasons give poor leverage on the full orbit. Omitting one changes the period to 1,466–1,672 days. The fitted timing RMS is about 23 s against 26 s for a quartic. In the orbit tables `rms_s` is the centered RMS. I use ordinary RMS for withheld events and polynomial comparisons. In withheld seasons the refitted Keplerian curve gives 393 s, worse than the quartic's 214 s. The eclipse data alone cannot select a unique physical explanation. See [the broad period grid](recoil_reference.json) and [polynomial comparisons](recoil_reference.json).

## Velocity evidence

I fit three shifted and broadened copies of 18 Sco to 32 clean transit spectra in 26 visits. I exclude contaminated and deblended spectra, require 90% finite flux and start a new visit at a gap exceeding one day. I use the 846–870 nm vacuum grid at 0.025 nm intervals and shift 18 Sco by 11.6 km/s. I fit separate calcium and other-line strengths. I give the wider star A a velocity K g and the inner pair a velocity −H g about separately fitted centers. Here g is the unit Kepler velocity from the timing fit. The inner velocities also include opposite sine terms B and C at the light-time-corrected eclipse phase. I estimate eclipse attenuation from simultaneous Gaia G flux assuming 30% of total light from each inner star. I test that assumption by ignoring dimming or dropping near-conjunction data.

| Quantity | Estimate | Visit deletion error |
| --- | --- | --- |
| Wider star K in km/s | 22.38 | 2.07 |
| Inner pair H in km/s | 9.49 | 2.05 |
| Short amplitudes B and C in km/s | 94.85 and 90.42 | 3.84 and 3.47 |
| Pair minus A center in km/s | 1.37 | 2.02 |
| Pair projected mass from inner velocities in solar masses | 2.34 | 0.23 |
| Pair projected mass from outer velocities in solar masses | 2.43 | 0.51 |

The projected masses use the ordinary Kepler factors proportional to the inner period times (B+C)³ and the outer period times (1−e²)^(3/2) K (K+H)². Each includes its own inclination factor. They share data. The errors in this table hold timing geometry and spectral model fixed.

[recoil_fits.csv](recoil_reference.json) includes separate long responses for B and C, 9.27 ± 3.75 and 9.68 ± 2.68 km/s. Fitting angular, proper motion and parallax terms separately for A and the pair leaves H at 8.52 ± 1.92. One transit lacks a usable scan angle. [recoil_deleted.csv](recoil_reference.json) records the visit omissions. [recoil_spectra.csv](recoil_reference.json) lists transit phases and model velocities. I do not interpret those predictions as independently measured velocities for individual exposures.

Fixing H at the timing prediction costs 0.41 weighted loss units. Fixing H to zero costs 13.09. In [recoil_prediction.csv](recoil_reference.json), positive gain means the timing prediction improves on zero pair motion when I refit the remaining parameters on other visits. It improves both chronological halves. In [recoil_forecast.csv](recoil_reference.json) the fitted H stays positive across the five season omissions, ranging from 7.94 to 12.41 km/s. The fitted K varies more, from 18.89 to 34.28 km/s. I would avoid precision mass claims.

## Controls and limits

I project the H derivative off nuisance directions at the zero-motion fit. With one random sign per visit, 3 of 65,535 draws equal or exceed the observed contribution. This assumes symmetric visit errors. I also simulate 160 cases each with matched templates, empirical rest-profile departures and variable line strengths, widths and wavelength offsets, all at H zero. I preserve within-visit residual structure. None reaches the observed H. A further 160 cases planted at 11.13 km/s give 10.96 with standard deviation 1.97. See [the sign test](recoil_reference.json), [summary](recoil_reference.json) and [individual trials](recoil_reference.json).

These tests condition on the selected object and orbital shape. I do not infer a catalogue-wide false-positive rate. They test an unrelated pair with no matching recoil. A superposition of systems with coincident long motions remains a more complicated alternative. The strongest evidence is the joint match of both signed spectra, the wider star's opposing velocity, the common velocity center and the independent eclipse delay.

## A second catalogue solution

After the first analysis I found Gaia's [supplementary single-line solution](https://cdn.gea.esac.esa.int/Gaia/gdr4/Non-single_stars/NssTwoBodyOrbitSupp/data/region=0323/sector_001/NssTwoBodyOrbitSupp_0323_001_001.parquet) at 1502.67 days. Its eccentricity of 0.523 and periastron angle of 110.22° are close to the values of 0.482 and 109.67° fitted to TESS. I checked the timing waveform using the extra solution without fitting the shape or phase to the eclipses. The fitted scale corresponds to 12.07 km/s. Fitting the period correction and two constant offsets gives RMS 506.6 s without any delay, 129.6 s at the measured 9.49 km/s and 71.7 s at the fitted scale. Leaving a season out of the three corrections and the scale fit gives 184.5 s RMS on the excluded seasons. These tests use data I had already inspected. The inferred long period and predicted speed depend on the assumed orbit and which seasons are included.

I also tried predicting the change in position during eclipse. The photocentre is very close to the centre of mass, so its projected motion could follow either the wider star or the eclipsing pair. Using the supplementary geometry on ten usable eclipse positions from seven visits gave a signed coefficient of −0.78 ± 0.50 mas. The two predicted coefficients are +1.75 and −1.58 mas using the 688 s projected light time, or +1.67 and −1.50 mas if I hold the speed at 11.13 km/s. With an additional 0.06 mas noise per measurement, the uncertainty rises to 0.81 mas. These positions disfavor the positive orientation. They provide no compelling preference for the negative prediction over a blend. I use the timing and spectral evidence for the wide motion.

Run `python3 linked.py --supplement` for the timing comparison. Add `--gaia photometry` with the two TIC 368334842 Gaia epoch CSV files named above to repeat the position calculation. The two projections use the same [geometry](LINKED.md) as the HD 333425 test. I require at least five usable astrometric samples, no blended or multi-peak flag, phase distance under 0.09 of a cycle from either conjunction, and measured dimming greater than 1%. I fitted 55 positions outside the eclipse windows. The prediction uses the supplement's inclination, node and photocentre amplitude. The code also tests alternative orbital shapes and sky fits, both signs and three error floors.
