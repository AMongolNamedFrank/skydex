---
id: roman-j193814p463924-eclipsing-binary
name: A faint eclipsing star in the Kepler field with a dip every 1.7505 days
short_description: A magnitude-21 star in the Kepler field loses about a third of its light for some two hours every
  1.7505 days.
claim: A faint star in Cygnus at RA 294.56112, Dec +46.65680 dims by 0.3 to 0.45 mag in Roman images on three dates
  in late 2026. Older ZTF and Gaia data show the same dip, with eclipses 1.750528 ± 0.000005 days apart.
claim_type: candidate detection
status: candidate
kind: eclipsing-binary
uat:
- Eclipsing binary stars
moving: false
discoverer: KammaKamma (@KammaKamma)
discovered_date: '2026-12-31'
viewer: data-plot
coords:
  ra_deg: 294.56112
  dec_deg: 46.6568
  epoch_mjd: 61355.91
identifiers:
- Gaia DR4 2128143380204193920
- TIC 1882705440
summary_rows:
- label: time between eclipses
  value: 1.750528 ± 0.000005 days
  dim: the orbit is this long, or twice as long if two similar stars take turns
- label: mid-eclipse
  value: HJD 2461356.4112 ± 0.0015
  dim: 11 November 2026
- label: depth
  value: 0.41 to 0.45 mag in F062 · 0.26 to 0.35 mag in redder filters
  dim: not measured at the same moment, so a color change is not proven
- label: length
  value: about 1 hour at half depth, about 2 hours in all
- label: brightness
  value: G 20.9 (Gaia) · 21.2 in F062 to 19.6 in F158 (AB)
  dim: outside the eclipses, steady to 0.02 mag
reproduce:
  command: python3 findings/code/roman-j193814p463924-eclipsing-binary/period.py
  files:
  - path: findings/code/roman-j193814p463924-eclipsing-binary/period.py
    label: Period search in the older data, with shuffled controls
  - path: findings/code/roman-j193814p463924-eclipsing-binary/roman_light_curve.csv
    label: All 202 Roman measurements
  - path: findings/code/roman-j193814p463924-eclipsing-binary/three_eclipses.csv
    label: The three Roman eclipses, as charted
  - path: findings/code/roman-j193814p463924-eclipsing-binary/archive_light_curve.csv
    label: 814 ZTF and 33 Gaia measurements
  data_inputs: Public Roman WFI images and catalogues, program 1043, from MAST; ZTF r light curve from IRSA; Gaia
    DR4 epoch photometry from ESA
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope, WFI program 1043; Zwicky Transient Facility; ESA Gaia
  measured_by: KammaKamma, with the AI system Claude (Anthropic)
  found_by: KammaKamma, with the AI system Claude (Anthropic)
data:
  survey: Roman WFI, ZTF, Gaia DR4
  release: Public data as of 31 December 2026
  usage_rules: Public data via MAST, IRSA and the ESA Gaia archive
known_check:
  date: '2026-12-31'
  sources:
  - Gaia DR4 source table and variability flag
  - All Skydex data tables, by position and Gaia number
  result: No earlier report found. Gaia DR4 labels the star NON_VARIABLE; one of its 33 G measurements falls in
    an eclipse. Not in Skydex. The AAVSO variable star index (VSX), SIMBAD and Zenodo could not be reached and were
    not checked.
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-j193814p463924-eclipsing-binary/three_eclipses.csv", "x": "hours_from_mid_eclipse", "y": ["mag_change"], "by": "date"}
    mode: "scatter"
    x_label: "Hours from mid-eclipse"
    y_label: "Change in magnitude (fainter is down)"
    invert_y: true
    series:
      - label: "18 October 2026"
        style: points
        points:
          [[-0.37, 0.3144], [-0.317, 0.2814], [-0.17, 0.3503], [-0.065, 0.35], [-0.043, 0.3552], [-0.01, 0.3376], [0.036, 0.3325], [0.058, 0.339],
           [0.206, 0.3056], [0.23, 0.3103], [0.252, 0.3237], [0.317, 0.229], [0.338, 0.2272], [0.362, 0.2027]]
      - label: "6 November 2026"
        style: points
        points:
          [[-0.821, 0.0626], [-0.653, 0.1158], [-0.586, 0.1311], [-0.339, 0.2365], [-0.317, 0.2544], [-0.293, 0.2599], [-0.271, 0.2355]]
      - label: "11 November 2026"
        style: points
        points:
          [[-1.123, -0.0335], [-1.099, -0.0183], [-1.053, -0.0266], [-1.017, -0.0049], [-0.95, 0.0054], [-0.912, 0.0381], [-0.701, 0.0741], [-0.655, 0.1054],
           [-0.631, 0.1086], [-0.497, 0.1784], [-0.475, 0.1941], [-0.429, 0.2288], [-0.386, 0.2012], [-0.365, 0.2081], [-0.341, 0.1987], [-0.319, 0.2206],
           [-0.151, 0.407], [-0.12, 0.4482], [-0.096, 0.4108], [-0.074, 0.4276], [-0.05, 0.4357], [0.01, 0.3214], [0.055, 0.3177], [0.091, 0.2868],
           [0.113, 0.2871], [0.159, 0.2847], [0.243, 0.2925], [0.267, 0.2948], [0.303, 0.2629], [0.324, 0.2578], [0.348, 0.2671], [0.37, 0.2613],
           [0.55, 0.1288], [0.574, 0.1295], [0.615, 0.123], [0.639, 0.1158], [0.66, 0.1168], [0.684, 0.0765]]
---

## Plain-language summary

A faint star in the constellation Cygnus loses about a third of its light for some two hours, again and again. The likely reason is a second star that passes in front of it. The Roman telescope caught this on three dates, and older data from two other surveys show the same rhythm.

## Introduction

The Kepler telescope watched this field for years, but this star was too faint for its target list. Roman has returned to the field many times since September 2026 as part of its tests.

## Methods

We measured the star directly in the Roman images and compared it with about 70 to 300 neighbors in each image. The dip appears on two different detectors, and none of 163 neighbors of similar brightness shows it.

Three Roman dates alone leave several possible periods. We therefore searched 814 ZTF and 33 Gaia measurements from earlier years for a dip of the same shape.

## Results

The chart shows the three Roman eclipses. The complete one is from 11 November.

ZTF and Gaia, searched separately, both prefer 1.75053 days. Together they improve the fit by 75 in chi-squared. The best of 100 shuffled copies of the data reached 29. At the predicted times the star is 30 ± 4 percent fainter. Shorter periods of one half, one quarter or one fifth fit much worse.

## Discussion

- **Orbit:** no second, weaker dip is seen halfway between eclipses, to within about 10 percent. So either the companion is much dimmer, or both stars are alike and the orbit is 3.5011 days. Even and odd eclipses are equally deep within the errors, which leaves both options open.
- **Few points in eclipse:** only eight of the older measurements fall near mid-eclipse.
- **Filter F146 was left out.** It shows only about half the depth, most of its measurements carry a warning flag, and the reason is not understood.
- **F158** has only one measurement outside eclipse on one of the detectors, so its zero point there is less certain.
- **No spectrum:** masses, sizes and distance are unknown.
- **Novelty is open** until the main catalogue of variable stars has been checked.
- **Method:** the search and this text were made with the help of an AI system.

**What would settle it:** images one half cycle after an eclipse to look for a second dip, and a spectrum.

## Corrections
