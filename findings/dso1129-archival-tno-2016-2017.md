---
id: dso1129-archival-tno-2016-2017
name: DSO1129
short_description: A three-exposure sum anchors one end of a December to January track (2016–2017)
claim: DSO1129 is a candidate trans-Neptunian object with 12 measurements on 3 UTC dates from 2016-12-23 to 2017-01-04. A bound fit gives 0.057 arcsec radial RMS.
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
  ra_deg: 39.556121
  dec_deg: 12.730518
  epoch_mjd: 57745.2782593
identifiers:
- DSO1129
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 12 measurements on 3 UTC dates
- label: Arc
  value: 12.12 days, 2016-12-23 to 2017-01-04
- label: Radial RMS
  value: 0.057 arcsec
- label: Approximate distance
  value: 47.2 to 48.0 au from the Sun
viewer_data:
  dots:
  - - 39.556121
    - 12.730518
    - 47.6
  - - 39.506214
    - 12.719831
    - 47.6
  - - 39.506171
    - 12.719834
    - 47.6
  - - 39.506145
    - 12.719816
    - 47.6
  - - 39.506033
    - 12.719802
    - 47.6
  - - 39.506023
    - 12.71979
    - 47.6
  - - 39.505984
    - 12.71978
    - 47.6
  - - 39.505948
    - 12.719793
    - 47.6
  - - 39.505899
    - 12.719764
    - 47.6
  - - 39.449195
    - 12.709344
    - 47.6
  - - 39.449129
    - 12.709331
    - 47.6
  - - 39.449087
    - 12.70928
    - 47.6
reproduce:
  files:
  - path: findings/code/dso1129-archival-tno-2016-2017/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1129-archival-tno-2016-2017/residuals.csv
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
reported_to: MPC submission 2027-01-02T05:38:54.582_0000CUKZ by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2016–2017, CFHT MegaPrime recorded a faint moving source on 3 dates. At the time of these observations the object appeared to be roughly 47.2 to 48.0 times as far from the Sun as Earth.

## Introduction

The first and last positions are 383.5 arcsec apart on the sky. This separation includes the effect of Earth’s own motion and cannot by itself give the speed around the Sun.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 12 positions come from 1 stacks and 11 individual exposures registered against Gaia DR3, with reported uncertainties of 0.05 to 0.08 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.057 arcsec radial RMS and a largest residual of 0.116 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

One measurement combines three exposures. It counts once in the fit. The other 11 positions come from individual images, and no stationary match appeared within 0.6 arcsec in 102 comparisons. Images from a different observing season would test the longer-term path.
