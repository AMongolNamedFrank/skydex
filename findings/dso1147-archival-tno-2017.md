---
id: dso1147-archival-tno-2017
name: DSO1147
short_description: April images test three isolated February detections (2017)
claim: DSO1147 is a candidate trans-Neptunian object with 13 measurements on 6 UTC dates from 2017-02-18 to 2017-04-25. A bound fit gives 0.121 arcsec radial RMS.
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
  ra_deg: 161.931579
  dec_deg: 33.739407
  epoch_mjd: 57802.3846539
identifiers:
- DSO1147
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 13 measurements on 6 UTC dates
- label: Arc
  value: 65.97 days, 2017-02-18 to 2017-04-25
- label: Radial RMS
  value: 0.121 arcsec
- label: Approximate distance
  value: 38.8 au from the Sun
viewer_data:
  dots:
  - - 161.931579
    - 33.739407
    - 38.8
  - - 161.906368
    - 33.747846
    - 38.8
  - - 161.708862
    - 33.806493
    - 38.8
  - - 160.598134
    - 33.819312
    - 38.8
  - - 160.59806
    - 33.819242
    - 38.8
  - - 160.597893
    - 33.819195
    - 38.8
  - - 160.597815
    - 33.819127
    - 38.8
  - - 160.586066
    - 33.813292
    - 38.8
  - - 160.5860143
    - 33.8132513
    - 38.8
  - - 160.5848804
    - 33.8126274
    - 38.8
  - - 160.561952
    - 33.799957
    - 38.8
  - - 160.561551
    - 33.799716
    - 38.8
  - - 160.561404
    - 33.799686
    - 38.8
reproduce:
  files:
  - path: findings/code/dso1147-archival-tno-2017/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1147-archival-tno-2017/residuals.csv
    label: Positions and orbit residuals in arcseconds
  data_inputs: Public archive exposures listed in the astrometry. Use UTC midpoints and the station codes in the file. Fit the two coordinates with their listed uncertainties and include light time. CFHT MegaPrime (17AP30, 17AF23). Gaia DR3 reference frame. The residuals use a bound trajectory and the listed astrometry.
credit:
  observed_by: CFHT MegaPrime (17AP30, 17AF23)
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
reported_to: MPC submission 2027-01-02T05:33:05.485_0000CUKL by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2017, CFHT MegaPrime recorded a faint moving source on 6 dates. At the time of these observations the object appeared to be roughly 38.8 times as far from the Sun as Earth.

## Introduction

The images cover 6 dates spread over 0.2 years. A successful link must explain how the object moves against the stars as Earth changes position, including the long gaps between observing seasons.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 13 positions come from individual exposures registered against Gaia DR3, with reported uncertainties of 0.05 to 0.22 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.121 arcsec radial RMS and a largest residual of 0.307 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

None of 60 displaced controls matched a source in all three original test images. Two weaker April 23 measurements lie 0.17 and 0.32 arcsec from a fit excluding that night. Each February date contributes just one point, so the long-term orbit is provisional. Images from a different observing season would test the longer-term path.
