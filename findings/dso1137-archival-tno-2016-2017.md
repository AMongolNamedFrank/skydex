---
id: dso1137-archival-tno-2016-2017
name: DSO1137
short_description: A second track in images shared with DSO1128 (2016–2017)
claim: DSO1137 is a candidate trans-Neptunian object with 17 measurements on 3 UTC dates from 2016-12-23 to 2017-01-04. A bound fit gives 0.032 arcsec radial RMS.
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
  ra_deg: 39.304823
  dec_deg: 13.427509
  epoch_mjd: 57745.2742153
identifiers:
- DSO1137
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 17 measurements on 3 UTC dates
- label: Arc
  value: 12.13 days, 2016-12-23 to 2017-01-04
- label: Radial RMS
  value: 0.032 arcsec
- label: Approximate distance
  value: 39.4 au from the Sun
viewer_data:
  dots:
  - - 39.304823
    - 13.427509
    - 39.4
  - - 39.304771
    - 13.427504
    - 39.4
  - - 39.304723
    - 13.427496
    - 39.4
  - - 39.243877
    - 13.419789
    - 39.4
  - - 39.243828
    - 13.419792
    - 39.4
  - - 39.243794
    - 13.419784
    - 39.4
  - - 39.243733
    - 13.419784
    - 39.4
  - - 39.243694
    - 13.419783
    - 39.4
  - - 39.243646
    - 13.419772
    - 39.4
  - - 39.243598
    - 13.419758
    - 39.4
  - - 39.243544
    - 13.419762
    - 39.4
  - - 39.243499
    - 13.419759
    - 39.4
  - - 39.174299
    - 13.414262
    - 39.4
  - - 39.174273
    - 13.41426
    - 39.4
  - - 39.174235
    - 13.414269
    - 39.4
  - - 39.174178
    - 13.414267
    - 39.4
  - - 39.17418
    - 13.414259
    - 39.4
reproduce:
  files:
  - path: findings/code/dso1137-archival-tno-2016-2017/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1137-archival-tno-2016-2017/residuals.csv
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
reported_to: MPC submission 2027-01-02T05:44:46.006_0000CUKk by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2016–2017, CFHT MegaPrime recorded a faint moving source on 3 dates. At the time of these observations the object appeared to be roughly 39.4 times as far from the Sun as Earth.

## Introduction

The first and last positions are 459.9 arcsec apart on the sky. This separation includes the effect of Earth’s own motion and cannot by itself give the speed around the Sun.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 17 positions come from individual exposures registered against Gaia DR3, with reported uncertainties of 0.05 to 0.05 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.032 arcsec radial RMS and a largest residual of 0.068 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

The two tracks are spatially distinct despite sharing images. The search recorded no fixed counterpart within 0.6 arcsec in 174 comparisons. Seventeen positions on three nights still sample only a small part of the orbit. Images from a different observing season would test the longer-term path.
