---
id: 2026-em138-independent-decam-recovery-2015
name: 2026 EM138
short_description: Independent recovery in 2015 images could extend the observed path of a Rubin object from 51 days to 11 years
claim: Proposed precovery of 2026 EM138 in 13 DECam stacks on seven nights in January 2015. A fit including 22 published Rubin positions gives 0.123 arcsec radial RMS over 4,122 days.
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
  ra_deg: 135.427937
  dec_deg: -2.693004
  epoch_mjd: 57040.2472882
identifiers:
- 2026 EM138
- K26ED8M
images:
  survey: auto
  fov_arcsec: 35
summary_rows:
- label: Recovery
  value: 18–24 January 2015, 649 DECam exposures in 13 stacks
- label: Reference
  value: Rubin Observatory, 22 published positions from 12 March to 2 May 2026
- label: Combined arc
  value: 4,121.84 days, 0.260 arcsec largest residual
viewer_data:
  el:
    a: 34.523487
    e: 0.3161097
    i: 19.71112
    node: 250.81895
    peri: 355.2898
    M0: 309.6041
    n: 0.0048620994
    epoch: 2461111.653221758
  obs_jd:
  - 2457040.7472882
  - 2457040.8270914
  - 2457041.7450799
  - 2457041.8027847
  - 2457042.8145961
  - 2457043.7442558
  - 2457043.8115752
  - 2457044.7611111
  - 2457044.8271088
  - 2457045.7375185
  - 2457045.7985972
  - 2457046.7349491
  - 2457046.8148924
reproduce:
  files:
  - path: findings/code/2026-em138-independent-decam-recovery-2015/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/2026-em138-independent-decam-recovery-2015/residuals.csv
    label: Positions and orbit residuals in arcseconds
  - path: findings/code/2026-em138-independent-decam-recovery-2015/stacks.csv
    label: DECam exposures contributing to each stack
  - path: findings/code/2026-em138-independent-decam-recovery-2015/withheld.csv
    label: Predictions from complementary fits across both seasons
  data_inputs: Public archive exposures listed in the astrometry. Use UTC midpoints and the station codes in the file. Fit the two coordinates with their listed uncertainties and include light time. Use NOIRLab program 2014B-0064. Compare with the 22 Rubin X05 positions published by the MPC for 2026 EM138, reproduced separately in residuals.csv.
credit:
  observed_by: CTIO DECam 2014B-0064 and Rubin Observatory X05
  measured_by: F. Liao with Claude, 2015 stacks only
  found_by: Original object credited to Rubin Observatory. Independent archival recovery by Frank Liao with Claude and checks using Codex.
data:
  survey: DECam (W84) and Rubin (X05)
  release: NOIRLab Astro Data Archive and MPC published observations
  usage_rules: Public archival data
known_check:
  date: '2027-01-02'
  sources:
  - MPC Distant.txt and published X05 observations
  - SkyDex findings, survey tables and open PR titles
  - JPL orbit comparison
  result: Known object 2026 EM138. No separate SkyDex entry located by designation, packed identifier or positional checks. This entry concerns earlier data only.
reported_to: MPC precovery submission 2027-01-02T05:55:00.596_0000CUL5 by F. Liao, accepted at intake.
---

## Plain-language summary

A faint moving object in seven nights of Chilean images appears to be the same body that Rubin Observatory recorded eleven years later. The early measurements could make it easier to locate 2026 EM138 again.

## Introduction

The public Rubin observations cover only 51 days. Extrapolating a short arc back to 2015 leaves considerable uncertainty. Our search first identified the moving source independently and then tested whether it could be linked to an existing designation.

## Methods

After subtracting the stationary sky, the search combined g-band images along trial paths. Each reported position uses 49 or 50 distinct exposures and a weighted UTC time. We checked exposure membership against the archive and fitted the 13 positions together with 22 published X05 measurements, accounting for observatory location, light time and planetary perturbations.

## Results

A joint fit spans 4,121.84 days with radial RMS 0.123 arcsec. Fitting complementary subsets drawn from both seasons predicts the omitted measurements with RMS errors of 0.140 and 0.173 arcsec. The worst of these predictions misses by 0.312 arcsec.

## Discussion

The nominal short-arc orbit alone misses the 2015 source by several arcminutes. The split tests use both seasons, so they cannot establish a unique recovery from a blind prediction. The review verified stack membership and timing bounds but did not independently rebuild the image weights. A third observing season would provide a stronger test. Discovery credit remains with the original observers.
