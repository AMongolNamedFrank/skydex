---
id: dso1157-archival-tno-2014-2016
name: DSO1157
short_description: Five early images extend a possible trans-Neptunian track to two years (2014–2016)
claim: DSO1157 is a candidate trans-Neptunian object with 18 positions on 11 dates from 2014-05-29 to 2016-05-30. A bound fit gives 0.079 arcsec radial RMS.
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
  ra_deg: 231.226975
  dec_deg: -13.285669
  epoch_mjd: 56806.3470324
identifiers:
- DSO1157
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 18 positions on 11 UTC dates
- label: Interval
  value: 732.13 days from 2014-05-29 to 2016-05-30
- label: Radial RMS
  value: 0.079 arcsec
- label: Trial orbit
  value: a ≈ 61.09 au, e ≈ 0.403, i ≈ 5.16°
viewer_data:
  el:
    a: 61.087088
    e: 0.4034387
    i: 5.1645
    node: 134.07845
    peri: 26.45093
    M0: 34.122721
    n: 0.0020657211
    epoch: 2457430.155680379
  obs_jd:
  - 2456806.8470324
  - 2456806.8859051
  - 2456806.9247396
  - 2456808.8708993
  - 2456857.7664456
  - 2457074.1525822
  - 2457430.1548912
  - 2457431.0944398
  - 2457482.0014491
  - 2457482.0067604
  - 2457482.9792222
  - 2457482.981875
  - 2457482.9845312
  - 2457483.9897361
  - 2457483.99239
  - 2457483.9950463
  - 2457507.9697002
  - 2457538.9782014
reproduce:
  files:
  - path: findings/code/dso1157-archival-tno-2014-2016/positions.psv
    label: Reviewed ADES positions and exposure identifiers
  - path: findings/code/dso1157-archival-tno-2014-2016/residuals.csv
    label: Fit residuals in arcseconds with comparison positions labeled
  data_inputs: Retrieve the exposures in the ADES file from CADC or NOIRLab. Use the UTC times, observatory codes and per-coordinate errors. Include light travel time and planetary perturbations. The residual table uses predicted minus measured positions.
credit:
  observed_by: CFHT MegaPrime (14AP05, 15AP05, 16AH03, 16AP05)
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
reported_to: MPC submission 2027-01-02T10:01:06.297_0000CURw by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

A faint source appears to move against the stars in CFHT MegaPrime images from 2014-05-29 to 2016-05-30. The 11 observing dates are consistent with an object beyond Neptune. Another observing season would test that interpretation.

## Introduction

Five positions from May 2014 are the key to testing the early part of this track. One 2015 measurement and twelve in 2016 constrain the later motion. The orbit must connect all three observing seasons.

## Methods

The search compared positions across nights in the CFHT MegaPrime archive. Stellar positions from Gaia DR3 set the reference frame. Each reported position comes from an individual exposure. I checked the measured path using the listed errors, station locations, light travel time and planetary perturbations.

## Results

The bound model gives a radial RMS of 0.079 arcsec and a largest residual of 0.159 arcsec. The residuals describe consistency along the selected path. They do not measure how often a search of this size could find a chance alignment. The provisional barycentric fit gives a semimajor axis of 61.09 au, eccentricity 0.403 and inclination 5.16 degrees.

## Discussion

The later arc supported the proposed 2014 detections. All eighteen measurements are retained. The fit suggests an eccentric orbit, but two years cover only a small part of a revolution. The data do not establish membership in a particular dynamical population.
