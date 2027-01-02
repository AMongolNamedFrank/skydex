---
id: dso0206-archival-tno-2019
name: DSO0206
short_description: A February track turns up in a different field in March (2019)
claim: DSO0206 is a candidate trans-Neptunian object with 7 measurements on 5 UTC dates from 2019-02-10 to 2019-03-07. A bound fit gives 0.121 arcsec radial RMS.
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
  ra_deg: 148.569358
  dec_deg: 6.75909
  epoch_mjd: 58524.2394144
identifiers:
- DSO0206
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 7 measurements on 5 UTC dates
- label: Arc
  value: 24.87 days, 2019-02-10 to 2019-03-07
- label: Radial RMS
  value: 0.121 arcsec
- label: Approximate distance
  value: 42.6 to 44.8 au from the Sun
viewer_data:
  dots:
  - - 148.569358
    - 6.75909
    - 43.7
  - - 148.45831
    - 6.801126
    - 43.7
  - - 148.458248
    - 6.801082
    - 43.7
  - - 148.292949
    - 6.866458
    - 43.7
  - - 148.292877
    - 6.866443
    - 43.7
  - - 148.275349
    - 6.873516
    - 43.7
  - - 148.118209
    - 6.939462
    - 43.7
reproduce:
  files:
  - path: findings/code/dso0206-archival-tno-2019/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso0206-archival-tno-2019/residuals.csv
    label: Positions and orbit residuals in arcseconds
  data_inputs: Public archive exposures listed in the astrometry. Use UTC midpoints and the station codes in the file. Fit the two coordinates with their listed uncertainties and include light time. DECam (2019A-0305, 2019A-0332). Gaia DR3 reference frame. The residuals use a bound trajectory and the listed astrometry.
credit:
  observed_by: DECam (2019A-0305, 2019A-0332)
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
reported_to: MPC submission 2027-01-02T05:04:57.190_0000CUJs by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2019, DECam recorded a faint moving source on 5 dates. At the time of these observations the object appeared to be roughly 42.6 to 44.8 times as far from the Sun as Earth.

## Introduction

The first and last positions are 1738.7 arcsec apart on the sky. This separation includes the effect of Earth’s own motion and cannot by itself give the speed around the Sun.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 7 positions come from individual exposures registered against Gaia DR3, with reported uncertainties of 0.10 to 0.12 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.121 arcsec radial RMS and a largest residual of 0.188 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

The March 7 measurement is the only point from that date. The earlier data predict it to within 0.50 arcsec. This check matters because the 25-day span depends on that one recovery. Images from a different observing season would test the longer-term path.
