---
id: dso1025-tilted-tno-near-3-2-resonance-2017-2021
name: DSO1025
short_description: 'Small object near Pluto’s average distance: 30.5 to 48 au, tilt 27°, 247 years per lap, seen from 2017 to 2021'
claim: 'Candidate trans-Neptunian object DSO1025: a 39.41 au, e 0.227, i 27.16°, H_V about 8.4 (roughly 60-140 km), measured in 15 single archival exposures on 9 nights, 2017-11-17 to 2021-02-17 (3.3 years). No match to a designated object as of 2027-01-01. Positions submitted to the MPC (2027-01-01T09:56:36.238_0000CU21), not yet designated.'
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
  ra_deg: 61.690602
  dec_deg: 4.291516
  epoch_mjd: 58074.23702
identifiers:
- DSO1025 (MPC trkSub)
images:
  cutouts:
  - src: findings/assets/dso1025-tilted-tno-near-3-2-resonance-2017-2021/2017-11-18.webp
    label: DECam VR · 2017-11-18 · 10 arcsec wide · shown as a negative
  - src: findings/assets/dso1025-tilted-tno-near-3-2-resonance-2017-2021/2021-02-12.webp
    label: CFHT r · 2021-02-12 · 10 arcsec wide · shown as a negative
summary_rows:
- label: orbit
  value: a 39.41 au, e 0.227, i 27.16°
  dim: 30.5 to 48.4 au from the Sun, 247 years per lap, 35.4 au in 2021
- label: size
  value: roughly 60-140 km
  dim: H_V about 8.4; assumes the surface reflects 20 to 4 percent of the light
- label: brightness
  value: g 23.9, r 23.8, VR 23.6, i 23.6
  dim: median magnitudes in the archival images
- label: positions
  value: 15 single exposures on 9 nights, all sent to the MPC
  dim: 2017-11-17 to 2021-02-17 (3.3 years)
viewer_data:
  export_pill: DSO1025 · a 39.41 au, e 0.227, i 27.16°
  el:
    a: 39.4085
    e: 0.22692
    i: 27.1558
    node: 93.8845
    peri: 253.688
    M0: 51.48536
    n: 0.0039840056
    epoch: 2459257.5
  obs_jd:
  - 2458074.73702
  - 2458075.73547
  - 2458103.75791
  - 2458103.87061
  - 2458424.99465
  - 2458425.09248
  - 2458852.57831
  - 2458852.58037
  - 2459256.77014
  - 2459256.78223
  - 2459257.75972
  - 2459257.77181
  - 2459258.78876
  - 2459258.80086
  - 2459262.73738
reproduce:
  command: null
  files:
  - path: findings/code/dso1025-tilted-tno-near-3-2-resonance-2017-2021/decam_subaru_cfht_2017_2021_dso1025_v3_submit.psv
    label: ADES PSV exactly as uploaded to the MPC
  repo: null
  data_inputs: NOIRLab Astro Data Archive; public Subaru archives; CADC archive; Gaia DR3
credit:
  observed_by: DECam at CTIO; Subaru Hyper Suprime-Cam; CFHT MegaPrime
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic)
data:
  survey: DECam (W84), Subaru (T09), CFHT (568)
  release: NOIRLab Astro Data Archive; public Subaru archives; CADC archive
  usage_rules: Public archival data
known_check:
  date: '2027-01-01'
  sources:
  - MPC distant-object list
  - MPC published observations, including objects without an orbit
  - MPC isolated tracklet file
  - MPChecker
  - SkyBoT
  - Skydex main and all pull requests (positions and orbits, rechecked 2027-01-01)
  result: No match.
reported_to: MPC, submission 2027-01-01T09:56:36.238_0000CU21 by F. Liao; not yet designated
---

## Plain-language summary
A small object beyond Neptune, probably 60 to 140 km across, on a steep orbit. It moves between 30.5 and 48 au from the Sun, tilted 27°, in about 247 years. Its lap is close to three halves of Neptune’s, like Pluto’s, so it may be locked in the 3:2 resonance. We have not tested that. It was closest around 1986 and is moving outward.

One au is the distance from the Earth to the Sun, and Neptune is at 30 au.

## Introduction
Neptune’s gravity can tilt orbits, but models struggle to tilt many of them this far. Each measured case helps to say how common they are.

## Methods
The object was found in CFHT images of February 2021. Its possible orbits led to DECam images of 2017 and 2020 and to Subaru images of 2017 and 2018. Every position was measured on a single exposure against Gaia DR3 stars. A second, independent analysis checked the object in the images and fitted the orbit again before the positions went to the MPC.

## Results
Fifteen exposures from three telescopes, on nine nights from 2017 to 2021, fit one orbit with a typical miss of 0.05 arcsec. The average distance is 39.41 ± 0.01 au around the centre of mass of the Solar System. Orbit: a 39.41 au, e 0.227, i 27.16°. Brightness: g 23.9, r 23.8, VR 23.6, i 23.6, which at this distance gives H_V about 8.4.

## Discussion
The nights of 2017 November 17 and 18 and of 2021 February 17 have a single usable image each. Each of them fits the orbit of the other positions within 0.09 arcsec. The size is an estimate from brightness alone. F. Liao uploaded the positions to the MPC (2027-01-01T09:56:36.238_0000CU21); no designation yet. The orbit drawn in the viewer is the one in the title, simplified for display.

## Corrections
