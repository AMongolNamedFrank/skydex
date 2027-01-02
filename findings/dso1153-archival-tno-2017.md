---
id: dso1153-archival-tno-2017
name: DSO1153
short_description: Twenty-six measurements trace a slow source on four nights in November (2017)
claim: DSO1153 is a candidate trans-Neptunian object with 26 positions on 4 dates from 2017-11-15 to 2017-11-23. A bound fit gives 0.043 arcsec radial RMS.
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
  ra_deg: 349.493218
  dec_deg: 6.573642
  epoch_mjd: 58072.3059907
identifiers:
- DSO1153
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 26 positions on 4 UTC dates
- label: Interval
  value: 8.08 days from 2017-11-15 to 2017-11-23
- label: Radial RMS
  value: 0.043 arcsec
- label: Trial distance
  value: 36.3 au from the Sun, model dependent
viewer_data:
  dots:
  - - 349.493218
    - 6.573642
    - 36.3
  - - 349.493203
    - 6.573617
    - 36.3
  - - 349.493174
    - 6.573588
    - 36.3
  - - 349.493151
    - 6.573564
    - 36.3
  - - 349.487835
    - 6.566198
    - 36.3
  - - 349.487839
    - 6.566162
    - 36.3
  - - 349.487816
    - 6.566133
    - 36.3
  - - 349.487793
    - 6.566099
    - 36.3
  - - 349.460547
    - 6.519488
    - 36.3
  - - 349.46051
    - 6.519408
    - 36.3
  - - 349.460471
    - 6.519355
    - 36.3
  - - 349.460439
    - 6.519282
    - 36.3
  - - 349.460415
    - 6.519205
    - 36.3
  - - 349.460386
    - 6.519142
    - 36.3
  - - 349.460322
    - 6.51905
    - 36.3
  - - 349.460295
    - 6.518971
    - 36.3
  - - 349.460267
    - 6.518904
    - 36.3
  - - 349.460214
    - 6.518858
    - 36.3
  - - 349.460206
    - 6.518761
    - 36.3
  - - 349.460134
    - 6.51867
    - 36.3
  - - 349.457251
    - 6.511714
    - 36.3
  - - 349.457006
    - 6.511127
    - 36.3
  - - 349.457009
    - 6.511114
    - 36.3
  - - 349.456962
    - 6.511048
    - 36.3
  - - 349.456978
    - 6.511029
    - 36.3
  - - 349.456952
    - 6.510993
    - 36.3
reproduce:
  files:
  - path: findings/code/dso1153-archival-tno-2017/positions.psv
    label: Reviewed ADES positions and exposure identifiers
  - path: findings/code/dso1153-archival-tno-2017/residuals.csv
    label: Fit residuals in arcseconds with comparison positions labeled
  data_inputs: Retrieve the exposures in the ADES file from CADC or NOIRLab. Use the UTC times, observatory codes and per-coordinate errors. Include light travel time and planetary perturbations. The residual table uses predicted minus measured positions.
credit:
  observed_by: CFHT MegaPrime (17BD89, 17BH09)
  measured_by: Frank Liao using Claude and Codex for archival measurements and checks
  found_by: Frank Liao with Claude
data:
  survey: CFHT MegaPrime
  release: CADC public archive
  usage_rules: Public archival data
known_check:
  date: '2027-01-02'
  sources:
  - SkyDex main 000f57728, individual reports, survey data and open pull requests
  - MPC Distant.txt orbital comparison at the observation epochs
  - Batch review of MPC and JPL orbits, isolated tracklets and Cerati v6 positions
  result: No secure match to a previously reported body in the comparisons performed. Other identifications may be pending.
reported_to: MPC submission 2027-01-02T09:59:41.617_0000CURq by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

A faint source appears to move against the stars in CFHT MegaPrime images from 2017-11-15 to 2017-11-23. The 4 observing dates are consistent with an object beyond Neptune. Another observing season would test that interpretation.

## Introduction

Multiple exposures in each observing sequence make it possible to check how well the measured positions follow a common path. The longest gap between observations is more informative for orbit determination than closely spaced repeats.

## Methods

The search compared positions across nights in the CFHT MegaPrime archive. Stellar positions from Gaia DR3 set the reference frame. Each reported position comes from an individual exposure. I checked the measured path using the listed errors, station locations, light travel time and planetary perturbations.

## Results

The bound model gives a radial RMS of 0.043 arcsec and a largest residual of 0.098 arcsec. The residuals describe consistency along the selected path. They do not measure how often a search of this size could find a chance alignment. The plotted directions use a representative distance of 36.3 au. The full orbit remains uncertain. The unconstrained fit reached or exceeded escape speed. The distance depends on requiring a bound orbit.

## Discussion

The observations come from two CFHT programs, 17BH09 and 17BD89. The close agreement of the measurements constrains the apparent path over eight days. Shared reference stars can produce correlated errors, and four dates still leave the velocity along the line of sight uncertain.
