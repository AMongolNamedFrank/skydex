---
id: dso1156-archival-tno-2014-2022
name: DSO1156
short_description: An eight-year track connects Canada–France–Hawaii Telescope and DECam images (2014–2022)
claim: DSO1156 is a candidate trans-Neptunian object with 25 positions on 14 dates from 2014-05-29 to 2022-05-22. A bound fit gives 0.099 arcsec radial RMS.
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
  ra_deg: 229.592759
  dec_deg: -12.471065
  epoch_mjd: 56806.3703507
identifiers:
- DSO1156
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 25 positions on 14 UTC dates
- label: Interval
  value: 2914.99 days from 2014-05-29 to 2022-05-22
- label: Radial RMS
  value: 0.099 arcsec
- label: Trial orbit
  value: a ≈ 39.55 au, e ≈ 0.220, i ≈ 14.44°
viewer_data:
  el:
    a: 39.548187
    e: 0.2203597
    i: 14.4442
    node: 72.72348
    peri: 206.18736
    M0: 331.127392
    n: 0.0039655731
    epoch: 2457484.9542544656
  obs_jd:
  - 2456806.8703507
  - 2456806.9091921
  - 2456806.9480312
  - 2456807.9779479
  - 2456808.8942882
  - 2456829.8734803
  - 2456829.9123623
  - 2456857.7899931
  - 2456857.8061528
  - 2457074.1525822
  - 2457482.0014491
  - 2457482.0067604
  - 2457482.9792222
  - 2457482.981875
  - 2457482.9845312
  - 2457483.9897361
  - 2457483.99239
  - 2457483.9950463
  - 2457484.9481551
  - 2457484.9508113
  - 2457484.9534653
  - 2458616.6702789
  - 2458635.6974468
  - 2459709.6911528
  - 2459721.8582755
reproduce:
  files:
  - path: findings/code/dso1156-archival-tno-2014-2022/positions.psv
    label: Reviewed ADES positions and exposure identifiers
  - path: findings/code/dso1156-archival-tno-2014-2022/residuals.csv
    label: Fit residuals in arcseconds with comparison positions labeled
  data_inputs: Retrieve the exposures in the ADES file from CADC or NOIRLab. Use the UTC times, observatory codes and per-coordinate errors. Include light travel time and planetary perturbations. The residual table uses predicted minus measured positions.
credit:
  observed_by: CFHT MegaPrime and DECam (14AP05, 15AP05, 16AH03, 2019A-0305)
  measured_by: Frank Liao using Claude and Codex for archival measurements and checks
  found_by: Frank Liao with Claude
data:
  survey: CFHT MegaPrime and DECam
  release: CADC and NOIRLab public archives
  usage_rules: Public archival data
known_check:
  date: '2027-01-02'
  sources:
  - SkyDex main 000f57728, individual reports, survey data and open pull requests
  - MPC Distant.txt orbital comparison at the observation epochs
  - Batch review of MPC and JPL orbits, isolated tracklets and Cerati v6 positions
  result: No secure match to a previously reported body in the comparisons performed. Other identifications may be pending.
reported_to: MPC submission 2027-01-02T10:00:29.013_0000CURt by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

A faint source appears to move against the stars in CFHT MegaPrime and DECam images from 2014-05-29 to 2022-05-22. The 14 observing dates are consistent with an object beyond Neptune. Another observing season would test that interpretation.

## Introduction

The first three seasons contain nine measurements in 2014, one in 2015 and eleven in 2016. Four later positions in 2019 and 2022 test whether the same object could have crossed both surveys.

## Methods

The search compared positions across nights in the CFHT MegaPrime and DECam archive. Stellar positions from Gaia DR3 set the reference frame. Each reported position comes from an individual exposure. I checked the measured path using the listed errors, station locations, light travel time and planetary perturbations.

## Results

The bound model gives a radial RMS of 0.099 arcsec and a largest residual of 0.350 arcsec. The residuals describe consistency along the selected path. They do not measure how often a search of this size could find a chance alignment. The provisional barycentric fit gives a semimajor axis of 39.55 au, eccentricity 0.220 and inclination 14.44 degrees.

## Discussion

DECam exposure 865476 on June 23, 2019 was excluded because the source was weak and the independent centroid missed the prediction by 0.47 arcsec. The retained measurements still cover both endpoints. An independent observing season could test the identification.
