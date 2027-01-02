---
id: dso1127-archival-tno-2016-2017
name: DSO1127
short_description: Seventeen positions trace a slow source across the new year (2016–2017)
claim: DSO1127 is a candidate trans-Neptunian object with 17 measurements on 3 UTC dates from 2016-12-23 to 2017-01-04. A bound fit gives 0.041 arcsec radial RMS.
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
  ra_deg: 39.396389
  dec_deg: 13.563044
  epoch_mjd: 57745.2742153
identifiers:
- DSO1127
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 17 measurements on 3 UTC dates
- label: Arc
  value: 12.13 days, 2016-12-23 to 2017-01-04
- label: Radial RMS
  value: 0.041 arcsec
- label: Approximate distance
  value: 40.9 au from the Sun
viewer_data:
  dots:
  - - 39.396389
    - 13.563044
    - 40.9
  - - 39.396347
    - 13.563041
    - 40.9
  - - 39.396287
    - 13.563015
    - 40.9
  - - 39.341634
    - 13.548058
    - 40.9
  - - 39.3416
    - 13.548063
    - 40.9
  - - 39.341551
    - 13.548057
    - 40.9
  - - 39.341511
    - 13.54804
    - 40.9
  - - 39.341478
    - 13.548021
    - 40.9
  - - 39.341427
    - 13.548015
    - 40.9
  - - 39.341384
    - 13.547996
    - 40.9
  - - 39.341339
    - 13.547997
    - 40.9
  - - 39.341306
    - 13.547985
    - 40.9
  - - 39.280154
    - 13.532144
    - 40.9
  - - 39.28014
    - 13.532178
    - 40.9
  - - 39.280109
    - 13.532148
    - 40.9
  - - 39.280059
    - 13.532146
    - 40.9
  - - 39.280056
    - 13.532137
    - 40.9
reproduce:
  files:
  - path: findings/code/dso1127-archival-tno-2016-2017/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1127-archival-tno-2016-2017/residuals.csv
    label: Positions and orbit residuals in arcseconds
  data_inputs: Public archive exposures listed in the astrometry. Use UTC midpoints and the station codes in the file. Fit the two coordinates with their listed uncertainties and include light time. CFHT MegaPrime (16BH04). Gaia DR3 reference frame. The residuals use a bound trajectory and the listed astrometry.
credit:
  observed_by: CFHT MegaPrime (16BH04)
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
reported_to: MPC submission 2027-01-02T05:36:41.336_0000CUKT by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2016–2017, CFHT MegaPrime recorded a faint moving source on 3 dates. At the time of these observations the object appeared to be roughly 40.9 times as far from the Sun as Earth.

## Introduction

The first and last positions are 422.1 arcsec apart on the sky. This separation includes the effect of Earth’s own motion and cannot by itself give the speed around the Sun.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 17 positions come from individual exposures registered against Gaia DR3, with reported uncertainties of 0.05 to 0.05 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.041 arcsec radial RMS and a largest residual of 0.082 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

None of 174 comparisons with other dates found a catalog source within 0.6 arcsec of the measured positions. The 17 measurements constrain the motion within each night much better than they constrain the full orbit. Images from a different observing season would test the longer-term path.
