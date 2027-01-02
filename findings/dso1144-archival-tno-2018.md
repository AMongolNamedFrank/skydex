---
id: dso1144-archival-tno-2018
name: DSO1144
short_description: A March DECam image tests a track first seen from Hawaii in February (2018)
claim: DSO1144 is a candidate trans-Neptunian object with 8 measurements on 4 UTC dates from 2018-02-10 to 2018-03-14. A bound fit gives 0.043 arcsec radial RMS.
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
  ra_deg: 166.168493
  dec_deg: 24.694655
  epoch_mjd: 58159.5363299
identifiers:
- DSO1144
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 8 measurements on 4 UTC dates
- label: Arc
  value: 31.63 days, 2018-02-10 to 2018-03-14
- label: Radial RMS
  value: 0.043 arcsec
- label: Approximate distance
  value: 44.3 au from the Sun
viewer_data:
  dots:
  - - 166.168493
    - 24.694655
    - 44.3
  - - 166.168357
    - 24.694713
    - 44.3
  - - 166.113845
    - 24.722591
    - 44.3
  - - 166.113715
    - 24.722626
    - 44.3
  - - 166.026145
    - 24.764746
    - 44.3
  - - 166.026039
    - 24.764813
    - 44.3
  - - 166.025706
    - 24.764933
    - 44.3
  - - 165.568408
    - 24.938072
    - 44.3
reproduce:
  files:
  - path: findings/code/dso1144-archival-tno-2018/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1144-archival-tno-2018/residuals.csv
    label: Positions and orbit residuals in arcseconds
  data_inputs: Public archive exposures listed in the astrometry. Use UTC midpoints and the station codes in the file. Fit the two coordinates with their listed uncertainties and include light time. CFHT MegaPrime and DECam (18AF15, 2014B-0404). Gaia DR3 reference frame. The residuals use a bound trajectory and the listed astrometry.
credit:
  observed_by: CFHT MegaPrime and DECam (18AF15, 2014B-0404)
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
reported_to: MPC submission 2027-01-02T05:50:29.587_0000CUL0 by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2018, CFHT MegaPrime and DECam recorded a faint moving source on 4 dates. At the time of these observations the object appeared to be roughly 44.3 times as far from the Sun as Earth.

## Introduction

The first and last positions are 2149.5 arcsec apart on the sky. This separation includes the effect of Earth’s own motion and cannot by itself give the speed around the Sun.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 8 positions come from individual exposures registered against Gaia DR3, with reported uncertainties of 0.05 to 0.15 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.043 arcsec radial RMS and a largest residual of 0.081 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

DECam exposure 730137 on March 14 extends the February sequence. Removing that point shifts its prediction by 2.40 arcsec. A possible source in the March 16 image is excluded because the positional agreement is weaker. Images from a different observing season would test the longer-term path.
