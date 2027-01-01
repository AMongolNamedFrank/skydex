---
id: roman-1046-four-eclipsing-pairs
name: Four eclipsing star pairs in a Roman test field, two with an orbit from old ZTF data
short_description: Four stars dip by 3 to 34% in Roman images of 11-13 December; old ZTF data give two orbits.
claim: Four stars near RA 65, Dec +77.5 dim in Roman images of 11 to 13 December 2026 the way star pairs do that
  eclipse each other. Archived ZTF images give orbits of 6.6467 and 6.7642 days for two of them. The second one
  corrects the 12.42 days listed in Gaia DR4. A third repeats every 20.1 hours in the Roman data. A fifth star in
  the same search was already known and serves as a test.
claim_type: candidate detection
status: candidate
kind: eclipsing-binary
uat:
- Eclipsing binary stars
moving: false
batch_count: 4
discoverer: KammaKamma (@KammaKamma)
discovered_date: '2026-12-31'
viewer: data-plot
coords:
  ra_deg: 64.670105
  dec_deg: 77.445731
  epoch_mjd: 61386.8981
identifiers:
- Gaia DR3 551576948741168128
- Gaia DR3 551627702371845376
- Gaia DR3 551651719827822080
- Gaia DR3 551608838875671296
summary_rows:
- label: EB2
  value: every 6.6467 days
  dim: G 17.3 · 13% deep
- label: EB3
  value: every 6.7642 days
  dim: G 18.3 · 34% deep · Gaia DR4 lists 12.42 days
- label: EB4
  value: orbit unknown
  dim: G 20.2 · 26% deep · one eclipse seen
- label: EB5
  value: every 20.1 hours
  dim: G 18.5 · 3 to 4% deep · red, spotted star
- label: EB1, already known
  value: every 0.80684 days
  dim: not counted · listed in VSX and SIMBAD with the same period · test of the method
reproduce:
  command: python3 findings/code/roman-1046-four-eclipsing-pairs/check.py
  files:
  - path: findings/code/roman-1046-four-eclipsing-pairs/check.py
    label: Recomputes the dips and tests the orbits
  - path: findings/code/roman-1046-four-eclipsing-pairs/catalog.csv
    label: The four stars and the known one (EB1)
  - path: findings/code/roman-1046-four-eclipsing-pairs/light_curves.csv
    label: Roman light curves
  - path: findings/code/roman-1046-four-eclipsing-pairs/ztf.csv
    label: ZTF brightness measurements of the five stars
  - path: findings/code/roman-1046-four-eclipsing-pairs/lead_folded.csv
    label: EB3, Roman data placed on its orbit
  data_inputs: Public Level 2 images of Roman WFI program 1046 (F158, F129) from MAST; ZTF light curves from IRSA;
    Gaia DR3 and DR4
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope, WFI program 1046; Zwicky Transient Facility
  measured_by: KammaKamma, with the AI system Claude (Anthropic)
  found_by: KammaKamma, with the AI system Claude (Anthropic)
data:
  survey: Roman WFI program 1046, ZTF
  release: Public data as of 31 December 2026
  usage_rules: Public data via MAST and IRSA
known_check:
  date: '2027-01-01'
  sources:
  - Gaia DR4 source table, eclipsing binary table, classes, rotation and short-timescale tables
  - AAVSO variable star index (VSX), by position
  - SIMBAD, by position (Harvard mirror)
  - All Skydex text and data tables, by position (1 January 2027)
  result: EB2 to EB5 are not in VSX, SIMBAD or Skydex. Gaia DR4 lists EB3 as an eclipsing pair with a period of 12.42
    days, flags EB2 and EB4 only as variable, and lists EB5 as a spotted star without eclipses. EB1 is known, VSX
    lists it from Gaia DR3 as an eclipsing star with a period of 0.80684 days. VizieR could not be searched as a whole,
    so a published list that is in none of these may contain some of the four.
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-1046-four-eclipsing-pairs/lead_folded.csv", "x": "orbit_fraction", "y": ["flux"], "err": "error"}
    mode: "scatter"
    x_label: "Fraction of the orbit"
    y_label: "Brightness (normal = 1)"
    series:
      - label: "Brightness (normal = 1)"
        style: points
        points:
          [[-0.1363, 0.9955, 0.0031], [-0.136, 1.007, 0.0031], [-0.1356, 1.0002, 0.0031], [-0.1346, 1.001, 0.0031], [-0.1343, 1.0058, 0.0032], [-0.1339, 1.0006, 0.0031], [-0.1329, 1.0005, 0.0031], [-0.1326, 0.9998, 0.0032],
           [-0.1322, 1.003, 0.0031], [-0.1312, 0.9958, 0.0031], [-0.1309, 1.0017, 0.0031], [-0.1306, 0.9997, 0.0031], [-0.1295, 1.0043, 0.0031], [-0.1292, 0.998, 0.0032], [-0.1288, 1.0007, 0.0031], [-0.1278, 1.0018, 0.0031],
           [-0.1275, 1.0024, 0.0031], [-0.1272, 0.9998, 0.0031], [-0.1244, 0.9959, 0.0031], [-0.1241, 0.997, 0.0031], [-0.1238, 0.9984, 0.0031], [-0.1227, 1.0046, 0.0031], [-0.1224, 1.0035, 0.0031], [-0.1221, 0.9996, 0.0031],
           [-0.121, 1.0016, 0.0031], [-0.1207, 1, 0.0031], [-0.1204, 1.0033, 0.0031], [-0.1193, 0.9945, 0.0031], [-0.119, 1.0009, 0.0032], [-0.1187, 0.9936, 0.0031], [-0.1177, 0.9959, 0.0031], [-0.1173, 0.9985, 0.0031],
           [-0.117, 1.0014, 0.0031], [-0.116, 1.0019, 0.0031], [-0.1156, 0.9978, 0.0031], [-0.1153, 0.9947, 0.0031], [-0.1143, 0.9987, 0.0031], [-0.114, 0.9953, 0.0031], [-0.1136, 0.9981, 0.0031], [-0.1109, 0.9993, 0.0031],
           [-0.1106, 0.9982, 0.0031], [-0.1102, 0.9972, 0.0031], [-0.1092, 0.997, 0.0031], [-0.1089, 0.9988, 0.0031], [-0.1086, 1.0011, 0.0031], [-0.1075, 1.0016, 0.0031], [-0.1072, 1.0014, 0.0031], [-0.1069, 0.9973, 0.0031],
           [-0.1059, 1.0011, 0.0031], [-0.1055, 0.9973, 0.0031], [-0.1052, 0.9981, 0.0031], [-0.1042, 1, 0.0031], [-0.1038, 0.9974, 0.0031], [-0.1035, 1.0006, 0.0031], [-0.1025, 0.9995, 0.0031], [-0.1021, 1.0003, 0.0031],
           [-0.1018, 0.9988, 0.0031], [-0.1008, 0.9973, 0.0031], [-0.1004, 1.0001, 0.0031], [-0.1001, 1.0026, 0.0031], [-0.0974, 1.0012, 0.0031], [-0.097, 1.0012, 0.0031], [-0.0967, 1.0013, 0.0031], [-0.0956, 0.9958, 0.0031],
           [-0.0953, 1.0002, 0.0031], [-0.095, 1.0002, 0.0031], [-0.0939, 0.998, 0.0031], [-0.0936, 0.9932, 0.0031], [-0.0932, 1.0038, 0.0031], [-0.0922, 0.9932, 0.0031], [-0.0919, 0.9954, 0.0031], [-0.0915, 1.0012, 0.0031],
           [-0.0905, 0.9952, 0.0031], [-0.0902, 0.9992, 0.0031], [-0.0898, 0.996, 0.0031], [-0.0888, 0.9991, 0.0031], [-0.0885, 1.0008, 0.0031], [-0.0881, 0.9942, 0.0031], [-0.0854, 0.9926, 0.0031], [-0.085, 0.9947, 0.0032],
           [-0.0847, 1.0017, 0.0031], [-0.0837, 1.0013, 0.0031], [-0.0833, 0.9928, 0.0031], [-0.083, 0.999, 0.0031], [-0.082, 1.0012, 0.0031], [-0.0816, 0.9984, 0.0031], [-0.0813, 0.9925, 0.0031], [-0.0803, 0.9991, 0.0031],
           [-0.0799, 0.9903, 0.0031], [-0.0796, 1.0001, 0.0031], [-0.0785, 0.9993, 0.0031], [-0.0782, 0.9976, 0.0031], [-0.0779, 0.9955, 0.0031], [-0.0768, 1.0011, 0.0031], [-0.0765, 1.0012, 0.0032], [-0.0762, 1.0012, 0.0031],
           [-0.0751, 0.997, 0.0031], [-0.0748, 0.9992, 0.0031], [-0.0745, 0.9983, 0.0031], [-0.0717, 1.0014, 0.0031], [-0.0714, 0.9988, 0.0031], [-0.0711, 0.9978, 0.0031], [-0.07, 1.0004, 0.0031], [-0.0697, 1.0015, 0.0031],
           [-0.0693, 0.9929, 0.0031], [-0.0683, 0.9976, 0.0031], [-0.068, 1.0057, 0.0032], [-0.0677, 0.9958, 0.0031], [-0.0666, 1.001, 0.0031], [-0.0663, 1.0018, 0.0031], [-0.066, 1.0061, 0.0031], [-0.0649, 0.9967, 0.0031],
           [-0.0646, 0.9989, 0.0031], [-0.0643, 0.9971, 0.0031], [-0.0632, 0.9969, 0.0031], [-0.0629, 0.9967, 0.0031], [-0.0626, 0.9979, 0.0031], [-0.0615, 0.9959, 0.0031], [-0.0612, 0.9959, 0.0031], [-0.0608, 0.9967, 0.0031],
           [-0.058, 1.0012, 0.0031], [-0.0577, 1.001, 0.0031], [-0.0574, 0.9934, 0.0031], [-0.0563, 0.9952, 0.0031], [-0.056, 0.9966, 0.0031], [-0.0557, 1.0039, 0.0031], [-0.0546, 0.9952, 0.0031], [-0.0543, 0.9965, 0.0031],
           [-0.0539, 0.9983, 0.0031], [-0.0529, 0.9966, 0.0031], [-0.0526, 0.9938, 0.0031], [-0.0522, 0.9986, 0.0031], [-0.0168, 0.9989, 0.0033], [-0.015, 1.0073, 0.0033], [-0.0131, 1.0021, 0.0033], [-0.0113, 1.001, 0.0033],
           [-0.0095, 0.9687, 0.0033], [-0.0059, 0.8419, 0.0033], [-0.0041, 0.7698, 0.0033], [-0.0023, 0.6991, 0.0033], [-0.0005, 0.6636, 0.0033], [0.0012, 0.6704, 0.0033], [0.0048, 0.762, 0.0033], [0.0067, 0.8445, 0.0033],
           [0.0084, 0.9102, 0.0033], [0.0103, 0.9721, 0.0033], [0.0123, 0.9944, 0.0033], [0.016, 0.9964, 0.0033], [0.0179, 0.9991, 0.0033], [0.0197, 1.0039, 0.0033], [0.0218, 1.0018, 0.0033], [0.0237, 0.996, 0.0033],
           [0.0273, 0.9998, 0.0033], [0.0295, 1.0026, 0.0033], [0.0316, 1.0009, 0.0033], [0.034, 0.997, 0.0033], [0.0358, 1.0006, 0.0033], [0.0401, 0.9965, 0.0033], [0.0421, 0.9991, 0.0033], [0.0439, 1.0064, 0.0033],
           [0.0457, 1.0018, 0.0033], [0.0482, 0.9978, 0.0033], [0.0518, 1.005, 0.0033], [0.0535, 1.0057, 0.0033], [0.0555, 1.0092, 0.0033], [0.0581, 0.9988, 0.0033], [0.0603, 1.0061, 0.0033]]
---

## Plain-language summary

Many stars come in pairs. If we see the orbit from the side, the two stars take turns blocking each other's light. Roman stared at one field for a day and a half and caught five stars doing this, one of them already known. For two of the four others, seven years of older images from the ground show how often it happens.

## Introduction

From 11 to 13 December 2026, Roman took about 300 test images of 134 seconds each of a field near RA 65.5, Dec +77.3 (program 1046, filters F158 and F129). They span 35 hours with gaps. The images are deliberately out of focus, so stars look like rings about 75 pixels wide and the normal source catalogues cannot be used.

## Methods

I measured about 4,800 Gaia stars in this field by fitting the ring shape, which was learned from bright stars in the same images. Changes common to all stars on a detector were removed. I then searched each light curve for dips, and ran the same search on upside-down light curves to see how many false dips to expect. The five stars here are far above that level.

One Roman eclipse gives the shape and the exact time, but not the orbit. For that I used ZTF images from 2018 to 2025: with shape, depth and time fixed by Roman, I tried every orbit between about 8 hours and 12 days and asked which one makes the ZTF points dim at the right moments.

## Results

| Star | Depth | Orbit | ZTF significance | ZTF points in eclipse |
|---|---|---|---|---|
| EB1 (known) | 24% | 0.80684 d | 46 | 46 |
| EB2 | 13% | 6.6466 d | 28 | 30 |
| EB3 | 34% | 6.7643 d | 18 | 10 |
| EB4 | 26% | unknown | | |
| EB5 | 3 to 4% | 20.1 h | not seen in ZTF | |

The chart shows EB3. Roman saw one of its eclipses and covers about a fifth of the orbit.

EB1 is a check of the method. We found its orbit of 0.80684 days without knowing that VSX already lists the star with the same period.

For EB3, the 12.42-day period in Gaia DR4 reaches a significance of only 5 in the same test, against 18 for 6.764 days.

EB5 is a red star of about 3,700 K. It shows two different eclipses in turn, and its brightness also swings by about 8% in step with the orbit, most likely because of large star spots.

## Discussion

EB3 rests on ten ZTF points. Half its period, 3.382 days, is less likely because the eclipses would then have to be half as deep on average in ZTF, but it is not excluded if a second, shallower eclipse exists. The EB5 period rests on two orbits seen by Roman alone. EB4 needs more data.

There are no spectra, so the masses are unknown. The Roman times are not corrected to the Sun's centre, a shift of a few minutes that does not change the periods.

## Corrections

None so far.
