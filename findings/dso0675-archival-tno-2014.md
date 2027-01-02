---
id: dso0675-archival-tno-2014
name: DSO0675
short_description: Two independent sets of exposures each night trace a moving source for a week (2014)
claim: DSO0675 is a candidate trans-Neptunian object with 16 positions on 8 dates from 2014-02-03 to 2014-02-10. A bound fit gives 0.106 arcsec radial RMS.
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
  ra_deg: 135.0717964
  dec_deg: -4.8964899
  epoch_mjd: 56691.2621021
identifiers:
- DSO0675
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 16 positions on 8 UTC dates
- label: Interval
  value: 7.07 days from 2014-02-03 to 2014-02-10
- label: Radial RMS
  value: 0.106 arcsec
- label: Trial distance
  value: 36.3 au from the Sun, model dependent
viewer_data:
  dots:
  - - 135.0717964
    - -4.8964899
    - 36.3
  - - 135.0700486
    - -4.8961354
    - 36.3
  - - 135.048916
    - -4.8915845
    - 36.3
  - - 135.0470394
    - -4.8911951
    - 36.3
  - - 135.026297
    - -4.8865821
    - 36.3
  - - 135.0251677
    - -4.8863269
    - 36.3
  - - 135.0034832
    - -4.8813498
    - 36.3
  - - 135.0024525
    - -4.8810706
    - 36.3
  - - 134.9806446
    - -4.8758837
    - 36.3
  - - 134.9792823
    - -4.87552
    - 36.3
  - - 134.9577225
    - -4.8702329
    - 36.3
  - - 134.9561527
    - -4.8698834
    - 36.3
  - - 134.9348807
    - -4.864475
    - 36.3
  - - 134.9337846
    - -4.8642431
    - 36.3
  - - 134.9110023
    - -4.8581932
    - 36.3
  - - 134.9100456
    - -4.8579327
    - 36.3
reproduce:
  files:
  - path: findings/code/dso0675-archival-tno-2014/positions.psv
    label: Reviewed ADES positions and exposure identifiers
  - path: findings/code/dso0675-archival-tno-2014/residuals.csv
    label: Fit residuals in arcseconds with comparison positions labeled
  - path: findings/code/dso0675-archival-tno-2014/members.csv
    label: DECam exposure numbers, detector, UTC midpoints and relative weights
  - path: findings/code/dso0675-archival-tno-2014/holdouts.csv
    label: Prediction errors when a whole date is omitted
  data_inputs: Retrieve the exposures in the ADES file from CADC or NOIRLab. Use the UTC times, observatory codes and per-coordinate errors. Include light travel time and planetary perturbations. The residual table uses predicted minus measured positions. Shift the g-band images to the moving path before combining them. Compute the UTC from the weighted midpoints within each group.
credit:
  observed_by: DECam (2014A-0073)
  measured_by: Frank Liao using Claude and Codex for archival measurements and checks
  found_by: Frank Liao with Claude
data:
  survey: DECam
  release: NOIRLab public archive
  usage_rules: Public archival data
known_check:
  date: '2027-01-02'
  sources:
  - SkyDex main 000f57728, individual reports, survey data and open pull requests
  - MPC Distant.txt orbital comparison at the observation epochs
  - Batch review of MPC and JPL orbits, isolated tracklets and Cerati v6 positions
  result: No secure match to a previously reported body in the comparisons performed. Other identifications may be pending.
reported_to: MPC submission 2027-01-02T09:53:30.391_0000CURc by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

A faint source appears to move against the stars in DECam images from 2014-02-03 to 2014-02-10. The 8 observing dates are consistent with an object beyond Neptune. Another observing season would test that interpretation.

## Introduction

Each of the eight nights contributes two positions from disjoint groups of images. Their separation in time provides a check on the direction of motion within each night.

## Methods

I aligned 229 DECam exposures with the trial motion to make 16 stacks. Each exposure contributes only once to this target. The same inverse-variance weights determine both the combined signal and the mean observation time. Gaia DR3 stars set the coordinate grid.

## Results

The bound model gives a radial RMS of 0.106 arcsec and a largest residual of 0.251 arcsec. The signal at the predicted position scored between 5.14 and 11.92 relative to the local noise. These scores do not account for all the paths searched. The plotted directions use a representative distance of 36.3 au. The full orbit remains uncertain.

## Discussion

Dropping one night at a time gives a worst prediction error of 0.28 arcsec. The same motion estimate guided the original search and the choice of stacks. A position from another season would test the orbit more strongly.
