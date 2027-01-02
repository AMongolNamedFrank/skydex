---
id: dso1142-archival-tno-2005
name: DSO1142
short_description: Four nights in 2005 capture a faint object moving beyond Neptune (2005)
claim: DSO1142 is a candidate trans-Neptunian object with 11 measurements on 4 UTC dates from 2005-11-28 to 2005-12-04. A bound fit gives 0.076 arcsec radial RMS.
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
  ra_deg: 351.515077
  dec_deg: -2.100827
  epoch_mjd: 53702.2178275
identifiers:
- DSO1142
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 11 measurements on 4 UTC dates
- label: Arc
  value: 5.99 days, 2005-11-28 to 2005-12-04
- label: Radial RMS
  value: 0.076 arcsec
- label: Approximate distance
  value: 42.2 to 43.9 au from the Sun
viewer_data:
  dots:
  - - 351.515077
    - -2.100827
    - 43.05
  - - 351.51503
    - -2.100828
    - 43.05
  - - 351.515026
    - -2.10087
    - 43.05
  - - 351.511604
    - -2.103108
    - 43.05
  - - 351.511574
    - -2.103107
    - 43.05
  - - 351.511551
    - -2.103136
    - 43.05
  - - 351.511535
    - -2.103128
    - 43.05
  - - 351.509152
    - -2.105395
    - 43.05
  - - 351.509111
    - -2.10536
    - 43.05
  - - 351.509022
    - -2.105821
    - 43.05
  - - 351.509014
    - -2.10583
    - 43.05
reproduce:
  files:
  - path: findings/code/dso1142-archival-tno-2005/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1142-archival-tno-2005/residuals.csv
    label: Positions and orbit residuals in arcseconds
  data_inputs: Public archive exposures listed in the astrometry. Use UTC midpoints and the station codes in the file. Fit the two coordinates with their listed uncertainties and include light time. CFHT MegaPrime (05BC19). Gaia DR3 reference frame. The residuals use a bound trajectory and the listed astrometry.
credit:
  observed_by: CFHT MegaPrime (05BC19)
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
reported_to: MPC submission 2027-01-02T05:48:21.494_0000CUKv by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2005, CFHT MegaPrime recorded a faint moving source on 4 dates. At the time of these observations the object appeared to be roughly 42.2 to 43.9 times as far from the Sun as Earth.

## Introduction

The first and last positions are 28.3 arcsec apart on the sky. This separation includes the effect of Earth’s own motion and cannot by itself give the speed around the Sun.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 11 positions come from individual exposures registered against Gaia DR3, with reported uncertainties of 0.05 to 0.12 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.076 arcsec radial RMS and a largest residual of 0.174 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

The measurements span the end of November and the start of December. No fixed match appeared in 76 comparisons within 0.6 arcsec. The six-day baseline limits what can be inferred from the observed curvature. Images from a different observing season would test the longer-term path.
