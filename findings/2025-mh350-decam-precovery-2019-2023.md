---
id: 2025-mh350-decam-precovery-2019-2023
name: 2025 MH350
short_description: Four DECam positions could extend the observed path of 2025 MH350 back to June 2019
claim: Independent precovery of the known object 2025 MH350 at four earlier epochs. A combined fit to 28 positions spans 2,280 days with 0.176 arcsec radial RMS.
claim_type: precovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
viewer: solar-orbit
coords:
  ra_deg: 307.577648
  dec_deg: -19.782321
  epoch_mjd: 58660.3155289
identifiers:
- 2025 MH350
- K25MZ0H
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Earlier images
  value: One in June 2019 and three in July 2023
- label: Published comparison
  value: 24 Rubin measurements from June to September 2025
- label: Combined span
  value: 2,279.79 days
- label: Radial RMS
  value: 0.176 arcsec for 28 positions
viewer_data:
  el:
    a: 112.745809
    e: 0.6523484
    i: 29.42627
    node: 305.68344
    peri: 28.01553
    M0: 356.910169
    n: 0.0008238444
    epoch: 2460847.745857005
  obs_jd:
  - 2458660.8155289
  - 2460141.6760313
  - 2460142.7168275
  - 2460153.7585926
  - 2460847.7450563
  - 2460847.7455236
  - 2460847.7690614
  - 2460847.769543
  - 2460874.5957726
  - 2460874.6191196
  - 2460875.8672894
  - 2460875.8754037
  - 2460876.7178089
  - 2460877.6036944
  - 2460877.6045905
  - 2460877.6371414
  - 2460878.5978988
  - 2460878.6181436
  - 2460878.8503917
  - 2460879.609655
  - 2460879.6448217
  - 2460879.8504153
  - 2460902.6893706
  - 2460904.7723606
  - 2460904.7906033
  - 2460921.7455547
  - 2460940.505594
  - 2460940.6022265
reproduce:
  files:
  - path: findings/code/2025-mh350-decam-precovery-2019-2023/positions.psv
    label: Reviewed ADES positions and exposure identifiers
  - path: findings/code/2025-mh350-decam-precovery-2019-2023/residuals.csv
    label: Fit residuals in arcseconds with comparison positions labeled
  - path: findings/code/2025-mh350-decam-precovery-2019-2023/holdouts.csv
    label: Errors at withheld epochs, with the omitted dates identified
  data_inputs: Retrieve the exposures in the ADES file from CADC or NOIRLab. Use the UTC times, observatory codes and per-coordinate errors. Include light travel time and planetary perturbations. The residual table uses predicted minus measured positions. Refit without the dates in the omit column, then predict those dates. Use the 24 published Rubin X05 positions of 2025 MH350 for comparison.
credit:
  observed_by: DECam (2014B-0404, 2019A-0305)
  measured_by: Frank Liao using Claude and Codex for archival measurements and checks
  found_by: Frank Liao with Claude, archival recovery only
data:
  survey: DECam
  release: NOIRLab public archive
  usage_rules: Public archival data
known_check:
  date: '2027-01-02'
  sources:
  - SkyDex main 000f57728, individual reports, survey data and open pull requests
  - MPC Distant.txt orbital comparison at the observation epochs
  - Batch review of MPC and JPL orbits, isolated tracklets and Cerati v6 positions
  - MPC positions for 2025 MH350, 24 Rubin measurements at X05
  result: Known object 2025 MH350. It appears as a reference row in the SkyDex Planet Y analysis. No dedicated report or prior report of these four positions was located.
reported_to: MPC submission 2027-01-02T09:51:36.352_0000CURa by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

Four older images may show 2025 MH350 years before Rubin observed it. The earliest is from June 26, 2019. If the identification holds, these images extend the measured path from about three months to more than six years.

## Introduction

2025 MH350 already has an MPC designation. It is included in the catalog used for the [SkyDex Planet Y analysis](https://skydex.org/planet-y-tilted-kuiper-belt-retest). This report concerns four earlier positions from an independent search of the DECam archive. Discovery credit remains with the original observers.

## Methods

The 2019 i-band image and the July 16, 17 and 28 images from 2023 were measured individually against Gaia DR3. I compared their positions with 24 published Rubin measurements from June 21 to September 22, 2025. The fit accounts for the location of each observatory, light travel time and planetary perturbations.

## Results

The largest residual in the joint fit is 0.445 arcsec. The nominal barycentric semimajor axis is about 113 au, the eccentricity is 0.652 and the inclination is 29.4 degrees. Fitting 2023 and 2025 alone predicts the 2019 point within 0.35 arcsec. Fitting 2019 and 2025 predicts all three 2023 points within 0.27 arcsec.

## Discussion

The short Rubin arc alone extrapolates poorly. Its nominal prediction misses the oldest measurement by about 115 arcsec. Agreement improves when either earlier season is added. The 2019 observation stands alone on its night, so another independent epoch would be valuable. The MPC will determine whether to associate the earlier measurements with the designated object.
