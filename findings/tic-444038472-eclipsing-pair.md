---
id: tic-444038472-eclipsing-pair
name: "TIC 444038472"
batch_count: null
short_description: "A dim red star that is really two, eclipsing each other every 2.89 days"
claim: "TIC 444038472 (Gaia DR3 597519805884965504) is an eclipsing binary candidate with a period of 2.888924 d and eclipses 19% and 9% deep in TESS. ZTF shows the same deeper eclipse."
claim_type: new discovery
status: candidate
kind: eclipsing-binary
uat:
  - Eclipsing binary stars
  - M dwarf stars
moving: false
discoverer: "Siddharth Bansal (@Sidsolegend)"
discovered_date: "2027-01-01"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/tic-444038472-eclipsing-pair/figure.webp
  figure_caption: "Left: TESS images from sector 72, folded on the 2.8889 d period. Right: ZTF readings of the same star over several years, folded on the same period."
coords:
  ra_deg: 133.71814
  dec_deg: 9.508107
  epoch_mjd: null
identifiers:
  - "TIC 444038472"
  - "Gaia DR3 597519805884965504"
  - "2MASS J08545238+0930301"
summary_rows:
  - label: "Orbital period"
    value: "2.888924 d"
    dim: "from ZTF and TESS together"
  - label: "Deeper eclipse"
    value: "BJD(TDB) 2460262.1706 + N x 2.888924"
    dim: "time of mid-eclipse, TESS sector 72"
  - label: "Eclipse depths"
    value: "19% and 9%"
    dim: "TESS band, not corrected for light from fainter neighbours"
  - label: "Eclipse length"
    value: "about 1.9 hours"
    dim: "both eclipses"
  - label: "Distance"
    value: "roughly 110 to 140 pc"
    dim: "uncertain: TESS catalogue 113 pc, Gaia DR3 parallax 7.10 mas with a poor fit (RUWE 8.3)"
  - label: "Brightness"
    value: "G = 13.69"
    dim: "Gaia DR3; colour BP-RP 2.37, a red dwarf"
reproduce:
  command: null
  files:
    - path: findings/code/tic-444038472-eclipsing-pair/tess_eclipses.csv
      label: "TESS brightness around each eclipse, 200-second images"
    - path: findings/code/tic-444038472-eclipsing-pair/ztf_readings.csv
      label: "ZTF readings of this star"
  repo: null
  data_inputs: "TESS full-frame images, sector 72; ZTF light curves from IRSA; Gaia DR3"
credit:
  observed_by: "NASA TESS mission; Zwicky Transient Facility; ESA Gaia"
  measured_by: "Siddharth Bansal, with AI-assisted analysis (Claude)"
  found_by: "Siddharth Bansal"
data:
  survey: "TESS, ZTF, Gaia"
  release: "TESS sector 72; ZTF public light curves; Gaia DR3"
  usage_rules: "Public data from MAST, IRSA and the ESA Gaia archive"
known_check:
  date: "2027-01-01"
  sources:
    - "AAVSO VSX, ASAS-SN variables, ATLAS variables (VizieR copies)"
    - "Gaia DR3 eclipsing binaries; Gaia DR4 eclipsing binaries, matched by position and period"
    - "TESS Ten Thousand Catalog (Kostov+ 2025), all tables"
    - "TESS eclipsing binaries (Prsa+ 2022); TESS variability (Fetherolf+ 2023)"
    - "Catalog of M and M eclipsing binaries (Oddo+ 2025), full table"
    - "ExoFOP, DataCite, OpenAlex, Skydex"
  result: "The star is in the unvetted table 2 of Kostov+ 2025, a list of about 900,000 possible eclipsing stars picked by software, with no period given. No earlier source with a period or measured eclipses was found. Gaia DR4's two-body orbit tables were not checked. SIMBAD (Harvard mirror, checked 2 January 2027) has no entry within 60 arcsec. TESS first observed this star in sector 34."
reported_to: "not yet"
---

## Plain-language summary
This dim red star is really at least two stars. Every 2.89 days its light drops by about a fifth, and half a lap later by about a tenth, as the two pass in front of each other.

## Introduction
Eclipsing pairs let astronomers measure the sizes and weights of stars directly. The two eclipses here have different depths, which means the two stars differ in surface brightness.

## Methods
I folded TESS images from sector 72 on one steady rhythm and measured each eclipse. I then checked which star in the images loses the light. Last, I looked for the same rhythm in several years of ZTF readings.

## Results
- **Two different eclipses.** In sector 72 the average depths are 19% (8 eclipses) and 9% (7 eclipses). They sit half a lap apart, at phase 0.500.
- **The dips come from this star.** A much fainter star sits about 3 arcsec away, and TESS cannot separate the two. It gives under 2% of the light, so it cannot cause dips this deep.
- **A second telescope agrees.** ZTF readings show the deeper eclipse at the same rhythm. None of 14 random rhythms tested the same way came close.

## Discussion
This is a candidate. Gaia's position fit for this star is poor, which can happen when a third star is present, but this is not proof of one. It also makes the distance uncertain. The weights of the stars are unknown until someone measures their speeds.
