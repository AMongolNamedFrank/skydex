---
id: d17n22-distant-object-26-31-au-2017
name: D17N22
short_description: Small object near Neptune’s distance, 26 to 31 au away in 2017, tilt 20 to 38°; seen on four nights, orbit not yet known
claim: 'Candidate distant minor planet D17N22: 26 to 31 au from the Sun in August 2017, i 20 to 38°, H_V 8.6 to 9.3 (roughly 40-130 km), measured in 9 single archival exposures on 4 nights, 2017-08-28 to 2017-09-01 (4.2 days). No match to a designated object as of 2027-01-01. Positions submitted to the MPC (2027-01-01T07:58:54.459_0000CTzN), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-17'
viewer: solar-orbit
coords:
  ra_deg: 307.493237
  dec_deg: -36.649325
  epoch_mjd: 57993.01433
identifiers:
- D17N22 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/d17n22-distant-object-26-31-au-2017/2017-08-28.webp
    label: DECam r · 2017-08-28 · 10 arcsec wide
  - src: findings/assets/d17n22-distant-object-26-31-au-2017/2017-08-29.webp
    label: DECam r · 2017-08-29 · 10 arcsec wide
summary_rows:
- label: orbit
  value: 26 to 31 au from the Sun in August 2017, i 20 to 38°
  dim: the average distance and the shape of the orbit are open
- label: size
  value: roughly 40-130 km
  dim: H_V 8.6 to 9.3; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: r 23.1
  dim: median magnitudes in the archival images
- label: positions
  value: 9 single exposures on 4 nights, all sent to the MPC
  dim: 2017-08-28 to 2017-09-01 (4.2 days)
viewer_data:
  export_pill: D17N22 · 26 to 31 au from the Sun in August 2017, i 20 to 38°
  el:
    a: 28.5805
    e: 0.02386
    i: 25.9527
    node: 339.7735
    peri: 204.284
    M0: 112.37479
    n: 0.0064505886
    epoch: 2457994.5
  obs_jd:
  - 2457993.51433
  - 2457993.55366
  - 2457993.68738
  - 2457993.72684
  - 2457994.56871
  - 2457995.51366
  - 2457995.55624
  - 2457997.59719
  - 2457997.67926
reproduce:
  command: null
  files:
  - path: findings/code/d17n22-distant-object-26-31-au-2017/decam2017_d17n22_submit.psv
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
reported_to: MPC, submission 2027-01-01T07:58:54.459_0000CTzN by F. Liao; not yet designated
---

## Plain-language summary
A small object near Neptune’s distance, probably 40 to 130 km across. It was 26 to 31 au from the Sun in August 2017, on an orbit tilted 20 to 38°. We have nine images on four nights within four days, so its orbit is not known yet, and the size is uncertain too.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects near Neptune’s distance and beyond are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found in DECam images of 2017 August 28 and followed on the nights around it. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Nine exposures on four nights fit one orbit with a typical miss of 0.08 arcsec. As a test, the images of these nights that are not reported were added along the orbit: they show the object at 21.2 times the noise. Orbit: 26 to 31 au from the Sun in August 2017, i 20 to 38°. Brightness: r 23.1, which at this distance gives H_V 8.6 to 9.3.

## Discussion
The positions are 4.9 to 16 times the noise. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2027-01-01T07:58:54.459_0000CTzN); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
