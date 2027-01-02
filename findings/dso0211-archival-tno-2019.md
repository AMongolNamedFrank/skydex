---
id: dso0211-archival-tno-2019
name: DSO0211
short_description: A March 7 image tests a track first seen six days earlier (2019)
claim: DSO0211 is a candidate trans-Neptunian object with 15 measurements on 3 UTC dates from 2019-03-01 to 2019-03-07. A bound fit gives 0.133 arcsec radial RMS.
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
  ra_deg: 147.603137
  dec_deg: 5.411848
  epoch_mjd: 58543.21314
identifiers:
- DSO0211
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 15 measurements on 3 UTC dates
- label: Arc
  value: 5.95 days, 2019-03-01 to 2019-03-07
- label: Radial RMS
  value: 0.133 arcsec
- label: Approximate distance
  value: 40 to 55 au from the Sun
viewer_data:
  dots:
  - - 147.603137
    - 5.411848
    - 47.5
  - - 147.603077
    - 5.411873
    - 47.5
  - - 147.602948
    - 5.411894
    - 47.5
  - - 147.602881
    - 5.411951
    - 47.5
  - - 147.602746
    - 5.411947
    - 47.5
  - - 147.602738
    - 5.411907
    - 47.5
  - - 147.602638
    - 5.411997
    - 47.5
  - - 147.602529
    - 5.411999
    - 47.5
  - - 147.602518
    - 5.412082
    - 47.5
  - - 147.602454
    - 5.412074
    - 47.5
  - - 147.602389
    - 5.412102
    - 47.5
  - - 147.585289
    - 5.418978
    - 47.5
  - - 147.585191
    - 5.419009
    - 47.5
  - - 147.585147
    - 5.41901
    - 47.5
  - - 147.497976
    - 5.454593
    - 47.5
reproduce:
  files:
  - path: findings/code/dso0211-archival-tno-2019/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso0211-archival-tno-2019/residuals.csv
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
reported_to: MPC submission 2027-01-02T05:07:26.719_0000CUJt by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2019, DECam recorded a faint moving source on 3 dates. At the time of these observations the object appeared to be roughly 40 to 55 times as far from the Sun as Earth.

## Introduction

The first and last positions are 407.1 arcsec apart on the sky. This separation includes the effect of Earth’s own motion and cannot by itself give the speed around the Sun.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 15 positions come from individual exposures registered against Gaia DR3, with reported uncertainties of 0.06 to 0.12 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.133 arcsec radial RMS and a largest residual of 0.280 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

Fourteen positions came before March 7. The orbit fitted without that date predicted the final point within 0.93 arcsec. The long range of possible distances reflects the short baseline. Images from a different observing season would test the longer-term path.
