---
id: dso0212-archival-tno-2019
name: DSO0212
short_description: Two March images test a February track (2019)
claim: DSO0212 is a candidate trans-Neptunian object with 7 measurements on 4 UTC dates from 2019-02-24 to 2019-03-07. A bound fit gives 0.129 arcsec radial RMS.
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
  ra_deg: 147.775477
  dec_deg: 6.016994
  epoch_mjd: 58538.2475683
identifiers:
- DSO0212
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 7 measurements on 4 UTC dates
- label: Arc
  value: 10.93 days, 2019-02-24 to 2019-03-07
- label: Radial RMS
  value: 0.129 arcsec
- label: Approximate distance
  value: 38.5 to 45.9 au from the Sun
viewer_data:
  dots:
  - - 147.775477
    - 6.016994
    - 42.2
  - - 147.716946
    - 6.037085
    - 42.2
  - - 147.71687
    - 6.037127
    - 42.2
  - - 147.678284
    - 6.050587
    - 42.2
  - - 147.677408
    - 6.050947
    - 42.2
  - - 147.566274
    - 6.0909
    - 42.2
  - - 147.564872
    - 6.091406
    - 42.2
reproduce:
  files:
  - path: findings/code/dso0212-archival-tno-2019/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso0212-archival-tno-2019/residuals.csv
    label: Positions and orbit residuals in arcseconds
  data_inputs: Public archive exposures listed in the astrometry. Use UTC midpoints and the station codes in the file. Fit the two coordinates with their listed uncertainties and include light time. DECam (2019A-0305, 2019A-0272, 2019A-0332). Gaia DR3 reference frame. The residuals use a bound trajectory and the listed astrometry.
credit:
  observed_by: DECam (2019A-0305, 2019A-0272, 2019A-0332)
  measured_by: Frank Liao using Claude and Codex for measurement and verification
  found_by: Frank Liao with Claude
data:
  survey: DECam
  release: Public NOIRLab archive
  usage_rules: Public archival data
known_check:
  date: '2027-01-02'
  sources:
  - MPC Distant.txt, common-epoch orbit screen
  - SkyDex main, survey tables and open PR titles
  - 1 January review of the original track against MPChecker, JPL orbits, MPC isolated observations and Cerati v6
  result: No secure identification with a designated body in the comparisons performed. Short arcs and unpublished reports can still overlap.
reported_to: MPC submission 2027-01-02T05:26:14.971_0000CUK5 by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2019, DECam recorded a faint moving source on 4 dates. At the time of these observations the object appeared to be roughly 38.5 to 45.9 times as far from the Sun as Earth.

## Introduction

The first and last positions are 800.2 arcsec apart on the sky. This separation includes the effect of Earth’s own motion and cannot by itself give the speed around the Sun.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 7 positions come from individual exposures registered against Gaia DR3, with reported uncertainties of 0.09 to 0.20 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.129 arcsec radial RMS and a largest residual of 0.183 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

Two March 7 positions agree with predictions based on earlier nights to within 0.34 arcsec. Removing the final night shortens the arc and increases the distance uncertainty. Images from a different observing season would test the longer-term path.
