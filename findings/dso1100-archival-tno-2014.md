---
id: dso1100-archival-tno-2014
name: DSO1100
short_description: A faint source emerges when DECam frames are added along its path (2014)
claim: DSO1100 is a candidate trans-Neptunian object with 8 measurements on 6 UTC dates from 2014-02-05 to 2014-02-10. A bound fit gives 0.073 arcsec radial RMS.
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
  ra_deg: 136.828014
  dec_deg: -4.630553
  epoch_mjd: 56693.2851539
identifiers:
- DSO1100
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 8 measurements on 6 UTC dates
- label: Arc
  value: 5.02 days, 2014-02-05 to 2014-02-10
- label: Radial RMS
  value: 0.073 arcsec
- label: Approximate distance
  value: 47.8 ± 2.6 au from the Sun
viewer_data:
  dots:
  - - 136.828014
    - -4.630553
    - 47.8
  - - 136.811636
    - -4.625267
    - 47.8
  - - 136.810792
    - -4.625027
    - 47.8
  - - 136.79411
    - -4.619566
    - 47.8
  - - 136.792775
    - -4.619106
    - 47.8
  - - 136.776406
    - -4.613607
    - 47.8
  - - 136.759182
    - -4.60765
    - 47.8
  - - 136.741816
    - -4.601562
    - 47.8
reproduce:
  files:
  - path: findings/code/dso1100-archival-tno-2014/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1100-archival-tno-2014/residuals.csv
    label: Positions and orbit residuals in arcseconds
  - path: findings/code/dso1100-archival-tno-2014/stacks.csv
    label: DECam exposures contributing to each stack
  data_inputs: Public archive exposures listed in the astrometry. Use UTC midpoints and the station codes in the file. Fit the two coordinates with their listed uncertainties and include light time. DECam (2014A-0073). Gaia DR3 reference frame. The residuals use a bound trajectory and the listed astrometry.
credit:
  observed_by: DECam (2014A-0073)
  measured_by: Frank Liao using Claude and Codex for measurement and verification
  found_by: Frank Liao with Claude
data:
  survey: DECam
  release: Public NOIRLab archive
  usage_rules: Public archival data
known_check:
  date: '2027-01-02'
  sources:
  - MPC Distant.txt, common-epoch orbit screen
  - SkyDex main, survey tables and open PR titles
  - 1 January review of the original track against MPChecker, JPL orbits, MPC isolated observations and Cerati v6
  result: No secure identification with a designated body in the comparisons performed. Short arcs and unpublished reports can still overlap.
reported_to: MPC submission 2027-01-02T05:34:35.709_0000CUKM by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2014, DECam recorded a faint moving source on 6 dates. At the time of these observations the object appeared to be roughly 47.8 ± 2.6 times as far from the Sun as Earth.

## Introduction

The first and last positions are 326.4 arcsec apart on the sky. This separation includes the effect of Earth’s own motion and cannot by itself give the speed around the Sun.

## Methods

The search subtracted stationary light and added DECam frames along trial paths to reveal faint moving sources. The timing audit checked the list of contributing frames. The 8 positions come from motion-aligned stacks registered against Gaia DR3, with reported uncertainties of 0.07 to 0.11 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.073 arcsec radial RMS and a largest residual of 0.146 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

The eight stacks use 749 exposures. Their membership and time bounds were checked, but the original weights and summed pixels were not independently reconstructed. A new season is especially important because the entire arc spans just five days. Images from a different observing season would test the longer-term path.
