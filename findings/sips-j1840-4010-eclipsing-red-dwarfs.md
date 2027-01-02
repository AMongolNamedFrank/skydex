---
id: sips-j1840-4010-eclipsing-red-dwarfs
name: "SIPS J1840-4010"
batch_count: null
short_description: "A red dwarf 179 light-years away that looks like two near-twin stars, eclipsing every 2.3 days"
claim: "SIPS J1840-4010 (TIC 316096209), a red dwarf system at 55 pc, is an eclipsing binary candidate with a period of 2.296090 d and two nearly equal eclipses about 25% deep. Only TESS has seen the eclipses so far."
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
  figure: findings/assets/sips-j1840-4010-eclipsing-red-dwarfs/figure.webp
  figure_caption: "Left: TESS images from sector 104 (2026), folded on the 2.2961 d period. Right: the fitted depth of every dip in four TESS sectors. Alternate dips are slightly deeper each time."
coords:
  ra_deg: 280.135043
  dec_deg: -40.183301
  epoch_mjd: null
identifiers:
  - "SIPS J1840-4010"
  - "TIC 316096209"
  - "Gaia DR3 6728751303595489536"
  - "2MASS J18403258-4010569"
summary_rows:
  - label: "Orbital period"
    value: "2.296090 d"
    dim: "two eclipses per orbit, one every 1.148 d; from TESS, 2019 to 2026"
  - label: "Deeper eclipse"
    value: "BJD(TDB) 2461193.0342 + N x 2.2960902"
    dim: "time of mid-eclipse, TESS sector 104"
  - label: "Eclipse depths"
    value: "24.9% and 24.3%"
    dim: "sector 104; 20% to 25% in other sectors; not corrected for neighbours' light"
  - label: "Eclipse length"
    value: "about 1.1 hours"
    dim: "both eclipses"
  - label: "Distance"
    value: "55 pc (179 light-years)"
    dim: "Gaia DR3 parallax 18.20 mas"
  - label: "Brightness"
    value: "G = 14.21"
    dim: "Gaia DR3; colour BP-RP 3.17, a cool red dwarf"
reproduce:
  command: null
  files:
    - path: findings/code/sips-j1840-4010-eclipsing-red-dwarfs/tess_eclipses.csv
      label: "TESS brightness around each eclipse, four sectors, 2019 to 2026"
  repo: null
  data_inputs: "TESS full-frame images, sectors 13, 93, 94 and 104; Gaia DR3 and DR4"
credit:
  observed_by: "NASA TESS mission; ESA Gaia"
  measured_by: "Siddharth Bansal, with AI-assisted analysis (Claude)"
  found_by: "Siddharth Bansal"
data:
  survey: "TESS, Gaia"
  release: "TESS sectors 13, 93, 94 and 104; Gaia DR3; Gaia DR4"
  usage_rules: "Public data from MAST and the ESA Gaia archive"
known_check:
  date: "2027-01-01"
  sources:
    - "AAVSO VSX, ASAS-SN variables, ATLAS variables (VizieR copies)"
    - "Gaia DR3 eclipsing binaries; Gaia DR4 eclipsing binaries, matched by position and period"
    - "TESS Ten Thousand Catalog (Kostov+ 2025), all tables"
    - "TESS eclipsing binaries (Prsa+ 2022); TESS variability (Fetherolf+ 2023)"
    - "Catalog of M and M eclipsing binaries (Oddo+ 2025), full table"
    - "Gaia DR4 two-body, acceleration and multiple-orbit tables; ExoFOP, DataCite, OpenAlex, Skydex"
  result: "No earlier source listing eclipses was found. Gaia DR4's multiple-orbit table has an automated orbit fit for this star with a different period (2.6608 d) and low significance (2.6), and no mention of eclipses. The star is also in the unvetted table 2 of Kostov+ 2025, a list of about 900,000 possible eclipsing stars picked by software, with no period given. SIMBAD (Harvard mirror, checked 2 January 2027) lists the star only as a high proper-motion star, not as a binary or variable."
reported_to: "not yet"
---

## Plain-language summary
SIPS J1840-4010 looks like one dim red star. TESS shows its light dropping by about a quarter every 27.6 hours. The best explanation is two small red stars, nearly twins, circling each other every 2.3 days. Each one passes in front of the other once per lap.

## Introduction
Eclipsing pairs let astronomers measure the sizes and weights of stars directly. Pairs of red dwarfs are useful because small stars often turn out larger than theory predicts.

## Methods
I measured every dip on its own in TESS images from sectors 13, 93, 94 and 104, which span 2019 to 2026. I then compared alternate dips and fitted one steady rhythm to all of them. Last, I checked which star in the images loses the light. Sector 66 had no usable readings in the images I downloaded.

## Results
- **The dips alternate.** In all four sectors, every second dip is slightly deeper, by about 0.5 to 0.8 percentage points. The shallower ones also arrive about 2.7 minutes later than exactly halfway. Both point to two different eclipses and a 2.296 d orbit, not one eclipse every 1.148 d.
- **The rhythm is steady.** One period fits 78 dips over seven years.
- **The dips come from this star.** Among the Gaia stars nearby, its position matches the missing light far better than any other.

## Discussion
This is a candidate. Only TESS has seen the eclipses, and no second telescope backs them up yet. The star is too far south for ZTF.

The measured depth changes between sectors, from about 20% to 25%. TESS pixels are large, so the share of light from neighbouring stars differs each time, and the 2019 images were also taken less often. I have not tested whether that explains all of it.

Gaia DR4 gives an automated orbit of 2.6608 d for this star. That does not match the eclipses, and its significance is low. No speeds have been measured here, so the weights of the two stars are unknown. A few spectra showing both stars would settle that.
