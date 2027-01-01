---
id: dso0209-tno-36-55-au-sextans-2019
name: DSO0209
short_description: Object beyond Neptune, 36 to 55 au from the Sun in 2019; seen on two nights, orbit not known yet
claim: 'Candidate trans-Neptunian object DSO0209: 36 to 55 au from the Sun in February 2019, H_V 7.0 to 8.9 (roughly 50-260 km), measured in 6 single archival exposures on 2 nights, 2019-02-09 to 2019-02-10 (1.0 days). No match to a designated object as of 2027-01-01. Positions submitted to the MPC (2027-01-01T03:58:25.171_0000CTvB), not yet designated.'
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
  ra_deg: 148.793578
  dec_deg: 7.048127
  epoch_mjd: 58523.27731
identifiers:
- DSO0209 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0209-tno-36-55-au-sextans-2019/2019-02-09.webp
    label: DECam g · 2019-02-09 · 10 arcsec wide
  - src: findings/assets/dso0209-tno-36-55-au-sextans-2019/2019-02-10.webp
    label: DECam g · 2019-02-10 · 10 arcsec wide
summary_rows:
- label: orbit
  value: 36 to 55 au from the Sun in February 2019
  dim: the average distance and the shape of the orbit are open
- label: size
  value: roughly 50-260 km
  dim: H_V 7.0 to 8.9; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 24.8
  dim: median magnitudes in the archival images
- label: positions
  value: 6 single exposures on 2 nights, all sent to the MPC
  dim: 2019-02-09 to 2019-02-10 (1.0 days)
viewer_data:
  export_pill: DSO0209 · 36 to 55 au from the Sun in February 2019
  el:
    a: 39.2475
    e: 0.00391
    i: 10.5759
    node: 299.4245
    peri: 307.53
    M0: 262.16604
    n: 0.0040085457
    epoch: 2458524.5
  obs_jd:
  - 2458523.77731
  - 2458523.78112
  - 2458523.78872
  - 2458524.7174
  - 2458524.72122
  - 2458524.73641
reproduce:
  command: null
  files:
  - path: findings/code/dso0209-tno-36-55-au-sextans-2019/delve2019_c209_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programme 2019A-0305 at CTIO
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
reported_to: MPC, submission 2027-01-01T03:58:25.171_0000CTvB by F. Liao; not yet designated
---

## Plain-language summary
An object beyond Neptune, probably 50 to 260 km across. It was 36 to 55 au from the Sun in February 2019. We have six images on two nights within one day, so its orbit is not known yet, and the size is uncertain too.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Objects beyond Neptune are listed one by one, and each needs positions from more than one season before its orbit is usable. This entry gives the positions, the orbit they allow and what is still open.

## Methods
The object was found by comparing DECam images of a field in Sextans from 2019 February 9 and 10. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Six exposures on two nights fit one orbit with a typical miss of 0.08 arcsec. Orbit: 36 to 55 au from the Sun in February 2019. Brightness: g 24.8, which at this distance gives H_V 7.0 to 8.9.

## Discussion
The object is faint, 6 to 7 times the noise. Images of February 16, 24 and 25 show faint sources where it could have been; they are not reported. If all three are the object, the distance is 35 to 41 au and the tilt 8 to 16°. One-night tracks of other years can be made to fit an orbit this open by chance, so we name none. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2027-01-01T03:58:25.171_0000CTvB); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
