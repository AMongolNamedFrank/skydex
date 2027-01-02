---
id: dso0677-archival-tno-2014
name: DSO0677
short_description: Twelve stacks show the same movement across six consecutive nights (2014)
claim: DSO0677 is a candidate trans-Neptunian object with 12 positions on 6 dates from 2014-02-05 to 2014-02-10. A bound fit gives 0.065 arcsec radial RMS.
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
  ra_deg: 136.211833
  dec_deg: -4.6174867
  epoch_mjd: 56693.2409531
identifiers:
- DSO0677
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 12 positions on 6 UTC dates
- label: Interval
  value: 5.05 days from 2014-02-05 to 2014-02-10
- label: Radial RMS
  value: 0.065 arcsec
- label: Trial distance
  value: 37.2 au from the Sun, model dependent
viewer_data:
  dots:
  - - 136.211833
    - -4.6174867
    - 37.2
  - - 136.2107139
    - -4.6173039
    - 37.2
  - - 136.19006
    - -4.6131397
    - 37.2
  - - 136.189086
    - -4.6129317
    - 37.2
  - - 136.16828
    - -4.6086098
    - 37.2
  - - 136.1669412
    - -4.6083374
    - 37.2
  - - 136.1465085
    - -4.6039137
    - 37.2
  - - 136.1451153
    - -4.6036232
    - 37.2
  - - 136.1246452
    - -4.5990057
    - 37.2
  - - 136.1235317
    - -4.5988028
    - 37.2
  - - 136.102218
    - -4.5938164
    - 37.2
  - - 136.1016449
    - -4.5937033
    - 37.2
reproduce:
  files:
  - path: findings/code/dso0677-archival-tno-2014/positions.psv
    label: Reviewed ADES positions and exposure identifiers
  - path: findings/code/dso0677-archival-tno-2014/residuals.csv
    label: Fit residuals in arcseconds with comparison positions labeled
  - path: findings/code/dso0677-archival-tno-2014/members.csv
    label: DECam exposure numbers, detector, UTC midpoints and relative weights
  - path: findings/code/dso0677-archival-tno-2014/holdouts.csv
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
reported_to: MPC submission 2027-01-02T09:54:09.724_0000CURe by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

A faint source appears to move against the stars in DECam images from 2014-02-05 to 2014-02-10. The 6 observing dates are consistent with an object beyond Neptune. Another observing season would test that interpretation.

## Introduction

The search split each night into two time intervals. Comparing the two positions tests whether the source keeps moving within a night as well as from one night to the next.

## Methods

I aligned 143 DECam exposures with the trial motion to make 12 stacks. Each exposure contributes only once to this target. The same inverse-variance weights determine both the combined signal and the mean observation time. Gaia DR3 stars set the coordinate grid.

## Results

The bound model gives a radial RMS of 0.065 arcsec and a largest residual of 0.107 arcsec. The signal at the predicted position scored between 6.85 and 12.78 relative to the local noise. These scores do not account for all the paths searched. The plotted directions use a representative distance of 37.2 au. The full orbit remains uncertain. The unconstrained fit reached or exceeded escape speed. The distance depends on requiring a bound orbit.

## Discussion

The worst prediction error when a date was left out was 0.20 arcsec. The source crosses a field containing other slow movers. The nearest archived position in the earlier SkyDex comparison belonged to DSO0674, about 356 arcsec away.
