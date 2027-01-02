---
id: dso1163-archival-tno-2022
name: DSO1163
short_description: A star-subtraction test preserves a 34-day track in CFHT images (2022)
claim: DSO1163 is a candidate trans-Neptunian object with 9 positions on 5 dates from 2022-01-05 to 2022-02-08. A bound fit gives 0.128 arcsec radial RMS.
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
  ra_deg: 66.079715
  dec_deg: 16.015798
  epoch_mjd: 59584.4734144
identifiers:
- DSO1163
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 9 positions on 5 UTC dates
- label: Interval
  value: 33.75 days from 2022-01-05 to 2022-02-08
- label: Radial RMS
  value: 0.128 arcsec
- label: Trial distance
  value: 42.4 au from the Sun, model dependent
viewer_data:
  dots:
  - - 66.079715
    - 16.015798
    - 42.4
  - - 66.079658
    - 16.015784
    - 42.4
  - - 66.079574
    - 16.015778
    - 42.4
  - - 65.75545
    - 16.010637
    - 42.4
  - - 65.75551
    - 16.010597
    - 42.4
  - - 65.739226
    - 16.013838
    - 42.4
  - - 65.739159
    - 16.013763
    - 42.4
  - - 65.734506
    - 16.014997
    - 42.4
  - - 65.730271
    - 16.016261
    - 42.4
reproduce:
  files:
  - path: findings/code/dso1163-archival-tno-2022/positions.psv
    label: Reviewed ADES positions and exposure identifiers
  - path: findings/code/dso1163-archival-tno-2022/residuals.csv
    label: Fit residuals in arcseconds with comparison positions labeled
  data_inputs: Retrieve the exposures in the ADES file from CADC or NOIRLab. Use the UTC times, observatory codes and per-coordinate errors. Include light travel time and planetary perturbations. The residual table uses predicted minus measured positions.
credit:
  observed_by: CFHT MegaPrime (21BC13)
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
  result: No secure match to a previously reported body in the comparisons performed. Other identifications may be pending.
reported_to: MPC submission 2027-01-02T10:01:41.410_0000CURx by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

A faint source appears to move against the stars in CFHT MegaPrime images from 2022-01-05 to 2022-02-08. The 5 observing dates are consistent with an object beyond Neptune. Another observing season would test that interpretation.

## Introduction

On January 5 a bright star affected the measurements. Fitting both sources together at three aperture radii shifted the first three centroids by at most 0.045 arcsec. A fourth shifted by 0.23 to 0.47 arcsec.

## Methods

The search compared positions across nights in the CFHT MegaPrime archive. Stellar positions from Gaia DR3 set the reference frame. Eight measurements use individual exposures and one combines two exposures. I checked the measured path using the listed errors, station locations, light travel time and planetary perturbations.

## Results

The bound model gives a radial RMS of 0.128 arcsec and a largest residual of 0.249 arcsec. The residuals describe consistency along the selected path. They do not measure how often a search of this size could find a chance alignment. The plotted directions use a representative distance of 42.4 au. The full orbit remains uncertain.

## Discussion

The three retained January positions are flagged for interference. Exposure 2694997 is excluded. The remaining measurements include one stack of two frames and preserve the full span to February 8. A later recovery could test whether the star biased the inferred motion.
