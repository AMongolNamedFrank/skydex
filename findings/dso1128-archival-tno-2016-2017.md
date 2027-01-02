---
id: dso1128-archival-tno-2016-2017
name: DSO1128
short_description: Two objects share a set of images but follow different paths (2016–2017)
claim: DSO1128 is a candidate trans-Neptunian object with 14 measurements on 3 UTC dates from 2016-12-23 to 2017-01-04. A bound fit gives 0.035 arcsec radial RMS.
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
  ra_deg: 39.305628
  dec_deg: 13.362075
  epoch_mjd: 57745.2742153
identifiers:
- DSO1128
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 14 measurements on 3 UTC dates
- label: Arc
  value: 12.13 days, 2016-12-23 to 2017-01-04
- label: Radial RMS
  value: 0.035 arcsec
- label: Approximate distance
  value: 45.4 au from the Sun
viewer_data:
  dots:
  - - 39.305628
    - 13.362075
    - 45.4
  - - 39.305585
    - 13.362052
    - 45.4
  - - 39.305528
    - 13.362067
    - 45.4
  - - 39.25414
    - 13.349854
    - 45.4
  - - 39.25412
    - 13.349848
    - 45.4
  - - 39.254026
    - 13.349815
    - 45.4
  - - 39.253984
    - 13.349818
    - 45.4
  - - 39.253916
    - 13.349793
    - 45.4
  - - 39.253869
    - 13.349794
    - 45.4
  - - 39.19579
    - 13.337343
    - 45.4
  - - 39.195752
    - 13.337342
    - 45.4
  - - 39.195735
    - 13.337326
    - 45.4
  - - 39.195714
    - 13.337336
    - 45.4
  - - 39.195679
    - 13.337331
    - 45.4
reproduce:
  files:
  - path: findings/code/dso1128-archival-tno-2016-2017/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1128-archival-tno-2016-2017/residuals.csv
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
reported_to: MPC submission 2027-01-02T05:37:32.263_0000CUKX by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2016–2017, CFHT MegaPrime recorded a faint moving source on 3 dates. At the time of these observations the object appeared to be roughly 45.4 times as far from the Sun as Earth.

## Introduction

The first and last positions are 395.3 arcsec apart on the sky. This separation includes the effect of Earth’s own motion and cannot by itself give the speed around the Sun.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 14 positions come from individual exposures registered against Gaia DR3, with reported uncertainties of 0.05 to 0.05 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.035 arcsec radial RMS and a largest residual of 0.057 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

DSO1137 appears in some of the same exposures. Its positions trace a different path. Across 124 comparisons with other nights, no catalog source lay within 0.6 arcsec of a DSO1128 position. Images from a different observing season would test the longer-term path.
