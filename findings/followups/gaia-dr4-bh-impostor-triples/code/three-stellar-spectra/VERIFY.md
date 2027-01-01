# Independent replay of the three spectral patterns

I find three moving stellar spectra in both TIC 368334842 and HD 333425. Two absorption patterns move in opposite directions on the known eclipse clock, while a third follows the slower orbit. I used the same Gaia DR4 observations as the original spectral test and implemented the analysis separately. This check addresses the number of visible spectra. It cannot establish gravitational association.

## Run offline

I tested Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. From this directory I run

```sh
python -B verify.py --spectra path/to/spectra
```

By default I recompute and compare the five tables in [the reference file](verify_reference.json). Each JSON key is a table name. These are also the CSV names in a fresh export. Adding `--output new_directory` writes fresh tables for inspection. I use exactly three compressed Gaia DR4 `rvs_epoch_spectrum` CSV files in the spectra directory.

| Object | File |
| --- | --- |
| TIC 368334842 | `536205054631910784.csv.gz` |
| HD 333425, TIC 244286141 | `2029399505107197952.csv.gz` |
| 18 Sco, reference | `4345775217221821312.csv.gz` |

I read `source_id`, `transit_id`, `obs_time_rv`, `flux`, `flux_error`, `is_contaminated`, `deblended_ccds` and `combined_ccds`. Flux and uncertainty arrays contain 961 comma-separated values on the barycentric vacuum grid from 846 to 870 nm. I use unflagged, non-deblended transits with at least one CCD and 90% finite flux. I group transits into visits at gaps exceeding one day.

## Signed search

I take the long single-lined orbit and eclipse clock in `verify_targets.csv` as inputs. Times are TCB days from JD 2455197.5. I add 2739.375 to the tabulated periastron time. I shift each spectrum to the long star A using its systemic velocity plus orbital velocity u. I remove a broad continuum, the weighted mean spectrum and changes proportional to its depth, slope and curvature. The comparison spectrum is the median of 18 Sco shifted by 11.6 km/s.

I write x for the sine of the short orbital phase measured from primary eclipse. In the frame of A, I scan the two velocities d − (1 + q)u ± kx. B takes the minus sign and C the plus sign. The grid spans three offsets d, five ratios q, 17 amplitudes k and four widths, totaling 1,020 templates per sign. I first search each sign alone. I then subtract the best nonnegative fit for the opposite sign before repeating the search.

In `verify_branches.csv` the rank is one plus the number of control maxima reaching the target score, divided by 4,096. I use 4,095 other clocks within 35% of the frequency, excluding a central interval of three inverse time spans on each side. The threshold is 0.005. I retain the factor of ten for the two signs across the five targets originally examined. These ranks measure specificity at the supplied clock. They do not give a population false-alarm probability.

I also require positive support in both time halves and both velocity directions, at least two visits per direction, and less than half the positive support from any one visit. I require two positive calcium cores and ranks at most 0.05 in both the calcium regions and the remaining line-rich region. I check half and double periods and aliases at one and four cycles per day.

| TIC | Period in days | Raw B rank | Conditional B and C ranks | Gain over best flexible pair |
| --- | --- | --- | --- | --- |
| 368334842 | 3.545 | 0.0090 | Both 1/4096 | 76.0 |
| 244286141 | 2.852 | 0.2021 | Both 1/4096 | 38.0 |

Both raw B searches miss the threshold. Both conditional searches recover B. As a control I add C at 18% strength to 18 Sco with correlated noise and the first target's clock. B then fails with rank 0.948. Adding B at 12% strength recovers both signs. The grid amplitudes give approximate locations of peaks.

## Prediction check

In `verify_fourier.py` I fit free rest spectra with a penalty based on the reference spectrum's smoothed power. I predict one fifth of the visits at a time. In the fixed models I keep the selected velocities. In the flexible models I refit each star's coefficients of both orbital waveforms on training visits. The input clocks and starting choices use the full data, so this is an internal check.

In `verify_predictions.csv` positive gain means lower weighted squared error for ABC. S replaces A by a stationary spectrum. BCzero removes the long motion of both short components. Visit scatter gives a scale for the uncertainty. It does not account for overlap between training sets. In `verify_profiles.csv` I vary A's amplitude and estimate uncertainty by deleting one visit at a time. The three center columns measure offsets from the reference in km/s. The fitted long amplitudes are 21.4 ± 6.1 and 15.4 ± 1.3 km/s, respectively.

## Wavelength and time predictions

The main search uses the full interval to select velocities, then tests regions separately. I also ran a stricter check. I selected both velocity paths using only the regions within 360 km/s of the calcium lines. I tested them on pixels more than 400 km/s from those lines. I repeated this in reverse. I refitted the strength of the opposing spectrum in each test region. The scores use disjoint spectral masks, but the same input observations, interpolation and continuum subtraction.

In [the transfer test](verify_reference.json), the calcium-based velocities for TIC 368334842 predict the other regions with ranks 5/4096 and 1/4096. For HD 333425 the ranks are 30/4096 and 1/4096. The first HD 333425 rank is weaker than 0.005. In the reverse direction all four ranks are at most 3/4096. These are control-clock ranks with parameters fixed at the selection from the training region. I use them as supporting evidence only.

After unblinding, I made a separate [chronological comparison](verify_reference.json). I used the original early velocity choices in [orbits.csv](orbits.csv) and estimated free rest spectra from the earlier observations alone. I then predicted later spectra with no refitting. On the four later observations of TIC 368334842 with absolute orbital sine above 0.52, the three-spectrum model reduces weighted squared error by 10.11 against AB, 14.53 against AC and 29.06 against BC. For the five separated observations of HD 333425 it loses 7.17 and 4.64 against AB and AC, even though it wins in both comparisons over all 13 later observations. BCzero retains both short-period amplitudes and removes the wider motion of their center. These gains are model comparisons and do not have a known chi-squared distribution.

## A different test using only three calcium lines

A separate blind analysis covered TIC 445479192 and HD 333425. Run `python3 calcium.py --spectra spectra`. Add `--comparison --controls` after retrieving the comparison spectra with `replay.py --all-tests --download`. This test uses the same Gaia observations. Its B label is positive sine and C negative, the reverse of the sign labels above.

I fit the 854.444 nm calcium line without supplying the three velocity amplitudes from the earlier search. I used 11 starting points. The resulting velocities and widths predict the other lines at 850.035 and 866.452 nm. For each predicted component I remove the local continuum, the two other profiles with independent strengths and first-order changes in their velocities. In a stricter check I also remove free profiles moving at their velocities, described by 30 Fourier harmonics over 1,280 km/s. I used that extra check because one of nine absent tracks in an initial calibration had passed without it. I fixed the check before measuring the target spectra.

| Target | Amplitudes from 854 nm in km/s, A / B / C | Fractions from group signs, B / C | Contrast ratios, B / C |
|---|---|---|---|
| TIC 445479192 | 72 / 119 / 129 | 0.000623 / 0.000580 | 5.57 / 4.43 |
| HD 333425 | 13 / 109 / 110 | 0.000010 / 0.000115 | 6.00 / 6.86 |
| HD 273514, comparison | 15 / 171 / 104 | 0.02135 / 0.000015 | 0.87 / 6.94 |

A retained track required positive strength in each reserved line, positive strength after removing any group, and a one-sided sign fraction at most 0.05/9. I grouped observations at gaps longer than half a day. The test originally sampled signs. The table gives exact fractions after omitting zero-weight groups. The stricter check requires positive strength in each line and a joint strength at least three times its group-deletion error with the projection held fixed. The contrast ratios are strength divided by this error. The comparison target fails the B test. A fitted velocity for that failed track has no physical interpretation.

The additional 288 simulations use broadened copies of 18 Sco, the observed masks and cadences and correlated noise at 0.88 times the formal errors. Two of 192 absent tracks passed the initial test. Neither survived the stricter check. With injected spectral coefficients of 0.16 and 0.18 the complete procedure recovered both faint stars in 15/16 trials for TIC 445479192, 11/16 for HD 333425 and 11/16 for the comparison. The simulations share profiles and assume particular noise and velocity distributions. Sign tests assume symmetric grouped errors.

## Why the HD 333425 disagreement remains

I checked whether a revised long orbit from ground photometry could repair the failed five-observation comparison. Run `python3 hd_diagnostic.py --spectra spectra --trials 256`. Substituting the ground timing fit still loses 8.30 and 4.25 units on that subset. None of the tested variants passes the full comparison. This was an investigation of a known failure.

The test is a poor discriminator in simulations. Using the ground clock with empirical visit residuals, it accepted 39/256 and 52/256 simulations with only one added spectrum, depending on sign. It accepted only 23/256 trials with two added templates of strength 0.15 each, rising to 84/256 at 0.25. It requires positive gains in both comparisons, on the full later block and on its separated subset, and a positive gain on at least four of five individual deletions in the latter. I preserve this negative result. I base the identification on the original two-track spectral test, the conditional searches, the multi-visit comparisons and the separate calcium-line predictions.
