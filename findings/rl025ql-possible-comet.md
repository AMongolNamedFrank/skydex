---
id: rl025ql-possible-comet
name: RL025qL
short_description: "Possible comet waking up just beyond Saturn, on a 120,000-year orbit"
claim: "RL025qL, an unnamed object found by Rubin Observatory, has a long-period comet's orbit (q 10.04 au, i 31.3 deg, barycentric a about 2,440 au) and is missing from 2016 Subaru images that should show it, so it was at least 0.5 mag fainter then than an inactive body of its 2026 brightness. This suggests, but does not prove, comet activity."
claim_type: null-result
status: candidate
kind: comet
uat:
  - Comets
  - Long period comets
moving: true
discoverer: "Vera C. Rubin Observatory (object); Brandon Schlichter (@BrandonS1985) (orbit type and fading)"
discovered_date: "2026-12-31"
viewer: figure
images:
  cutouts:
    - src: findings/assets/rl025ql-possible-comet/line-2016.webp
      label: "Subaru 2016, nine exposures added along the predicted line, cut into 4 rows. Nothing stands out"
    - src: findings/assets/rl025ql-possible-comet/line-2016-test.webp
      label: "Same images with five test objects added (the middle one is split between rows 2 and 3)"
  crosshair: false
  fov_arcsec: 62
  figure: findings/assets/rl025ql-possible-comet/evidence.webp
  figure_caption: "Top: nine 2016 Subaru exposures added along the predicted line, and the same with five test objects of i 25.6. Bottom: brightness with distance taken out."
coords:
  ra_deg: 322.298625
  dec_deg: -45.613333
  epoch_mjd: 61354.05067
identifiers:
  - "RL025qL (MPC isolated tracklet file, station X05)"
summary_rows:
  - label: orbit
    value: "q 10.04 au, i 31.3 deg, e 0.996"
    dim: "around the solar system's center; a 2,440 au (95%: 2,365 to 2,535); perihelion 2025-12-30"
  - label: sightings
    value: "19 on 8 nights"
    dim: "Rubin, 2026-05-13 to 2026-11-10, scatter 0.15 arcsec"
  - label: 2016 images
    value: "not seen"
    dim: "HSC-SSP, 4 nights; 24 of 24 planted objects at i 25.6 recovered; expected i 25.1 to 25.2"
  - label: 2021 images
    value: "not seen"
    dim: "DECam, 2 nights, about 85% of the predicted line covered"
viewer_data:
  export_pill: "RL025qL · possible comet · q 10.0 au"
reproduce:
  command: null
  files:
    - path: findings/code/rl025ql-possible-comet/sightings.csv
      label: The 19 Rubin sightings from the MPC isolated tracklet file
    - path: findings/code/rl025ql-possible-comet/summary.json
      label: Orbit, limits and planted-object counts
  repo: null
  data_inputs: "MPC isolated tracklet file (2026-12-30); HSC-SSP PDR3; DECam exposures 1008387 and 1008844 (NOIRLab archive)"
credit:
  observed_by: "Vera C. Rubin Observatory; Subaru HSC-SSP; DECam program 2020B-0300"
  measured_by: "Rubin (2026 positions); B. Schlichter with Claude (Anthropic) (limits)"
  found_by: "Rubin (object); B. Schlichter with Claude (Anthropic) (orbit type and fading)"
data:
  survey: "Rubin LSST, HSC-SSP, DECam"
  release: "MPC isolated tracklet file 2026-12-30; HSC-SSP PDR3; NOIRLab archive"
  usage_rules: "Public data. No Rubin image pixels are shown."
known_check:
  date: "2026-12-31"
  sources: ["MPC orbit catalog", "JPL Small-Body Database (asteroids and comets)", "SkyDex", "Giorgi 2026 catalog"]
  result: "No match"
reported_to: "MPC Help Center CMSHLP-1194 (2026-12-31, question on possible activity, pending); Rubin Observatory by email (2026-12-31)"
---

## Plain-language summary
Rubin Observatory saw an unnamed object 10 au from the Sun on an orbit that takes about 120,000 years. It is missing from older images that should show it, which is what a comet that has recently become active would look like.

## Introduction
Most comets are found once they are bright. An object caught just as it wakes up beyond Saturn, too cold for water ice to drive it, would help show what does.

## Methods
The orbit was fitted to Rubin's 19 sightings in the MPC isolated tracklet file, planets included. Nine Subaru HSC exposures from 2016 and two DECam exposures from June 2021 were added up along the predicted line, with known stars and galaxies masked. Test objects were planted in the Subaru images before masking and searched for the same way.

## Results
Nothing stands out on the line. In 2016 all 24 planted objects of i 25.6 were recovered, while an inactive body of the 2026 brightness would be i 25.1 to 25.2, so RL025qL was at least 0.5 mag too faint. In 2021 it was probably 0.8 mag or more too faint, on the 85% of the line that was imaged.

## Limits
No image shows a coma or tail. Rotation could change the brightness, but it would have to be faint on all six nights. An orbit error larger than the fit allows would also explain the misses. The Subaru search covered 4 sigma along the line and 11 arcsec to each side.

## Open questions
Does it show a coma in Rubin's own images? The next good view from the ground is from about May 2027.
