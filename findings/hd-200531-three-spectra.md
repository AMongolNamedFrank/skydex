---
id: hd-200531-three-spectra
name: "A third star in HD 200531"
short_description: "Two stars orbit every 3.053 days and move together opposite a third over about 53 days."
claim: "I identify three stellar spectra in HD 200531. Two move in opposite directions every 3.053 days. Their shared motion runs opposite the third on a roughly 53-day cycle."
claim_type: new discovery
kind: multiple-star
uat: ["Trinary stars", "Spectroscopic binary stars", "Radial velocity"]
moving: false
discoverer: "Ning Ye (@Atlearia)"
discovered_date: "2027-01-01"
viewer: figure
images:
  cutout: null
  fov_arcsec: 180
  survey: dss2
  crosshair: true
  figure: "findings/assets/hd-200531-three-spectra/calcium.webp"
  figure_caption: "One early and two later Gaia visits. White curves show filtered calcium absorption. Letters mark the predicted velocities, including blended features."
coords:
  ra_deg: 315.74856456147364
  dec_deg: 35.037615451963944
  epoch_mjd: null
identifiers:
  - "HD 200531"
  - "HIP 103888"
  - "TIC 162994619"
  - "Gaia DR4 1868150077570725504"
  - "Gaia DR3 1868150077570725504"
  - "2MASS J21025960+3502152"
summary_rows:
  - label: "Fast motion"
    value: "3.053 days"
    dim: "inner pair"
  - label: "Slower cycle"
    value: "about 53 days"
    dim: "opposite motion"
  - label: "Gaia spectra"
    value: "60"
    dim: "40 early, 20 later"
reproduce:
  command: "python3 findings/code/hd-200531-three-spectra/run.py --cache hd200531-data --download --controls"
  files:
    - path: findings/code/hd-200531-three-spectra/PRIOR.md
      label: "Earlier work, identity and priority search"
    - path: findings/code/hd-200531-three-spectra/README.md
      label: "Reproduction guide and caveats"
    - path: findings/code/hd-200531-three-spectra/calcium.csv
      label: "Calcium profiles in the figure"
    - path: findings/code/hd-200531-three-spectra/cv_all.csv
      label: "Full-band prediction errors"
    - path: findings/code/hd-200531-three-spectra/cv_weak.csv
      label: "Prediction errors away from calcium"
    - path: findings/code/hd-200531-three-spectra/figure.py
      label: "Draw the data figure"
    - path: findings/code/hd-200531-three-spectra/fourier.py
      label: "Fit spectral shapes and test two-star explanations"
    - path: findings/code/hd-200531-three-spectra/line_check.py
      label: "Independent line-by-line test"
    - path: findings/code/hd-200531-three-spectra/line_notes.md
      label: "Methods of the independent analysis"
    - path: findings/code/hd-200531-three-spectra/line_results.txt
      label: "Independent test results"
    - path: findings/code/hd-200531-three-spectra/peak_test.py
      label: "Repeat the failed blind peak test"
    - path: findings/code/hd-200531-three-spectra/requirements.txt
      label: "Tested Python packages"
    - path: findings/code/hd-200531-three-spectra/run.py
      label: "Verify data and run the measurements"
    - path: findings/code/hd-200531-three-spectra/template_check.py
      label: "Three reference spectra and tests"
    - path: findings/code/hd-200531-three-spectra/template_clocks.csv
      label: "Trial periods including the failed test"
    - path: findings/code/hd-200531-three-spectra/template_fits.csv
      label: "Fit parameters and alternatives"
    - path: findings/code/hd-200531-three-spectra/template_notes.md
      label: "Screening and fixed criteria"
    - path: findings/code/hd-200531-three-spectra/template_visits.csv
      label: "Individual velocities and test results"
  data_inputs: "Gaia DR4 RVS epoch spectra of HD 200531 (1868150077570725504) and 18 Sco (4345775217221821312). See template_notes.md."
credit:
  observed_by: "ESA Gaia and DPAC"
  measured_by: "Ning Ye (@Atlearia)"
  found_by: "Ning Ye (@Atlearia)"
data:
  survey: "Gaia RVS"
  release: "Gaia DR4"
  usage_rules: "Public archive data. Credit ESA Gaia and DPAC. See README.md for details."
known_check:
  date: "2027-01-01"
  sources:
    - "SIMBAD, VizieR, WDS, MSC, SB9, GCS, SBX coverage"
    - "Gaia DR4, triple catalogues, literature and SkyDex submissions"
  result: "A binary flag, velocity variation, Gaia double velocities and uncertain astrometric alternatives were known. One SkyDex screening table lists a failed request. I found no earlier identification of three spectra or these two clocks. Live SBX rows remain unverified. See PRIOR.md."
reported_to: "not yet"
---

## Plain-language summary

HD 200531 was known as a double. I find light from three stars. Two of them trade places in velocity every day and a half. As they do, the pair as a whole moves in the opposite direction to the third star over a much slower cycle.

## Introduction

The [Geneva–Copenhagen Survey](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=V/117A/newcat) flagged a binary and measured large velocity changes. Gaia reported two velocities at a time. I looked for an extra star by following the weaker absorption lines as they moved through the stronger ones.

## Methods

Of 61 Gaia spectra, I excluded one with deblended detector crossings. The first 40 supplied the predictions for the last 20. I used the spectrum of 18 Sco as a reference. A separate analysis fitted the calcium lines individually, allowing each star to move in either direction at each period. A third analysis learned the line shapes directly from the early data.

## Results

The fast motion repeats every 3.053 days. All three calcium lines show the same pattern. Two stars move in opposite directions, while their shared slower motion runs opposite the third. The strongest period in the changing pixels was about 53 days both inside and outside the calcium lines.

Three of five well-separated later visits, spanning two observing groups, returned all three velocities within 14 km/s in a free fit. A stricter blind search requiring coincident calcium and weak-line peaks in a single visit failed on all 20 later spectra.

With both models learning line shapes only from early spectra, three stars reduced the total squared prediction error by 18.5% relative to two. The improvement held in all 15 later observing groups. When only the two-star model could learn new shapes from later spectra, it won away from calcium.

## Discussion

The identification rests on repeatable motion across the spectra. The precise longer period failed one forecast test. Of 19,999 comparison clocks, 26 scored better in the full band, all between 52.920 and 53.432 days. I report only the approximate timescale. The very long astrometric alternatives in Gaia do not establish another star.

I found no prior identification of the third spectrum. The checks use one spacecraft. Spectra from a second instrument at predicted large separations would directly test the three-star interpretation.

*Ning Ye directed this analysis with OpenAI Codex assisting numerical work, checks and writing the report. Separate AI sessions handled blind checks and review. No outside expert has reviewed the result.*
