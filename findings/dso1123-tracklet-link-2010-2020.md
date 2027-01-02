---
id: dso1123-tracklet-link-2010-2020
name: DSO1123
short_description: A decade of images may connect three previously reported sets of observations (2010–2020)
claim: Candidate linkage of the MPC tracklets 9FFE2CF, ALA19y and S032406 to 65 separate positions on 13 dates from 2010 to 2020. The 65-position fit has 0.060 arcsec radial RMS.
claim_type: link
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
viewer: solar-orbit
coords:
  ra_deg: 31.510533
  dec_deg: -5.387603
  epoch_mjd: 55218.2180208
identifiers:
- DSO1123
- 9FFE2CF
- ALA19y
- S032406
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 65 measurements on 13 UTC dates
- label: Arc
  value: 3947.95 days, 2010-01-22 to 2020-11-13
- label: Radial RMS
  value: 0.060 arcsec
- label: Fit
  value: a ≈ 58.74 au, e ≈ 0.416, i ≈ 34.01°
viewer_data:
  el:
    a: 58.738964
    e: 0.4160354
    i: 34.00999
    node: 56.20974
    peri: 328.36162
    M0: 0.504765
    n: 0.0021908185
    epoch: 2455454.134242851
  obs_jd:
  - 2455218.7180208
  - 2455218.7243912
  - 2455218.7307593
  - 2455218.7371053
  - 2455450.128603
  - 2455450.1325984
  - 2455450.1365995
  - 2455451.0627234
  - 2455451.0667188
  - 2455451.0707106
  - 2455451.074706
  - 2455451.0787002
  - 2455451.0826979
  - 2455451.0866933
  - 2455451.090772
  - 2455451.094816
  - 2455451.0988241
  - 2455451.1033646
  - 2455451.1066968
  - 2455452.0072569
  - 2455452.0106007
  - 2455452.0139606
  - 2455452.0173021
  - 2455452.0206435
  - 2455453.066022
  - 2455453.0700174
  - 2455453.0740185
  - 2455453.0780197
  - 2455453.0820162
  - 2455453.0860127
  - 2455453.0900081
  - 2455453.0980289
  - 2455453.102022
  - 2455453.1060556
  - 2455454.0210926
  - 2455454.0250891
  - 2455454.0290845
  - 2455454.0371088
  - 2455454.0411111
  - 2455454.0491215
  - 2455454.053147
  - 2455454.0571609
  - 2455454.0691528
  - 2455454.0731447
  - 2455454.0771412
  - 2455454.0811366
  - 2455454.0851319
  - 2455454.089125
  - 2455454.093184
  - 2455454.1052593
  - 2455454.10925
  - 2455454.1293993
  - 2455454.1334769
  - 2456627.6941887
  - 2456627.6955648
  - 2456654.6168819
  - 2456654.6182616
  - 2456654.619625
  - 2456951.7436238
  - 2456951.8058021
  - 2456959.7810709
  - 2456959.7824502
  - 2458458.6393263
  - 2458459.6487372
  - 2459166.6659735
reproduce:
  files:
  - path: findings/code/dso1123-tracklet-link-2010-2020/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1123-tracklet-link-2010-2020/residuals.csv
    label: Positions and orbit residuals in arcseconds
  - path: findings/code/dso1123-tracklet-link-2010-2020/prior.csv
    label: Earlier isolated observations for comparison only
  data_inputs: Public archive exposures listed in the astrometry. Use UTC midpoints and the station codes in the file. Fit the two coordinates with their listed uncertainties and include light time. CFHT MegaPrime and DECam (09BD97, 10BC18, 2012B-0001, 2018B-0282, 2020B-0300). Gaia DR3 reference frame. The residuals use a bound trajectory and the listed astrometry.
credit:
  observed_by: CFHT MegaPrime and DECam (09BD97, 10BC18, 2012B-0001, 2018B-0282, 2020B-0300)
  measured_by: Frank Liao using Claude and Codex for measurement and verification
  found_by: Frank Liao with Claude. Proposed linkage to earlier reports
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
  result: Proposed association with 9FFE2CF, ALA19y and S032406. Credit for those observations stays with the original reporters. No new discovery claimed.
reported_to: MPC submission 2027-01-02T05:29:02.693_0000CUK9 by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2010–2020, CFHT MegaPrime and DECam recorded a faint moving source on 13 dates. Three previously reported sets of observations appear to belong to the same body. This report proposes a link and preserves credit for the earlier sightings.

## Introduction

The images cover 13 dates spread over 10.8 years. A successful link must explain how the object moves against the stars as Earth changes position, including the long gaps between observing seasons.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 65 positions come from individual exposures registered against Gaia DR3, with reported uncertainties of 0.05 to 0.22 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.060 arcsec radial RMS and a largest residual of 0.158 arcsec. The nominal barycentric orbit has a semimajor axis of 58.74 au, eccentricity 0.416 and inclination 34.01°. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

A fit to the original 61 positions put all 13 isolated observations within 0.49 arcsec. The expanded series includes three later DECam points and a tentative second measurement on 29 October 2014. That point lies 0.043 arcsec from the prediction made without the date, but the two images are only 119 seconds apart. The prior observations are excluded from the fit shown here. The proposed linkage still needs MPC assessment.
