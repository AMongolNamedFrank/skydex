# Tests of the third spectrum

## What the velocities measure

A, B and C are local labels. A has the strongest average absorption. B and C have similar spectra, and the labels can swap when their lines overlap. The velocities are barycentric in km/s, positive for recession. Time t is barycentric TCB Julian date minus 2,455,197.5. One transit is a pass across Gaia’s focal plane. Consecutive transits with gaps no longer than two days belong to one group.

This is an identification in the **light of a known system**. The components are unresolved in the sky image. No new sky position, single-star catalogue identifier, exact stellar mass or coplanar geometry is assigned.

## Selection and chronology

The parent screen used 611,979 published velocity pairs for 27,620 Gaia sources. Both measurements had to be valid. The search used GRVS below 11.6, velocity errors below 12 and 20 km/s respectively, at least six pairs and a maximum separation of at least 70 km/s. This screen used catalogue information from the full mission. HD 197906 passed even with its 17 earlier pairs alone, reaching a separation of 104 km/s.

Of 8,848 ranked targets, 4,108 met the temperature and quality filters for the second search. Of those, 3,990 were rescored and 3,155 remained after prior work and known multiples were excluded. The search checked names for 180. The exploratory route then selected 26 sources for 524 early spectra. Six had possible extra features across wavelength ranges. Only HD 197906 advanced to the test reported here. [screen.csv](screen.csv) identifies those 26 sources. The selections were adaptive. There is no survey-wide discovery probability or estimate of the number of such systems.

The time split was t = 3000. Late timestamps and quality metadata were available before testing, as were aggregate flags and the existence of an astrometric solution. The archive delivered whole files. The initial analysis selected early rows before extracting flux. The later line profiles and numerical sky orbit were reserved. The early model and criteria were recorded privately on 31 December 2026 at 20:19 UTC. These checksums identify the archived files. They cannot establish a public priority date.

| File | SHA-256 |
| --- | --- |
| [epochs.csv](epochs.csv) | `948424561efdea3966836591ff3933ca65dfc430d860ff82f1b153c8e17d674f` |
| [solution.json](solution.json) | `994034217c5b5d62c1cde3a76bd4a3b19b5033e57b037392b894a9be127c5cd6` |
| [predictions.csv](predictions.csv) | `24195a0751d86a91354b91a39842e3e207c72ecaf47e863aed33ef5d80294ee9` |

Require over 780 finite samples with positive errors, no contamination, no deblended CCDs and no other measurement within 0.005 day. The two deblended transits, 33428298392560845 and 96882807057998966, were excluded. That leaves 20 early spectra in 14 groups and 25 late spectra in 12 groups. The independent reanalysis retained both and treated each group as a sampling unit.

## Predicting the later light

The empirical template comes from 18 early spectra of 18 Sco. Three calcium lines set its velocity origin. I removed smooth continuum structure with a Gaussian seven samples wide in standard deviation. The calcium windows extend 251 km/s either side of 850.035, 854.444 and 866.452 nm. The other mask covers regions more than 285 km/s from these wavelengths and more than 0.27 nm from 862.3 nm. Both omit the outer 0.6 nm of the 846–870 nm band.

A follows the long Keplerian orbit. The centre of B and C moves oppositely. The two inner velocities include a short-period oscillation with a second harmonic and a correction for light travel time. The 19 fitted parameters include strengths and broadening for all three templates. The replay starts from the early period search estimates in `model.init`. It refits the target and checks the archived solution. It does not repeat the search across all 27,620 sources.

## Six tests specified before inspecting the later spectra

All six had to pass. The conditional score for C projects out the depths, shifts and broadening of the other two spectra and a constant. Its numerator is the projection onto the remaining C template. The denominator for the amplitude is the squared length of that template. Dividing by the square root instead gives a noise-scaled score. Correlated errors, shared calibration and selection make it unsafe to read these numbers as Gaussian significances.

| Test | Requirement | Result |
| --- | --- | --- |
| Coverage | At least 15 later transits, eight groups and five groups with every pair at least 35 km/s apart | 25 transits, 12 groups and seven separated groups |
| Free peak search | All three within 10 km/s in at least three separated groups, including both signs of C minus B | Four of seven, both signs |
| Faint absorption | Amplitude between 0.10 and 0.30, score over 10, peak within 7 km/s and four groups above 3 | 0.165, 12.02, −2 km/s and seven groups |
| Different wavelengths | Scores over 6 in both masks and over 3 in two of three calcium windows | Other lines 6.58, calcium 9.51. The three windows scored 4.67, 5.95 and 5.72 |
| All later spectra | Score over 10, peak within 7 km/s and stronger than wrong phases | 15.96, −2 km/s. Strongest comparison phase 8.63 |
| Two stars versus three | Summed reduction in weighted squared residual over 25 with gains in at least four groups | 98.14, with gains in all seven |

**What missed.** A search using up to four peaks in 3 km/s steps rejected peaks with rounded amplitude at or below 0.085 or score at or below 4. On 3 June 2018, C was 10.73 km/s away. On 24 November 2018 and 17 September 2019, B lacked a qualifying peak and A missed by more than 10 km/s. The free peak search precedes assignment to the forecasts. It differs from the profile plot.

**Model choice.** The two-star comparison allowed separate velocities, depths and widths for each transit. The three-star fit used the early velocities and widths. The reported gain allows the three depths to change. With depths fixed as well, the gain was 74.32. The separate gains with adjustable depths were 29.02 outside the calcium lines and 27.19 in calcium alone. Only four of the seven individual calcium comparisons favoured three spectra. These are finite optimizations with one family of stellar templates.

**Controls.** The code rotates C by 0.10 to 0.90 cycle in steps of 0.01 while retaining A and B. These are related wrong-phase comparisons. In a separate simulation I sampled early residual spectra by group and added 3 km/s velocity errors. Of 10,000 trials without C, zero passed the combined strength and mask cuts. The same cuts recovered 192 at depth 0.125, 4,976 at 0.15 and 9,814 at 0.190. This tests those cuts only. A single synthetic rehearsal passed all six checks. The experiment cannot rule out every kind of spectral variability.

**Independent challenge.** See [INDEPENDENT.md](INDEPENDENT.md). The absolute B–C separation agreed within 20 km/s in 11 of 12 groups. For the signed separation this fell to 10 of 12, including two swapped assignments. The absolute separation has a strong half-period ambiguity. The sign information and repeated reversals matter. A flexible two-spectrum alternative even won some exploratory wavelength comparisons. No single periodogram or line establishes three stars.

## The second orbit and the limits on precision

The early spectroscopic model gave a 1,234.95-day outer period and eccentricity 0.533. The reserved Gaia positional orbit gave 1,231.10 ± 3.18 days and 0.515 ± 0.019. The periastron time differed by 12.36 days modulo one orbit and the angle by 3.15° modulo 180°. The allowed differences were 100 days, 0.14 in eccentricity, 60 days and 20° respectively. This is a separate measurement channel on the same spacecraft. It tests the long orbit only.

The short period moved from 6.105474 ± 0.000094 days in the early model to 6.105029 ± 0.000080 days in an exploratory two-Keplerian fit to all 45 clean spectra. The quoted errors are local estimates grouped by visit. The shift exceeds either estimate, so I give the result as **6.105 days**. The second fit gives velocity amplitudes of about 64 and 68 km/s for the inner stars and 20 km/s for A. See [refit.csv](refit.csv). None of the early predictions were replaced.

## Checks with other instruments

* [RAVE, 3 October 2007](https://www.rave-survey.org/files/fits/20071003/RAVE_20071003_2044m61_081.fits) gives an integrated velocity compatible with the combined light. The single broad profile could not establish the presence of three spectra.
* [TESS](https://mast.stsci.edu/) sectors 13, 27, 67 and 104 did not give a consistent brightness signal at twice the predicted orbital frequency. The sign of the mean cosine term differed between the two light-curve products.

These checks supply no independent confirmation of the close pair. A strong challenge would be a series of high-resolution observations that track only two spectra through both phases of maximum predicted separation with sensitivity sufficient to recover a third one.

## Could Gaia's scan direction mimic the short orbit?

A second source at an offset on the sky can shift across the spectrograph as Gaia rotates. The difference between the two reported velocities might then depend on the direction of the scan. I compared that explanation with the short orbital period. This supplementary test uses **previously examined velocities**. I fixed its criteria before examining the actual scan angles.

One of 41 velocity pairs lacked a usable angle. I took the absolute velocity difference for the other 40, so the order of the two published velocities does not matter. Sixteen pairs before day 3000 set the coefficients for a 6.105-day oscillation plus the known slow motion. Twenty-four later pairs fall into ten groups. The fitted gap adds the absolute values of a linear function of the long-orbit velocity factor and a sinusoid at the short period. The script compares it with a stationary offset, a linearly drifting offset and versions where the slow and projected parts contribute separate absolute values. It also tries a 12-coefficient model with terms through three times the scan angle.

**The strictest comparison failed.** I required a root mean square error under 10 km/s, less than half that of the best alternative, a lower error with equal group weights and a win in at least two thirds of the groups. The orbital prediction gave 4.95 km/s. The flexible scan model reached 6.97 km/s when fitted directly on the 24 test observations. The orbit won only three of ten groups against that fit. In simulations with Gaussian noise of 4 km/s, even an injected clock passed this demanding comparison in zero of 500 noisy trials.

I added two narrower checks after a simulated-angle pilot showed the low sensitivity, still before looking at the measured angles. The closest static or drifting projection reached 17.94 km/s, even allowing fits on the later observations. In comparisons trained on early data only, the best scan model gave 27.08 km/s and lost in all ten groups. Injected clocks passed these two narrower checks 430 and 496 times in 500 trials. None of the 500 simulated stationary offsets passed either check. These controls disfavor simple geometric contamination. Other instrumental effects remain possible.

The primary and secondary checks use the same pairs. None is a new detection sample. The [scan code](scan.py) contains the exact equations, selection and simulation settings.
