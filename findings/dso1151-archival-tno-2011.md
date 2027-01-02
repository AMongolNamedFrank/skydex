---
id: dso1151-archival-tno-2011
name: DSO1151
short_description: A five-night track passes close to a star on September 1 (2011)
claim: DSO1151 is a candidate trans-Neptunian object with 15 positions on 5 dates from 2011-08-31 to 2011-09-05. A bound fit gives 0.092 arcsec radial RMS.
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
  ra_deg: 39.6911
  dec_deg: 13.3009
  epoch_mjd: 55804.6181644
identifiers:
- DSO1151
images:
  survey: auto
  fov_arcsec: 36
summary_rows:
- label: Coverage
  value: 15 positions on 5 UTC dates
- label: Interval
  value: 5.00 days from 2011-08-31 to 2011-09-05
- label: Radial RMS
  value: 0.092 arcsec
- label: Trial distance
  value: 39.4 au from the Sun, model dependent
viewer_data:
  dots:
  - - 39.6911
    - 13.3009
    - 39.4
  - - 39.691093
    - 13.300917
    - 39.4
  - - 39.691081
    - 13.300881
    - 39.4
  - - 39.68424
    - 13.298075
    - 39.4
  - - 39.683991
    - 13.298013
    - 39.4
  - - 39.683706
    - 13.297821
    - 39.4
  - - 39.669145
    - 13.291964
    - 39.4
  - - 39.668843
    - 13.291838
    - 39.4
  - - 39.668533
    - 13.2917
    - 39.4
  - - 39.668243
    - 13.291617
    - 39.4
  - - 39.660147
    - 13.288392
    - 39.4
  - - 39.659823
    - 13.288263
    - 39.4
  - - 39.659364
    - 13.288088
    - 39.4
  - - 39.650722
    - 13.284698
    - 39.4
  - - 39.650255
    - 13.284489
    - 39.4
reproduce:
  files:
  - path: findings/code/dso1151-archival-tno-2011/positions.psv
    label: Reviewed ADES positions and exposure identifiers
  - path: findings/code/dso1151-archival-tno-2011/residuals.csv
    label: Fit residuals in arcseconds with comparison positions labeled
  data_inputs: Retrieve the exposures in the ADES file from CADC or NOIRLab. Use the UTC times, observatory codes and per-coordinate errors. Include light travel time and planetary perturbations. The residual table uses predicted minus measured positions.
credit:
  observed_by: CFHT MegaPrime (11BD92)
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
reported_to: MPC submission 2027-01-02T09:58:25.853_0000CURn by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
---

## Plain-language summary

A faint source appears to move against the stars in CFHT MegaPrime images from 2011-08-31 to 2011-09-05. The 5 observing dates are consistent with an object beyond Neptune. Another observing season would test that interpretation.

## Introduction

The main concern is whether light from a nearby star pulled the measured source away from its true position. All three September 1 exposures carry an interference flag in the astrometry.

## Methods

The search compared positions across nights in the CFHT MegaPrime archive. Stellar positions from Gaia DR3 set the reference frame. Each reported position comes from an individual exposure. I checked the measured path using the listed errors, station locations, light travel time and planetary perturbations.

## Results

The bound model gives a radial RMS of 0.092 arcsec and a largest residual of 0.183 arcsec. The residuals describe consistency along the selected path. They do not measure how often a search of this size could find a chance alignment. The plotted directions use a representative distance of 39.4 au. The full orbit remains uncertain. The unconstrained fit reached or exceeded escape speed. The distance depends on requiring a bound orbit.

## Discussion

The r-band detections extend from August 31 through September 5. Exposure 1332776 was left out. A useful check would fit the star and moving source jointly in the flagged frames and compare the results with the other four nights.
