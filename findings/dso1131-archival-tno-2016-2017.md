---
id: dso1131-archival-tno-2016-2017
name: DSO1131
short_description: A sum of three January images helps trace a faint outer Solar System object (2016–2017)
claim: DSO1131 is a candidate trans-Neptunian object with 9 measurements on 3 UTC dates from 2016-12-23 to 2017-01-04. A bound fit gives 0.053 arcsec radial RMS.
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
  ra_deg: 39.303097
  dec_deg: 13.597755
  epoch_mjd: 57745.2742153
identifiers:
- DSO1131
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 9 measurements on 3 UTC dates
- label: Arc
  value: 12.12 days, 2016-12-23 to 2017-01-04
- label: Radial RMS
  value: 0.053 arcsec
- label: Approximate distance
  value: 42.9 to 43.6 au from the Sun
viewer_data:
  dots:
  - - 39.303097
    - 13.597755
    - 43.25
  - - 39.303042
    - 13.597756
    - 43.25
  - - 39.303016
    - 13.597746
    - 43.25
  - - 39.249772
    - 13.584131
    - 43.25
  - - 39.249681
    - 13.584116
    - 43.25
  - - 39.249656
    - 13.584099
    - 43.25
  - - 39.249613
    - 13.584105
    - 43.25
  - - 39.249575
    - 13.584088
    - 43.25
  - - 39.18973
    - 13.569845
    - 43.25
reproduce:
  files:
  - path: findings/code/dso1131-archival-tno-2016-2017/positions.psv
    label: Reviewed ADES astrometry and exposure identifiers
  - path: findings/code/dso1131-archival-tno-2016-2017/residuals.csv
    label: Positions and orbit residuals in arcseconds
  data_inputs: Public archive exposures listed in the astrometry. Use UTC midpoints and the station codes in the file. Fit the two coordinates with their listed uncertainties and include light time. CFHT MegaPrime (16BH04). Gaia DR3 reference frame. The residuals use a bound trajectory and the listed astrometry.
credit:
  observed_by: CFHT MegaPrime (16BH04)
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
reported_to: MPC submission 2027-01-02T05:41:11.063_0000CUKe by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

In 2016–2017, CFHT MegaPrime recorded a faint moving source on 3 dates. At the time of these observations the object appeared to be roughly 42.9 to 43.6 times as far from the Sun as Earth.

## Introduction

The first and last positions are 409.2 arcsec apart on the sky. This separation includes the effect of Earth’s own motion and cannot by itself give the speed around the Sun.

## Methods

The search linked slow-moving sources across nights after comparing their positions with the stationary sky. Image checks at the proposed locations tested whether the signal repeated. The 9 positions come from 1 stacks and 8 individual exposures registered against Gaia DR3, with reported uncertainties of 0.05 to 0.08 arcsec per coordinate.

## Results

A bound fit with light time, observatory location and planetary perturbations gives 0.053 arcsec radial RMS and a largest residual of 0.087 arcsec. The dots show measured directions at a representative distance from the preliminary fit. The full orbit remains uncertain. The fit measures consistency at selected positions. The search-wide false-positive rate has not been calibrated.

## Discussion

The January 4 stack was reconstructed from its three parent exposures. The stack contributes one position. Eight other positions come from individual frames, and 89 comparisons with other nights yielded no source within 0.6 arcsec. Images from a different observing season would test the longer-term path.
