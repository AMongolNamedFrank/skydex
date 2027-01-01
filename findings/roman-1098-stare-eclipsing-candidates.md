---
id: roman-1098-stare-eclipsing-candidates
name: 29 eclipsing star candidates in two Roman stare fields
short_description: 29 stars dip by 5 to 39% in two-day Roman stares; 16 dip more than once and 13 have a period.
claim: 29 stars in two fields watched by Roman for two days each in December 2026 show dips of 5 to 39% that look
  like one star passing in front of another. 16 dip more than once, and 13 have a likely orbital period between
  5.7 and 33.5 hours.
claim_type: candidate detection
status: candidate
kind: eclipsing-binary
uat:
- Eclipsing binary stars
moving: false
batch_count: 29
discoverer: KammaKamma (@KammaKamma)
discovered_date: '2026-12-31'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/roman-1098-stare-eclipsing-candidates/normal.webp
    label: F2-10-2300 · outside the dips · average of 8 images
  - src: findings/assets/roman-1098-stare-eclipsing-candidates/dip.webp
    label: F2-10-2300 · in the dips · average of 8 images
  fov_arcsec: 5.6
  scale_label: 5.6 arcsec
coords:
  ra_deg: 136.719001
  dec_deg: -70.22576
  epoch_mjd: 61392.6252
identifiers:
- Roman J090652.56-701332.7
- F2-10-2300 (working name of the star shown)
summary_rows:
- label: stars
  value: '29'
  dim: 26 near RA 136, Dec -70 · 3 near RA 84, Dec -34
- label: dip more than once
  value: 16 stars
  dim: 13 of them with a likely period
- label: one whole dip seen
  value: 4 stars
  dim: period unknown
- label: one dip cut by a gap
  value: 9 stars
  dim: least certain group
- label: depth
  value: 5 to 39%
- label: brightness
  value: 15.7 to 23.3 mag (F129, AB)
  dim: 13 of the 29 are in Gaia DR4
reproduce:
  command: python3 findings/code/roman-1098-stare-eclipsing-candidates/check.py
  files:
  - path: findings/code/roman-1098-stare-eclipsing-candidates/check.py
    label: Recomputes every dip from the light curves
  - path: findings/code/roman-1098-stare-eclipsing-candidates/catalog.csv
    label: The 29 stars, with periods and Gaia data
  - path: findings/code/roman-1098-stare-eclipsing-candidates/dips.csv
    label: All 70 dips, with time, depth and length
  - path: findings/code/roman-1098-stare-eclipsing-candidates/earlier.py
    label: Times the dips of 5 December
  - path: findings/code/roman-1098-stare-eclipsing-candidates/light_curves.csv
    label: Light curves of the 29 stars
  - path: findings/code/roman-1098-stare-eclipsing-candidates/images_4_5_december.csv
    label: Brightness in the images of 4 and 5 December
  - path: findings/code/roman-1098-stare-eclipsing-candidates/lead_folded.csv
    label: The star in the chart, folded on its period
  data_inputs: Public Level 4 source catalogues of Roman WFI programs 1098 (F129) and 1097 (F106, F158, F184), from
    MAST
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope, WFI programs 1097 and 1098
  measured_by: KammaKamma, with the AI system Claude (Anthropic)
  found_by: KammaKamma, with the AI system Claude (Anthropic)
data:
  survey: Roman WFI programs 1097 and 1098
  release: Public data as of 31 December 2026
  usage_rules: Public data via MAST
known_check:
  date: '2026-12-31'
  sources:
  - Gaia DR4 source table, eclipsing binary table and variability classes
  - All Skydex data tables, by position
  - The public roman-1400 lists on GitHub (phyous)
  - AAVSO variable star index (VSX), all 29 positions, checked 2027-01-01 after publication
  result: None of the 29 is in the Gaia DR4 table of eclipsing binaries; stars that are were removed. Gaia DR4 flags
    six as variable. Its automatic classifier already sorts two of them, F2-9-117 and F2-15-77, under eclipsing
    stars, but gives no orbit. One star, F2-16-909, appears as an unnamed row in two Skydex search tables, without
    a claim. VSX lists three of the 29, all from Gaia DR3. F2-9-117 was already known there as an eclipsing star
    with a period of 11.152 hours. F2-14-39 and F2-15-77 are listed as RS CVn variables, without a period. The
    other 26 are not in VSX. SIMBAD could not be reached and was not checked.
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-1098-stare-eclipsing-candidates/lead_folded.csv", "x": "orbit_fraction", "y": ["flux_psf"], "err": "error"}
    mode: "scatter"
    x_label: "Fraction of the orbit"
    y_label: "Brightness (normal = 1)"
    series:
      - label: "Measured"
        style: points
        points:
          [[-0.2496, 0.9979, 0.0122], [-0.2438, 1.0113, 0.0122], [-0.2427, 0.9995, 0.0122], [-0.2419, 1.0008, 0.0122], [-0.2413, 1.0129, 0.0122], [-0.2386, 0.9981, 0.0122], [-0.2292, 1.0039, 0.0122], [-0.2281, 0.9912, 0.0122],
           [-0.2273, 0.9971, 0.0122], [-0.2267, 1.0356, 0.0122], [-0.2239, 1.0118, 0.0122], [-0.2145, 1.0116, 0.0122], [-0.2135, 1.0056, 0.0122], [-0.2127, 0.9901, 0.0122], [-0.212, 1.0118, 0.0122], [-0.2093, 0.9953, 0.0122],
           [-0.1999, 1.0148, 0.0122], [-0.198, 0.9905, 0.0122], [-0.1974, 1.0023, 0.0122], [-0.1947, 1.0084, 0.0122], [-0.1853, 1.0152, 0.0122], [-0.1834, 1.002, 0.0122], [-0.1828, 1.0068, 0.0122], [-0.182, 1.0082, 0.0122],
           [-0.1801, 1.0099, 0.0122], [-0.1707, 1.0039, 0.0122], [-0.1688, 1.0017, 0.0122], [-0.1682, 1.0038, 0.0122], [-0.1674, 1.0233, 0.0122], [-0.1655, 0.9952, 0.0122], [-0.1561, 1.0048, 0.0122], [-0.1542, 1.0261, 0.0122],
           [-0.1536, 1.001, 0.0122], [-0.1528, 1.0068, 0.0122], [-0.1509, 0.9961, 0.0122], [-0.1415, 0.9951, 0.0122], [-0.1396, 0.9866, 0.0122], [-0.139, 0.9911, 0.0122], [-0.1382, 1.0106, 0.0122], [-0.1363, 1.0089, 0.0122],
           [-0.1269, 1.0056, 0.0122], [-0.125, 1.0066, 0.0122], [-0.1244, 1.0025, 0.0122], [-0.1236, 0.9838, 0.0122], [-0.1216, 0.9988, 0.0122], [-0.1123, 0.9987, 0.0122], [-0.1104, 1.0027, 0.0122], [-0.1098, 1.0096, 0.0122],
           [-0.109, 0.9982, 0.0122], [-0.107, 1.0139, 0.0122], [-0.0977, 0.9897, 0.0122], [-0.0958, 0.9877, 0.0122], [-0.0952, 0.9979, 0.0122], [-0.0944, 0.9947, 0.0122], [-0.0924, 1.0142, 0.0122], [-0.0811, 0.996, 0.0122],
           [-0.0805, 0.9927, 0.0122], [-0.0798, 0.9871, 0.0122], [-0.0778, 1.0001, 0.0122], [-0.0665, 0.9835, 0.0122], [-0.0651, 1.0316, 0.0122], [-0.0632, 1.0034, 0.0122], [-0.0584, 0.9831, 0.0122], [-0.0505, 0.9904, 0.0122],
           [-0.0486, 0.9772, 0.0122], [-0.0438, 0.9533, 0.0122], [-0.034, 0.8818, 0.0122], [-0.0292, 0.8282, 0.0122], [-0.0194, 0.7473, 0.0122], [-0.0184, 0.741, 0.0122], [-0.0146, 0.7188, 0.0122], [-0.0048, 0.6641, 0.0122],
           [0, 0.652, 0.0122], [0.0099, 0.6793, 0.0122], [0.0146, 0.6977, 0.0122], [0.0293, 0.8527, 0.0122], [0.0439, 0.9487, 0.0122], [0.0585, 0.9883, 0.0122], [0.0731, 0.9719, 0.0122], [0.0877, 0.9955, 0.0122],
           [0.089, 1.0126, 0.0122], [0.1023, 0.9974, 0.0122], [0.1036, 0.9925, 0.0122], [0.1182, 1.0062, 0.0122], [0.1328, 0.9914, 0.0122], [0.1474, 1.0091, 0.0122], [0.1475, 1.0051, 0.0122], [0.162, 1.0189, 0.0122],
           [0.1621, 1.0051, 0.0122], [0.1766, 1.0038, 0.0122], [0.1767, 0.9881, 0.0122], [0.1897, 1.014, 0.0122], [0.1898, 0.9836, 0.0122], [0.1912, 0.9923, 0.0122], [0.1913, 1.0209, 0.0122], [0.2045, 0.9837, 0.0122],
           [0.2058, 1.0036, 0.0122], [0.2059, 1.0095, 0.0122], [0.2191, 1.0079, 0.0122], [0.2205, 0.9873, 0.0122], [0.2205, 1.0048, 0.0122], [0.2257, 1.0068, 0.0122], [0.2337, 0.9975, 0.0122], [0.2351, 1.0036, 0.0122],
           [0.2351, 1.0432, 0.0122], [0.2404, 1.0211, 0.0122], [0.2483, 1.016, 0.0122], [0.2497, 1.0133, 0.0122], [0.255, 0.9874, 0.0122], [0.2629, 1.0009, 0.0122], [0.2644, 1.0109, 0.0122], [0.2696, 0.9869, 0.0122],
           [0.272, 0.9767, 0.0122], [0.2775, 1.0031, 0.0122], [0.279, 1.0064, 0.0122], [0.2842, 1.0084, 0.0122], [0.2866, 1.0238, 0.0122], [0.2921, 1.01, 0.0122], [0.2936, 0.9886, 0.0122], [0.2988, 1.0136, 0.0122],
           [0.3012, 1.0158, 0.0122], [0.3068, 1.0121, 0.0122], [0.3082, 0.9957, 0.0122], [0.3134, 1.0192, 0.0122], [0.3159, 0.9972, 0.0122], [0.3162, 0.9915, 0.0122], [0.3214, 1.0013, 0.0122], [0.3228, 0.9947, 0.0122],
           [0.328, 0.9979, 0.0122], [0.3305, 0.9951, 0.0122], [0.3308, 1.0114, 0.0122], [0.336, 0.9909, 0.0122], [0.3426, 1.0183, 0.0122], [0.3451, 1.0176, 0.0122], [0.3454, 1.0191, 0.0122], [0.3506, 1.0042, 0.0122],
           [0.3543, 1.0096, 0.0122], [0.3573, 0.9986, 0.0122], [0.3597, 1.022, 0.0122], [0.36, 1.004, 0.0122], [0.3652, 1.0146, 0.0122], [0.3719, 1.0053, 0.0122], [0.3743, 0.9952, 0.0122], [0.3746, 0.9957, 0.0122],
           [0.3798, 1.0117, 0.0122], [0.3865, 1.0152, 0.0122], [0.3889, 1.0078, 0.0122], [0.3892, 1.0086, 0.0122], [0.3944, 1.0031, 0.0122], [0.4011, 0.9936, 0.0122], [0.4035, 0.9907, 0.0122], [0.4039, 1.0018, 0.0122],
           [0.4181, 0.994, 0.0122], [0.4185, 0.9997, 0.0122], [0.4282, 1.0033, 0.0122], [0.4328, 0.9866, 0.0122], [0.4331, 1.0097, 0.0122], [0.4336, 1.0065, 0.0122], [0.4428, 0.9858, 0.0122], [0.4477, 1.01, 0.0122],
           [0.4483, 0.9832, 0.0122], [0.4574, 0.9608, 0.0122], [0.4607, 0.9311, 0.0122], [0.4623, 0.9135, 0.0122], [0.4629, 0.9292, 0.0122], [0.472, 0.8701, 0.0122], [0.4753, 0.8748, 0.0122], [0.4775, 0.8339, 0.0122],
           [0.4866, 0.8028, 0.0122], [0.49, 0.7675, 0.0122], [0.4921, 0.7684, 0.0122], [0.4968, 0.7614, 0.0122], [0.4986, 0.7548, 0.0122], [0.5012, 0.7436, 0.0122], [0.5046, 0.7511, 0.0122], [0.5067, 0.7625, 0.0122],
           [0.5114, 0.7724, 0.0122], [0.5158, 0.796, 0.0122], [0.5192, 0.7958, 0.0122], [0.5213, 0.8213, 0.0122], [0.5261, 0.8616, 0.0122], [0.5304, 0.8806, 0.0122], [0.5338, 0.8971, 0.0122], [0.5359, 0.9061, 0.0122],
           [0.5407, 0.9623, 0.0122], [0.5451, 0.9694, 0.0122], [0.5484, 0.9875, 0.0122], [0.5505, 0.9974, 0.0122], [0.5553, 1.001, 0.0122], [0.5597, 0.9719, 0.0122], [0.563, 1.0202, 0.0122], [0.5652, 0.9937, 0.0122],
           [0.5699, 1.0109, 0.0122], [0.5743, 1.0136, 0.0122], [0.5761, 0.9963, 0.0122], [0.5776, 0.9916, 0.0122], [0.5798, 0.9769, 0.0122], [0.5819, 0.9948, 0.0122], [0.5845, 0.9853, 0.0122], [0.5889, 0.9995, 0.0122],
           [0.5907, 1.022, 0.0122], [0.5922, 0.9975, 0.0122], [0.5944, 0.9996, 0.0122], [0.5965, 1.0369, 0.0122], [0.5991, 0.9818, 0.0122], [0.6035, 0.9909, 0.0122], [0.6053, 1.0009, 0.0122], [0.6069, 1.0153, 0.0122],
           [0.609, 1.0051, 0.0122], [0.6111, 1.0074, 0.0122], [0.6137, 1.0103, 0.0122], [0.6181, 0.9767, 0.0122], [0.6199, 1.008, 0.0122], [0.6215, 0.9789, 0.0122], [0.6236, 0.9867, 0.0122], [0.6258, 0.9996, 0.0122],
           [0.6283, 1.0158, 0.0122], [0.6345, 1.0104, 0.0122], [0.6361, 1.0035, 0.0122], [0.6382, 0.9951, 0.0122], [0.6404, 1.0091, 0.0122], [0.643, 1.0044, 0.0122], [0.6492, 1.0082, 0.0122], [0.655, 0.9999, 0.0122],
           [0.6564, 1.0103, 0.0122], [0.6576, 1.0146, 0.0122], [0.6638, 1.0281, 0.0122], [0.6696, 1.0009, 0.0122], [0.6704, 1.0224, 0.0122], [0.6711, 1.0156, 0.0122], [0.6722, 1.0093, 0.0122], [0.6755, 0.994, 0.0122],
           [0.6784, 0.9863, 0.0122], [0.6842, 1.0103, 0.0122], [0.6851, 0.9936, 0.0122], [0.6857, 1.0039, 0.0122], [0.6868, 0.9967, 0.0122], [0.693, 1.0052, 0.0122], [0.6988, 0.9813, 0.0122], [0.6997, 1.016, 0.0122],
           [0.7003, 1.0207, 0.0122], [0.7014, 1.0145, 0.0122], [0.7076, 1.0025, 0.0122], [0.7134, 1.0002, 0.0122], [0.7143, 1.002, 0.0122], [0.7149, 0.9835, 0.0122], [0.716, 1.0092, 0.0122], [0.728, 0.9989, 0.0122],
           [0.7289, 1.021, 0.0122], [0.7295, 1.0111, 0.0122], [0.7427, 0.9854, 0.0122], [0.7435, 1.0084, 0.0122], [0.7441, 0.9843, 0.0122], [0.7468, 1.0095, 0.0122]]
---

## Plain-language summary

Many stars come in pairs. If we happen to see the orbit from the side, the two take turns blocking each other's light, and the point of light dims for an hour or so. These 29 stars do that in new Roman images. They are candidates: for about half of them only one dip was caught.

## Introduction

Roman watched two fields for two days each: one near RA 84.1, Dec -33.9 on 29 to 31 December 2026 (226 images), and one near RA 136.3, Dec -70.2 on 18 to 20 December 2026 (254 images), taking a 285-second image in the F129 filter (near-infrared, 1.3 micrometres) about every five minutes, with longer gaps. The images and their source catalogues are public. Such steady watching catches short dips in stars that are too faint for most other surveys.

## Methods

I matched the public catalogues of all images in both fields, for all 18 detectors, and built a light curve for every object. Shifts common to all stars on a detector were removed using neighbouring steady stars. I searched the 47,606 point-like stars with a signal-to-noise ratio above 25 for dips of at least three measurements in a row, each more than 3.5 times its error, in two different brightness measurements. 55 stars passed. With the measurement times shuffled, 13 passed, so part of a raw list like this is noise. I then looked at every light curve, compared the images inside and outside each dip, and kept only stars whose light drops in the images by the same amount. Stars already known as eclipsing in Gaia DR4 were taken out. The search had found 10 of the 14 known ones on the detectors.

## Results

The chart shows F2-10-2300, whose two dips are 34 and 25% deep and alternate every 2.854 hours, so the full orbit takes 5.708 hours. The full list is in `catalog.csv`. The column `evidence` gives the grade:

- **Repeats** (16 stars): two or more dips. For 13 of them I give a period.
- **One whole dip** (4 stars): start and end were both seen.
- **One dip, cut by a gap** (9 stars): real in the images, but its full shape is unknown.

Two stars were seen again. Roman program 1097 took images of part of the field on 4 and 5 December 2026. F2-16-909 dipped by 17% on 5 December in the F184 filter, at a time that fits a dip every 7.0874 hours to within a minute. F2-14-373, with one dip in the main data, dipped again by 16% on the same day.

F1-17-29 stands out: one dip of about 40% that lasted 4.5 hours.

## Discussion

Where both dips are equally deep, the period could be half as long. The table then lists both values. Periods longer than about 24 hours rest on two to four dips and may change.

The dips could also come from a faint eclipsing pair hidden behind or beside a brighter star. Single dips could in rare cases be something else, such as a dusty cloud. There are no spectra, and the times are not corrected to the Sun's centre.

Fields like these would need only a few more hours of Roman or large-telescope time to confirm the single dips.

## Corrections

- 2027-01-01: F2-9-117 is not new. The AAVSO variable star index (VSX), which I could not reach before publishing, already lists it from Gaia DR3 as an eclipsing star with a period of 0.464672 days (11.152 hours). That agrees with the shorter of the two values in `catalog.csv` (`half_period_h`, 11.16 hours), so the 22.33 hours given as its period is probably twice the true value.
- 2027-01-01: VSX also lists F2-14-39 and F2-15-77 from Gaia DR3 as variable stars of type RS CVn (active, spotted stars, often in close pairs), without a period and not as eclipsing. They were known as variable, and starspots may add to their changes in brightness. The other 26 stars have no VSX entry within 5 arcseconds.
