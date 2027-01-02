---
id: dso1133-archival-tno-2013
name: DSO1133
short_description: A faint August track tests the limits of single-image measurements (2013)
claim: DSO1133 is a candidate trans-Neptunian object with 8 measurements on 3 UTC dates from 2013-08-05 to 2013-08-09. A bound fit gives 0.079 arcsec radial RMS.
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
  ra_deg: 20.159455
  dec_deg: 3.484459
  epoch_mjd: 56509.610625
identifiers:
- DSO1133
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 8 measurements on 3 UTC dates
- label: Arc
  value: 3.99 days, 2013-08-05 to 2013-08-09
- label: Radial RMS
  value: 0.079 arcsec
- label: Approximate distance
  value: 37 to 44 au from the Sun
viewer_data:
  dots:
  - - 20.159455
    - 3.484459
    - 40.5
  - - 20.159445
    - 3.48447
    - 40.5
  - - 20.159407
    - 3.484442
    - 40.5
  - - 20.152077
    - 3.48297
    - 40.5
  - - 20.152045
    - 3.482966
    - 40.5
  - - 20.12686
    - 3.477515
    - 40.5
  - - 20.126805
    - 3.477511
    - 40.5
  - - 20.126743
    - 3.477469
    - 40.5
reproduce:
  files:
  - path: findings/code/dso1133-archival-tno-2013/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1133-archival-tno-2013/residuals.csv
    label: Positions and orbit residuals in arcseconds
  data_inputs: Public archive exposures listed in the astrometry. Use UTC midpoints and the station codes in the file. Fit the two coordinates with their listed uncertainties and include light time. CFHT MegaPrime (13AP07). Gaia DR3 reference frame. The residuals use a bound trajectory and the listed astrometry.
credit:
  observed_by: CFHT MegaPrime (13AP07)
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
reported_to: MPC submission 2027-01-02T05:41:54.424_0000CUKg by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2013, CFHT MegaPrime recorded a faint moving source on 3 dates. At the time of these observations the object appeared to be roughly 37 to 44 times as far from the Sun as Earth.

## Introduction

The first and last positions are 120.2 arcsec apart on the sky. This separation includes the effect of Earth’s own motion and cannot by itself give the speed around the Sun.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 8 positions come from individual exposures registered against Gaia DR3, with reported uncertainties of 0.05 to 0.10 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.079 arcsec radial RMS and a largest residual of 0.143 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

Four of the eight positions have reported signal-to-noise below five. The image review checked all eight locations and the search found no fixed match in 44 comparisons within 0.6 arcsec. The four-day arc leaves identification open. Images from a different observing season would test the longer-term path.
