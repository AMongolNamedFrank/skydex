---
id: dso0445-distant-object-27-45-au-2017
name: DSO0445
short_description: Object in the outer Solar System, 27 to 45 au away in 2017, tilt 23° or more; seen on three nights, orbit not yet known
claim: 'Candidate distant minor planet DSO0445: 27 to 45 au from the Sun in August 2017, i 23° or more, H_V 7.9 to 10.1 (roughly 30-170 km), measured in 9 single archival exposures on 3 nights, 2017-08-27 to 2017-08-29 (2.1 days). No match to a designated object as of 2027-01-01. Positions submitted to the MPC (2027-01-01T08:46:26.316_0000CU0Y), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-24'
viewer: solar-orbit
coords:
  ra_deg: 317.320057
  dec_deg: -34.179897
  epoch_mjd: 57992.10001
identifiers:
- DSO0445 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0445-distant-object-27-45-au-2017/2017-08-27.webp
    label: DECam r · 2017-08-27 · 10 arcsec wide
  - src: findings/assets/dso0445-distant-object-27-45-au-2017/2017-08-28.webp
    label: DECam r · 2017-08-28 · 10 arcsec wide
summary_rows:
- label: orbit
  value: 27 to 45 au from the Sun in August 2017, i 23° or more
  dim: the average distance and the shape of the orbit are open
- label: size
  value: roughly 30-170 km
  dim: H_V 7.9 to 10.1; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.7, r 24.0
  dim: median magnitudes in the archival images
- label: positions
  value: 9 single exposures on 3 nights, all sent to the MPC
  dim: 2017-08-27 to 2017-08-29 (2.1 days)
viewer_data:
  export_pill: DSO0445 · 27 to 45 au from the Sun in August 2017, i 23° or more
  el:
    a: 30.6978
    e: 0.01635
    i: 27.076
    node: 94.9359
    peri: 180.22
    M0: 37.21403
    n: 0.0057948757
    epoch: 2457993.5
  obs_jd:
  - 2457992.60001
  - 2457992.65111
  - 2457992.69488
  - 2457992.73905
  - 2457993.54611
  - 2457993.58687
  - 2457993.67969
  - 2457994.60067
  - 2457994.72158
reproduce:
  command: null
  files:
  - path: findings/code/dso0445-distant-object-27-45-au-2017/decam2017_dso0445_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programmes 2017B-0907 and 2017B-0253 at CTIO
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: DECam (W84)
  release: NOIRLab Astro Data Archive
  usage_rules: Public archival data
known_check:
  date: '2027-01-01'
  sources:
  - MPC distant-object list
  - MPC published observations, including objects without an orbit
  - MPC isolated tracklet file
  - MPChecker
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2027-01-01)
  result: No match.
reported_to: MPC, submission 2027-01-01T08:46:26.316_0000CU0Y by F. Liao; not yet designated
---

## Plain-language summary
An object in the outer Solar System, probably 30 to 170 km across. It was 27 to 45 au from the Sun in August 2017, on an orbit tilted 23° or more. We have nine images on three nights within two days, so its orbit is not known yet, and the size is uncertain too.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects near Neptune’s distance and beyond are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of 2017 August 27 and followed on the nights around it. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Nine exposures on three nights fit one orbit with a typical miss of 0.06 arcsec. As a test, the images of these nights that are not reported were added along the orbit: they show the object at 12.5 times the noise. Orbit: 27 to 45 au from the Sun in August 2017, i 23° or more. Brightness: g 24.7, r 24.0, which at this distance gives H_V 7.9 to 10.1.

## Discussion
The positions are 4.5 to 9 times the noise. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2027-01-01T08:46:26.316_0000CU0Y); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
