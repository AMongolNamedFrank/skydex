---
id: rubin-twelve-unnamed-comet-orbits
name: Twelve unnamed Rubin objects on comet-like orbits, and two misfiled sightings
batch_count: 12
short_description: Twelve likely comets from Rubin data, none from another star. Two July 2025 sightings look misfiled.
claim: Twelve objects that Rubin Observatory reported without a name follow nearly parabolic orbits, like long-period comets.
  Traced back before the planets disturbed them, none comes from outside the solar system. Two Rubin sightings of 3 July 2025,
  filed under asteroid 2025 OD795, fit one of the twelve (RL025qN) instead.
claim_type: measurement
status: candidate
kind: long-period-comet-candidates
uat:
- Long period comets
- Orbit determination
moving: true
discoverer: Vera C. Rubin Observatory (objects); KammaKamma (@KammaKamma) (orbits and origin)
discovered_date: '2027-01-01'
viewer: data-plot
coords:
  ra_deg: 46.22529
  dec_deg: -64.69773
  epoch_mjd: 61391.04560
identifiers:
- RL025qF
- RL025qM
- RL025qP
- OC20601
- RL025qK
- RL025q9
- RL025qC
- RL025qS
- RL025qA
- RL025qL
- RL025qE
- RL025qN
summary_rows:
- label: comes closest to the Sun
  value: RL025qF, 1.815 ± 0.007 au
  dim: about 6 June 2032, give or take a week; now still 16 au away
- label: stays farthest out
  value: RL025qN, 13.81 ± 0.01 au
  dim: among known comets only C/2025 D1 stays farther out
- label: from another star
  value: none of the twelve
  dim: the least certain, RL025qF, could have arrived with at most about 1.6 km/s (2 sigma)
- label: misfiled sightings
  value: 2, from 3 July 2025
  dim: 0.4 and 0.7 arcsec from RL025qN, 11 arcmin from 2025 OD795
reproduce:
  command: python3 findings/code/rubin-twelve-unnamed-comet-orbits/orbits.py
  files:
  - path: findings/code/rubin-twelve-unnamed-comet-orbits/orbits.py
    label: Fits the orbits, traces them back and tests the two sightings
  - path: findings/code/rubin-twelve-unnamed-comet-orbits/orbits.csv
    label: The twelve orbits with errors
  - path: findings/code/rubin-twelve-unnamed-comet-orbits/sightings.txt
    label: All Rubin sightings used, from the MPC isolated tracklet file
  - path: findings/code/rubin-twelve-unnamed-comet-orbits/filed_as_2025_od795.txt
    label: The nine sightings filed under 2025 OD795 at the MPC
  data_inputs: MPC isolated tracklet file and MPC observations service, both 1 January 2027; JPL DE440
credit:
  observed_by: Vera C. Rubin Observatory
  measured_by: Rubin (positions); KammaKamma, with the AI system Claude (Anthropic) (orbits)
  found_by: Rubin (objects); KammaKamma, with the AI system Claude (Anthropic) (orbit type, origin, misfiled sightings)
data:
  survey: Rubin Observatory, station X05
  release: MPC isolated tracklet file, 1 January 2027
  usage_rules: Public data from the Minor Planet Center
known_check:
  date: '2027-01-01'
  sources:
  - JPL Small-Body Database, all 907 objects with e above 0.95 and perihelion beyond 1.5 au
  - All Skydex entries and data tables, by label
  - GitHub, by label
  result: None has a name or a JPL orbit. RL025qL is on Skydex already (rl025ql-possible-comet). The GitHub project derek/starlord
    published matching orbits for the other eleven on the same day, independently. The origin and the misfiled sightings
    were not found anywhere.
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/rubin-twelve-unnamed-comet-orbits/orbits.csv", "x": "q_au", "y": ["original_inv_a_1e6_per_au"], "err": "original_inv_a_err"}
    mode: "scatter"
    x_label: "Closest distance to the Sun (au)"
    y_label: "Bound before meeting the planets (1/a, millionths per au)"
    series:
      - label: "Bound before meeting the planets (1/a, millionths per au)"
        style: points
        points:
          [[1.815, -461, 1129], [2.86, 347, 38], [4.285, 40, 97], [4.972, 712, 700], [6.021, 561, 8], [6.229, 1408, 7], [7.311, -7, 39], [7.802, 117, 40],
           [8.471, 166, 41], [10.033, 82, 7], [10.245, 81, 1], [13.809, 275, 288]]
---

## Plain-language summary

Rubin Observatory has reported twelve faint moving objects that have no name yet. Their paths are those of comets that fall in from the far edge of the solar system. We checked whether any of them came from another star. None did. We also found two sightings that seem to be filed under the wrong object.

## Introduction

The Minor Planet Center keeps a public file of sightings that are not yet tied to a known object. Rubin discovered these twelve and linked its own sightings. What we add is where they come from, and one filing error.

## Methods

We fitted each orbit to Rubin's sightings, with the pull of the Sun and all eight planets. We then followed it back to 250 au from the Sun, before the planets changed it, and measured how firmly it was bound there. The orbits were calculated twice with separate programs, which agree within the errors.

## Results

| Label | Sightings | Days covered | Closest to Sun (au) | Date of closest approach | Tilt |
|---|---|---|---|---|---|
| RL025qF | 12 | 42 | 1.815 ± 0.007 | 6 June 2032 ± 7 days | 107.6° |
| RL025qM | 11 | 33 | 2.860 | 4 February 2028 | 49.4° |
| RL025qP | 10 | 35 | 4.285 | 10 October 2026 | 72.9° |
| OC20601 | 21 | 32 | 4.972 | 6 May 2025 | 168.6° |
| RL025qK | 15 | 80 | 6.021 | 1 February 2026 | 49.6° |
| RL025q9 | 21 | 400 | 6.229 | 19 September 2024 | 71.9° |
| RL025qC | 23 | 71 | 7.311 | 4 August 2024 | 89.7° |
| RL025qS | 15 | 81 | 7.802 | 4 September 2026 | 100.8° |
| RL025qA | 16 | 57 | 8.471 | 21 August 2027 | 102.3° |
| RL025qL | 19 | 181 | 10.033 | 30 December 2025 | 31.3° |
| RL025qE | 28 | 380 | 10.245 | 26 July 2025 | 129.0° |
| RL025qN | 13 | 38 | 13.809 ± 0.007 | 29 May 2026 ± 22 days | 87.5° |

**Origin.** The chart shows how firmly each object was bound before it met the planets. Above zero means bound to the Sun. An object from another star would lie far below zero: 3I/ATLAS would be at about -3,800,000 on this scale. All twelve are bound or agree with zero within the errors.

**Two misfiled sightings.** The MPC files two Rubin sightings of 3 July 2025 under the asteroid 2025 OD795. The asteroid's other seven sightings fit one orbit to 0.05 arcsec, and that orbit misses the two by 11 arcmin. The orbit of RL025qN, fitted without them, passes 0.4 and 0.7 arcsec from them.

## Discussion

- **Comet or not:** the orbits are typical of comets, but we have seen no image of a coma or tail.
- **Short coverage:** for RL025qF, OC20601 and RL025qN the origin is still uncertain, because they were followed for only 32 to 42 days.
- **RL025qF is worth watching.** It is already at magnitude 23 at 16 au, which hints at activity, and it comes inside 2 au in 2032. How bright it will get cannot be predicted from these data.
- **Only gravity** was included. Gas jets could shift the orbits slightly.
- **Method:** the calculations and this text were made with the help of an AI system.

**What would settle it:** new sightings of RL025qF and RL025qN, and a deep image to look for a coma.

## Corrections
