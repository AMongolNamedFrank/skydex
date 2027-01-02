---
id: dso1143-archival-tno-2010
name: DSO1143
short_description: Combining images from several detectors fills a gap in an October track (2010)
claim: DSO1143 is a candidate trans-Neptunian object with 8 measurements on 3 UTC dates from 2010-10-06 to 2010-10-15. A bound fit gives 0.045 arcsec radial RMS.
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
  ra_deg: 49.462125
  dec_deg: -2.243114
  epoch_mjd: 55475.4674745
identifiers:
- DSO1143
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 8 measurements on 3 UTC dates
- label: Arc
  value: 9.13 days, 2010-10-06 to 2010-10-15
- label: Radial RMS
  value: 0.045 arcsec
- label: Approximate distance
  value: 39.6 to 43.3 au from the Sun
viewer_data:
  dots:
  - - 49.462125
    - -2.243114
    - 41.45
  - - 49.461962
    - -2.243174
    - 41.45
  - - 49.461907
    - -2.243212
    - 41.45
  - - 49.381899
    - -2.281908
    - 41.45
  - - 49.315807
    - -2.310726
    - 41.45
  - - 49.31574
    - -2.310736
    - 41.45
  - - 49.315397
    - -2.310884
    - 41.45
  - - 49.314641
    - -2.31119
    - 41.45
reproduce:
  files:
  - path: findings/code/dso1143-archival-tno-2010/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1143-archival-tno-2010/residuals.csv
    label: Positions and orbit residuals in arcseconds
  data_inputs: Public archive exposures listed in the astrometry. Use UTC midpoints and the station codes in the file. Fit the two coordinates with their listed uncertainties and include light time. CFHT MegaPrime (10BF11). Gaia DR3 reference frame. The residuals use a bound trajectory and the listed astrometry.
credit:
  observed_by: CFHT MegaPrime (10BF11)
  measured_by: Frank Liao using Claude and Codex for measurement and verification
  found_by: Frank Liao with Claude
data:
  survey: CFHT MegaPrime
  release: Public CADC archive
  usage_rules: Public archival data
known_check:
  date: '2027-01-02'
  sources:
  - MPC Distant.txt, common-epoch orbit screen
  - SkyDex main, survey tables and open PR titles
  - 1 January review of the original track against MPChecker, JPL orbits, MPC isolated observations and Cerati v6
  result: No secure identification with a designated body in the comparisons performed. Short arcs and unpublished reports can still overlap.
reported_to: MPC submission 2027-01-02T05:49:35.928_0000CUKx by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2010, CFHT MegaPrime recorded a faint moving source on 3 dates. At the time of these observations the object appeared to be roughly 39.6 to 43.3 times as far from the Sun as Earth.

## Introduction

The first and last positions are 584.4 arcsec apart on the sky. This separation includes the effect of Earth’s own motion and cannot by itself give the speed around the Sun.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 8 positions come from 1 stacks and 7 individual exposures registered against Gaia DR3, with reported uncertainties of 0.05 to 0.12 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.045 arcsec radial RMS and a largest residual of 0.070 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

Five exposures on October 11 contribute a single position. An independent reconstruction recovered a centered signal from those inputs. None of 94 comparisons with other nights showed a match within 0.6 arcsec. Images from a different observing season would test the longer-term path.
