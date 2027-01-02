---
id: dso1152-archival-tno-2011
name: DSO1152
short_description: An unused group of images supports a four-night moving track (2011)
claim: DSO1152 is a candidate trans-Neptunian object with 8 positions on 4 dates from 2011-08-31 to 2011-09-05. A bound fit gives 0.117 arcsec radial RMS.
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
  ra_deg: 40.414427
  dec_deg: 13.060304
  epoch_mjd: 55804.6181644
identifiers:
- DSO1152
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 8 positions on 4 UTC dates
- label: Interval
  value: 5.00 days from 2011-08-31 to 2011-09-05
- label: Radial RMS
  value: 0.117 arcsec
- label: Trial distance
  value: 44.8 au from the Sun, model dependent
viewer_data:
  dots:
  - - 40.414427
    - 13.060304
    - 44.8
  - - 40.41433
    - 13.060257
    - 44.8
  - - 40.396966
    - 13.050254
    - 44.8
  - - 40.396213
    - 13.049885
    - 44.8
  - - 40.389637
    - 13.046299
    - 44.8
  - - 40.389477
    - 13.046194
    - 44.8
  - - 40.389117
    - 13.046006
    - 44.8
  - - 40.38177
    - 13.04209
    - 44.8
reproduce:
  files:
  - path: findings/code/dso1152-archival-tno-2011/positions.psv
    label: Reviewed ADES positions and exposure identifiers
  - path: findings/code/dso1152-archival-tno-2011/residuals.csv
    label: Fit residuals in arcseconds with comparison positions labeled
  data_inputs: Retrieve the exposures in the ADES file from CADC or NOIRLab. Use the UTC times, observatory codes and per-coordinate errors. Include light travel time and planetary perturbations. The residual table uses predicted minus measured positions.
credit:
  observed_by: CFHT MegaPrime (11BD92)
  measured_by: Frank Liao using Claude and Codex for archival measurements and checks
  found_by: Frank Liao with Claude
data:
  survey: CFHT MegaPrime
  release: CADC public archive
  usage_rules: Public archival data
known_check:
  date: '2027-01-02'
  sources:
  - SkyDex main 000f57728, individual reports, survey data and open pull requests
  - MPC Distant.txt orbital comparison at the observation epochs
  - Batch review of MPC and JPL orbits, isolated tracklets and Cerati v6 positions
  result: No secure match to a previously reported body in the comparisons performed. Other identifications may be pending. Possible Kitt Peak associations MB85910 and MA20042 remain unresolved.
reported_to: MPC submission 2027-01-02T09:59:06.900_0000CURp by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

A faint source appears to move against the stars in CFHT MegaPrime images from 2011-08-31 to 2011-09-05. The 4 observing dates are consistent with an object beyond Neptune. Another observing season would test that interpretation.

## Introduction

Three unused images provide a check between the first and last observations. Combining CFHT exposures 1332437, 1332449 and 1332456 on September 1 places a peak within 0.06 arcsec of the predicted path.

## Methods

The search compared positions across nights in the CFHT MegaPrime archive. Stellar positions from Gaia DR3 set the reference frame. Each reported position comes from an individual exposure. I checked the measured path using the listed errors, station locations, light travel time and planetary perturbations.

## Results

The bound model gives a radial RMS of 0.117 arcsec and a largest residual of 0.233 arcsec. The residuals describe consistency along the selected path. They do not measure how often a search of this size could find a chance alignment. The plotted directions use a representative distance of 44.8 au. The full orbit remains uncertain. The unconstrained fit reached or exceeded escape speed. The distance depends on requiring a bound orbit.

## Discussion

The September 1 check adds no time to the arc and is excluded from the eight reported positions. Two older Kitt Peak pairs, MB85910 and MA20042, remain unlinked. No position from either pair enters the fit.
