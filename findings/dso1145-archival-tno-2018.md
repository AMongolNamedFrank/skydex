---
id: dso1145-archival-tno-2018
name: DSO1145
short_description: Eleven images trace a slow object over eight days in February (2018)
claim: DSO1145 is a candidate trans-Neptunian object with 11 measurements on 3 UTC dates from 2018-02-10 to 2018-02-18. A bound fit gives 0.089 arcsec radial RMS.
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
  ra_deg: 166.085029
  dec_deg: 24.303462
  epoch_mjd: 58159.5288866
identifiers:
- DSO1145
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 11 measurements on 3 UTC dates
- label: Arc
  value: 7.89 days, 2018-02-10 to 2018-02-18
- label: Radial RMS
  value: 0.089 arcsec
- label: Approximate distance
  value: 34.9 to 37.8 au from the Sun
viewer_data:
  dots:
  - - 166.085029
    - 24.303462
    - 36.349999999999994
  - - 166.084884
    - 24.303595
    - 36.349999999999994
  - - 166.084701
    - 24.303677
    - 36.349999999999994
  - - 166.084358
    - 24.303871
    - 36.349999999999994
  - - 166.084237
    - 24.304005
    - 36.349999999999994
  - - 166.018983
    - 24.343026
    - 36.349999999999994
  - - 166.018842
    - 24.343066
    - 36.349999999999994
  - - 166.018709
    - 24.34321
    - 36.349999999999994
  - - 165.913217
    - 24.402791
    - 36.349999999999994
  - - 165.91302
    - 24.402889
    - 36.349999999999994
  - - 165.912684
    - 24.403105
    - 36.349999999999994
reproduce:
  files:
  - path: findings/code/dso1145-archival-tno-2018/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1145-archival-tno-2018/residuals.csv
    label: Positions and orbit residuals in arcseconds
  data_inputs: Public archive exposures listed in the astrometry. Use UTC midpoints and the station codes in the file. Fit the two coordinates with their listed uncertainties and include light time. CFHT MegaPrime (18AF15). Gaia DR3 reference frame. The residuals use a bound trajectory and the listed astrometry.
credit:
  observed_by: CFHT MegaPrime (18AF15)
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
reported_to: MPC submission 2027-01-02T05:54:02.685_0000CUL4 by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2018, CFHT MegaPrime recorded a faint moving source on 3 dates. At the time of these observations the object appeared to be roughly 34.9 to 37.8 times as far from the Sun as Earth.

## Introduction

The first and last positions are 669.6 arcsec apart on the sky. This separation includes the effect of Earth’s own motion and cannot by itself give the speed around the Sun.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 11 positions come from individual exposures registered against Gaia DR3, with reported uncertainties of 0.06 to 0.11 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.089 arcsec radial RMS and a largest residual of 0.138 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

The source appears on all three nights in two filters. No fixed match appeared within 0.6 arcsec in 104 comparisons. The eight days do not give a useful upper bound on the semimajor axis. Images from a different observing season would test the longer-term path.
