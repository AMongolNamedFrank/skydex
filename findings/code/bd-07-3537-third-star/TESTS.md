# How to distinguish the third star from a spurious peak

The stars labelled A and B have large velocities that change sign on the known 4.62-day orbit. C has a narrower pattern of stellar lines. It persists as A and B exchange sides. The decisive question is whether C can be explained by imperfect removal of A and B, moonlight, stationary contamination or another image of the same star.

## 1. Predict the lines before measuring them

The [screen](screen.csv) covers 192 selected exposures at 96 Gaia source IDs. There were 190 usable initial profiles and 92 scored sources. The target choice was adaptive. Two FEROS exposures, March 30, 2013 and May 31, 2015, suggested the extra pattern. Both raised concerns about moonlight. They do not count as tests of the forecast.

In a private record on December 31, 2026 at 20:25 UTC, the analysis fixed [the predictions](forecast.csv), the scoring code and the thresholds before inspecting the remaining 18 target spectra. This was an internal record, without public preregistration. The forecast file has SHA-256 `5b8dba737e82221b52d2519727baa71ada4c134e72d69b5a1e5198d574fcf61b`. [The orbital calculation](orbit.py) uses the Gaia DR3 SB2 eccentric orbit at the barycentric midpoint of each exposure. Its phase zero is periastron. The column `phase` in the forecast file gives the illuminated fraction of the Moon.

The primary test used exposures with archive signal-to-noise ratio at least 30 and both predicted binary velocities at least 38 km/s from −9 km/s. [The extraction](spectra.py) fits broadened 6200 K and 5400 K templates, searches the residual using a 5400 K template within 8 km/s of −9, then fits all three with a 5000 K template for C. These temperatures define filters. They do not measure stellar temperatures. The accepted signal must survive both wavelength halves, have positive contributions from at least 20 of 23 bands, beat all 52 displaced searches and stay separated after refitting. See `one` in spectra.py and `decision` and `confirm` in [reproduce.py](reproduce.py) for every threshold and the joint requirements on nights, velocities, strength and lunar geometry.

| Exposure group | Passed | How it was used |
|---|---:|---|
| FEROS screen | 2/2 | Chose the target and C velocity |
| FEROS reserved, selected | 8/8 | Six nights, first test |
| HARPS reserved, selected | 5/5 | Five nights, second instrument |
| Reserved outside selection | 2/5 | One additional success per instrument |

The three unsuccessful exposures are HARPS on February 15 and twice on April 7, 2015. The patterns overlap. The velocities in those three fits carry no weight in the claim. [Injections into simulated blends](calibration.csv) used two observed stellar standards. At third-template coefficients 0, 0.025, 0.050 and 0.062 the recovery counts were 0, 8, 35 and 39 per 39 cases. Recovery in these mixtures uses the internal per-exposure criteria and velocity accuracy within 4 km/s. Adding the final displaced-search and separation checks gives the same counts. These coefficients do not give a calibrated light ratio. The tests share templates and spectra. Local contrasts and sign probabilities do not estimate the survey-wide false-alarm rate.

## 2. Remove the orbital assumptions

A separate analysis searched the same spectra for peaks without knowing the predicted tracks at detection or subtracting a binary. [The independent method](blind.py) estimates broadening functions over 40 Å blocks between 4000 and 6800 Å. It uses three templates and four smoothing scales. Alternating blocks nominate and test peaks. A sign-flip tail for the test blocks is multiplied by the number of proposals, 689, and capped at one. This calculation assumes sign symmetry and independent blocks under the null. The exposures and template errors can be correlated.

The primary profile uses 5800 K and 2 km/s smoothing. A usable triplet needs three verified peaks with at least 20 km/s separation and dips of at least 15% between them. The program labels them A, B and C by height after detection. It picks the same 17 exposures as the first method. None of the 14 simulated single or binary controls acquired an extra peak. The two measured broad peaks agree with the forecast to within 7.7 km/s. C stays at least 25.2 km/s from either. The two C measurements differ by a median absolute 0.14 km/s and a maximum 0.52 km/s.

The [table](blind_peaks.csv) gives peak velocities `va, vb, vc`, widths at half prominence and conditional standard deviations `sda, sdb, sdc` from 2,000 block resamples. The median for C is 0.12 km/s. This excludes common calibration errors, template mismatch, uncertainty in choosing peaks and line blending systematics. No acceleration or orbit for C is inferred from this precision.

A [direct stack](lines.py) starts from 1,920 isolated model line positions. In each usable exposure the absorption at C is deeper than the adjacent wings in all three wavelength bands. The bands share the velocities found in the profile search. A [reflected sunlight calculation](moon.csv) misses C by at least 8.26 km/s and by more than 15 km/s in 11 of 17 exposures. Moonlight may still bias individual visits.

## 3. Give Earth-based contamination a chance to win

The planned comparison failed in FEROS. [The code](earth.py) estimates component spectra in Fourier space, leaving out one exposure at a time in each of 19 wavelength ranges. These errors condition on velocities estimated using the spectra being predicted. The table gives pooled squared prediction error relative to a two-star baseline. Smaller is better. Both reductions interpolate invalid samples, normalize the flux, clip it to [0, 1.3] and remove a smooth continuum. The extra mask applies only to the last two rows.

| Instrument and pixels | A + B + C | A + B + Earth |
|---|---:|---:|
| FEROS, standard | 0.936 | **0.909** |
| HARPS, standard | **0.769** | 1.149 |
| FEROS, spike mask | **0.865** | 0.971 |
| HARPS, spike mask | **0.765** | 1.153 |

The spike mask was chosen after the failure. It interpolates over bright excursions above 1.15 in normalized flux and their immediate surroundings. It cannot turn the first test into a success. The following cross-instrument comparison also came after that failure.

With the standard preprocessing, no extra mask and the Earth component retained, transferring C from HARPS to FEROS lowered error by 7.04% across 19 of 19 bands. Transferring C from FEROS to HARPS lowered pooled error by 14.54%, with 17 of 19 bands improving. Separately, in the A + B + C model each instrument gives a peak lag for C against the same 5000 K PHOENIX template. These lags differ between instruments by at most 1 km/s in each of the 19 bands. A near-constant barycentric C performs similarly. See [the errors](earth.csv) and [the transfer comparison](transfer.csv). The evidence for a distinct photosphere rests on this repeatable absorption spectrum, its separation from A and B, and the second instrument. The measured changes in C alone cannot establish motion.

## 4. A separate check against two reference stars

[frames.py](frames.py) uses 510 absorption lines shared by observed spectra of HIP 79672 and HD 10700. It measures lines in two stretches from 4380 to 4790 Å and from 4930 to 5240 Å. This check uses existing observations, binary velocities predicted from Gaia DR3 and a fixed −9 km/s for C. It avoids subtracting a model binary. The two binary peaks and a local maximum near −9 km/s appeared in all 15 exposures meeting the original signal-to-noise and predicted separation cuts. This count includes both initial screening observations. It is a stricter subset of the 17 triplets in the independent blind analysis.

Across four groups with different instruments or observing dates, the weakest group’s contrast at −9 km/s was 0.0257. The best common offset between −140 and +140 km/s gave 0.00085 for Earth and 0.00098 for reflected sunlight using the same weakest-group test. With only the eight reserved FEROS exposures, an Earth offset near −66 km/s did better than the stellar value. In five of these eight exposures, the shifted terrestrial velocity fell within 3 km/s of a measured binary peak. The absence of a common terrestrial velocity across groups is more informative than that restricted comparison.

**Contrary evidence.** The extra star did not show the predicted narrow absorption in a test of the three infrared calcium lines in FEROS. Only 4 of 10 selected exposures showed positive mean contrast at that velocity. Missing pixels affected part of one line but do not cover the predicted center. A later test with 120 weaker infrared lines gave positive contrast on 10 of 10 visits. This test shared a template family with the initial analysis and was chosen after the failure. The calcium discrepancy remains unexplained. The identification rests on the optical spectra.

## 5. What Gaia did and did not recover

An independent analysis used 24 Gaia DR4 RVS transits in 19 day groups. It developed tracks using the calcium triplet and tested them on weaker lines at least 420 km/s from the triplet lines. The calcium analysis used the DR4 binary orbit as a starting point and had no ESO velocity for C. [gaia.py](gaia.py) uses the saved predictions, the target and a separate 18 Sco reference. The letters C and M below denote proposed extra tracks in this test. They do not assign either track to the ESO star.

| Frozen test | Positive measurements | Adjusted tail | Verdict |
|---|---:|---:|---|
| Binary A | 21/21 | 0.002 | Recovered |
| Binary B | 21/21 | 0.002 | Recovered |
| Extra track near −34 km/s | 6/15 | 1.000 | Failed |
| Extra track from varying calcium peaks | 3/5 | 1.000 | Failed |

The extra tracks failed. Neither tested the narrow ESO spectrum at its measured velocity. The nearest eligible fixed-track test was 2.09 days from a separated ESO exposure and proposed −34 km/s. The nearest eligible varying-track test was about 252 days from any separated ESO exposure. A later exploratory search suggested a moving weak pattern. Its strength fell when the model also removed stationary structure. This cannot serve as confirmation or as a measurement of C's orbit.

## 6. Other observations with too little separation

Two additional archival checks were inconclusive. The [RAVE observation from April 15, 2009](https://www.rave-survey.org/files/fits/20090415/RAVE_20090415_1308m09_062.fits) has roughly 40 km/s resolution. At that binary phase the stellar features blend. A check with the later ESO signal fixed slightly favored a binary-only fit and was sensitive to the assumed velocities. This single spectrum cannot identify C. The catalogue classification is discussed in [PRIOR.md](PRIOR.md).

Gaia DR4 also provided epoch astrometry and G-band fluxes for this same source. Only two qualifying visits caught significant dimming, and they scanned in almost the same direction. They could not locate a separate star. These two auxiliary checks are outside the replay code and supply no confirmation. The evidence comes from FEROS and HARPS.

## What would change the conclusion?

A reproducible instrumental or scattered-light model that creates all three profiles, the changing separations and the absorption pattern shared by both instruments would challenge the identification. A previous source-specific identification would change the claim of novelty. A useful next test would measure C on new high-resolution spectra at widely separated binary velocities, with a simultaneous sky spectrum. A sustained motion of C opposite the binary's center of mass would test physical association. A projected field star remains possible.
