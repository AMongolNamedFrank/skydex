---
id: dso1139-archival-tno-2010
name: DSO1139
short_description: A four-day track leaves a wide range of possible distances (2010)
claim: DSO1139 is a candidate trans-Neptunian object with 14 measurements on 3 UTC dates from 2010-09-08 to 2010-09-12. A bound fit gives 0.098 arcsec radial RMS.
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
  ra_deg: 48.330032
  dec_deg: 30.804572
  epoch_mjd: 55447.5915289
identifiers:
- DSO1139
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 14 measurements on 3 UTC dates
- label: Arc
  value: 3.95 days, 2010-09-08 to 2010-09-12
- label: Radial RMS
  value: 0.098 arcsec
- label: Approximate distance
  value: 41.2 to 47.3 au from the Sun
viewer_data:
  dots:
  - - 48.330032
    - 30.804572
    - 44.25
  - - 48.329995
    - 30.804612
    - 44.25
  - - 48.329998
    - 30.804592
    - 44.25
  - - 48.329927
    - 30.804635
    - 44.25
  - - 48.329893
    - 30.804622
    - 44.25
  - - 48.329824
    - 30.804669
    - 44.25
  - - 48.32983
    - 30.804693
    - 44.25
  - - 48.307381
    - 30.812947
    - 44.25
  - - 48.307314
    - 30.812984
    - 44.25
  - - 48.307267
    - 30.812962
    - 44.25
  - - 48.299062
    - 30.815523
    - 44.25
  - - 48.299029
    - 30.815508
    - 44.25
  - - 48.298897
    - 30.815508
    - 44.25
  - - 48.29886
    - 30.815593
    - 44.25
reproduce:
  files:
  - path: findings/code/dso1139-archival-tno-2010/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1139-archival-tno-2010/residuals.csv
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
reported_to: MPC submission 2027-01-02T05:46:35.785_0000CUKr by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2010, CFHT MegaPrime recorded a faint moving source on 3 dates. At the time of these observations the object appeared to be roughly 41.2 to 47.3 times as far from the Sun as Earth.

## Introduction

The first and last positions are 104.2 arcsec apart on the sky. This separation includes the effect of Earth’s own motion and cannot by itself give the speed around the Sun.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 14 positions come from individual exposures registered against Gaia DR3, with reported uncertainties of 0.05 to 0.10 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.098 arcsec radial RMS and a largest residual of 0.177 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

None of 158 comparisons with other dates showed a catalog source within 0.6 arcsec. Predicting a third night from two is sensitive to the assumed distance. The three-night solution should be used only as a short arc. Images from a different observing season would test the longer-term path.
