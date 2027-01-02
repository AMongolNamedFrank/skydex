---
id: dso1099-archival-tno-2014
name: DSO1099
short_description: Four nights of faint detections suggest a distant moving object (2014)
claim: DSO1099 is a candidate trans-Neptunian object with 4 positions on 4 dates from 2014-02-04 to 2014-02-07. A bound fit gives 0.078 arcsec radial RMS.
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
  ra_deg: 135.4004438
  dec_deg: -4.5493818
  epoch_mjd: 56692.2756386
identifiers:
- DSO1099
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 4 positions on 4 UTC dates
- label: Interval
  value: 3.01 days from 2014-02-04 to 2014-02-07
- label: Radial RMS
  value: 0.078 arcsec
- label: Trial distance
  value: 51.1 au from the Sun, model dependent
viewer_data:
  dots:
  - - 135.4004438
    - -4.5493818
    - 51.1
  - - 135.3801188
    - -4.5435505
    - 51.1
  - - 135.3597947
    - -4.5374915
    - 51.1
  - - 135.3388201
    - -4.5311922
    - 51.1
reproduce:
  files:
  - path: findings/code/dso1099-archival-tno-2014/positions.psv
    label: Reviewed ADES positions and exposure identifiers
  - path: findings/code/dso1099-archival-tno-2014/residuals.csv
    label: Fit residuals in arcseconds with comparison positions labeled
  - path: findings/code/dso1099-archival-tno-2014/members.csv
    label: DECam exposure numbers, detector, UTC midpoints and relative weights
  - path: findings/code/dso1099-archival-tno-2014/holdouts.csv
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
reported_to: MPC submission 2027-01-02T09:57:42.416_0000CURl by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

A faint source appears to move against the stars in DECam images from 2014-02-04 to 2014-02-07. The 4 observing dates are consistent with an object beyond Neptune. Another observing season would test that interpretation.

## Introduction

Each night provides only one measurement. Two more nights, February 3 and 8, gave weak results when the images were split. They remain outside this four-position fit.

## Methods

I aligned 199 DECam exposures with the trial motion to make 4 stacks. Each exposure contributes only once to this target. The same inverse-variance weights determine both the combined signal and the mean observation time. Gaia DR3 stars set the coordinate grid.

## Results

The bound model gives a radial RMS of 0.078 arcsec and a largest residual of 0.109 arcsec. The signal at the predicted position scored between 4.89 and 6.85 relative to the local noise. These scores do not account for all the paths searched. The plotted directions use a representative distance of 51.1 au. The full orbit remains uncertain. The unconstrained fit reached or exceeded escape speed. The distance depends on requiring a bound orbit.

## Discussion

The weakest retained stack scored 4.89 at the predicted location. The fit has just two degrees of freedom. Omitting one night leaves only three positions, so the worst prediction error of 0.36 arcsec depends strongly on the assumed speed limit. This is a low-confidence track.
