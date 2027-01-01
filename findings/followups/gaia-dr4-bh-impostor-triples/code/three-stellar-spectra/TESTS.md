# How I tested for three sources of starlight

The [parent catalogue](https://doi.org/10.5281/zenodo.25327250) gave me both periods in advance. A catalogue orbit derived from one set of lines and a light curve showing eclipses can come from the same binary, two unrelated systems or three stars in a hierarchy. I tested a more specific prediction. When I follow the dominant spectrum on the long orbit, two different residual patterns should move in opposite directions with the phase of the eclipses. A single set of moving lines does not meet that prediction.

## Selection

I screened two groups of 44 and 75 objects from the 339-object catalogue. I selected them for expected spectral coverage, velocity separation and eclipse information. Of the 119 unique targets, 112 received a numerical score in the first time block. The other seven did not support that calculation. I used the earlier observations to choose promising systems and velocity templates. I asked the same question about several additional systems while developing the search. There is no estimate of occurrence or formal survey-wide false alarm rate.

The accompanying 12-target replay covers the common two-track tests, including nine comparisons and rejections. An additional early pilot used a different test and is outside this replay. The full search also included other SkyDex catalogues. The three systems here are the ones for which I find new evidence of three visible photospheres after follow-up and priority checks.

## Test design

1. Order each [Gaia DR4 RVS time series](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_spectroscopy/ssec_dm_rvs_epoch_spectrum.html) by time. Group adjacent transits separated by at most one day. Assign the first half of the groups, rounding up, to template selection before applying quality cuts. Exclude contaminated transits and all with deblended CCDs, require more than 780 of the 961 samples to have finite flux and positive finite error, and suppress duplicate times.
2. Use 18 Sco as a template. In the dominant star's velocity frame, suppress features common to multiple transits. Test two additional copies with opposite short-period velocities. The assumed velocity of the pair's center can vary against the dominant star. Fix both short velocity amplitudes, the two widths and this common drift before the late test. Timing and the dominant star's published orbit use Gaia information over the whole mission. Only the test spectra were reserved.
3. Score the two signals jointly and with the other one fitted. Repeat by spectral region, removing visits and varying the reference velocity. Compare with incorrect orbital clocks and a single added spectrum. The scores are normalized template matches. The clocks and wavelength tests are correlated. A score of six is not a six-sigma discovery.
4. Test separately whether the pair's measured drift favors the proposed orbit over a moving pair in the foreground or background. This condition is stronger than detecting three stellar spectra.

| Source | Earlier / later spectra | Later groups | Joint score | Conditional scores | Gain over one added spectrum | Separated-phase score |
|---|---:|---:|---:|---:|---:|---:|
| TIC 445479192 | 22 / 18 | 11 | 6.10 | 3.65, 5.00 | 9.47 | 4.11 |
| TIC 368334842 | 18 / 14 | 13 | 6.89 | 6.17, 5.49 | 24.64 | 2.23 |
| HD 333425 | 13 / 13 | 11 | 7.49 | 6.14, 5.45 | 17.18 | 4.14 |

The complete criteria are in `gates` in [lines.py](lines.py). The `pair` and `assoc` fields of [tests.csv](tests.csv) record failures by name. I required a joint score of 5.5, both conditional scores at least 3, at least 10 gain in squared score over one added spectrum, at least 3 on separated phases and the coverage, control-clock, deletion, wavelength and amplitude checks. Only HD 333425 passed all the two-track criteria in the later data. None of the three passed the complete set with the extra drift requirement. I retain those outcomes.

## Reasons to take the additional evidence seriously

- TIC 445479192 missed the gain of 10. With the dominant spectrum plus only one added moving spectrum, a match remains at nearly the expected velocity of the other star on separate visits to the target by a different telescope. The [LAMOST test](OPTICAL.md) made predictions in advance and uses both blue and red wavelengths. The isolated features are seen on different dates, not three clean peaks in every exposure.
- TIC 368334842 missed the separated-phase cut on four later spectra. A [blind implementation](VERIFY.md) recovered both signs and predicted metal lines from information in the calcium region. With freely estimated spectral profiles, adding either member improved predictions on the reserved well-separated visits. The pair also [changes its common velocity](RECOIL.md) as the eclipse timing model predicts.
- HD 333425 passed the two-track test, but its original common-drift score favored the comparison model. One track was weak in a blind search until the other had been fitted. Conditional searches and transfer between wavelength regions supported both signs. The free-profile check on the most separated visits did not give the same support as for TIC 368334842. The original catalogue-period timing test also failed. The revised [ground test](GROUND.md) and [position check](LINKED.md) use additional assumptions.

Across the 12 tested cadences the screening part of the [injection experiments](injections.csv) selected no pairs in 970 single-star, 970 blend and 970 one-orbit realizations. It selected 280 of 970 simulated systems with an unrelated moving pair, with two also passing the simulated drift check. Those contain three spectra by construction. The simulations show why two moving patterns do not by themselves establish binding. On the 11 cadences using the same contrast grid, the screen recovered 146, 490 and 699 of 770 injections at template coefficients of 0.10, 0.20 and 0.30. Template coefficients are not flux fractions. Some experiments use shared noise draws or random seeds. Their counts describe recovery in these specific tests and are not independent samples of the sky.

The Doppler map combines earlier and later spectra for display. Each cell asks how well the residual absorption follows a trial signed velocity amplitude and a constant offset from the assumed pair motion. Each row has maxima on both sides. Adjacent cells share spectra and a template. The same color scale applies to all rows. The narrow dark and bright ridges away from the central region are not additional stars. The velocities in this illustration need not equal those from a three-spectrum fit. Component labels in separate scripts follow the sign conventions given in their accompanying notes.

## Could we see the lines fade in eclipse?

I tried to tell which of the two short-period spectra dimmed during individual eclipses. **This test failed for all three targets.** It uses the same Gaia spectra again and does not contribute to any identification.

I matched exact transit IDs to G photometry. The expected change in normalized absorption is the fractional flux loss divided by the remaining fraction, times the difference between the combined template and the surface being hidden. This ignores differences in passband, surface intensity and velocity across a rotating star. I fitted the uneclipsed spectra outside 0.1 cycles of either eclipse and tested flux losses of at least 2% within 0.09 cycles. Only 9, 4 and 4 exposures qualified, respectively, in 8, 4 and 4 groups. With four groups, even a perfect one-sided sign test cannot beat 1/16.

The original calculation added an empirical residual spectrum to its baseline and reused it in the predicted change. Its noise then enters the two sides of the comparison with opposite signs. When I repeated the whole fit in 384 noise simulations per target, this created large negative scores even with no true change. I discard those scores. Without this residual spectrum the scores in the order above were −1.44, +1.06 and +1.30. The first object disagrees in sign with a simple solar-like occulted spectrum. In the corresponding simple simulations with fading inserted, the mean scores were +1.22, +0.39 and +1.35. This reversal is a genuine discrepancy for that model. Three transits dominate the test. Allowing a common velocity offset measured outside eclipse greatly reduces the predicted signal. Rotation alone does little to explain it. This is a poor test of the eclipse assignment. It cannot resolve which specific surface is hidden. Stars passing each other in velocity near an eclipse also have especially blended lines. The main orbital searches use the differing velocities across many phases and do not use this change-of-depth statistic.

Run [eclipse_lines.py](eclipse_lines.py) with `--spectra spectra --photometry photometry`. Save [TIC 445479192](https://gea.esac.esa.int/data-server/data?ID=505476629519002112&RELEASE=Gaia+DR4&RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&DATA_STRUCTURE=DATAMODEL_GAIA&FORMAT=csv), [TIC 368334842](https://gea.esac.esa.int/data-server/data?ID=536205054631910784&RELEASE=Gaia+DR4&RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&DATA_STRUCTURE=DATAMODEL_GAIA&FORMAT=csv) and [HD 333425](https://gea.esac.esa.int/data-server/data?ID=2029399505107197952&RELEASE=Gaia+DR4&RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&DATA_STRUCTURE=DATAMODEL_GAIA&FORMAT=csv) as `<source_id>_epoch_photometry.csv` in the photometry folder, extracting the CSV if the archive sends a ZIP. I used the Gaia DR4 source IDs in [PRIOR.md](PRIOR.md).

## A mass scale from the short orbits

Do the opposing motions survive if we remove all the spectra taken near eclipse? Run [projected.py](projected.py) with the same four Gaia files as in the main replay. This diagnostic uses data already examined. I retained spectra where the absolute sine of the orbital phase angle from primary eclipse exceeded 0.6. I fitted the three absorption patterns together, allowing each a different constant velocity, width and strength. The two short-period coefficients could each take either sign. I used the original long-orbit shape and initial pair motion and also tried a constant centre and a fitted common motion.

| Target | Spectra / groups | Signed velocity amplitudes, km/s | Projected mass of each star in solar units | Combined range on deleting one group |
|---|---:|---:|---:|---:|
| TIC 445479192 | 24 / 17 | +122, −132 | 1.01, 0.93 | 0.85–1.20 |
| TIC 368334842 | 9 / 8 | +91, −96 | 1.24, 1.18 | 1.07–1.33 |
| HD 333425 | 13 / 12 | +96, −99 | 1.12, 1.09 | 1.03–1.17 |

For a circular orbit the projected mass is the mass times the cube of the sine of the inclination. For the first star it equals the period times the other star's speed amplitude times the square of the sum of both amplitudes, divided by 2πG. Use the absolute amplitudes, a period in seconds, speeds in km/s and the [nominal solar mass parameter](https://www.astronomy.ohio-state.edu/pogge.1/Ast2292/Docs/NominalConstants.pdf) in place of G to express masses in solar units.

Four starting points converged to the same velocity solution for each main fit. The opposing speeds remained above 50 km/s under individual group deletions. The three-component fit lowered weighted squared residuals by about 13, 31 and 48 compared with dropping one short-period spectrum and allowing the remaining short velocity to take either sign. The calculation recovers noiseless injected velocities, and the gain goes to zero when either short spectrum is absent from the injection. This checks the calculation, with no allowance for model error. The separate search simulations above test more realistic cases.

The range in the last column covers both stars over the deletion fits. It is not a confidence interval. Inclination, orbital eccentricity, line shapes and the long-motion prescription matter. For example, holding the centre of TIC 445479192 fixed changes its projected estimates to about 1.22 and 1.24. These are scale estimates for the eclipsing pair. They do not measure the mass of the long-period star or prove that it is bound to the pair.

## Can two stars account for all the absorption?

I repeated the measurement without a stellar template. Run `python3 apertures.py --spectra spectra` on the same Gaia files. The [independent calculation](apertures.py) uses the single-line catalogue solution to place the long-period star A. It puts the pair's centre at half that velocity in the opposite direction, relative to the systemic velocity. For B and C it uses a circular pair with one solar mass apiece and the known eclipse period. This choice was made with the approximate speeds already known. It does not measure masses or test whether the three stars are bound.

For each of A, B and C in turn I fit away the two other spectra. Each can change its shape with both orbital phases, using cubic splines at 14 km/s spacing, multiplied separately by a constant and by each orbital velocity function. I project the light deficit and a ±36 km/s measuring window through the same fit. A positive residual means that the two spectra leave extra absorption along the third path. I compare the absorption with the scatter from deleting whole visits. All three calcium lines contribute with positive sign in every test. No single visit deletion reverses a combined sign.

| Target | Spectra / visits | A | B | C |
|---|---:|---:|---:|---:|
| TIC 445479192 | 40 / 22 | 8.41 | 4.07 | 6.45 |
| TIC 368334842 | 32 / 26 | 6.50 | 4.81 | 6.86 |
| HD 333425 | 26 / 22 | 10.13 | 6.29 | 5.72 |

Values are absorption divided by the grouped jackknife error. They describe the full sample, after selection. They have no assumed Gaussian significance. This method tests three specified paths against a restricted class of two-star spectra. Line profiles with more freedom can absorb part of the signal. The weaker branch in TIC 445479192 is less convincing when the data are split in time. The five separated later spectra of HD 333425 remain a challenge for predictions from the earlier profiles. This check is an independent analysis of the same pixels. It does not replace the chronological tests.

## Could the red star beside HD 333425 put its lines in the wrong place?

Gaia's spectrograph has no slit. An object offset in the scan direction can introduce a [spurious velocity](https://discovery.ucl.ac.uk/id/eprint/10133184/1/aa41008-21.pdf) of about 145 km/s for each arcsecond of separation in that direction. A [red neighbor](https://gea.esac.esa.int/archive/) at 5.87 arcsec, source 2029399505107196928, has 3.68% as much integrated RVS light as the target. For the ratio I used G_RVS 14.219903 versus 10.633856 from Gaia DR4 all_source_rvs. This assumes all its light could enter. Its single-star radial velocity carries a failed validity flag.

I recovered 37 spectra of the neighboring star itself. The 22 clean spectra give a combined calcium correlation peak around −42 km/s, ranging from −50 to −28 for individual lines. The per-exposure noise is high. This is a rough check only. In the 122 usable broad-band measurements the median inside the eclipse windows is essentially identical to that outside them. Integrated G light from this star is only 1.05% of the target's.

I matched scan angles to 25 of 26 clean target spectra. In the three scans with less than 2 arcsec of separation across the scan, the separation along it always exceeds 5.51 arcsec. Even allowing 130–160 km/s per arcsecond and a further ±300 km/s shift, the triplet lines from the neighbor would miss all three calcium centers by over 340 km/s, beyond either star's expected motion. This calculation allows one calcium line to land on another. It does not exclude leakage from other wavelengths or an unresolved blend.

For `python3 apertures.py --field --spectra spectra` I used the mean angles from [Gaia astrometry](linked_positions.csv), the DR4 positions and proper motions, and a tangent plane. Omitting differential parallax at this scale changes offsets by under 0.003 arcsec. Requiring at least 2 arcsec across the scan from the red neighbor leaves 22 spectra in 19 visits. The A, B and C contrasts are 9.19, 4.87 and 4.77. Increasing that threshold to 3 arcsec leaves 13 spectra and gives 2.54, 1.85 and 2.48. Excluding the [3.99 arcsec neighbor](PRIOR.md) as well at the 2 arcsec cut leaves 14 spectra with 2.85, 2.77 and 2.96. In the later 13 spectra alone the aperture test with flexible profiles is weak at 1.34, 1.42 and 0.69. The profiles are difficult to constrain on small sets. The stricter cuts do not independently confirm the detection.

For the neighbor itself save [epoch spectra](https://gea.esac.esa.int/data-server/data?ID=2029399505107196928&RELEASE=Gaia+DR4&RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS&DATA_STRUCTURE=DATAMODEL_GAIA&FORMAT=csv) and [photometry](https://gea.esac.esa.int/data-server/data?ID=2029399505107196928&RELEASE=Gaia+DR4&RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&DATA_STRUCTURE=DATAMODEL_GAIA&FORMAT=csv) as EPOCH_SPECTRUM_RVS.csv and EPOCH_PHOTOMETRY.csv in the same folder. Extract the CSV if the archive returns a ZIP. Run `python3 apertures.py --neighbor DIR` with that directory. The script checks the hashes of the CSV contents. The spectral diagnostic fits a quadratic continuum around each calcium line, using a Gaussian of width 24 km/s and a weight given by the inverse square of each spectrum's median error. The light check uses ±0.04 cycles of either eclipse centre.

A second reduction required more than 2 arcsec across the scan from **both** named neighbors and used fixed line shapes. In 14 spectra on 12 visits the best pair speeds were +100 and −100 km/s. Requiring only CCD normalization flags left nine spectra on eight visits and speeds of +105 and −100 km/s. Replacing a short-period spectrum with the red star's own median spectrum worsened the fit. After training on just eight early spectra clearing both 2 arcsec cuts, the predictions lost to a single added spectrum on five later, widely separated exposures. Restricting four neighbors at once to at least 1.2 arcsec left four groups, all with the same sign of orbital phase. These cuts offer no guarantee against all spectral contamination.

## Can the spectra recover the eclipse periods?

I ran two retrospective searches. The eclipse periods, approximate speeds and results of the other tests were already known to the analysts. The calculations selected their maxima across 0.5–6 days before comparing with the eclipse clocks. Both models assumed symmetric motions about a centre displaced by minus half of the single-lined orbital velocity relative to its systemic velocity. They used 16 phases over a half cycle and a frequency step at most 1/(24 times the full time span). Two identical spectra exchange places every half orbit. I report the full orbital periods under that convention. A match requires a global peak within 0.25 cycles across the time span and a phase difference below 0.06 cycles, allowing exchange.

| Target | Frequencies | Eclipse period (d) | Flexible slow profile (d) | Fixed profiles (d) | Fixed profiles, late only (d) |
|---|---:|---:|---:|---:|---:|
| TIC 445479192 | 75,168 | 1.148316 | 1.92902 | 1.148292 | 1.148292 |
| TIC 368334842 | 82,549 | 3.544639 | 1.09771 | 3.544709 | 3.544988 |
| HD 333425 | 78,831 | 2.851587 | 2.11144 | 2.851648 | 2.851648 |


The first search allowed each line in every exposure an independent quadratic continuum and changes in the depth and velocity of the slow spectrum at three different widths. The pair templates had Gaussian widths of 24 km/s and speeds of 90, 120 and 150 km/s. I subtracted their phase averages. In every case a different period won. I found 10, 2,605 and 523 higher local peaks, respectively, after enforcing a minimum spacing of half a cycle over the time span. In tests on the same cadences, planted Gaussian pairs at a depth of 0.03 gave 4, 0 and 1 successful recoveries out of 16 per star. At 0.10 the counts were 16, 15 and 16. Even a single moving spectrum at 0.10 gave 11, 1 and 7 correct periods. These idealized Gaussian noise tests are small and reuse the same phases and noise across amplitudes.

A separate reviewer used a fixed profile in TIC 368334842. I applied that method to the other two stars after seeing that result. It uses a 25% Gaussian plus 75% Lorentzian profile, fixed across exposures, a quadratic continuum and a fourth speed of 60 km/s. All three peaks met the two tolerances, including on the late halves alone. Of the individual calcium lines, only 854 nm recovered the clock for TIC 445479192, all three did for TIC 368334842 and the two redder ones did for HD 333425. In the early halves only TIC 368334842 passed. The supplementary single-lined orbit for that star also works. This model dependence matters. A period match identifies a repeating change in absorption. It cannot count the stars or by itself distinguish motion from changes in line shape. These secondary checks did not change the original test decisions.

An independent implementation reproduced the maxima. None of the 22, 26 or 22 single-visit deletions changed which clock the fixed-profile search recovered. The result was sensitive to the shape assumptions. In a separate stress test a periodic change in the width and strength of the slow lines alone recovered the known clock in 0, 24 and 29 of 32 simulations, respectively. None matched the actual score or margin over the strongest distant alias. These small conditional tests illustrate a failure mode. They supply no population probabilities.

From the code directory run `python3 apertures.py --spectra spectra --period-scan`. Add `--trials 16` to repeat the injections. These are diagnostics of the same selected observations.

## Can two spectra imitate three calcium tracks?

Run `python3 -B false_pairs.py --spectra spectra --output pairs.json` beside [apertures.py](apertures.py) and [lines.py](lines.py). Supply all 13 compressed epoch tables in [manifest.csv](manifest.csv), as for the all-tests replay. The script checks their decompressed digests. It needs NumPy, pandas and SciPy. Omit `--output` for JSON on stdout. Add `--demo` for 64 trials deliberately chosen to include example 4784. This block cannot estimate a rate. On one CPU thread the full run took about 11 minutes and the demo about 30 seconds.

The table counts preliminary hits in 16,384 simulations per cell. A follows the slow orbit. B and C follow opposing eclipse motions. The model varies line width, velocity, depth and phase, using observed stellar templates and residuals from six comparison sources in blocks matched to the number of exposures per visit.

| Injected spectra | TIC 445479192 | TIC 368334842 | HD 333425 |
|---|---:|---:|---:|
| A | 0 | 0 | 0 |
| A + B | 5 | 4 | 2 |
| A + C | 1 | 0 | 1 |
| A + one companion at twice the period | 0 | 0 | 0 |
| A + one companion at half the period | 0 | 0 | 0 |
| B + C | 21 | 1 | 1 |

These **36 of 294,912** pass a preliminary screen. For each track, the calcium depth divided by its visit jackknife error reaches 3.5, at least two lines contribute positively, and removing any visit leaves positive depth. This screen omits the matched absence ranking. None of the 36 reaches the observed depth of the missing component.

Every hit is regenerated over all 961 pixels. The later pair test uses either the fixed [parameters](orbits.csv) or the pair maximizing the weaker conditional score over 243 earlier choices. Six pass the latter, all with simulated B and C inputs and **no injected A**. Only trial 4784 also passes with the fixed parameters.

| Schedule | Zero-based BC trial | Apparent A depth | Strongest peak within 15 km/s of A |
|---|---:|---:|---:|
| TIC 445479192 | 3371 | 0.0341 | 6/40 |
| | 6420 | 0.0225 | 6/40 |
| | 10424 | 0.0229 | 11/40 |
| | 15106 | 0.0299 | 8/40 |
| | 15469 | 0.0264 | 8/40 |
| TIC 368334842 | 4784 | 0.0339 | 7/32 |

For TIC 445479192 the observed A depth is 0.1004 with 31/40 peaks nearby. For TIC 368334842 it is 0.0606 with 25/32 nearby. The peak comparison is descriptive. All three real objects miss at least one later criterion after the alternative selection. Only HD 333425 passes the fixed later pair test. A zero-drift starting point can trigger an optimizer warning because the later fit uses a minimum drift coefficient of 0.08.

The preliminary screen already uses both time blocks. Comparison sources can contain additional stars. Reused residuals, limited templates and incomplete search selection preclude a survey false-alarm probability. These tests do not establish physical association.

A separate stress test used spectra of 18 Sco on its own observed dates. On the HD 333425 eclipse clock an apparent branch had a ratio of 4.11 but a depth of only 0.00323, compared with 0.03505 in the target. Adding one moving spectrum to the reference gave preliminary hits in 28 of 720 related trials across twelve clocks. All 28 failed both versions of the later test. Letting the slow star's shape vary separately in every line and exposure weakens the signals in all three targets. That test also loses most planted signals. The comparison star and the three selected systems do not define a population false-positive rate.
