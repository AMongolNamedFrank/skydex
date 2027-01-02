---
id: dso1138-archival-tno-2010
name: DSO1138
short_description: A moving source repeats in eighteen images over four days (2010)
claim: DSO1138 is a candidate trans-Neptunian object with 18 measurements on 3 UTC dates from 2010-09-08 to 2010-09-12. A bound fit gives 0.021 arcsec radial RMS.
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
  ra_deg: 48.282013
  dec_deg: 31.456226
  epoch_mjd: 55447.5915289
identifiers:
- DSO1138
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 18 measurements on 3 UTC dates
- label: Arc
  value: 3.95 days, 2010-09-08 to 2010-09-12
- label: Radial RMS
  value: 0.021 arcsec
- label: Approximate distance
  value: 33.4 au from the Sun
viewer_data:
  dots:
  - - 48.282013
    - 31.456226
    - 33.4
  - - 48.281968
    - 31.456258
    - 33.4
  - - 48.281927
    - 31.456273
    - 33.4
  - - 48.281884
    - 31.456314
    - 33.4
  - - 48.281827
    - 31.45635
    - 33.4
  - - 48.281775
    - 31.456369
    - 33.4
  - - 48.281741
    - 31.456406
    - 33.4
  - - 48.281684
    - 31.456435
    - 33.4
  - - 48.281645
    - 31.456471
    - 33.4
  - - 48.251962
    - 31.474021
    - 33.4
  - - 48.25186
    - 31.474077
    - 33.4
  - - 48.25181
    - 31.4741
    - 33.4
  - - 48.251764
    - 31.474117
    - 33.4
  - - 48.240889
    - 31.479657
    - 33.4
  - - 48.240837
    - 31.479684
    - 33.4
  - - 48.240786
    - 31.479705
    - 33.4
  - - 48.240738
    - 31.479728
    - 33.4
  - - 48.240694
    - 31.479755
    - 33.4
reproduce:
  files:
  - path: findings/code/dso1138-archival-tno-2010/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1138-archival-tno-2010/residuals.csv
    label: Positions and orbit residuals in arcseconds
  data_inputs: Public archive exposures listed in the astrometry. Use UTC midpoints and the station codes in the file. Fit the two coordinates with their listed uncertainties and include light time. CFHT MegaPrime (10BD95). Gaia DR3 reference frame. The residuals use a bound trajectory and the listed astrometry.
credit:
  observed_by: CFHT MegaPrime (10BD95)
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
reported_to: MPC submission 2027-01-02T05:45:48.033_0000CUKn by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2010, CFHT MegaPrime recorded a faint moving source on 3 dates. At the time of these observations the object appeared to be roughly 33.4 times as far from the Sun as Earth.

## Introduction

The first and last positions are 152.6 arcsec apart on the sky. This separation includes the effect of Earth’s own motion and cannot by itself give the speed around the Sun.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 18 positions come from individual exposures registered against Gaia DR3, with reported uncertainties of 0.05 to 0.05 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.021 arcsec radial RMS and a largest residual of 0.041 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

No fixed match appeared within 0.6 arcsec in 216 comparisons with images from other dates. The object repeats across all three nights. Four days cannot distinguish among the longer-term orbital solutions. Images from a different observing season would test the longer-term path.
