---
id: roman-1400-j022834-214322-arc-lens-candidate
name: "Thin blue arc beside the red galaxy J022834.2-214322 in Roman images: a possible weakly lensed galaxy"
short_description: "A thin blue arc bends towards a red galaxy: a distant galaxy mildly stretched by gravity, or a foreground one."
claim: "Three Roman F158 exposures of 17 December 2026 show a thin arc 3.4 arcsec long and 0.3 arcsec wide, 2.0 to 2.5 arcsec north of the red galaxy J022834.2-214322 (photometric redshift 0.76), at signal-to-noise 12.1, 10.7 and 6.3. DECam g-band images show the same blue arc independently. It bends towards the galaxy with a radius of curvature of 4.5 arcsec (3.6 to 6.0). Its colours do not fit the redshift of the galaxy. No counter-image and no galaxy group are found, so it is not a classical strong lens. It may be a background galaxy mildly stretched by the red galaxy, or an unrelated thin foreground galaxy. There is no spectrum."
claim_type: candidate
kind: gravitational-arc-candidate
uat:
  - Strong gravitational lensing
  - Gravitational lensing
  - Elliptical galaxies
hunt: strong-lenses-roman
moving: false
discoverer: "KammaKamma (@KammaKamma)"
discovered_date: "2027-01-01"
viewer: figure
images:
  cutouts:
    - src: "findings/assets/roman-1400-j022834-214322-arc-lens-candidate/cutout.webp"
      label: "Roman F158, median of three exposures (N up, E left)"
    - src: "findings/assets/roman-1400-j022834-214322-arc-lens-candidate/cutout_galaxy_removed.webp"
      label: "Roman F158, smooth galaxy light removed"
    - src: "findings/assets/roman-1400-j022834-214322-arc-lens-candidate/cutout_legacy.webp"
      label: "Legacy Surveys DR10, DECam g, r, z (16.6 arcsec field)"
  fov_arcsec: 9.9
  figure: "findings/assets/roman-1400-j022834-214322-arc-lens-candidate/figure.webp"
  figure_caption: "North is up, east is left, and each bar is 1 arcsec. Panels 1 to 3: the three separate Roman F158 exposures (two on detector WFI16 at different places, one on WFI14). Panel 4: their median with the galaxy's smooth light removed; the bright spot next to the centre is left over from the subtraction and is not claimed as an image. Panel 5: DECam colour image of the same field, with a faint blue patch at the arc. Images: NASA/STScI/MAST (Roman), Legacy Surveys / D. Lang (Perimeter Institute) (DECam)."
coords:
  ra_deg: 37.14248
  dec_deg: -21.72272
  epoch_mjd: null
identifiers:
  - "J022834.2-214322"
  - "WISEA J022834.20-214321.3"
summary_rows:
  - label: Arc
    value: "3.4 by 0.3 arcsec"
    dim: "2.0 arcsec from the galaxy at its middle, 2.5 at its ends"
  - label: Seen in
    value: "Roman and DECam"
    dim: "3 of 3 Roman exposures (signal-to-noise 12.1, 10.7, 6.3) and DECam g (about 19)"
  - label: Curvature
    value: "radius 4.5 arcsec"
    dim: "3.6 to 6.0; towards the galaxy, flatter than a circle around it"
  - label: Colours
    value: "not at the galaxy's redshift"
    dim: "12 of 726 galaxies with such colours lie at redshift 0.70 to 0.85"
  - label: Against a strong lens
    value: "no counter-image, no group"
    dim: "A round lens with an Einstein radius above 1.4 arcsec is ruled out"
viewer_data: {}
reproduce:
  command: "python3 findings/code/roman-1400-j022834-214322-arc-lens-candidate/verify.py"
  files:
    - path: findings/code/roman-1400-j022834-214322-arc-lens-candidate/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library)"
    - path: findings/code/roman-1400-j022834-214322-arc-lens-candidate/arc_per_exposure.csv
      label: "Light of the arc in each of the three Roman exposures, with its scatter on blank sky"
    - path: findings/code/roman-1400-j022834-214322-arc-lens-candidate/dr10_catalogue.csv
      label: "Legacy Surveys DR10 sources at the galaxy and at the arc"
    - path: findings/code/roman-1400-j022834-214322-arc-lens-candidate/arc_ridge.csv
      label: "Ridge of the arc in slices along its length"
    - path: findings/code/roman-1400-j022834-214322-arc-lens-candidate/counter_image_test.csv
      label: "Light at the place of the counter-image a round lens would make"
    - path: findings/code/roman-1400-j022834-214322-arc-lens-candidate/colour_matched_redshifts.csv
      label: "Measured redshifts of faint galaxies with colours like the arc"
    - path: findings/code/roman-1400-j022834-214322-arc-lens-candidate/neighbour_counts.csv
      label: "Galaxies with a similar redshift estimate around the target and at random places"
    - path: findings/code/roman-1400-j022834-214322-arc-lens-candidate/results.json
      label: "Quoted numbers"
    - path: findings/code/roman-1400-j022834-214322-arc-lens-candidate/README.md
      label: "Data, method, limits, checks and acknowledgements"
  data_inputs: "Roman WFI F158 images of program 1400 at MAST (level 3 file set r01400_p_v01142024001002_038m21x62y41_f158; level 2 file sets r0140001142024001002_0001_wfi16_f158, r0140001142024001002_0002_wfi16_f158, r0140001142024001002_0003_wfi14_f158); Legacy Surveys DR10 images in g, r, i, z and catalogue with photometric and spectroscopic redshifts (Astro Data Lab)"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, WFI program 1400 (High Latitude Wide Area Survey); Dark Energy Camera (Legacy Surveys DR10)"
  measured_by: "KammaKamma, with the AI system Claude (Anthropic)"
  found_by: "KammaKamma, with the AI system Claude (Anthropic)"
data:
  survey: "Roman High Latitude Wide Area Survey; Legacy Surveys"
  release: "Roman program 1400, exposures of 17 December 2026 UTC, public at MAST; Legacy Surveys DR10"
  usage_rules: "Public data via STScI MAST; Legacy Surveys DR10 is public"
known_check:
  date: "2027-01-01"
  sources:
    - "All Skydex text and data tables (state of 1 January 2027, 16:50 UTC; 300 arcsec)"
    - "lenscat lens compilation (32,838 entries, 60 arcsec)"
    - "NED (30 arcsec)"
    - "Lens list of arXiv:2612.29317 (Zenodo 25235257, 579 entries) and field list of arXiv:2612.33956"
  result: "No lens or arc is reported at this place. NED lists only the galaxy itself (WISEA J022834.20-214321.3) with no references. The earlier Skydex lens entries in this strip (roman-1400-three-lens-candidates, roman-1400-n71-four-image-lens-candidates, roman-p1400-south-f158-two-lens-leads, roman-pid1400-eridanus-j021448-234931, roman-1400-south-three-lens-candidates) do not include it. Both arXiv papers used commissioning fields far from here; the nearest entry of the Zenodo list is 19 degrees away. Not reached - SIMBAD, VizieR, SLED, NASA ADS."
reported_to: "not yet"
---

## Plain-language summary

A red galaxy in new Roman telescope images has a thin, slightly bent streak of blue light beside it. Checks with a ground telescope show the streak is real and is not part of the red galaxy. It is not a textbook gravitational lens. It may be a far more distant galaxy whose image the red galaxy stretches and bends a little, or a thin galaxy in front that happens to lie there.

## Introduction

Roman's High Latitude Wide Area Survey (program 1400) is sharp enough to show arcs 1 to 2 arcsec from a galaxy. Several lens searches of the same public images are already on Skydex, among them roman-1400-three-lens-candidates, roman-1400-n71-four-image-lens-candidates, roman-p1400-south-f158-two-lens-leads and roman-1400-south-three-lens-candidates. This galaxy is in none of them.

## Methods

We searched the level 3 images of program 1400: one full coverage of the XMM-LSS field in F146 (4,660 mosaics) and all mosaics of the southern fields in F158 and F129 (32,664 mosaics of 15,440 sky cells). For every extended galaxy brighter than 21.0 mag (XMM-LSS and the first sixth of the southern cells) or 20.3 mag (the rest, including this one) we subtracted a smooth elliptical model and, separately, the same image turned by 180 degrees, and kept what survived both. Long, thin leftovers lying across the direction to the galaxy were ranked and the best few hundred were looked at by eye.

For this galaxy we fetched the three level 2 exposures, put each on a north-up grid and measured the light inside the arc's outline. The error is the scatter of the same outline on about 700 blank spots. A second, independent rebuild of the exposures showed the same arc. The README describes the five further tests below.

## Results

| | |
|---|---|
| Galaxy | RA 37.14248°, Dec -21.72272°; F158 20.19 mag (AB) |
| Galaxy redshift | 0.76 (0.73 to 0.80), from colours, Legacy Surveys DR10 |
| Arc length and width | 3.4″ and 0.30″ (stars: 0.18″) |
| Distance of the ridge from the galaxy | 2.0″ at the middle, 2.5″ at the ends |
| Radius of curvature | 4.5″ (3.6 to 6.0″), towards the galaxy |
| Signal-to-noise, Roman exposures 1, 2, 3 | 12.1, 10.7, 6.3 |
| Signal-to-noise of the Roman arc shape in DECam g | about 19 |
| Long axis, Roman and DECam | 69° and 69° east of north |
| Colour g-z, arc and galaxy | 0.53 and 3.74 |
| Galaxies with arc-like colours at redshift 0.70 to 0.85 | 12 of 726 |
| Neighbours with a similar redshift within 60″ | 2 (random places: 4.0) |

![Curvature, ground image, counter-image test, colour-matched redshifts and neighbour counts.](findings/assets/roman-1400-j022834-214322-arc-lens-candidate/evidence.webp)

- **The arc is on the sky.** It shows in all three Roman exposures on two detectors. DECam images taken years earlier show blue light of the same shape at the same place.
- **It bends towards the galaxy.** The centre of its curvature lies on the line through the galaxy, but behind it. The arc is flatter than a circle around the galaxy.
- **It is not at the galaxy's distance.** In the COSMOS field, 726 faint galaxies with a measured redshift have colours like the arc. 419 of them are nearer than redshift 0.6 and 258 are beyond 2. Only 12 lie at 0.70 to 0.85.

## Discussion

- **No spectrum.** Nothing shows yet whether the arc lies in front of the galaxy or behind it.
- **Not a classical strong lens.** A round lens would make a second, smaller arc on the other side. None is seen between 0.65 and 1.85″ south. The light there is at most a third of what such a lens predicts, which rules out an Einstein radius above 1.4″. Closer to the centre the test is blind.
- **No group.** Counts of galaxies with a similar redshift estimate are at or below the field average out to 3′.
- **A weak-lens reading fits.** If the source is a straight, thin galaxy behind the red one, the measured bend gives an Einstein radius of 0.9″ (0.7 to 1.1″). That suits one galaxy of this brightness, stretches the source about 1.8 times and makes no second image. The source would then have to lie across the line to the galaxy by chance.
- **A foreground reading fits too.** More than half of the colour-matched galaxies are nearer than the red galaxy. A thin, slightly warped blue galaxy in front would look the same.
- **One Roman filter.** Euclid DR1, Hubble and Webb have no image of this place.
- **The search.** Its hit rate was not measured with artificial lenses. It recovered three known lenses and one published candidate.

A spectrum of the arc would settle it.
