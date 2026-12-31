---
id: rl00jqp-precovery-2017
name: RL00jqP
short_description: "Distant object past Neptune, traced back to 2017 in 47 public images"
claim: "RL00jqP, an unnamed distant object found by Rubin Observatory in 2025, is traced in 47 DECam and VST images from 2017 to 2025 and in three Rubin alerts of 2026, which fixes its orbit: a 118.33 au (95%: 118.28 to 118.37, barycentric), q 31.0 au, i 25.5 deg."
claim_type: precovery
status: candidate
kind: trans-neptunian-precovery
uat:
  - Trans-Neptunian objects
  - Scattered disk objects
moving: true
discoverer: "Vera C. Rubin Observatory (object); Brandon Schlichter (@BrandonS1985) (2017 to 2026 link)"
discovered_date: "2026-12-31"
viewer: solar-orbit
images:
  cutouts:
  - src: findings/assets/rl00jqp-precovery-2017/stack-all.webp
    label: All 47 images added up at the predicted spot (rows run along its path)
    crosshair: [0.5, 0.5]
  - src: findings/assets/rl00jqp-precovery-2017/stack-2017.webp
    label: 2017, 6 DECam images
    crosshair: [0.5, 0.5]
  - src: findings/assets/rl00jqp-precovery-2017/stack-2022.webp
    label: 2022, 16 VST images
    crosshair: [0.5, 0.5]
  - src: findings/assets/rl00jqp-precovery-2017/stack-2025.webp
    label: 2025, 15 DECam images
    crosshair: [0.5, 0.5]
  fov_arcsec: 20
coords:
  ra_deg: 347.977584
  dec_deg: -10.792536
  epoch_mjd: 61356.01716
identifiers:
  - "RL00jqP (MPC isolated tracklet file, station X05)"
summary_rows:
  - label: orbit
    value: "a 118.33 au, q 31.04 au, i 25.46 deg"
    dim: "barycentric a, 95%: 118.28 to 118.37; e 0.738; perihelion 2047"
  - label: old images
    value: "47 images on 18 nights, combined signal 16"
    dim: "DECam and VST, 2017-08-01 to 2025-11-24"
  - label: Rubin
    value: "15 sightings on 11 nights"
    dim: "8 nights of 2025 in the MPC file, 3 public alerts of 2026"
  - label: size
    value: "about 136 km"
    dim: "for 8% reflectivity; brightness H about 7.7"
viewer_data:
  export_pill: "RL00jqP · a 118 au · q 31 au · traced to 2017"
  el: {a: 120.9554, e: 0.74356, i: 25.4605, node: 155.2806, peri: 242.1705, M0: 354.2297, n: 0.0007409, epoch: 2461041.5}
  obs_jd: [2457986.60, 2457987.61, 2458366.71, 2459813.61, 2460289.54, 2460874.80, 2460875.74, 2460876.76, 2460880.76, 2460902.67, 2460904.74, 2460914.82, 2460915.66, 2460941.67, 2460942.67, 2460967.67, 2460968.57, 2460969.57, 2460976.59, 2460988.57, 2460991.58, 2461003.55, 2461218.92, 2461343.56, 2461356.52]
reproduce:
  command: null
  files:
    - path: findings/code/rl00jqp-precovery-2017/positions.csv
      label: Every position used in the orbit, with its source
    - path: findings/code/rl00jqp-precovery-2017/summary.json
      label: Orbit, signal by year and luck tests
  repo: null
  data_inputs: "MPC isolated tracklet file (2026-12-30); NOIRLab archive (DECam); ESO archive (VST/OmegaCAM); Rubin alerts through the Fink broker; OrbitSift-D25 (doi 10.5281/zenodo.25800843)"
credit:
  observed_by: "Vera C. Rubin Observatory; DECam programs in the NOIRLab archive; VST programs 0103.C-0326, 105.208C and 105.20A5"
  measured_by: "Rubin (2025 and 2026); Gioele Cerati, OrbitSift-D25 (3 DECam nights of 2025); B. Schlichter with Claude (Anthropic) (other DECam and VST nights)"
  found_by: "Rubin (object); B. Schlichter with Claude (Anthropic) (older images, 2026 alerts and orbit)"
data:
  survey: "Rubin LSST, DECam, VST"
  release: "Public archives as of 2026-12-31"
  usage_rules: "Public data. OrbitSift-D25 is CC BY 4.0."
known_check:
  date: "2026-12-31"
  sources: ["MPC orbit catalog", "SkyDex", "Giorgi 2026 catalog", "MPC isolated tracklet file"]
  result: "No match"
reported_to: "not yet (Rubin filed its 2025 sightings with the MPC)"
---

## Plain-language summary
Rubin Observatory saw this object past Neptune for six weeks in 2025, too short to know its orbit well. It turns out to be in public images going back to 2017, so its path around the Sun, about 1,300 years long, is now well known.

## Introduction
Objects on stretched orbits like this one were scattered outward by Neptune. Many are lost after one season, so a nine-year record is worth having.

## Methods
Rubin's 2025 sightings and three nights from OrbitSift-D25 gave a first orbit, planets included. Rubin's public alerts within 100 arcsec of the predicted place were read for 325 nights of 2026. DECam and VST images were then added up along the predicted line, with known stars masked. Five more nights were kept out of the orbit and their predicted places written down before those images were opened.

## Results
| Test | Result |
|---|---|
| 2026 Rubin alerts | 3 match, within 0.15 arcsec of the final orbit; about 1 in 100,000 by luck |
| 13 images, 5 nights, 2017 to 2023 | combined signal 8.2; 0 of 300 trials with the nights shifted reach it; about 1 in 8,700 by luck |
| 5 nights kept out of the orbit | combined signal 5.2 at the exact predicted spot |
| All 47 images | combined signal 16.1 |

## Limits
Most single images are too faint to show it alone, so the older positions come from sums. The 1 in 8,700 is extrapolated from the trials. The size assumes 8% reflectivity.

## Open questions
Subaru images of September 5 and 6, 2021 should show it clearly, but they are only in a raw archive we did not use.
