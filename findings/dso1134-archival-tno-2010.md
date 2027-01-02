---
id: dso1134-archival-tno-2010
name: DSO1134
short_description: Four nights of September images trace an object against a crowded field (2010)
claim: DSO1134 is a candidate trans-Neptunian object with 15 measurements on 4 UTC dates from 2010-09-10 to 2010-09-14. A bound fit gives 0.120 arcsec radial RMS.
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
  ra_deg: 35.955051
  dec_deg: -3.803902
  epoch_mjd: 55449.628603
identifiers:
- DSO1134
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 15 measurements on 4 UTC dates
- label: Arc
  value: 3.90 days, 2010-09-10 to 2010-09-14
- label: Radial RMS
  value: 0.120 arcsec
- label: Approximate distance
  value: 35.8 to 41.2 au from the Sun
viewer_data:
  dots:
  - - 35.955051
    - -3.803902
    - 38.5
  - - 35.955014
    - -3.803917
    - 38.5
  - - 35.955006
    - -3.804037
    - 38.5
  - - 35.944467
    - -3.814479
    - 38.5
  - - 35.944261
    - -3.814659
    - 38.5
  - - 35.944256
    - -3.814674
    - 38.5
  - - 35.943897
    - -3.814898
    - 38.5
  - - 35.933435
    - -3.825124
    - 38.5
  - - 35.933377
    - -3.825139
    - 38.5
  - - 35.933357
    - -3.825204
    - 38.5
  - - 35.933284
    - -3.82526
    - 38.5
  - - 35.909013
    - -3.847781
    - 38.5
  - - 35.908972
    - -3.847833
    - 38.5
  - - 35.908912
    - -3.847882
    - 38.5
  - - 35.908793
    - -3.847962
    - 38.5
reproduce:
  files:
  - path: findings/code/dso1134-archival-tno-2010/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1134-archival-tno-2010/residuals.csv
    label: Positions and orbit residuals in arcseconds
  data_inputs: Public archive exposures listed in the astrometry. Use UTC midpoints and the station codes in the file. Fit the two coordinates with their listed uncertainties and include light time. CFHT MegaPrime (10BC18). Gaia DR3 reference frame. The residuals use a bound trajectory and the listed astrometry.
credit:
  observed_by: CFHT MegaPrime (10BC18)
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
reported_to: MPC submission 2027-01-02T05:42:56.439_0000CUKh by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2010, CFHT MegaPrime recorded a faint moving source on 4 dates. At the time of these observations the object appeared to be roughly 35.8 to 41.2 times as far from the Sun as Earth.

## Introduction

The first and last positions are 229.7 arcsec apart on the sky. This separation includes the effect of Earth’s own motion and cannot by itself give the speed around the Sun.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 15 positions come from individual exposures registered against Gaia DR3, with reported uncertainties of 0.05 to 0.16 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.120 arcsec radial RMS and a largest residual of 0.248 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

One source fell within 0.6 arcsec in 297 comparisons with other dates. The scatter around a common path is appreciable for this CFHT sample, so the four nights carry more weight than the number of individual frames. Images from a different observing season would test the longer-term path.
