# Five narrow peaks around Ceres match water vapour

**Ceres, 18 January 2023.** I find five emission peaks in the combined off-disc light. All five match transitions of gaseous water. Four are particularly convincing. The fifth, at 2.6454 µm, is more sensitive to how I remove scattered light. The pattern persists well away from the bright disc. I think the water identification is strong, but these exposures alone cannot establish where the gas came from.

**Pallas, 1 October 2022, and Hygiea, 1 August 2022.** I find no significant narrow emission in any ring or in either combined spectrum. Fainter emission could be present. All dates are UTC.

![Combined searches, radial brightness of two Ceres lines and the sensitivity to a single line in each ring](lines.png)

## What passed the search

Brightness here and below is integrated over one line, in **nW m⁻² sr⁻¹**. It is a noise-weighted average over the observed sky, with a one-standard-deviation statistical error. A compact patch could be much brighter. The wavelength is the best search grid point in the files, spaced every 0.2 nm. A thousand nm make one µm.

| Ceres peak (nm) | Predicted in file (nm) | Water at rest (nm) | Brightness | Local score | Score without disc subtraction¹ |
|---:|---:|---:|---:|---:|---:|
| 2630.2 | 2630.18 | 2630.597 | 11.0 ± 1.4 | 8.03σ | 7.4σ |
| 2645.4 | 2645.44 | 2645.857 | 7.4 ± 1.4 | 5.44σ | 4.8σ |
| 2679.0 | 2679.01 | 2679.432 | 17.5 ± 1.4 | 12.48σ | 9.7σ |
| 2695.4 | 2695.43 | 2695.852 | 10.7 ± 1.4 | 7.52σ | 5.4σ |
| 2710.8 | 2710.74 | 2711.165 | 16.8 ± 1.5 | 11.47σ | 7.0σ |

¹ Same samples and weights, omitting the correction for the disc's narrow spectral features. The search still removes a smooth background.

These are transitions in the asymmetric stretch band of ordinary water (H₂¹⁶O, 001 → 000). The five peaks are within about 0.06 nm of the predictions, much less than the assumed 0.90 nm instrumental width. This agreement does not give 0.06 nm absolute wavelength accuracy.

The strongest peak anywhere around **Pallas** was 9.8 ± 2.8 at 2709.2 nm, 3.56σ in the 0.35–0.65″ ring. Around **Hygiea** it was 7.1 ± 2.1 at 2699.6 nm, 3.45σ in the outermost ring. In their combined spectra the largest excursions were respectively 2.9 ± 1.2 at 2621.4 nm and 2.3 ± 0.9 at 2677.8 nm. Searching many wavelengths readily produces peaks this large.

## How far out?

Distances start at the apparent edge of each disc. Each entry gives **the highest single-line score / the fixed water-pattern score** in σ. Bold scores passed both the numerical threshold and the three-exposure check. The last column measures Ceres at one fixed wavelength even where it falls short.

| Beyond limb (arcsec) | Ceres | Pallas | Hygiea | Ceres 2679.0 nm brightness |
|---|---:|---:|---:|---:|
| 0–0.15 | 4.14 / 4.09 | 2.87 / −0.07 | 2.15 / −1.14 | 37.7 ± 12.0 |
| 0.15–0.35 | **8.16 / 9.20** | 2.42 / 1.05 | 2.87 / −0.41 | 35.8 ± 4.5 |
| 0.35–0.65 | **8.37 / 10.72** | 3.56 / 1.35 | 2.57 / 0.31 | 27.6 ± 3.3 |
| 0.65–1.00 | **8.58 / 12.13** | 2.73 / −0.29 | 2.60 / 0.08 | 19.6 ± 2.3 |
| 1.00–1.40 | **9.34 / 10.79** | 2.71 / 1.51 | 2.38 / −2.05 | 15.5 ± 1.7 |
| 1.40–1.80 | 4.66 / **7.34** | 3.09 / 1.61 | 2.66 / −2.80 | 9.2 ± 2.1 |
| 1.80–field edge | 3.15 / 3.70 | 2.53 / 1.94 | 3.45 / 0.26 | 12.5 ± 4.7 |
| All off-disc | **12.48 / 14.69** | 2.45 / 2.23 | 2.68 / −1.71 | 17.5 ± 1.4 |

For Ceres the two strongest lines pass individually from 0.15 to 1.40″. The 2630 and 2695 nm lines also pass in the three rings from 0.35 to 1.40″. The 2645 nm peak passes only when combined. The pattern reaches the 1.40–1.80″ ring. Neither the innermost ring nor the outer corners alone establish a detection. The combined result uses the same photons as the rings.

## How faint a line could I see?

Each pair gives the injected line brightness recovered **50% / 90%** of the time across the band. Use the second number for a line that would usually be found. These limits apply to one isolated, unresolved line filling the sampled part of the aperture uniformly. They are not confidence bounds on a particular source.

| Beyond limb (arcsec) | Ceres | Pallas | Hygiea |
|---|---:|---:|---:|
| 0–0.15 | 60.1 / 80.4 | 73.0 / 98.6 | 79.2 / 100.9 |
| 0.15–0.35 | 21.8 / 28.0 | 24.9 / 32.5 | 20.8 / 26.4 |
| 0.35–0.65 | 16.2 / 20.4 | 12.6 / 15.7 | 10.8 / 13.9 |
| 0.65–1.00 | 11.1 / 13.9 | 9.8 / 12.6 | 6.0 / 7.9 |
| 1.00–1.40 | 8.0 / 10.5 | 9.3 / 12.0 | 6.1 / 7.8 |
| 1.40–1.80 | 10.1 / 13.3 | 9.2 / 11.5 | 5.7 / 7.4 |
| 1.80–field edge | 22.6 / 29.0 | 11.8 / 14.5 | 9.7 / 12.6 |
| All off-disc | 6.8 / 8.7 | 6.1 / 7.7 | 4.2 / 5.5 |

I tried 600 wavelengths per aperture with random positions between grid points. I added the response of a fake line through the detector-row filters to the real data, holding masks, weights and noise calibration fixed. I solved for the minimum input that passed both rules within 0.4 nm. At five times the median error, the combined spectra recovered 53%, 53% and 54%. At seven times, they recovered 96%, 99% and 96%.

I also added lines directly to the calibrated detector samples at each estimated 90% limit, before rejection and weighting. I reran the reduction with six widely separated lines per pass and the original noise calibration. The combined spectra recovered 89, 86 and 85 out of 96 respectively. Across individual rings the counts were 82–91 out of 96. The median measured increase was 99–100% of the input. These trials reuse the same noise and include the real peaks, so the quoted fractions are approximate.

## Could it be an artefact?

**The biggest risk is light from the bright disc.** It carries narrow solar absorption lines. Subtracting a slightly shifted or overly deep copy can leave apparent emission. All three pointings share the instrument and calibration. Repetition alone cannot exclude this, especially for the 2645 nm feature. The errors above describe spectral scatter and exclude uncertainty in the scattered-light model.

Three checks favour real off-disc emission.

- The median Ceres background falls from about 2,460 to 145 MJy/sr between the 0.15–0.35″ and 1.00–1.40″ rings. The 2679 nm line falls only from 35.8 to 15.5 in the same rings. Simple leakage in fixed proportion to the background would fall much faster.
- I repeated the fits more than 0.65″ beyond each limb using only completely unflagged pixels. I fitted a straight background and a line together in each detector row, dropped outlying row fits and gave the remaining rows equal weight. I used no disc spectrum. In wavelength order the Ceres peaks scored 7.2, 4.8, 10.1, 6.2 and 8.7σ. Every peak was positive in each of three pointings and in separate odd and even slice groups. At 2679 nm the three measurements were 15.2 ± 2.5, 16.9 ± 2.6 and 14.9 ± 2.6. Neither comparison object exceeded 2σ at any of those five positions in its combined alternative fit.
- The strongest negative single-line excursion anywhere was −3.60σ. The combined Ceres water pattern scored 14.69σ at the predicted shift. Moving the pattern by at least 1.25 nm in either direction gave at most 5.57σ. The other two objects lack the pattern. The shifts overlap, and the pattern reuses the individual lines. These are consistency checks, not independent probabilities.

The simple water model also predicts appreciable light near 2693.4, 2666.7 and 2719.9 nm on Ceres. I find only 0.2, 1.2 and 1.3σ there. The model gets some relative strengths wrong. I would use the matching wavelengths for identification and would not infer a temperature or gas production rate from the fitted pattern.

## How I measured significance

I saved [the search plan](PLAN.md) before looking at spectra or scores. I checked all 18 calibrated files from programme 1244. NRS1 ends below 2.431 µm. I used all three NRS2 pointings per object and the sky positions and wavelengths embedded in each file. I fitted a blurred disc edge to broadband light with a common brightness gradient across each object's three pointings. I used circular radii of 0.330″, 0.180″ and 0.108″ from [JPL Horizons](https://ssd-api.jpl.nasa.gov/doc/horizons.html). A sample entered a ring according to its centre. I kept partial rings out to the furthest usable samples, 2.40″, 2.97″ and 2.54″ beyond the respective limbs. The [IFU sampling](https://jwst-docs.stsci.edu/jwst-near-infrared-spectrograph/nirspec-observing-modes/nirspec-ifu-spectroscopy) is roughly 0.1″. Light from either side of a ring boundary can mix.

I excluded unusable, saturated and non-finite samples, clipped large outliers and fitted a sliding straight background over 25 detector pixels, about 10 nm. I subtracted the fractional fine structure measured inside 85% of the disc radius, scaled to that local background. I weighted by inverse variance using the supplied errors plus 1.8% of the background in quadrature to reduce the influence of bright regions. I summed on a 0.05 nm grid and corrected the fitted brightness for losses from background removal.

I searched 2600–2750 nm for a Gaussian line 0.90 nm wide at half height, about 2.25 pixels, close to the [G235H resolution](https://jwst-docs.stsci.edu/jwst-near-infrared-spectrograph/nirspec-instrumentation/nirspec-dispersers-and-filters). I divided the weighted line signal by its propagated noise, removed the median across wavelengths and measured the remaining scatter as 1.4826 times the median absolute deviation, with a floor of one. This uses the combined data's own scatter. The raw scores have a negative offset in many apertures, possibly because pixel errors depend on signal. I kept the stricter requirement that each exposure's contribution be positive even before recentring.

For the water test I used the 50 strongest predicted lines from a simple model using [HITRAN](https://hitran.org/hapi/) transition data, 40 K initial populations, sunlight approximated by a 5778 K blackbody and one absorption followed by emission. I used 600 circular shifts spaced by 0.25 nm to estimate the score's baseline and scatter in the same way. I did not optimise the shift. I combined Horizons range rates from JWST with the wavelength multiplier actually applied in each file. Disabling that multiplier in memory verified its sign. The effective offsets from laboratory wavelengths correspond to −47.0, −22.6 and +45.5 km/s respectively. The bright disc spectra independently shift by about +0.15 and +0.80 nm relative to Ceres, consistent with the ordering and scale.

I allowed a 1% chance of any false alarm under a Gaussian noise model. Dividing 0.01 by 3 targets × 8 apertures × (751 wavelengths + 1 pattern) gives a **one-sided threshold of 4.871σ**, plus the repeat requirement. Even the weakest of the five combined Ceres peaks has a nominal trials-adjusted probability below 0.0005 under that model. The scores are local. The limited wavelength span cannot verify such rare noise tails, and systematic errors could make the actual probabilities much larger.

## Scope and reproduction

I did not reprocess raw ramps, model the telescope's full scattering pattern, fit irregular limb shapes, test other epochs or search a catalogue of alternative molecules. Sensitivity to broad lines, jets or variable emission could be different. The data do not establish emission all the way to the field edge.

Run `bash run.sh` here with Python 3.13. It uses the local virtual environment, cached public reference tables and cached detector coordinates. [Full scan](work/scan.csv) and [aperture summary](work/apertures.csv) give unrounded results. [Primary search](search.py), [injections](inject.py) and [alternative extraction](independent.py) contain the tests. The scripts use the supplied exposures and public instrument, ephemeris and molecular data. No earlier target analyses were used.
