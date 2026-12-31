---
id: roman-1400-seven-more-asteroids
name: 7 more asteroids with orbits in the Roman XMM-LSS field
batch_count: 7
short_description: Seven asteroids missed by earlier searches of the same five nights of Roman images, each with
  an orbit.
claim: Seven asteroid candidates followed by Roman for 3.7 to 4.5 days on 23-27 December 2026 match no catalogued
  asteroid and no earlier public list in our checks. All have fitted main-belt orbits (a = 2.33 to 3.17 au).
claim_type: candidate detection
status: candidate
kind: asteroids
uat:
- Asteroids
- Main belt asteroids
moving: true
discoverer: KammaKamma (@KammaKamma)
discovered_date: '2026-12-31'
viewer: solar-orbit
images:
  cutouts:
  - src: findings/assets/roman-1400-seven-more-asteroids/mr26221.webp
    label: MR26221 · 17 images shifted to follow it and averaged
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1400-seven-more-asteroids/mr26061.webp
    label: MR26061 · 11 images shifted to follow it and averaged
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1400-seven-more-asteroids/mr26068.webp
    label: MR26068 · 13 images shifted to follow it and averaged
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1400-seven-more-asteroids/mr26085.webp
    label: MR26085 · 18 images shifted to follow it and averaged
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1400-seven-more-asteroids/mr26114.webp
    label: MR26114 · 16 images shifted to follow it and averaged
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1400-seven-more-asteroids/mr26132.webp
    label: MR26132 · 14 images shifted to follow it and averaged
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1400-seven-more-asteroids/mr26213.webp
    label: MR26213 · 14 images shifted to follow it and averaged
    crosshair:
    - 0.5
    - 0.5
  fov_arcsec: 4
  scale_label: 4″ field · north up, east left
coords:
  ra_deg: 37.264878
  dec_deg: -4.528927
  epoch_mjd: 61400.32158
identifiers:
- MR26061
- MR26068
- MR26085
- MR26114
- MR26132
- MR26213
- MR26221
summary_rows:
- label: asteroids with no catalogue match
  value: '7'
  dim: 103 positions · 11 to 18 each · arcs of 3.7 to 4.5 days
- label: orbit size
  value: 2.33 to 3.17 au
  dim: semimajor axis · 5 to 95% ranges in the table
- label: chance tracks this long
  value: '0'
  dim: in three runs on shifted images
- label: our other tracks here
  value: '236'
  dim: left out · 234 already public, 2 too uncertain
viewer_data:
  el:
    a: 2.7681
    e: 0.1452
    i: 14.935
    node: 119.996
    peri: 357.067
    M0: 310.307
    n: 0.214003
    epoch: 2461400.8224
  obs_jd:
  - 2461398.2566
  - 2461399.0578
  - 2461399.2744
  - 2461399.9481
  - 2461400.0234
  - 2461400.0314
  - 2461400.7364
  - 2461400.7524
  - 2461400.8224
  - 2461400.8263
  - 2461401.5201
  - 2461401.5362
  - 2461401.5913
  - 2461401.5993
  - 2461401.9904
  - 2461401.9943
  - 2461401.9983
  orbits_file: findings/code/roman-1400-seven-more-asteroids/catalog.csv
reproduce:
  files:
  - path: findings/code/roman-1400-seven-more-asteroids/catalog.csv
    label: 'The 7 asteroids: orbits with ranges, brightness'
  - path: findings/code/roman-1400-seven-more-asteroids/positions.csv
    label: All 103 positions, with Roman's place and the file names
  data_inputs: Public Roman WFI single-exposure source catalogues and calibrated images, program 1400, from MAST
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope, WFI program 1400
  measured_by: KammaKamma, with the AI system Claude (Anthropic)
  found_by: KammaKamma, with the AI system Claude (Anthropic)
data:
  survey: Roman WFI, XMM-LSS field
  release: Program 1400, 23-27 December 2026 UTC
  usage_rules: Public data via STScI MAST
known_check:
  date: '2026-12-31'
  sources:
  - MPChecker, observatory code 289 (31 December, two times for each object)
  - JPL Small-Body Database (26 to 31 December)
  - All Skydex data tables (31 December)
  - Roman Field Notes, all tables (31 December)
  result: No match in place and motion. Skydex and Roman Field Notes were compared by position in the same images.
    One of the 14 positions of MR26213 is also in a table of unlinked detections in Roman Field Notes. The Minor
    Planet Center file of unlinked observations was not checked.
reported_to: not yet
---

## Plain-language summary

Several teams have already pulled hundreds of moving asteroids out of five nights of Roman images of one patch of sky. These seven were still missing from the public lists we checked, and each was followed long enough to work out its orbit.

## Introduction

This field is well searched: [250 asteroids with orbits](https://skydex.org/roman-1400-asteroid-orbits) by Ruturaj Bhosale and 133 tracks in Philip Youssef's [Roman Field Notes](https://phyous.github.io/roman-1400/) came first. We searched independently, compared afterwards and list only what remained.

## Methods

We removed every source that stays in place from the Roman catalogues, linked the rest into tracks over several days and fitted an orbit with the Sun's gravity and Roman's own position. Repeating the search on shifted images gave no chance track with ten or more detections; each object here has at least 11. Six were found on 26 December and one, MR26221, on 31 December. We then looked at the images: light appears at the measured places, stretched along the direction of motion for the faster objects.

## Results

| Object | a (au) | e | i (°) | Detections | Arc (days) |
|---|---:|---:|---:|---:|---:|
| MR26061 | 3.17 | 0.21 | 26.0 | 11 | 4.4 |
| MR26068 | 3.17 | 0.07 | 13.7 | 13 | 4.4 |
| MR26085 | 3.13 | 0.08 | 24.4 | 18 | 4.4 |
| MR26114 | 3.10 | 0.22 | 19.4 | 16 | 4.5 |
| MR26132 | 3.02 | 0.17 | 16.1 | 14 | 4.5 |
| MR26213 | 2.33 | 0.29 | 22.8 | 14 | 4.4 |
| MR26221 | 2.77 | 0.15 | 14.9 | 17 | 3.7 |

All seven are main-belt asteroids. MR26213 has the smallest orbit and comes closest to the Sun, at about 1.66 au.

## Discussion

These are candidates, and none has been sent to the Minor Planet Center. The orbits rest on less than five days, so predicted places will soon become too uncertain to find the objects easily.

- **Brightness:** measured in an aperture stretched along the trail. Some images have a star or spike close by, so single values can be off by several tenths of a magnitude.
- **Left out:** 234 of our tracks that others had already published, one single-position overlap (MR26150) and one distant candidate that fell on a star's spike in two of six images.
- **Method:** the search and this text were made with the help of an AI system.

**What would settle it:** the same objects in later Roman images, or a link to older unlinked observations at the Minor Planet Center.
