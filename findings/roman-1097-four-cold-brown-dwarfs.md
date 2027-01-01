---
id: roman-1097-four-cold-brown-dwarfs
name: Four cold brown dwarf candidates, one with the colors of a type T9
short_description: Four faint points have the colors of very cold brown dwarfs; the coldest looks like T9, maybe
  200 light-years away.
claim: Four faint point sources near RA 136.3, Dec -70.2 have the near-infrared colors of cold, methane-bearing
  brown dwarfs in Roman images from December 2026. The best color matches are types T9, T7, T5 and T4. There is
  no spectrum yet.
claim_type: candidate detection
status: candidate
kind: brown-dwarf
uat:
- Brown dwarfs
- T dwarfs
moving: false
batch_count: 4
discoverer: KammaKamma (@KammaKamma)
discovered_date: '2026-12-31'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/roman-1097-four-cold-brown-dwarfs/f158.webp
    label: J090639.97-700803.1 · F158 (1.6 micrometres)
  - src: findings/assets/roman-1097-four-cold-brown-dwarfs/f184.webp
    label: J090639.97-700803.1 · F184 (1.8 micrometres), much fainter
  - src: findings/assets/roman-1097-four-cold-brown-dwarfs/f129.webp
    label: J090639.97-700803.1 · F129 (1.3 micrometres)
  - src: findings/assets/roman-1097-four-cold-brown-dwarfs/f106.webp
    label: J090639.97-700803.1 · F106 (1.1 micrometres)
  fov_arcsec: 4.4
  scale_label: 4.4 arcsec
coords:
  ra_deg: 136.666528
  dec_deg: -70.134203
  epoch_mjd: 61378.9
identifiers:
- Roman J090639.97-700803.1
- Roman J090500.71-700619.4
- Roman J090557.51-701839.9
- Roman J090301.43-701117.4
summary_rows:
- label: coldest
  value: Roman J090639.97-700803.1 · like T9
  dim: F129 23.32 · about 60 parsecs (190 light-years), or 110 if it is a T8
- label: second
  value: Roman J090500.71-700619.4 · like T7
  dim: F129 22.80 · about 140 parsecs (450 light-years)
- label: third
  value: Roman J090557.51-701839.9 · like T4 to T5
  dim: F129 23.46 · about 300 to 360 parsecs
- label: fourth, least certain
  value: Roman J090301.43-701117.4 · like T4
  dim: F158 23.60 · about 360 parsecs · no F129 image
- label: methane sign
  value: F158 - F184 = -0.4 to -1.3 mag
  dim: 'ordinary stars: about -0.1'
reproduce:
  command: python3 findings/code/roman-1097-four-cold-brown-dwarfs/classify.py
  files:
  - path: findings/code/roman-1097-four-cold-brown-dwarfs/classify.py
    label: Compares the colors with known types and gives distances
  - path: findings/code/roman-1097-four-cold-brown-dwarfs/measurements.csv
    label: Every brightness measurement used
  - path: findings/code/roman-1097-four-cold-brown-dwarfs/reference_colors.csv
    label: Colors of known types, from the Skydex entry roman-pfac-t-dwarf-candidates
  - path: findings/code/roman-1097-four-cold-brown-dwarfs/chart.csv
    label: The points in the chart
  data_inputs: Public Level 4 source catalogues of Roman WFI programs 1097 (F106, F158, F184) and 1098 (F129), from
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
  - All Skydex data tables, by position
  - The public roman-1400 lists on GitHub (phyous)
  result: No earlier report found. None of the four positions is in a Skydex table. Gaia DR4 did not answer for
    these positions, but they are far too faint for it. SIMBAD, VizieR and lists of known brown dwarfs outside Skydex
    could not be reached and were not checked.
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-1097-four-cold-brown-dwarfs/chart.csv", "x": "f158_minus_f184", "y": ["f106_minus_f158"], "by": "group"}
    mode: "scatter"
    x_label: "F158 - F184 (negative: methane)"
    y_label: "F106 - F158 (mag)"
    series:
      - label: "known red dwarfs (M)"
        style: points
        points:
          [[-0.058, 0.267], [-0.122, 0.214], [-0.071, 0.302], [-0.075, 0.23], [-0.078, 0.317], [-0.093, 0.298], [-0.083, 0.33], [-0.098, 0.306],
           [-0.037, 0.47], [0.077, 0.62]]
      - label: "known brown dwarfs (L)"
        style: points
        points:
          [[-0.001, 0.702], [-0.005, 0.726], [0.048, 0.947], [0.053, 0.977], [0.077, 0.96], [0.022, 1.068], [0.072, 1.125], [0.153, 1.218],
           [0.124, 1.179], [-0.152, 1.096]]
      - label: "known cold brown dwarfs (T)"
        style: points
        points:
          [[-0.093, 0.88], [-0.199, 0.78], [-0.215, 0.818], [-0.36, 0.562], [-0.359, 0.506], [-0.614, 0.112], [-0.647, 0.11], [-0.854, 0.039],
           [-1.067, 0.238], [-1.242, 0.077]]
      - label: "the four candidates"
        style: points
        points:
          [[-0.847, -0.103], [-0.395, 0.463], [-0.461, 0.214], [-1.275, -0.101]]
---

## Plain-language summary

Brown dwarfs are failed stars. They are too light to shine by nuclear fusion like the Sun, so they slowly cool down. The coldest ones have methane in their air, and methane swallows infrared light of certain colors. Four faint points of light in new Roman images show this pattern. The coldest one would have a temperature of only a few hundred degrees Celsius.

## Introduction

Roman program 1097 took images of a field in Carina on 4 and 5 December 2026 in the filters F106, F158 and F184. Program 1098 watched much of the same field on 18 to 20 December in F129. Methane and water absorb strongly in F184 (1.8 micrometres) and in part of F158 (1.6 micrometres).

## Methods

I matched the public source catalogues of program 1097 for all 18 detectors, using one F106, four F158 and four F184 images. Of 112,353 sources I kept points that are clearly fainter in F184 than in F158. I compared their colors with those of known red and brown dwarfs, taken from the Skydex entry roman-pfac-t-dwarf-candidates. I kept sources that were bright enough (more than 41 times the noise in F158), had an F106 value and matched type T4 or colder best. I then looked at the images. All four are real, round points in F106, F158 and F184. In F129 part of J090500.71-700619.4 falls on bad pixels, so its value there has a larger error (0.08 mag).

## Results

| object | F106 | F129 | F158 | F184 | best type |
|---|---|---|---|---|---|
| J090639.97-700803.1 | 23.69 | 23.32 | 23.79 | 25.06 | T9 |
| J090500.71-700619.4 | 23.18 | 22.80 | 23.29 | 24.13 | T7 |
| J090557.51-701839.9 | 23.89 | 23.46 | 23.67 | 24.14 | T5 or T4 |
| J090301.43-701117.4 | 24.06 | none | 23.60 | 23.99 | T4 or T3 |

For the first two, no type warmer than T comes close (misfit above 350, against about 10 for the best type). The distances in the summary assume the normal brightness for each type.

J090639.97-700803.1 was also in all 254 images of the two-day watch. Its brightness stayed steady to about 2%, which is the measurement error.

## Discussion

The first two are strong candidates. The third has no perfect match, and it lies at the very edge of the detector in F129, so that value is less reliable. The fourth has only three filters and is the least certain. Some distant galaxies with bright emission lines can imitate such colors. They are usually extended and rarely fit all four filters.

Types and distances are estimates from colors alone. Real brown dwarfs of one type differ from each other, and pairs look brighter and therefore closer. A spectrum, for example with Roman's own prism, would confirm them. A second look after a year would show their motion across the sky.

## Corrections

None so far.
