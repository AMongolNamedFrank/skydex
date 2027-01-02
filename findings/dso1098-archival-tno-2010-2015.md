---
id: dso1098-archival-tno-2010-2015
name: DSO1098
short_description: Earlier CFHT images add four years to a faint DECam track (2010–2015)
claim: DSO1098 is a candidate trans-Neptunian object with 31 measurements on 11 UTC dates from 2010-11-07 to 2015-02-22. A bound fit gives 0.096 arcsec radial RMS.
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
  ra_deg: 133.8972369
  dec_deg: -2.9685719
  epoch_mjd: 55507.6048609
identifiers:
- DSO1098
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 31 measurements on 11 UTC dates
- label: Arc
  value: 1567.56 days, 2010-11-07 to 2015-02-22
- label: Radial RMS
  value: 0.096 arcsec
- label: Fit
  value: a ≈ 41.08 au, e ≈ 0.072, i ≈ 19.85°
viewer_data:
  el:
    a: 41.08283
    e: 0.0719117
    i: 19.84967
    node: 214.83016
    peri: 95.47654
    M0: 190.168373
    n: 0.0037454611
    epoch: 2456698.8228296842
  obs_jd:
  - 2455508.1048609
  - 2455508.1094081
  - 2455508.1139995
  - 2455508.1185525
  - 2455508.1231036
  - 2455508.1322373
  - 2455509.0747421
  - 2455509.079332
  - 2455509.0884608
  - 2455509.0930908
  - 2455509.1022055
  - 2455565.9512336
  - 2455565.9557863
  - 2455565.960338
  - 2455565.9840221
  - 2455565.9885804
  - 2455565.9931686
  - 2456694.7348438
  - 2456694.7844583
  - 2456695.7527431
  - 2456695.8320567
  - 2456696.718978
  - 2456696.7399838
  - 2456697.7547894
  - 2456697.8218252
  - 2456698.7613588
  - 2456698.8220521
  - 2457071.6736088
  - 2457072.5684123
  - 2457072.739883
  - 2457075.6659757
reproduce:
  files:
  - path: findings/code/dso1098-archival-tno-2010-2015/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1098-archival-tno-2010-2015/residuals.csv
    label: Positions and orbit residuals in arcseconds
  - path: findings/code/dso1098-archival-tno-2010-2015/stacks.csv
    label: DECam exposures contributing to each stack
  data_inputs: Public archive exposures listed in the astrometry. Use UTC midpoints and the station codes in the file. Fit the two coordinates with their listed uncertainties and include light time. CFHT MegaPrime and DECam (10BF11, 11AF06, 2014A-0073, 2015A-0608). Gaia DR3 reference frame. The residuals use a bound trajectory and the listed astrometry.
credit:
  observed_by: CFHT MegaPrime and DECam (10BF11, 11AF06, 2014A-0073, 2015A-0608)
  measured_by: Frank Liao using Claude and Codex for measurement and verification
  found_by: Frank Liao with Claude
data:
  survey: CFHT MegaPrime and DECam
  release: Public CADC and NOIRLab archives
  usage_rules: Public archival data
known_check:
  date: '2027-01-02'
  sources:
  - MPC Distant.txt, common-epoch orbit screen
  - SkyDex main, survey tables and open PR titles
  - 1 January review of the original track against MPChecker, JPL orbits, MPC isolated observations and Cerati v6
  result: No secure identification with a designated body in the comparisons performed. Short arcs and unpublished reports can still overlap.
reported_to: MPC submission 2027-01-02T05:27:44.261_0000CUK6 by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2010–2015, CFHT MegaPrime and DECam recorded a faint moving source on 11 dates. The long gap between images lets us test whether one orbit connects different observing seasons.

## Introduction

The images cover 11 dates spread over 4.3 years. A successful link must explain how the object moves against the stars as Earth changes position, including the long gaps between observing seasons.

## Methods

The search subtracted stationary light and added DECam frames along trial paths to reveal faint moving sources. Image checks at the proposed locations tested whether the signal repeated. The 31 positions come from 14 stacks and 17 individual exposures registered against Gaia DR3, with reported uncertainties of 0.05 to 0.18 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.096 arcsec radial RMS and a largest residual of 0.219 arcsec. The nominal barycentric orbit has a semimajor axis of 41.08 au, eccentricity 0.072 and inclination 19.85°. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

The 17 CFHT detections precede 14 DECam stacks made from 516 images. Two disjoint stacks on 19 February 2015 agree with a fit excluding that date to 0.24 arcsec or better. The pair using just two images is weak. The original weights for 12 retained stacks were unavailable, and the possible March 2026 extension is excluded. An independent recovery in another season would test this link.
