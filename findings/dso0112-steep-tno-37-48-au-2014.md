---
id: dso0112-steep-tno-37-48-au-2014
name: DSO0112
short_description: Object beyond Neptune, 37 to 48 au from the Sun in 2014, tilt 27° or more; seen on two nights, orbit not known yet
claim: 'Candidate trans-Neptunian object DSO0112: 37 to 48 au from the Sun in June 2014 (if prograde), i 27° or more, H_V 5.9 to 7.1 (roughly 110-440 km), measured in 3 single archival exposures on 2 nights, 2014-06-28 to 2014-06-29 (1.0 days). No match to a designated object as of 2027-01-01. Positions submitted to the MPC (2027-01-01T02:16:32.909_0000CTtQ), not yet designated.'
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
  ra_deg: 296.514236
  dec_deg: 3.546592
  epoch_mjd: 56836.30154
identifiers:
- DSO0112 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0112-steep-tno-37-48-au-2014/2014-06-28.webp
    label: DECam VR · 2014-06-28 · 16 arcsec wide
  - src: findings/assets/dso0112-steep-tno-37-48-au-2014/2014-06-29.webp
    label: DECam VR · 2014-06-29 · 16 arcsec wide
summary_rows:
- label: orbit
  value: 37 to 48 au from the Sun in June 2014 (if prograde), i 27° or more
  dim: the average distance and the shape of the orbit are open
- label: size
  value: roughly 110-440 km
  dim: H_V 5.9 to 7.1; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: VR 22.5
  dim: median magnitudes in the archival images
- label: positions
  value: 3 single exposures on 2 nights, all sent to the MPC
  dim: 2014-06-28 to 2014-06-29 (1.0 days)
viewer_data:
  export_pill: DSO0112 · 37 to 48 au from the Sun in June 2014 (if prograde), i 27° or more
  el:
    a: 39.9691
    e: 0.0191
    i: 28.7435
    node: 172.1415
    peri: 284.224
    M0: 199.49266
    n: 0.0039004749
    epoch: 2456837.5
  obs_jd:
  - 2456836.80154
  - 2456837.71971
  - 2456837.79924
reproduce:
  command: null
  files:
  - path: findings/code/dso0112-steep-tno-37-48-au-2014/candidate112_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; Gaia DR3
credit:
  observed_by: DECam programme 2014A-0327 at CTIO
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
reported_to: MPC, submission 2027-01-01T02:16:32.909_0000CTtQ by F. Liao; not yet designated
---

## Plain-language summary
An object beyond Neptune, probably 110 to 440 km across. It was 37 to 48 au from the Sun in June 2014, on an orbit tilted at least 27°. We have three images on two nights within one day, so its orbit is not known yet, and the size is uncertain too.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found by comparing DECam images of 2014 June 28 and 29. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Three exposures on two nights fit one orbit. Three positions test this only weakly. They are 13 to 20 times the noise. Orbit: 37 to 48 au from the Sun in June 2014 (if prograde), i 27° or more. Brightness: VR 22.5, which at this distance gives H_V 5.9 to 7.1.

## Discussion
We assume that it goes around the Sun in the same direction as the planets; a backward orbit could reach 58 au. If the orbit is not very oval (e below 0.4), the distance is 39 to 43 au and the tilt 28 to 30°. The object was not found again in images of 2015 and 2016. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2027-01-01T02:16:32.909_0000CTtQ); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
