---
id: dso1095-steep-tno-43-au-2015
name: DSO1095
short_description: Small object beyond Neptune, 42.8 au from the Sun in January 2015; too faint for single images, orbit not known yet
claim: 'Candidate trans-Neptunian object DSO1095: 42.8 ± 0.8 au from the Sun in January 2015, i 26 to 31°, H_V about 8.9 (roughly 50-110 km), measured in 14 positions on 8 nights, 2015-01-18 to 2015-01-25 (7.1 days); each position comes from a sum of 42 to 142 exposures. No match to a designated object as of 2027-01-01. Positions submitted to the MPC (2027-01-01T09:35:18.581_0000CU1V), not yet designated.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
moving: true
discoverer: Frank Liao (@AMongolNamedFrank)
discovered_date: '2026-12-31'
viewer: solar-orbit
coords:
  ra_deg: 135.491266
  dec_deg: -2.158199
  epoch_mjd: 57040.25185
identifiers:
- DSO1095 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso1095-steep-tno-43-au-2015/2015-01-18.webp
    label: DECam g, sum of 152 images, stars removed · 2015-01-18 · 16 arcsec wide
  - src: findings/assets/dso1095-steep-tno-43-au-2015/2015-01-25.webp
    label: DECam g, sum of 152 images, stars removed · 2015-01-25 · 16 arcsec wide
summary_rows:
- label: orbit
  value: 42.8 ± 0.8 au from the Sun in January 2015, i 26 to 31°
  dim: the average distance and the shape of the orbit are open
- label: size
  value: roughly 50-110 km
  dim: H_V about 8.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 25.5
  dim: median magnitudes in the archival images
- label: positions
  value: 14 positions on 8 nights, all sent to the MPC
  dim: 2015-01-18 to 2015-01-25 (7.1 days); each position comes from a sum of 42 to 142 exposures
viewer_data:
  export_pill: DSO1095 · 42.8 ± 0.8 au from the Sun in January 2015, i 26 to 31°
  el:
    a: 45.7823
    e: 0.03939
    i: 30.3341
    node: 171.5933
    peri: 325.776
    M0: 357.04664
    n: 0.0031816858
    epoch: 2457044.5
  obs_jd:
  - 2457040.75185
  - 2457040.8285
  - 2457041.78659
  - 2457042.73596
  - 2457043.76491
  - 2457043.83467
  - 2457044.75571
  - 2457044.83168
  - 2457045.75322
  - 2457045.83147
  - 2457046.74906
  - 2457046.83092
  - 2457047.75442
  - 2457047.83154
reproduce:
  command: null
  files:
  - path: findings/code/dso1095-steep-tno-43-au-2015/decam2015_dso1095_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programme 2014B-0064 at CTIO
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
  - SkyBoT
  - Giorgi 2026 NSC DR2 + HSC linking catalogue (Zenodo 10.5281/zenodo.25157200)
  - Huang et al. DECam candidate list
  - Cerati GCT catalogue
  - Skydex main and all pull requests (positions and orbits, rechecked 2027-01-01)
  result: No match.
reported_to: MPC, submission 2027-01-01T09:35:18.581_0000CU1V by F. Liao; not yet designated
---

## Plain-language summary
A small object beyond Neptune, probably 50 to 110 km across. It was about 43 au from the Sun in January 2015, on an orbit tilted 26 to 31°. It is too faint for one image, so dozens of short images of the same night were added along its motion. All images are from one week, so the orbit is not known yet.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
Many short DECam images of four nights in January 2015 were added along a grid of slow motions, after the stars and galaxies had been subtracted. Spots that move alike from night to night were linked. The object was then found at the predicted place on nights that the search had not used. Positions were measured against Gaia DR3 stars; each position comes from a sum of 42 to 142 exposures. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Fourteen positions on eight nights fit one orbit with a typical miss of 0.09 arcsec. Orbit: 42.8 ± 0.8 au from the Sun in January 2015, i 26 to 31°. Brightness: g 25.5, which at this distance gives H_V about 8.9.

## Discussion
The positions are 6.9 to 12 times the noise. On January 20 the object was near the edge of a detector, and that position fits less well, 0.25 arcsec off. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2027-01-01T09:35:18.581_0000CU1V); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
