---
id: roman-lmc-four-blended-eclipsing-stars
name: Four faint eclipsing star candidates in the Roman LMC field
short_description: Four faint stars beside brighter neighbours dip by 9 to 34% in 21 hours of Roman images of the LMC.
claim: Four faint stars (F146 AB 23.1 to 23.9) in a small part of the Roman field in the Large Magellanic Cloud dip
  by 9 to 34% for one and a half to three hours, as if one star passes in front of another. Two dip once, one twice
  and one three times within 21 hours.
claim_type: candidate detection
status: candidate
kind: eclipsing-binary
uat:
- Eclipsing binary stars
moving: false
batch_count: 4
discoverer: KammaKamma (@KammaKamma)
discovered_date: '2027-01-01'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/roman-lmc-four-blended-eclipsing-stars/normal.webp
    label: Star A · outside the dip · median image, not north-up
  - src: findings/assets/roman-lmc-four-blended-eclipsing-stars/dip.webp
    label: Star A · in the dip · median image, not north-up
  fov_arcsec: 2.2
  scale_label: 2.2 arcsec
coords:
  ra_deg: 80.316725
  dec_deg: -69.524907
  epoch_mjd: 61374.2356
identifiers:
- Star A (working name of the star shown)
- Stars B, C and D in catalog.csv
summary_rows:
- label: stars
  value: '4'
  dim: all on detector WFI01, within about 75 arcsec
- label: depth
  value: 9 to 34%
  dim: on top of a scatter of 3 to 4% per image
- label: dips seen
  value: A 1 · B 1 · C 2 · D 3
  dim: no secure orbital period for any of them
- label: brighter neighbour
  value: 0.29 to 0.54 arcsec away
  dim: its light stays constant during the dips
- label: brightness
  value: 23.1 to 23.9 mag (F146, AB)
  dim: too faint for Gaia
reproduce:
  command: python3 findings/code/roman-lmc-four-blended-eclipsing-stars/check.py
  files:
  - path: findings/code/roman-lmc-four-blended-eclipsing-stars/check.py
    label: Recomputes every dip, and the neighbour at the same time
  - path: findings/code/roman-lmc-four-blended-eclipsing-stars/catalog.csv
    label: The four stars
  - path: findings/code/roman-lmc-four-blended-eclipsing-stars/dips.csv
    label: All seven dips, with time, depth and length
  - path: findings/code/roman-lmc-four-blended-eclipsing-stars/light_curves.csv
    label: Light curves of the stars and their neighbours
  - path: findings/code/roman-lmc-four-blended-eclipsing-stars/lead_binned.csv
    label: Star A around its dip, three images per point
  data_inputs: Public Level 2 images of Roman WFI program 1018 (F146, detector WFI01), 29 and 30 November 2026, from
    MAST
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope, WFI program 1018
  measured_by: KammaKamma, with the AI system Claude (Anthropic)
  found_by: KammaKamma, with the AI system Claude (Anthropic)
data:
  survey: Roman WFI program 1018
  release: Public data as of 1 January 2027
  usage_rules: Public data via MAST
known_check:
  date: '2027-01-01'
  sources:
  - All Skydex text and data tables, by position, including the large LMC variable star list of 11 December 2026
  - OGLE-III and OGLE-IV lists of eclipsing stars in the LMC, through VizieR
  - AAVSO variable star index (VSX)
  - Gaia DR3 and DR4 source tables
  result: No entry for any of the four stars. A fifth star found in the same test, at 80.313853 -69.526022, was left
    out because Skydex already lists it as RLMCE 01-024612. Gaia has no source at the four positions, only the
    brighter neighbours of C and D. Gaia DR4 flags the neighbour of D as variable and that of C as possibly variable.
    SIMBAD could not be reached and was not checked.
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-lmc-four-blended-eclipsing-stars/lead_binned.csv", "x": "hours", "y": ["flux"], "err": "error"}
    mode: "scatter"
    x_label: "Hours from the middle of the dip"
    y_label: "Brightness (normal = 1)"
    series:
      - label: "Measured"
        style: points
        points:
          [[-4.751, 0.9683, 0.0318], [-4.654, 1.0186, 0.0318], [-4.558, 0.9957, 0.0318], [-4.46, 0.9927, 0.0318], [-4.363, 1.0872, 0.0318], [-4.261, 1.0019, 0.0318], [-4.162, 0.9893, 0.0318], [-4.064, 0.9968, 0.0318],
           [-3.969, 1.0197, 0.0318], [-3.872, 1.0292, 0.0318], [-3.772, 0.9726, 0.0318], [-3.672, 0.9927, 0.0318], [-3.575, 0.9586, 0.0318], [-3.478, 0.9855, 0.0318], [-3.382, 0.9966, 0.0318], [-3.284, 0.9975, 0.0318],
           [-3.185, 1.0077, 0.0318], [-3.085, 1.0363, 0.0318], [-2.99, 0.9901, 0.0318], [-2.893, 0.9844, 0.0318], [-2.797, 0.9418, 0.0318], [-2.697, 1.0178, 0.0318], [-2.601, 0.9955, 0.0318], [-2.498, 0.999, 0.0318],
           [-2.401, 1.018, 0.0318], [-2.299, 0.9998, 0.0318], [-2.201, 1.0272, 0.0318], [-2.105, 1.0003, 0.0318], [-2.009, 0.9593, 0.0318], [-1.912, 0.9906, 0.0318], [-1.813, 0.9863, 0.0318], [-1.716, 0.971, 0.0318],
           [-1.618, 1.0275, 0.0318], [-1.516, 0.9562, 0.0318], [-1.416, 0.9854, 0.0318], [-1.315, 1.0207, 0.0318], [-1.218, 1.0236, 0.0318], [-1.116, 0.971, 0.0318], [-1.017, 0.9437, 0.0318], [-0.919, 0.8978, 0.0318],
           [-0.822, 0.9331, 0.0318], [-0.721, 0.9515, 0.0318], [-0.622, 0.8683, 0.0318], [-0.523, 0.8277, 0.0318], [-0.426, 0.7066, 0.0318], [-0.329, 0.7347, 0.0318], [-0.23, 0.6886, 0.0318], [-0.134, 0.6615, 0.0318],
           [-0.034, 0.7175, 0.0318], [0.069, 0.6972, 0.0318], [0.171, 0.6704, 0.0318], [0.274, 0.7023, 0.0318], [0.37, 0.78, 0.0318], [0.47, 0.8034, 0.0318], [0.567, 0.873, 0.0318], [0.664, 0.8723, 0.0318],
           [0.763, 0.8716, 0.0318], [0.859, 0.966, 0.0318], [0.957, 0.9737, 0.0318], [1.055, 0.9523, 0.0318], [1.153, 1.0117, 0.0318], [1.251, 0.9735, 0.0318], [1.352, 0.9733, 0.0318], [1.45, 0.9752, 0.0318],
           [1.549, 1.0006, 0.0318], [1.649, 1.021, 0.0318], [1.746, 1.0165, 0.0318], [1.842, 1.008, 0.0318], [1.939, 0.9655, 0.0318], [2.038, 0.979, 0.0318], [2.137, 1.01, 0.0318], [2.238, 1.0014, 0.0318],
           [2.337, 1.0576, 0.0318], [2.435, 1.0097, 0.0318], [2.532, 0.984, 0.0318], [2.631, 0.9683, 0.0318], [2.733, 0.9733, 0.0318], [2.83, 0.9696, 0.0318], [2.928, 0.988, 0.0318], [3.027, 0.9991, 0.0318],
           [3.125, 1.0437, 0.0318], [3.229, 0.9522, 0.0318], [3.327, 1.0027, 0.0318], [3.426, 0.9987, 0.0318], [3.525, 1.0431, 0.0318], [3.622, 0.9771, 0.0318], [3.718, 0.9746, 0.0318], [3.815, 0.9654, 0.0318],
           [3.914, 0.9688, 0.0318], [4.012, 1.0723, 0.0318], [4.112, 0.9884, 0.0318], [4.209, 1.1015, 0.0318], [4.311, 1.0167, 0.0318], [4.412, 0.9987, 0.0318], [4.508, 0.9609, 0.0318], [4.606, 1.0069, 0.0318],
           [4.704, 1.0463, 0.0318]]
---

## Plain-language summary

Many stars come in pairs. If we see the orbit from the side, one star can block part of the other's light, and the point of light dims for a few hours. Four faint stars in a neighbouring galaxy, the Large Magellanic Cloud, seem to do that. Each sits close to a brighter star, which makes them easy to miss. They are candidates, because we see only one to three dips of each.

## Introduction

Roman watched a crowded field in the Large Magellanic Cloud for 21 hours on 29 and 30 November 2026, taking an image in the F146 filter about every two minutes. Skydex already holds a list of almost 17,000 variable stars from these images. I used a small piece of the field to test a new program for crowded star fields, and these stars turned up in that test.

## Methods

I took a strip of 752 by 272 pixels from detector WFI01, about one percent of that detector. The program finds about 5,000 usable stars there and fits them all at the same time in each image, so that light from a neighbour is not counted twice. Shifts common to all stars, and changes that depend on where a star falls within a pixel, were removed. I searched one third of the images for repeated box-shaped dips. Six stars passed. One of them was dropped because its signal came from a few jumping values, and one was already on Skydex. I then measured the remaining four again with all 648 images.

## Results

The chart shows star A, which loses a third of its light for about two hours. Times, depths and lengths of all seven dips are in `dips.csv`.

- **A and B:** one complete dip each, 34 and 20% deep. The period is unknown.
- **C:** two dips of about 17 and 15%, 16.5 hours apart. The orbit takes 16.5 hours, or 33 hours if the two dips are two different eclipses.
- **D:** dips of 10, 15 and 9%, about 9.3 hours apart. The alternating depth suggests an orbit of about 18.6 hours. The third dip is cut by the end of the data.

In six of the seven dips the brighter neighbour changes by less than two times its error. During the first dip of C it drops by 1.5% (error 0.6%), which could make that dip look up to a few percent deeper or shallower but cannot replace it. `check.py` prints the average drop in the middle of each dip, so its values are a little smaller than the fitted depths.

## Discussion

The depths are measured after separating the light of close neighbours and may be off by more than the quoted errors. A third, unseen star in the blend could also carry the eclipses. There are no colours and no spectra. The images of 17 November 2026 from the same program do not show these stars on detector WFI01, so they could not be used as a second date. Times are mid-exposure and not corrected to the Sun's centre.
