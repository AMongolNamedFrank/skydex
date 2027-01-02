---
id: dso1130-archival-tno-2016-2017
name: DSO1130
short_description: A slow source repeats on three dates over twelve days (2016–2017)
claim: DSO1130 is a candidate trans-Neptunian object with 12 measurements on 3 UTC dates from 2016-12-23 to 2017-01-04. A bound fit gives 0.092 arcsec radial RMS.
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
  ra_deg: 39.455268
  dec_deg: 13.155648
  epoch_mjd: 57745.2742153
identifiers:
- DSO1130
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 12 measurements on 3 UTC dates
- label: Arc
  value: 12.13 days, 2016-12-23 to 2017-01-04
- label: Radial RMS
  value: 0.092 arcsec
- label: Approximate distance
  value: 45.5 au from the Sun
viewer_data:
  dots:
  - - 39.455268
    - 13.155648
    - 45.5
  - - 39.455205
    - 13.155573
    - 45.5
  - - 39.403772
    - 13.143032
    - 45.5
  - - 39.40376
    - 13.143065
    - 45.5
  - - 39.403712
    - 13.143044
    - 45.5
  - - 39.403709
    - 13.142996
    - 45.5
  - - 39.403634
    - 13.142969
    - 45.5
  - - 39.403537
    - 13.142977
    - 45.5
  - - 39.403485
    - 13.142967
    - 45.5
  - - 39.345282
    - 13.130045
    - 45.5
  - - 39.34521
    - 13.130031
    - 45.5
  - - 39.345194
    - 13.130057
    - 45.5
reproduce:
  files:
  - path: findings/code/dso1130-archival-tno-2016-2017/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1130-archival-tno-2016-2017/residuals.csv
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
reported_to: MPC submission 2027-01-02T05:40:10.509_0000CUKb by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2016–2017, CFHT MegaPrime recorded a faint moving source on 3 dates. At the time of these observations the object appeared to be roughly 45.5 times as far from the Sun as Earth.

## Introduction

The first and last positions are 396.7 arcsec apart on the sky. This separation includes the effect of Earth’s own motion and cannot by itself give the speed around the Sun.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 12 positions come from individual exposures registered against Gaia DR3, with reported uncertainties of 0.05 to 0.08 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.092 arcsec radial RMS and a largest residual of 0.137 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

The search found no source within 0.6 arcsec in 80 comparisons with other nights. Several bound trajectories fit the positions, and the residuals alone cannot tell which long-term orbit to prefer. Images from a different observing season would test the longer-term path.
