---
id: dso0678-archival-tno-2014
name: DSO0678
short_description: Seven stacked positions trace a faint source across five nights (2014)
claim: DSO0678 is a candidate trans-Neptunian object with 7 positions on 5 dates from 2014-02-03 to 2014-02-10. A bound fit gives 0.112 arcsec radial RMS.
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
  ra_deg: 135.8874746
  dec_deg: -4.1134659
  epoch_mjd: 56691.2554706
identifiers:
- DSO0678
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 7 positions on 5 UTC dates
- label: Interval
  value: 7.04 days from 2014-02-03 to 2014-02-10
- label: Radial RMS
  value: 0.112 arcsec
- label: Trial distance
  value: 53.0 au from the Sun, model dependent
viewer_data:
  dots:
  - - 135.8874746
    - -4.1134659
    - 53.0
  - - 135.8862319
    - -4.1131308
    - 53.0
  - - 135.870677
    - -4.1075453
    - 53.0
  - - 135.8693695
    - -4.1071218
    - 53.0
  - - 135.8538479
    - -4.1015113
    - 53.0
  - - 135.7859131
    - -4.0757813
    - 53.0
  - - 135.769024
    - -4.069118
    - 53.0
reproduce:
  files:
  - path: findings/code/dso0678-archival-tno-2014/positions.psv
    label: Reviewed ADES positions and exposure identifiers
  - path: findings/code/dso0678-archival-tno-2014/residuals.csv
    label: Fit residuals in arcseconds with comparison positions labeled
  - path: findings/code/dso0678-archival-tno-2014/members.csv
    label: DECam exposure numbers, detector, UTC midpoints and relative weights
  - path: findings/code/dso0678-archival-tno-2014/holdouts.csv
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
reported_to: MPC submission 2027-01-02T09:55:17.196_0000CURg by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

A faint source appears to move against the stars in DECam images from 2014-02-03 to 2014-02-10. The 5 observing dates are consistent with an object beyond Neptune. Another observing season would test that interpretation.

## Introduction

A stationary source near the moving path could mimic part of the signal. Comparisons with other nights flagged contaminated frames on February 3. Exposure 283906 was also excluded on February 10.

## Methods

I aligned 272 DECam exposures with the trial motion to make 7 stacks. Each exposure contributes only once to this target. The same inverse-variance weights determine both the combined signal and the mean observation time. Gaia DR3 stars set the coordinate grid.

## Results

The bound model gives a radial RMS of 0.112 arcsec and a largest residual of 0.239 arcsec. The signal at the predicted position scored between 5.03 and 8.14 relative to the local noise. These scores do not account for all the paths searched. The plotted directions use a representative distance of 53.0 au. The full orbit remains uncertain. The unconstrained fit reached or exceeded escape speed. The distance depends on requiring a bound orbit.

## Discussion

With one night removed at a time, the largest prediction error was 0.24 arcsec. A possible 2015 counterpart gave inconsistent peak positions when the data were split. Only the February 2014 measurements enter this report.
