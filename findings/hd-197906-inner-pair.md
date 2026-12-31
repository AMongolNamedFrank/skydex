---
id: hd-197906-inner-pair
name: "A third star in HD 197906"
short_description: "Two stars circle each other every six days inside a much wider orbit."
claim: "I identify a third stellar spectrum in HD 197906. Two sets of absorption lines trace opposite sides of a 6.105-day orbit."
claim_type: new discovery
kind: multiple-star
uat: ["Trinary stars", "Spectroscopic binary stars", "Radial velocity"]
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
  figure: "findings/assets/hd-197906-inner-pair/velocities.webp"
  figure_caption: "Seven Gaia velocity profiles. Letters mark predictions from earlier spectra. B and C trade sides. The automatic search found all three peaks within 10 km/s on four dates."
coords:
  ra_deg: 312.3875251734611
  dec_deg: -60.01899892664687
  epoch_mjd: null
identifiers:
  - "HD 197906"
  - "TIC 341004156"
  - "Gaia DR4 6454667205379624704"
  - "Gaia DR3 6454667205379624704"
  - "2MASS J20493296-6001081"
  - "TYC 9100-1403-1"
  - "RAVE J204933.0-600108"
summary_rows:
  - label: "Inner orbit"
    value: "6.105 days"
    dim: "Stars B and C"
  - label: "Outer orbit"
    value: "1,231 days"
    dim: "Gaia astrometry"
  - label: "Spectra tested"
    value: "25"
    dim: "12 groups"
reproduce:
  command: "python3 findings/code/hd-197906-inner-pair/reproduce.py"
  files:
    - path: findings/code/hd-197906-inner-pair/README.md
      label: "Repeat the analysis and find the Gaia data"
    - path: findings/code/hd-197906-inner-pair/PRIOR.md
      label: "What was already known about this star"
    - path: findings/code/hd-197906-inner-pair/TESTS.md
      label: "Selection, predictions and limits of the tests"
    - path: findings/code/hd-197906-inner-pair/reproduce.py
      label: "Check the measurements and refit the spectra"
    - path: findings/code/hd-197906-inner-pair/archive.py
      label: "Read and verify both Gaia series"
    - path: findings/code/hd-197906-inner-pair/model.py
      label: "Fit the short and long orbits"
    - path: findings/code/hd-197906-inner-pair/checks.py
      label: "Search for peaks and compare two and three spectra"
    - path: findings/code/hd-197906-inner-pair/figure.py
      label: "Plot the seven velocity profiles"
    - path: findings/code/hd-197906-inner-pair/requirements.txt
      label: "Python dependencies"
    - path: findings/code/hd-197906-inner-pair/screen.csv
      label: "Early spectral screening of 26 systems"
    - path: findings/code/hd-197906-inner-pair/epochs.csv
      label: "All 47 target visits and quality flags"
    - path: findings/code/hd-197906-inner-pair/predictions.csv
      label: "Frozen velocities before the later spectra were opened"
    - path: findings/code/hd-197906-inner-pair/solution.json
      label: "Early orbit, fitted parameters and covariance"
    - path: findings/code/hd-197906-inner-pair/auto_confirm.csv
      label: "Peak detections including missed peaks"
    - path: findings/code/hd-197906-inner-pair/proj_confirm.csv
      label: "Test the faint spectrum in each wavelength range"
    - path: findings/code/hd-197906-inner-pair/results_confirm.csv
      label: "Combined signal in each wavelength range"
    - path: findings/code/hd-197906-inner-pair/binary_confirm.csv
      label: "Best two-spectrum fits on the seven dates"
    - path: findings/code/hd-197906-inner-pair/calibration.csv
      label: "Trials with and without a third set of lines"
    - path: findings/code/hd-197906-inner-pair/profiles.csv
      label: "Velocity profiles for the 25 later spectra"
    - path: findings/code/hd-197906-inner-pair/refit.csv
      label: "Exploratory fit to all 45 clean spectra"
    - path: findings/code/hd-197906-inner-pair/sky.csv
      label: "Independent long orbit from sky positions"
    - path: findings/code/hd-197906-inner-pair/published.csv
      label: "Gaia catalogue velocities in 41 visits"
    - path: findings/code/hd-197906-inner-pair/catalogue.py
      label: "Compare the two catalogue extracts to ESA files"
    - path: findings/code/hd-197906-inner-pair/INDEPENDENT.md
      label: "What the blind review tested and where it failed"
    - path: findings/code/hd-197906-inner-pair/independent.py
      label: "Replay the independent analysis from Gaia"
    - path: findings/code/hd-197906-inner-pair/independent_model.py
      label: "Separate Fourier and absorption-line models"
    - path: findings/code/hd-197906-inner-pair/independent_reference.json
      label: "Blind predictions and numerical checks"
    - path: findings/code/hd-197906-inner-pair/scan.py
      label: "Challenge the short period with Gaia scan geometry"
    - path: findings/code/hd-197906-inner-pair/scan_angles.csv
      label: "Mean scan directions for 40 matched velocity pairs"
    - path: findings/code/hd-197906-inner-pair/ASTROMETRY.md
      label: "Limits from the position measurements"
    - path: findings/code/hd-197906-inner-pair/astrometry.py
      label: "Replay the independent position test"
  data_inputs: "Gaia DR4 epoch RVS spectra for 6454667205379624704 and 4345775217221821312, Gaia sky orbit, epoch positions, scan directions and double-velocity rows. See README.md for archive replay."
credit:
  observed_by: "ESA Gaia and the Gaia Data Processing and Analysis Consortium"
  measured_by: "Ning Ye (@Atlearia)"
  found_by: "Ning Ye (@Atlearia)"
data:
  survey: "Gaia Radial Velocity Spectrometer and astrometry"
  release: "Gaia DR4"
  usage_rules: "Public archive data. Credit ESA/Gaia/DPAC. See README.md for sources and acknowledgements."
known_check:
  date: "2026-12-31"
  sources:
    - "SIMBAD, VizieR, WDS, MSC, SB9 and the SBX sky footprint"
    - "Gaia DR3 and DR4 orbits, double velocities, resolved pairs and variability"
    - "RAVE, TESS catalogues, arXiv, Zenodo, SkyDex and public pull requests"
  result: "A long orbit and two velocities at a time were known. Gaia measured lines near all three tracks on different dates. I found no earlier identification of three stars or the 6.105-day inner orbit in the records checked. See PRIOR.md for the closest matches and limits."
reported_to: "not yet"
---

## Plain-language summary

HD 197906 looks like one star in the sky. Its light carries three patterns of dark lines, and two of them keep switching sides as the stars circle each other.

## Introduction

Gaia measured a 1,231-day wobble in the position of HD 197906. Its catalogue also lists two speeds at a time, but the gap between them sometimes changes by nearly 70 kilometres per second in little more than a day. I tested whether one of the apparent stars was itself a close pair.

## Methods

I used 20 early Gaia spectra to predict the positions of all three line patterns in 25 later spectra. Seven dates offered the clearest test because the predicted speeds were at least 35 km/s apart. A second analysis started blind from the same Gaia archive and used a different method to recover the orbits.

## Results

On all seven dates, three spectra at the predicted speeds fit better than two spectra free to move. A search without those predictions located all three peaks within 10 km/s on four dates. The blind analysis recovered the size of the velocity gap between B and C to within 20 km/s in 11 of 12 later groups, though it sometimes interchanged their labels.

## Discussion

B and C orbit each other every 6.105 days. Their combined motion runs opposite to A over the long orbit, supporting a triple system. Gaia had measured light from each star on different visits, but I found no earlier identification of three distinct stars here.

Gaia’s scan direction predicted the later velocity gaps poorly. A flexible model fitted directly to those later measurements came close enough that my strictest comparison failed. Gaia’s sky positions did not resolve the short orbit. One older RAVE spectrum could not distinguish the models. High-resolution spectra at opposite extremes of the short orbit could challenge this finding if they fail to show the fainter lines trading places.

*Ning Ye directed this analysis with OpenAI Codex assisting numerical work, checks and writing the report. A separate Codex session ran the blind analysis. No outside expert has reviewed the result.*
