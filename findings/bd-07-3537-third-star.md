---
id: bd-07-3537-third-star
name: "A third star in the light of BD−07 3537"
short_description: "As two stars trade places in the spectrum, a third set of lines stays near the middle."
claim: "In 17 FEROS and HARPS exposures of BD−07 3537, I identify a third star’s spectrum alongside the two that follow the known 4.62-day eclipsing orbit."
claim_type: new discovery
kind: multiple-star
uat: ["Spectroscopic binary stars", "Eclipsing binary stars", "Radial velocity"]
moving: false
known_host: true
discoverer: "Ning Ye (@Atlearia)"
discovered_date: "2026-12-31"
viewer: figure
images:
  cutout: null
  fov_arcsec: 180
  survey: dss2
  crosshair: true
  figure: "findings/assets/bd-07-3537-third-star/velocities.webp"
  figure_caption: "The shaded HARPS search windows caught C as A and B swapped sides. Below, the two curves show the known orbit."
coords:
  ra_deg: 196.02495161612
  dec_deg: -8.07440085042
  epoch_mjd: null
identifiers:
  - "BD-07 3537"
  - "ASAS J130406-0804.5"
  - "TIC 183655984"
  - "Gaia DR3 3628057800913942016"
  - "Gaia DR4 3628057800913942016"
  - "2MASS J13040597-0804278"
  - "TYC 5536-450-1"
  - "RAVE J130406.0-080428"
summary_rows:
  - label: "Three spectra"
    value: "17 of 20"
    dim: "Exposures"
  - label: "Binary period"
    value: "4.62 days"
    dim: "Known orbit"
  - label: "Two instruments"
    value: "2012–2015"
    dim: "15 nights"
reproduce:
  command: "python3 findings/code/bd-07-3537-third-star/reproduce.py"
  files:
    - path: findings/code/bd-07-3537-third-star/README.md
      label: "Reproduce the measurements and figure"
    - path: findings/code/bd-07-3537-third-star/PRIOR.md
      label: "Earlier measurements and identification search"
    - path: findings/code/bd-07-3537-third-star/TESTS.md
      label: "Selection, controls and failed tests"
    - path: findings/code/bd-07-3537-third-star/reproduce.py
      label: "Run the checks"
    - path: findings/code/bd-07-3537-third-star/requirements.txt
      label: "Tested Python packages"
    - path: findings/code/bd-07-3537-third-star/archive.py
      label: "Download and verify the ESO inputs"
    - path: findings/code/bd-07-3537-third-star/inputs.csv
      label: "ESO products and model checksums"
    - path: findings/code/bd-07-3537-third-star/visits.csv
      label: "Observation log by exposure"
    - path: findings/code/bd-07-3537-third-star/previous.csv
      label: "Original HARPS search windows and velocities"
    - path: findings/code/bd-07-3537-third-star/screen.csv
      label: "Initial survey and selection"
    - path: findings/code/bd-07-3537-third-star/orbit.py
      label: "Predict the binary and reflected sunlight"
    - path: findings/code/bd-07-3537-third-star/orbit.json
      label: "Gaia DR3 orbit used in advance"
    - path: findings/code/bd-07-3537-third-star/forecast.csv
      label: "Exposure predictions and selection"
    - path: findings/code/bd-07-3537-third-star/spectra.py
      label: "Fit two stars and search the residuals"
    - path: findings/code/bd-07-3537-third-star/measurements.csv
      label: "Residual and three-star fits"
    - path: findings/code/bd-07-3537-third-star/offsets.csv
      label: "Control searches at other velocities"
    - path: findings/code/bd-07-3537-third-star/calibration.csv
      label: "Results for injected signals"
    - path: findings/code/bd-07-3537-third-star/blind.py
      label: "Search for peaks without an orbital prediction"
    - path: findings/code/bd-07-3537-third-star/blind_peaks.csv
      label: "Independent velocities and uncertainties"
    - path: findings/code/bd-07-3537-third-star/profiles.csv
      label: "Measured velocity profiles"
    - path: findings/code/bd-07-3537-third-star/trials.csv
      label: "Candidate peaks across all templates and scales"
    - path: findings/code/bd-07-3537-third-star/blind_controls.csv
      label: "Artificial mixtures for the blind search"
    - path: findings/code/bd-07-3537-third-star/moon.csv
      label: "Moonlight velocities and geometry"
    - path: findings/code/bd-07-3537-third-star/lines.py
      label: "Stack stellar absorption lines directly"
    - path: findings/code/bd-07-3537-third-star/lines.csv
      label: "Line contrast in three wavelength bands"
    - path: findings/code/bd-07-3537-third-star/earth.py
      label: "Test stationary contamination across instruments"
    - path: findings/code/bd-07-3537-third-star/earth.csv
      label: "Errors with and without spike masking"
    - path: findings/code/bd-07-3537-third-star/transfer.csv
      label: "Prediction errors between instruments"
    - path: findings/code/bd-07-3537-third-star/gaia.py
      label: "Test four predictions in Gaia spectra"
    - path: findings/code/bd-07-3537-third-star/gaia_forecast.csv
      label: "Velocity tracks fixed before the weak-line test"
    - path: findings/code/bd-07-3537-third-star/gaia_tests.csv
      label: "Gaia results including the two failed predictions"
    - path: findings/code/bd-07-3537-third-star/figure.py
      label: "Draw the velocity figure"
    - path: findings/code/bd-07-3537-third-star/frames.py
      label: "Test 510 reference lines, sky contamination and infrared lines"
  data_inputs: "20 ESO FEROS and HARPS spectra, nine HARPS pipeline scans, HARPS-RVBank, PHOENIX models and Gaia DR3 and DR4. See README.md for identifiers and replay commands."
credit:
  observed_by: "Original ESO programme teams at La Silla and ESA Gaia/DPAC"
  measured_by: "Ning Ye (@Atlearia)"
  found_by: "Ning Ye (@Atlearia)"
data:
  survey: "ESO FEROS and HARPS, Gaia"
  release: "ESO Phase 3, Gaia DR3 and DR4"
  usage_rules: "Public archive data. See README.md for data credits, identifiers and references."
known_check:
  date: "2027-01-01"
  sources:
    - "SIMBAD, VizieR, VSX, WDS, MSC, SB9 and the SBX sky footprint"
    - "ESO original scans, HARPS-RVBank, RAVE, Gaia DR3 and DR4, TESS and ExoFOP"
    - "Programme publications, arXiv, Zenodo, SkyDex and recent public pull requests"
  result: "The eclipsing pair, Gaia acceleration and narrow HARPS velocities were public. The observer settings suggest deliberate tracking. I found no earlier public identification of the narrow spectrum as a third star in the records checked. See PRIOR.md."
reported_to: "not yet"
---

## Plain-language summary

Every 4.62 days, the two known stars in BD−07 3537 circle each other. Their fingerprints in the light swap sides, while a third, sharper fingerprint stays near the middle.

## Introduction

The published HARPS velocities barely change on several nights when the two stars should be racing in opposite directions. I wanted to know which star the instrument had measured.

## Methods

Two FEROS spectra suggested a third set of absorption lines. Before opening the remaining 18 spectra, I used Gaia’s published orbit to select 13 exposures where the patterns should separate. A blind analysis searched all 20 exposures without using those predictions or subtracting the binary.

## Results

All 13 selected exposures passed, and the blind analysis separated three spectra in 17 exposures on 15 nights, including those 13. The two strongest patterns follow the binary’s orbit and the third stays between −10.3 and −7.5 km/s, with a typical internal uncertainty of 0.12 km/s. On all six separated HARPS visits, the pipeline velocity matches this third star within 0.31 km/s and misses both binary stars by over 33 km/s.

## Discussion

On those six visits, the original HARPS search windows covered the third peak and excluded the other two centers. The observers likely tracked this signal, but I found no earlier public identification of it as a third star in the records checked.

One FEROS comparison favored Earth-based contamination. Once both models included that contamination, the third pattern from each instrument improved predictions for the other. A check using 510 lines shared by two reference stars recovered all three peaks in 15 well-separated exposures.

A separate FEROS test using infrared calcium lines failed. Gaia recovered the binary, while both predictions for extra lines failed. A later hint of motion weakened when the analysis accounted for stationary features.

A third star contributes light here. It may lie along the same sightline by chance. If it orbits the pair, future spectra should show the third star and the pair’s center of mass accelerating in opposite directions.

*Ning Ye directed this analysis with OpenAI Codex assisting numerical work, checks and writing the report. Separate Codex sessions performed the blind analyses and review. No outside expert has reviewed the result.*
