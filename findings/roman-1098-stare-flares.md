---
id: roman-1098-stare-flares
name: 16 stellar flare candidates in two Roman stare fields
short_description: 16 stars brighten for minutes to two hours in Roman stares; two of them more than double in light.
claim: 16 stars in two fields watched by Roman for two days each in December 2026 brighten suddenly by 3 to 114%
  and fade again over minutes to two hours, as in stellar flares. Two of them more than double their near-infrared
  light.
claim_type: candidate detection
status: candidate
kind: stellar-flare
uat:
- Stellar flares
- Low mass stars
moving: false
batch_count: 16
discoverer: KammaKamma (@KammaKamma)
discovered_date: '2026-12-31'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/roman-1098-stare-flares/normal.webp
    label: F2-5-1040 · at rest · average of 4 images
  - src: findings/assets/roman-1098-stare-flares/flare.webp
    label: F2-5-1040 · in the flare · average of 4 images
  fov_arcsec: 5.6
  scale_label: 5.6 arcsec
coords:
  ra_deg: 136.07397
  dec_deg: -69.910478
  epoch_mjd: 61393.0004
identifiers:
- Roman J090417.75-695437.7
- F2-5-1040 (working name of the star shown)
summary_rows:
- label: stars
  value: '16'
  dim: 15 near RA 136, Dec -70 · 1 near RA 84, Dec -34
- label: strongest
  value: +114% (F2-5-1040)
  dim: 19 December 2026, 00:00 UTC; still 3% above normal two hours later
- label: second strongest
  value: +106% (F2-11-2574)
  dim: the peak is next to a gap in the data
- label: others
  value: +3 to +25%
- label: brightness at rest
  value: 17.2 to 23.4 mag (F129, AB)
  dim: 3 of the 16 are in Gaia DR4
- label: false alarms expected
  value: about 1
  dim: 27 stars passed the search, 1 with shuffled times
reproduce:
  command: python3 findings/code/roman-1098-stare-flares/check.py
  files:
  - path: findings/code/roman-1098-stare-flares/check.py
    label: Recomputes every flare from the light curves
  - path: findings/code/roman-1098-stare-flares/catalog.csv
    label: The 16 stars and their flares
  - path: findings/code/roman-1098-stare-flares/light_curves.csv
    label: Light curves of the 16 stars
  - path: findings/code/roman-1098-stare-flares/lead_flare.csv
    label: The star in the chart, 12 hours around the flare
  data_inputs: Public Level 4 source catalogues of Roman WFI program 1098 (F129), from MAST
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope, WFI program 1098
  measured_by: KammaKamma, with the AI system Claude (Anthropic)
  found_by: KammaKamma, with the AI system Claude (Anthropic)
data:
  survey: Roman WFI program 1098
  release: Public data as of 31 December 2026
  usage_rules: Public data via MAST
known_check:
  date: '2026-12-31'
  sources:
  - Gaia DR4 source table, eclipsing binary table and variability classes
  - All Skydex data tables, by position
  - The public roman-1400 lists on GitHub (phyous)
  result: No earlier report found. None of the 16 is in a Skydex table, and Gaia DR4 does not flag the three it
    lists as variable. SIMBAD, VizieR and the AAVSO variable star index (VSX) could not be reached and were not
    checked.
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-1098-stare-flares/lead_flare.csv", "x": "hours_from_peak", "y": ["flux_psf"], "err": "error"}
    mode: "scatter"
    x_label: "Hours from the peak"
    y_label: "Brightness (normal = 1)"
    series:
      - label: "Measured"
        style: points
        points:
          [[-2.789, 0.9948, 0.0058], [-2.705, 0.9934, 0.0058], [-2.622, 0.9884, 0.0058], [-2.539, 0.9836, 0.0058], [-2.455, 1.0027, 0.0058], [-2.372, 0.9947, 0.0058], [-2.288, 0.9961, 0.0058], [-2.205, 1.0023, 0.0058],
           [-2.122, 0.9979, 0.0058], [-2.038, 0.9803, 0.0058], [-1.955, 0.9893, 0.0058], [-1.744, 0.9972, 0.0058], [-1.66, 0.9966, 0.0058], [-1.577, 0.9971, 0.0058], [-1.494, 0.9967, 0.0058], [-1.41, 1.0011, 0.0058],
           [-1.327, 0.9882, 0.0058], [-1.243, 0.9965, 0.0058], [-1.16, 0.9977, 0.0058], [-1.077, 1.0011, 0.0058], [-0.993, 0.999, 0.0058], [-0.91, 0.9928, 0.0058], [-0.826, 0.9945, 0.0058], [-0.667, 1.0014, 0.0058],
           [-0.583, 0.9827, 0.0058], [-0.5, 0.9903, 0.0058], [-0.416, 0.9851, 0.0058], [-0.333, 0.9934, 0.0058], [-0.25, 1.0008, 0.0058], [-0.166, 0.9977, 0.0058], [-0.083, 0.9953, 0.0058], [0.001, 2.1461, 0.0058],
           [0.084, 1.6171, 0.0058], [0.167, 1.4353, 0.0058], [0.251, 1.2915, 0.0058], [0.334, 1.2035, 0.0058], [0.53, 1.1387, 0.0058], [0.614, 1.1258, 0.0058], [0.697, 1.1141, 0.0058], [0.781, 1.1114, 0.0058],
           [0.864, 1.1409, 0.0058], [0.947, 1.1454, 0.0058], [1.031, 1.1194, 0.0058], [1.114, 1.0958, 0.0058], [1.198, 1.0888, 0.0058], [1.281, 1.0688, 0.0058], [1.365, 1.0679, 0.0058], [1.448, 1.0496, 0.0058],
           [1.531, 1.0468, 0.0058], [1.615, 1.0422, 0.0058], [1.698, 1.0211, 0.0058], [1.782, 1.028, 0.0058], [1.865, 1.0356, 0.0058], [1.948, 1.0283, 0.0058], [2.032, 1.0329, 0.0058]]
---

## Plain-language summary

Small red stars often have violent outbursts, much stronger than those of the Sun. For a few minutes the star shines brighter, then it calms down. Roman caught 16 likely outbursts while it stared at the same two patches of sky. In two cases the star more than doubled in brightness.

## Introduction

Roman watched two fields for two days each: one near RA 84.1, Dec -33.9 on 29 to 31 December 2026 (226 images), and one near RA 136.3, Dec -70.2 on 18 to 20 December 2026 (254 images), taking a 285-second image in the F129 filter (near-infrared, 1.3 micrometres) about every five minutes, with longer gaps. The images and their source catalogues are public. Flares are usually studied in blue light, where they stand out most. In the near-infrared they are weaker, so a doubling here means an especially strong flare.

## Methods

I matched the public catalogues of all images in both fields, for all 18 detectors, and built a light curve for every object. Shifts common to all stars on a detector were removed using neighbouring steady stars. I searched the 47,606 point-like stars with a signal-to-noise ratio above 25 for at least three measurements in a row that were brighter than normal by more than 3.5 times their error, in two different brightness measurements. 27 stars passed; with the measurement times shuffled, only one did. I removed detector steps and slow variables by eye. For each remaining star I compared images taken in and outside the flare. In all of them the star itself becomes brighter, and by the same amount as in the catalogue.

## Results

The chart shows F2-5-1040, a 21.2 magnitude star. It jumped to 2.1 times its normal light, faded quickly at first and then slowly, with a small second bump after about an hour. Two hours after the peak it was still about 3% above normal. This is the typical shape of a flare. F2-11-2574, at magnitude 23.4, also doubled.

The other 14 rose by 3 to 25%. Nine of the 16 flares are cut by a gap in the data, so their true peak or length is unknown. All values are in `catalog.csv`.

## Discussion

The brightness of the peak is a lower limit, because each image adds up nearly five minutes of light. There are no spectra and only one filter, so I cannot prove that these are small red stars. The three stars with Gaia data are all red.

A small planet or dust cannot make a star brighter like this. A brief brightening by gravity from a passing object would rise and fall evenly, unlike the best-covered cases here. For the weakest flares, below about 5%, a short instrument effect is still possible.

## Corrections

None so far.
