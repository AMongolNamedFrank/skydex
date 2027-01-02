---
id: dso1126-archival-tno-2016-2017
name: DSO1126
short_description: A background galaxy complicates the first night of a three-night track (2016–2017)
claim: DSO1126 is a candidate trans-Neptunian object with 15 measurements on 3 UTC dates from 2016-12-23 to 2017-01-04. A bound fit gives 0.023 arcsec radial RMS.
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
viewer: solar-orbit
coords:
  ra_deg: 39.35403
  dec_deg: 13.495185
  epoch_mjd: 57745.2742153
identifiers:
- DSO1126
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 15 measurements on 3 UTC dates
- label: Arc
  value: 12.13 days, 2016-12-23 to 2017-01-04
- label: Radial RMS
  value: 0.023 arcsec
- label: Approximate distance
  value: 41.7 au from the Sun
viewer_data:
  dots:
  - - 39.35403
    - 13.495185
    - 41.7
  - - 39.353985
    - 13.49517
    - 41.7
  - - 39.299628
    - 13.481301
    - 41.7
  - - 39.299596
    - 13.481291
    - 41.7
  - - 39.299548
    - 13.481284
    - 41.7
  - - 39.299506
    - 13.48127
    - 41.7
  - - 39.299469
    - 13.481263
    - 41.7
  - - 39.299415
    - 13.481254
    - 41.7
  - - 39.299384
    - 13.481241
    - 41.7
  - - 39.299341
    - 13.481229
    - 41.7
  - - 39.299299
    - 13.481226
    - 41.7
  - - 39.238369
    - 13.466838
    - 41.7
  - - 39.238328
    - 13.466828
    - 41.7
  - - 39.238295
    - 13.466813
    - 41.7
  - - 39.23824
    - 13.466802
    - 41.7
reproduce:
  files:
  - path: findings/code/dso1126-archival-tno-2016-2017/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1126-archival-tno-2016-2017/residuals.csv
    label: Positions and orbit residuals in arcseconds
  data_inputs: Public archive exposures listed in the astrometry. Use UTC midpoints and the station codes in the file. Fit the two coordinates with their listed uncertainties and include light time. CFHT MegaPrime (16BH04). Gaia DR3 reference frame. The residuals use a bound trajectory and the listed astrometry.
credit:
  observed_by: CFHT MegaPrime (16BH04)
  measured_by: Frank Liao using Claude and Codex for measurement and verification
  found_by: Frank Liao with Claude
data:
  survey: CFHT MegaPrime
  release: Public CADC archive
  usage_rules: Public archival data
known_check:
  date: '2027-01-02'
  sources:
  - MPC Distant.txt, common-epoch orbit screen
  - SkyDex main, survey tables and open PR titles
  - 1 January review of the original track against MPChecker, JPL orbits, MPC isolated observations and Cerati v6
  result: No secure identification with a designated body in the comparisons performed. Short arcs and unpublished reports can still overlap.
reported_to: MPC submission 2027-01-02T05:35:12.822_0000CUKO by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2016–2017, CFHT MegaPrime recorded a faint moving source on 3 dates. At the time of these observations the object appeared to be roughly 41.7 times as far from the Sun as Earth.

## Introduction

The first and last positions are 418.0 arcsec apart on the sky. This separation includes the effect of Earth’s own motion and cannot by itself give the speed around the Sun.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 15 positions come from individual exposures registered against Gaia DR3, with reported uncertainties of 0.05 to 0.05 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.023 arcsec radial RMS and a largest residual of 0.040 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

The two December 23 detections lie about 1.7 arcsec from a galaxy. Eight of 148 comparisons with other nights found nearby light, all at these two positions. Subtracting a December 28 template tests the blend, but the first pair deserves particular scrutiny. Images from a different observing season would test the longer-term path.
