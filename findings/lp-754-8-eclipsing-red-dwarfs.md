---
id: lp-754-8-eclipsing-red-dwarfs
name: "LP 754-8"
batch_count: null
short_description: "A red dwarf 79 light-years away that is really two stars, eclipsing each other every 24.3 hours"
claim: "LP 754-8 (TIC 10686217), a red dwarf system at 24.1 pc, is an eclipsing binary candidate with a period of 1.012696 d and eclipses 22% and 18% deep in TESS. ZTF shows the same dips."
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
  figure: findings/assets/lp-754-8-eclipsing-red-dwarfs/figure.webp
  figure_caption: "Left: TESS images from sector 92, folded on the 1.0127 d period. Right: ZTF readings of the same star over several years, folded on the same period."
coords:
  ra_deg: 299.464796
  dec_deg: -10.88606
  epoch_mjd: null
identifiers:
  - "LP 754-8"
  - "TIC 10686217"
  - "Gaia DR3 4189472728736232704"
  - "2MASS J19575199-1053050"
  - "1RXS J195751.7-105259"
summary_rows:
  - label: "Orbital period"
    value: "1.012696 d"
    dim: "about 24.3 hours, from ZTF and TESS together"
  - label: "Deeper eclipse"
    value: "BJD(TDB) 2460803.7199 + N x 1.012696"
    dim: "time of mid-eclipse, TESS sector 92"
  - label: "Eclipse depths"
    value: "22% and 18%"
    dim: "TESS band, not corrected for light from fainter neighbours"
  - label: "Eclipse length"
    value: "about 0.9 hours"
    dim: "both eclipses"
  - label: "Distance"
    value: "24.1 pc (79 light-years)"
    dim: "Gaia DR3 parallax 41.53 mas"
  - label: "Brightness"
    value: "G = 12.84"
    dim: "Gaia DR3; colour BP-RP 3.05, a cool red dwarf"
reproduce:
  command: null
  files:
    - path: findings/code/lp-754-8-eclipsing-red-dwarfs/tess_eclipses.csv
      label: "TESS brightness around each eclipse, 200-second images"
    - path: findings/code/lp-754-8-eclipsing-red-dwarfs/ztf_readings.csv
      label: "ZTF readings of this star"
  repo: null
  data_inputs: "TESS full-frame images, sector 92; ZTF light curves from IRSA; Gaia DR3"
credit:
  observed_by: "NASA TESS mission; Zwicky Transient Facility; ESA Gaia"
  measured_by: "Siddharth Bansal, with AI-assisted analysis (Claude)"
  found_by: "Siddharth Bansal"
data:
  survey: "TESS, ZTF, Gaia"
  release: "TESS sector 92; ZTF public light curves; Gaia DR3"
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
  result: "The star is in the unvetted table 2 of Kostov+ 2025, a list of about 900,000 possible eclipsing stars picked by software, with no period given. No earlier source with a period or measured eclipses was found. Gaia DR4's two-body orbit tables were not checked. SIMBAD (Harvard mirror, checked 2 January 2027) lists the star only as a high proper-motion star, not as a binary or variable. Vrijmoet+ 2020, a search for unresolved red dwarf binaries, includes it without flagging it as one. TESS first observed this star in sector 54."
reported_to: "not yet"
---

## Plain-language summary
LP 754-8 looks like one dim red star, and it is close to us by star standards. TESS shows its light dropping by about a fifth twice in every 24.3 hours. The best explanation is two small red stars circling each other, each passing in front of the other.

## Introduction
Eclipsing pairs let astronomers measure the sizes and weights of stars directly. Few are known among red dwarfs this close, and those are the easiest to study in detail.

## Methods
I folded TESS images from sector 92 on one steady rhythm and measured each eclipse. I then checked which star in the images loses the light. Last, I looked for the same rhythm in several years of ZTF readings.

## Results
- **Two different eclipses.** In sector 92 the average depths are 22% (21 eclipses) and 18% (24 eclipses). They sit half a lap apart, at phase 0.500.
- **The dips come from this star.** LP 754-8 moves quickly across the sky. Among the Gaia stars nearby, its current position matches the missing light far better than any other.
- **A second telescope agrees.** ZTF separates this star from its neighbours. Its readings dip at the same rhythm, and 14 random rhythms tested the same way all did worse.

## Discussion
This is a candidate. ZTF caught the deeper eclipse with only a handful of readings and the other with fewer, so TESS carries most of the evidence. No speeds have been measured here, so the weights of the two stars are unknown. A few spectra showing both stars would settle that.
