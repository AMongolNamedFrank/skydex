---
id: dso1146-archival-tno-2008-2019
name: DSO1146
short_description: A 2008 sequence in Hawaii extends the track seen again in 2017–2019 (2008–2019)
claim: DSO1146 is a candidate trans-Neptunian object with 25 measurements on 11 UTC dates from 2008-11-03 to 2019-03-06. A bound fit gives 0.077 arcsec radial RMS.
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
  ra_deg: 154.458107
  dec_deg: 34.063072
  epoch_mjd: 54773.6355602
identifiers:
- DSO1146
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 25 measurements on 11 UTC dates
- label: Arc
  value: 3774.57 days, 2008-11-03 to 2019-03-06
- label: Radial RMS
  value: 0.077 arcsec
- label: Fit
  value: a ≈ 42.98 au, e ≈ 0.190, i ≈ 27.06°
viewer_data:
  el:
    a: 42.981076
    e: 0.1895486
    i: 27.05607
    node: 90.50738
    peri: 225.56438
    M0: 204.33562
    n: 0.0035000955
    epoch: 2457802.8854546947
  obs_jd:
  - 2454774.1355602
  - 2454774.1375081
  - 2454774.1403912
  - 2454774.1423403
  - 2457802.8846539
  - 2457803.9479537
  - 2457803.9792488
  - 2457812.0117106
  - 2457865.8464039
  - 2457865.8527188
  - 2457865.8590278
  - 2457865.871728
  - 2457865.878066
  - 2457865.884375
  - 2457865.890684
  - 2457866.8187083
  - 2457866.8250243
  - 2457866.9179977
  - 2457868.7339595
  - 2457868.851537
  - 2458156.8035891
  - 2458164.764787
  - 2458546.7110741
  - 2458546.7131806
  - 2458548.7087994
reproduce:
  files:
  - path: findings/code/dso1146-archival-tno-2008-2019/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1146-archival-tno-2008-2019/residuals.csv
    label: Positions and orbit residuals in arcseconds
  data_inputs: Public archive exposures listed in the astrometry. Use UTC midpoints and the station codes in the file. Fit the two coordinates with their listed uncertainties and include light time. CFHT MegaPrime and DECam (08BC04, 17AP30, 17AF23, 2014B-0404). Gaia DR3 reference frame. The residuals use a bound trajectory and the listed astrometry.
credit:
  observed_by: CFHT MegaPrime and DECam (08BC04, 17AP30, 17AF23, 2014B-0404)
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
reported_to: MPC submission 2027-01-02T05:32:17.380_0000CUKK by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2008–2019, CFHT MegaPrime and DECam recorded a faint moving source on 11 dates. The long gap between images lets us test whether one orbit connects different observing seasons.

## Introduction

The images cover 11 dates spread over 10.3 years. A successful link must explain how the object moves against the stars as Earth changes position, including the long gaps between observing seasons.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 25 positions come from individual exposures registered against Gaia DR3, with reported uncertainties of 0.05 to 0.15 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.077 arcsec radial RMS and a largest residual of 0.243 arcsec. The nominal barycentric orbit has a semimajor axis of 42.98 au, eccentricity 0.190 and inclination 27.06°. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

The four earliest measurements span only ten minutes. In the original test, a fit to later dates alone missed the 2008 sequence by up to 4.17 arcsec. The revised fit includes DECam 830335 on 6 March 2019. An unresolved June 2025 signal is excluded. An independent recovery in another season would test this link.
