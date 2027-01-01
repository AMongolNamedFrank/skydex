---
id: dso0460-tilted-tno-36-46-au-2014
name: DSO0460
short_description: Object beyond Neptune, 36 to 46 au from the Sun in 2014, tilt 17° or more; seen on two nights, orbit not known yet
claim: 'Candidate trans-Neptunian object DSO0460: 36 to 46 au from the Sun in June 2014 (if prograde), i 17° or more, H_V 6.4 to 7.4 (roughly 100-350 km), measured in 3 single archival exposures on 2 nights, 2014-06-27 to 2014-06-29 (2.0 days). No match to a designated object as of 2027-01-01. Positions submitted to the MPC (2027-01-01T02:24:28.794_0000CTtV), not yet designated.'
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
  ra_deg: 261.511854
  dec_deg: -36.420485
  epoch_mjd: 56835.10267
identifiers:
- DSO0460 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso0460-tilted-tno-36-46-au-2014/2014-06-27.webp
    label: DECam VR · 2014-06-27 · 8 arcsec wide
  - src: findings/assets/dso0460-tilted-tno-36-46-au-2014/2014-06-29.webp
    label: DECam VR · 2014-06-29 · 8 arcsec wide · beside a star
summary_rows:
- label: orbit
  value: 36 to 46 au from the Sun in June 2014 (if prograde), i 17° or more
  dim: the average distance and the shape of the orbit are open
- label: size
  value: roughly 100-350 km
  dim: H_V 6.4 to 7.4; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: VR 22.7
  dim: median magnitudes in the archival images
- label: positions
  value: 3 single exposures on 2 nights, all sent to the MPC
  dim: 2014-06-27 to 2014-06-29 (2.0 days)
viewer_data:
  export_pill: DSO0460 · 36 to 46 au from the Sun in June 2014 (if prograde), i 17° or more
  el:
    a: 40.4168
    e: 0.011
    i: 20.7699
    node: 46.295
    peri: 199.873
    M0: 18.60369
    n: 0.0038358474
    epoch: 2456835.5
  obs_jd:
  - 2456835.60267
  - 2456835.78138
  - 2456837.61679
reproduce:
  command: null
  files:
  - path: findings/code/dso0460-tilted-tno-36-46-au-2014/candidate460_submit.psv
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
reported_to: MPC, submission 2027-01-01T02:24:28.794_0000CTtV by F. Liao; not yet designated
---

## Plain-language summary
An object beyond Neptune, probably 100 to 350 km across. It was 36 to 46 au from the Sun in June 2014, on an orbit tilted at least 17°. We have three images on two nights, two days apart, so its orbit is not known yet, and the size is uncertain too.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found by comparing DECam images of a field in the Milky Way from 2014 June 27 and 29. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Three exposures on two nights fit one orbit. Three positions test this only weakly. They are 14, 8 and 10 times the noise. Orbit: 36 to 46 au from the Sun in June 2014 (if prograde), i 17° or more. Brightness: VR 22.7, which at this distance gives H_V 6.4 to 7.4.

## Discussion
We assume that it goes around the Sun in the same direction as the planets; a backward orbit could reach 56 au. If the orbit is not very oval (e below 0.3), the distance is 39 to 41 au and the tilt 19 to 24°. The third position lies 2.1 arcsec from a star of magnitude 19.4. The object was not found again in images of 2015. Images from another year would settle the orbit. F. Liao uploaded the positions to the MPC (2027-01-01T02:24:28.794_0000CTtV); no designation yet. The orbit drawn in the viewer is only one of many that fit: a nearly round one.

## Corrections
