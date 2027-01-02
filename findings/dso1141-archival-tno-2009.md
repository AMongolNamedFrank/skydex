---
id: dso1141-archival-tno-2009
name: DSO1141
short_description: Two May 14 images anchor a sixteen-day track (2009)
claim: DSO1141 is a candidate trans-Neptunian object with 8 measurements on 3 UTC dates from 2009-05-14 to 2009-05-30. A bound fit gives 0.061 arcsec radial RMS.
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
  ra_deg: 245.586
  dec_deg: -0.681927
  epoch_mjd: 54965.5893021
identifiers:
- DSO1141
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 8 measurements on 3 UTC dates
- label: Arc
  value: 15.89 days, 2009-05-14 to 2009-05-30
- label: Radial RMS
  value: 0.061 arcsec
- label: Approximate distance
  value: 40.1 to 40.7 au from the Sun
viewer_data:
  dots:
  - - 245.586
    - -0.681927
    - 40.400000000000006
  - - 245.585752
    - -0.681881
    - 40.400000000000006
  - - 245.394242
    - -0.648105
    - 40.400000000000006
  - - 245.394118
    - -0.648098
    - 40.400000000000006
  - - 245.393963
    - -0.648072
    - 40.400000000000006
  - - 245.27802
    - -0.634642
    - 40.400000000000006
  - - 245.277802
    - -0.634615
    - 40.400000000000006
  - - 245.277409
    - -0.634623
    - 40.400000000000006
reproduce:
  files:
  - path: findings/code/dso1141-archival-tno-2009/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1141-archival-tno-2009/residuals.csv
    label: Positions and orbit residuals in arcseconds
  data_inputs: Public archive exposures listed in the astrometry. Use UTC midpoints and the station codes in the file. Fit the two coordinates with their listed uncertainties and include light time. CFHT MegaPrime (09AO02). Gaia DR3 reference frame. The residuals use a bound trajectory and the listed astrometry.
credit:
  observed_by: CFHT MegaPrime (09AO02)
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
reported_to: MPC submission 2027-01-02T05:31:01.911_0000CUKG by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2009, CFHT MegaPrime recorded a faint moving source on 3 dates. At the time of these observations the object appeared to be roughly 40.1 to 40.7 times as far from the Sun as Earth.

## Introduction

The first and last positions are 1123.8 arcsec apart on the sky. This separation includes the effect of Earth’s own motion and cannot by itself give the speed around the Sun.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 8 positions come from individual exposures registered against Gaia DR3, with reported uncertainties of 0.05 to 0.07 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.061 arcsec radial RMS and a largest residual of 0.105 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

Both early points are visible in the pixel check. One of 81 comparisons with other dates found a nearby catalog source. The preference for a large orbit depends on that first pair, so no dynamical class is assigned. Images from a different observing season would test the longer-term path.
