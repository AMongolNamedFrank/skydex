---
id: hd-27562-inner-pair
name: "A five-day pair inside HD 27562"
short_description: "Telescopes see a double. Its spectrum shows three stars, two in a 5.169-day orbit."
claim: "I identify three stellar spectra in the known visual double HD 27562. Two of the stars orbit each other every 5.169 days."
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
  figure: "findings/assets/hd-27562-inner-pair/pair.webp"
  figure_caption: "Left, 118 optical lines reveal three stars. Right, two of them exchange velocities over one orbit. Diamonds mark later measurements."
coords:
  ra_deg: 65.30540397021637
  dec_deg: 6.23293892081257
  epoch_mjd: null
identifiers:
  - "HD 27562"
  - "WDS J04212+0614AB"
  - "ADS 3144 AB"
  - "TIC 365553440"
  - "Gaia DR4 3285079167403507584"
  - "Gaia DR4 3285079167403507456"
  - "Gaia DR3 3285079167403296000"
  - "2MASS J04211317+0613593"
summary_rows:
  - label: "Close orbit"
    value: "5.169 days"
    dim: "A and B"
  - label: "Optical spectrum"
    value: "3 components"
    dim: "ESO FEROS"
  - label: "Later test"
    value: "4 of 4"
    dim: "separated visits"
reproduce:
  command: "python3 findings/code/hd-27562-inner-pair/reproduce.py --cache hd27562-data --download --controls"
  files:
    - path: findings/code/hd-27562-inner-pair/PRIOR.md
      label: "Earlier work, identity and priority search"
    - path: findings/code/hd-27562-inner-pair/README.md
      label: "Reproduction guide and caveats"
    - path: findings/code/hd-27562-inner-pair/archive.py
      label: "Download and verify the source files"
    - path: findings/code/hd-27562-inner-pair/clockfit.py
      label: "Measure the period"
    - path: findings/code/hd-27562-inner-pair/controls.py
      label: "Repeat signal injections"
    - path: findings/code/hd-27562-inner-pair/earlyFits.csv
      label: "Early Gaia velocities"
    - path: findings/code/hd-27562-inner-pair/earlyResult.csv
      label: "Early Gaia diagnostics"
    - path: findings/code/hd-27562-inner-pair/feros.csv
      label: "FEROS velocities"
    - path: findings/code/hd-27562-inner-pair/feros.py
      label: "Fit the optical spectrum"
    - path: findings/code/hd-27562-inner-pair/figure.py
      label: "Draw the data figure"
    - path: findings/code/hd-27562-inner-pair/fourier_residuals.csv
      label: "Independent prediction errors"
    - path: findings/code/hd-27562-inner-pair/gaia.py
      label: "Gaia spectral fits and forecasts"
    - path: findings/code/hd-27562-inner-pair/geometry.py
      label: "Check the scan shift from the visual pair"
    - path: findings/code/hd-27562-inner-pair/inputs.csv
      label: "Archive products and checksums"
    - path: findings/code/hd-27562-inner-pair/lateResult.csv
      label: "Diagnostics for all five withheld spectra"
    - path: findings/code/hd-27562-inner-pair/neighbor4.csv
      label: "Local Gaia positions and magnitudes"
    - path: findings/code/hd-27562-inner-pair/orbit.csv
      label: "Parameters fixed before the test"
    - path: findings/code/hd-27562-inner-pair/profile.csv
      label: "Average of 118 optical lines"
    - path: findings/code/hd-27562-inner-pair/profiles_gaussian.csv
      label: "Gaussian profile checks"
    - path: findings/code/hd-27562-inner-pair/profiles_rotation.csv
      label: "Rotational profile checks"
    - path: findings/code/hd-27562-inner-pair/reproduce.py
      label: "Run the main analysis"
    - path: findings/code/hd-27562-inner-pair/requirements.txt
      label: "Tested Python packages"
    - path: findings/code/hd-27562-inner-pair/robustness.py
      label: "Period and geometry sensitivity"
    - path: findings/code/hd-27562-inner-pair/simearly.csv
      label: "Early injection results"
    - path: findings/code/hd-27562-inner-pair/simlate.csv
      label: "Later injection results"
    - path: findings/code/hd-27562-inner-pair/spectral_review.md
      label: "Independent optical and Gaia tests"
    - path: findings/code/hd-27562-inner-pair/spectral_review.py
      label: "Repeat the independent tests"
  data_inputs: "Gaia DR4 RVS and astrometry for 3285079167403507584, 18 Sco, ESO FEROS ADP.2016-09-27T07:02:45.422 and PHOENIX models. See inputs.csv."
credit:
  observed_by: "ESA Gaia and ESO FEROS observers, programme 090.D-0133(A)"
  measured_by: "Ning Ye (@Atlearia)"
  found_by: "Ning Ye (@Atlearia)"
data:
  survey: "Gaia RVS and ESO FEROS"
  release: "Gaia DR4 and ESO Phase 3"
  usage_rules: "Public archive data. Credit ESA Gaia and DPAC. Based on observations from the ESO Science Archive Facility (doi:10.18727/archive/33). See README.md for details."
known_check:
  date: "2027-01-01"
  sources:
    - "SIMBAD, VizieR, WDS, MSC, SB9, GCS, SBX coverage"
    - "Gaia DR4, triple catalogues, literature and SkyDex submissions"
  result: "The visual pair, a spectroscopic binary flag and double velocities were known. I found no previous explicit identification of three spectra or this close orbit. Live SBX rows remain unverified. See PRIOR.md."
reported_to: "not yet"
---

## Plain-language summary

Telescopes have shown two points of light here for over a century. The starlight carries three distinct sets of absorption lines. Two of them swap sides every half orbit, revealing a close pair that takes just over five days to go around once.

## Introduction

[WDS 04212+0614](https://www.astro.gsu.edu/wds/bsl/cir215.pdf#page=2) is a known visual double. The [Geneva–Copenhagen Survey](https://www.aanda.org/articles/aa/pdf/2004/18/aa0959.pdf#page=32) also flagged spectroscopic binarity in the combined light. Gaia measured pairs of velocities. Those records did not identify three separate line systems or establish the five-day orbit.

## Methods

On 23 December 2012, [ESO’s FEROS spectrograph](https://archive.eso.org/dataset/ADP.2016-09-27T07:02:45.422) recorded the three line systems together. I fitted that exposure and 12 early Gaia spectra, then froze the predictions for five later Gaia visits. Gaia’s slitless instrument shifts the apparent velocity of an offset source as the scan direction changes. I included that effect for the visual neighbor.

## Results

A separate analysis of 118 optical lines recovered the three velocities before seeing the original fit. Letters refer only to spectral components.

| Component | FEROS fit | Blind line analysis |
| --- | ---: | ---: |
| A | −6.4 km/s | −6.0 km/s |
| B | +52.3 km/s | +52.5 km/s |
| C | +17.9 km/s | +17.4 km/s |

The early Gaia spectra alone give a period of 5.16887 days for A and B. Including FEROS gives 5.16872 days. Four later spectra on three dates were predicted to separate all three tracks by at least 30 km/s. All four passed the fixed test. The largest discrepancy was 4.9 km/s in the combined fit and 8.6 km/s for calcium alone. One of those four had deblended detector crossings. The fifth visit had an expected blend and was excluded by the separation rule.

After seeing the orbital solution, a separate analyst tested all five later visits. On every visit, a model with three line systems predicted the spectrum better than any two of the three tracks.

## Discussion

Gaia resolves the known neighbor 0.491 arcsec away. Its position accounts for the shift of C, leaving the two stars in the fast orbit. The extra star comes to light through that close pair. I found no previous identification of three spectra or this short orbit. Which visual component contains the pair and whether all three stars are gravitationally bound remain open. Spectra at opposite extremes of the short orbit should show A and B switching sides.

*Ning Ye directed this analysis with OpenAI Codex assisting numerical work, checks and writing the report. Separate AI sessions handled blind checks and review. No outside expert has reviewed the result.*
