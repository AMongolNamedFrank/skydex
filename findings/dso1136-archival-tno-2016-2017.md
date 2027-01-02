---
id: dso1136-archival-tno-2016-2017
name: DSO1136
short_description: A source near the detector edge reappears across twelve days (2016–2017)
claim: DSO1136 is a candidate trans-Neptunian object with 11 measurements on 3 UTC dates from 2016-12-23 to 2017-01-04. A bound fit gives 0.033 arcsec radial RMS.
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
  ra_deg: 39.310587
  dec_deg: 13.181305
  epoch_mjd: 57745.2742153
identifiers:
- DSO1136
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 11 measurements on 3 UTC dates
- label: Arc
  value: 12.13 days, 2016-12-23 to 2017-01-04
- label: Radial RMS
  value: 0.033 arcsec
- label: Approximate distance
  value: 40.2 to 40.7 au from the Sun
viewer_data:
  dots:
  - - 39.310587
    - 13.181305
    - 40.45
  - - 39.310549
    - 13.181294
    - 40.45
  - - 39.310521
    - 13.181285
    - 40.45
  - - 39.259496
    - 13.157066
    - 40.45
  - - 39.259376
    - 13.157007
    - 40.45
  - - 39.259305
    - 13.156965
    - 40.45
  - - 39.259266
    - 13.156956
    - 40.45
  - - 39.259194
    - 13.156921
    - 40.45
  - - 39.203307
    - 13.128323
    - 40.45
  - - 39.203262
    - 13.128289
    - 40.45
  - - 39.203229
    - 13.128279
    - 40.45
reproduce:
  files:
  - path: findings/code/dso1136-archival-tno-2016-2017/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1136-archival-tno-2016-2017/residuals.csv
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
reported_to: MPC submission 2027-01-02T05:30:10.931_0000CUKD by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2016–2017, CFHT MegaPrime recorded a faint moving source on 3 dates. At the time of these observations the object appeared to be roughly 40.2 to 40.7 times as far from the Sun as Earth.

## Introduction

The first and last positions are 422.0 arcsec apart on the sky. This separation includes the effect of Earth’s own motion and cannot by itself give the speed around the Sun.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 11 positions come from individual exposures registered against Gaia DR3, with reported uncertainties of 0.05 to 0.05 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.033 arcsec radial RMS and a largest residual of 0.071 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

Changing the image boundary and fitting radius moved the centers in exposures 2068747 and 2068748 by at most 0.013 arcsec in the review. All five middle-night images show the source. No separate detector mask was available for this test. Images from a different observing season would test the longer-term path.
