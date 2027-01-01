---
id: gaia-dr4-four-southern-galah-skymapper-dark-companions
name: "Gaia DR4 5286476512216959232 (TIC 167525114)"
batch_count: 4
short_description: "Four southern Gaia DR4 giant binaries (1.41-1.55 Msun) vetted dark with GALAH DR4 (R=28,000) and SkyMapper u/v"
claim: "Four previously unreported southern Gaia DR4 giant binaries (m2=1.41-1.55 Msun, m2_lower=1.35-1.46 Msun, P=497-1,218 d) pass zero photocenter dilution (fluxratio=-0.014 to +0.029, upper <=0.038), public 3.9-m AAT/HERMES GALAH DR4 R=28,000 audits (CCD1 0.973-0.986, CCF2 <=+0.29%, quiescent Halpha), and a 175-giant SkyMapper DR4 u/v locus (z_ug=-1.75 to +1.18). The same pipeline independently verifies 5468674518174169984 (Pieck 2026) and Gaia BH2."
claim_type: new discovery
kind: compact-object-binary-candidate
uat:
  - Compact binary stars
  - Astrometric binary stars
  - Neutron stars
moving: false
discoverer: "Bin Yang (@BinYang-tju)"
discovered_date: "2027-01-01"

viewer: data-plot
images:
  cutout: null
  fov_arcsec: 45
  survey: auto
  blink_surveys:
    - dss2
    - ps1
    - legacy
    - unwise

coords:
  ra_deg: 100.3956
  dec_deg: -63.3892

identifiers:
  - "Gaia DR4 5286476512216959232"
  - "TIC 167525114"
  - "Gaia DR4 6362128458495488512"
  - "TIC 401623248"
  - "Gaia DR4 4677064873898524800"
  - "TYC 8880-00532-1"
  - "TIC 38843858"
  - "Gaia DR4 5478052665165275776"
  - "TIC 150247346"

summary_rows:
  - label: "All-sky zero-dilution pool"
    value: "272 orbits (119 N / 153 S)"
    dim: "From 1,882 clean Gaia DR4 orbits -> 11 GALAH DR4 -> 5 evolved subgiants/RGB"
  - label: "Lead target (78.8σ)"
    value: "5286476512216959232 (G=12.71)"
    dim: "m2=1.55/1.42/1.19 M☉, fluxratio=-0.014 (<0.011), z_ug=-1.75"
  - label: "GALAH DR4 (R=28,000)"
    value: "CCD1 0.973-0.986, CCF2 <= +0.29%"
    dim: "All 4 new systems single-lined; quiescent Hα core 0.133-0.253"
  - label: "SkyMapper DR4 u/v locus"
    value: "z_ug = -1.75 to +1.18"
    dim: "vs 175 single control giants (σ_ug=0.0564, σ_vg=0.0468 mag)"
  - label: "Independent verification"
    value: "5468674518174169984 (Pieck 2026)"
    dim: "m2=2.13 M☉; CCD1=0.963, CCF2=+0.35%, z_ug=+0.64 (not in batch_count)"

viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-four-southern-galah-skymapper-dark-companions/skymapper_uv_excess_chart.csv", "x": "z_ug", "y": ["z_vg"], "by": "group"}
    mode: "scatter"
    x_label: "SkyMapper u-band excess z_(u-g) (+ = UV-brighter, sigma)"
    y_label: "SkyMapper v-band excess z_(v-g) (+ = UV-brighter, sigma)"
    series:
      - label: "Single control giants (171 of 175 within +-4.5 sigma)"
        style: points
        points:
          [[-0.03, -0.08], [2.97, 3.15], [0.79, 0.94], [-0.33, -0.3], [-0.74, 0.34], [-2.21, -1.75], [0.68, 0.62], [-2.06, -1.43],
           [0.27, 0.69], [-0.53, -0.02], [0.67, 0.98], [1.88, 1.96], [0.64, 0.09], [-0.18, -0.25], [-0.06, -0.62], [-0.9, -1.2],
           [-1.62, -1.65], [0.81, 0.79], [3.95, 4.4], [-0.37, -0.72], [-0.14, -0.42], [2.77, 2.32], [-1.92, -2.21], [0.35, 0],
           [-0.14, -0.74], [1.62, 1.27], [1.39, 0.85], [0.43, -0.11], [2.82, 3.32], [0.28, 0.18], [0.68, 1.09], [0.98, 1],
           [0.01, 0.16], [-0.5, -0.9], [-0.83, -0.99], [0.11, -0.38], [-0.14, -0.64], [-1.05, -1.59], [-0.45, -1.38], [-0.64, -0.92],
           [-0.68, 0.16], [1.98, 2.06], [-0.71, -0.64], [0.09, 0.32], [-0.96, -0.58], [-0.65, -0.42], [-0.55, -0.37], [-1.13, -0.09],
           [-0.21, -0.25], [-1.34, -0.97], [-1.06, -1.21], [-2.24, -1.99], [-0.35, -0.36], [0.39, 0.28], [0.53, 0.79], [-0.37, -0.64],
           [0.19, -0.09], [-0.33, 0.14], [1.27, 1.36], [1.51, 1.48], [-0.31, -0.08], [0.8, 0.73], [-1.9, -1.54], [0.47, 0.74],
           [0.56, -0.06], [0.22, 0.14], [-0.12, -0.13], [1.51, 1.32], [0.69, 0.62], [0.67, 0.99], [0.65, 0.35], [0.69, 2.08],
           [1.49, 1.44], [1.37, 1.01], [-0.54, -1.24], [-0.48, -1.08], [1.98, 1.85], [-0.32, -1.36], [1.31, 0.3], [-0.14, -0.37],
           [-0.3, -0.65], [-0.08, 0.14], [0.22, 0.25], [-0.83, -0.34], [0.54, 0.38], [0.06, -0.78], [-0.56, -0.96], [-0.08, -0.83],
           [0.34, 0.43], [0.67, 0.42], [-0.34, -0.24], [-0.1, -0.14], [0.45, 0.78], [-0.94, -0.27], [-0.11, -0.23], [-1.84, -1.72],
           [2.25, 2.03], [0.59, 0.34], [0.3, -0.29], [1.05, 0.42], [-0.34, -0.64], [-0.21, -0.43], [0, -0.17], [0.02, 0.38],
           [1.41, 1.14], [-0.55, -0.05], [-2.4, -1.67], [-0.87, -0.46], [-0.08, 0.49], [0.13, 0.16], [0.19, 0.76], [3.7, 4.4],
           [-0.82, -0.35], [0.37, 0.67], [0.53, 0.27], [-0.78, -0.42], [1.24, 1.08], [-1.77, -1.6], [3.37, 3.6], [-2.54, -1.97],
           [1.56, 1.27], [-0.2, -0.14], [3.24, 4.49], [0.41, 0.52], [0.34, 0.67], [-0.21, -0.2], [0.92, 1.06], [-0.47, -0.25],
           [-0.55, -0.35], [0.76, -0.31], [1.72, 1.29], [-0.09, 0.14], [0.82, 0.59], [2.81, 2.63], [-1.52, -1.73], [-1.01, -0.58],
           [0.33, 0.01], [1.67, 2.04], [0, -0.17], [-0.82, -0.75], [-1.19, -0.39], [-0.19, 0.32], [0.5, 0.45], [0.01, 0.37],
           [4.41, 4.06], [-1.2, -1.12], [-0.54, -0.8], [1.08, 0.77], [-1.16, -0.99], [-0.29, -0.17], [0.26, 0.19], [-0.21, -0.98],
           [-0.73, -0.53], [-0.4, -0.05], [1.41, 1.65], [-0.3, -0.74], [0.22, 0.1], [-0.56, 0.05], [-0.22, -0.14], [-0.73, -0.65],
           [-1.13, -3.04], [-1.69, -2.04], [0.54, -0.24], [-1.58, -2.55], [-1.6, -1.52], [1.68, 1.67], [1.27, 1.12], [-0.54, -0.03],
           [-0.1, -0.12], [1.34, 1.1], [1.52, 1.27]]
      - label: "Four new southern dark-companion candidates"
        style: points
        points:
          [[-1.75, -1.57], [0.54, -0.86], [0.33, -0.09], [1.18, 1.08]]
      - label: "Independent verification: 5468674518174169984 (Pieck 2026)"
        style: points
        points:
          [[0.64, 0.86]]
reproduce:
  command: "python3 findings/code/gaia-dr4-four-southern-galah-skymapper-dark-companions/verify_southern_galah_skymapper.py"
  files:
    - path: findings/code/gaia-dr4-four-southern-galah-skymapper-dark-companions/skymapper_uv_excess_chart.csv
      label: The numbers in the chart
    - path: "findings/code/gaia-dr4-four-southern-galah-skymapper-dark-companions/gaia_dr4_clean_orbits_1882_summary.csv"
      label: "All-sky 1,882 clean Gaia DR4 orbits reproducing the 272 zero-dilution pool (119 N / 153 S)"
    - path: "findings/code/gaia-dr4-four-southern-galah-skymapper-dark-companions/galah_dr4_11_zero_dil_matches.csv"
      label: "All 15 GALAH DR4 spectra across the 11 zero-dilution Gaia DR4 matches (11 -> 5 objective filter)"
    - path: "findings/code/gaia-dr4-four-southern-galah-skymapper-dark-companions/skymapper_galah_control_giants.csv"
      label: "175 frozen single GALAH+SkyMapper control giants calibrating the u/v locus"
    - path: "findings/code/gaia-dr4-four-southern-galah-skymapper-dark-companions/skymapper_galah_targets.csv"
      label: "GALAH DR4 atmospheric parameters and SkyMapper DR4 u/v/g/r photometry for all 6 audited systems"
    - path: "findings/code/gaia-dr4-four-southern-galah-skymapper-dark-companions/southern_galah_skymapper_audit.json"
      label: "Complete spectral audit output (CCD1 dilution, CCF2 peak, Halpha core, mass sensitivity)"
    - path: "findings/code/gaia-dr4-four-southern-galah-skymapper-dark-companions/verify_southern_galah_skymapper.py"
      label: "Standalone offline script reproducing every selection count, mass sensitivity, and SkyMapper z-score"
  data_inputs: "ESA Gaia DR4 (nss_two_body_orbit, nss_masses); GALAH DR4 (3.9-m AAT/HERMES public single-fit FITS via Data Central); SkyMapper DR4 (u, v, g, r PSF photometry)"

credit:
  observed_by: "ESA Gaia DR4, GALAH Survey (3.9-m AAT/HERMES), SkyMapper Southern Survey (ANU)"
  measured_by: "ESA Gaia DPAC, GALAH DR4 Team / Data Central, SkyMapper DR4 Team"
  found_by: "Bin Yang (@BinYang-tju) (all-sky zero-dilution Gaia DR4 + GALAH DR4 R=28,000 & SkyMapper DR4 u/v audit)"

data:
  survey: "ESA Gaia DR4 + GALAH DR4 (3.9-m AAT/HERMES) + SkyMapper DR4"
  release: "Gaia DR4 (Dec 2026), GALAH DR4 (2024), SkyMapper DR4 (2024)"
  usage_rules: "100% public archival catalogs, photometry, and Data Central GALAH DR4 FITS spectra; no proprietary data"

known_check:
  date: "2027-01-01"
  sources:
    - "Gaia DR4 bh_two_body_orbit"
    - "SIMBAD, OpenAlex, arXiv, and Zenodo (multi-alias: Gaia DR4 ID, TIC, TYC)"
    - "Skydex llms.txt (checked by Gaia DR4 ID, TIC, and TYC name: 0 hits)"
  result: "0/4 new candidates in Gaia DR4 bh_two_body_orbit or Skydex. Three (5286476512216959232, 6362128458495488512, 5478052665165275776) have zero prior dark-companion or binary literature hits; 4677064873898524800 (TYC 8880-00532-1) appeared in Beck et al. (2024) as a solar-like oscillating giant but is newly identified as a zero-dilution dark-companion candidate here. A fifth system passing our identical filter, Gaia DR4 5468674518174169984 (m2 = 2.13 Msun), was independently posted by Pieck (Dec 2026, Zenodo) and is explicitly separated here as an independent high-resolution GALAH DR4 + SkyMapper DR4 verification (excluded from batch_count)."

reported_to: "not yet"
---

## Plain-language summary
Extending our all-sky Gaia DR4 zero-dilution dark-companion search into the Southern Hemisphere using 100% public high-resolution spectra from the 3.9-m Anglo-Australian Telescope (GALAH DR4, $R=28{,}000$) and near-UV photometry from SkyMapper DR4 ($u$ at 350 nm and $v$ at 384 nm), we identify **four previously unreported southern giant binaries** hosting unseen $1.41\text{--}1.55\,M_\odot$ companions. All four show zero astrometric photocenter dilution, single-lined high-resolution optical spectra matching single-star models to $\ge 97.3\%$ line depth with no secondary cross-correlation peaks, quiescent H$\alpha$ absorption cores, normal barium abundances, and zero near-UV excess relative to 175 matched single SkyMapper control giants. The exact same public pipeline independently verifies the $2.13\,M_\odot$ candidate `Gaia DR4 5468674518174169984` (Pieck 2026) and recovers `Gaia BH2` as a positive control.

## Introduction
Most Gaia DR4 astrometric+RV giant binaries with companion masses $m_2 \gtrsim 1.4\,M_\odot$ are contaminated by luminous main-sequence stars or hierarchical inner binaries. Applying an astrometric-versus-RV photocenter zero-dilution cut (`fluxratio <= 0.03`, `fluxratio_upper <= 0.08`, `m2_lower >= 1.35 Msun`) to 1,882 clean Gaia DR4 orbits yields 272 zero-dilution systems split nearly evenly across the sky: **119 northern ($\delta \ge 0^\circ$) and 153 southern ($\delta < 0^\circ$)** (136/136 at $\delta = -10^\circ$). Whereas northern targets can be audited with LAMOST and GALEX, southern systems at $\delta < -25^\circ$ benefit from a complementary, 100% public high-resolution resource: **GALAH DR4** ($R=28{,}000$ across four HERMES arms on the 3.9-m AAT) paired with **SkyMapper DR4** short-wavelength $u$ (350 nm) and $v$ (384 nm) photometry, which directly probes blue continuum light from hidden A/F/G-dwarf companions.

## Methods
1. **Objective GALAH DR4 selection (`272 -> 11 -> 5`)**: Cross-matching the 272 zero-dilution Gaia DR4 orbits against the public GALAH DR4 main catalog yields **11 unique orbits (15 spectra)**, all at $\delta < 0^\circ$ and all independently flagged single-lined (`rv_comp_nr = 1`) by GALAH DR4. Applying an objective evolved-primary and orbit-coverage cut ($2.5 \le \overline{\log g} \le 3.5$ and $P \le 1{,}500$\,d) selects **5 systems** (4 newly vetted dark-companion candidates plus 1 independent verification target, `5468674518174169984`), excluding 5 luminous upper-RGB/AGB giants ($\log g = 0.62\text{--}2.26$, where a faint inner binary has very low flux contrast) and 1 short-period dwarf (`6475655404885617920`, $\log g=4.47, P=46.1$\,d). `Gaia BH2` (`5870569352746779008`, `fluxratio_upper = 0.084` in the 1,882 catalog) is carried alongside as a positive control.
2. **Public 3.9-m AAT/HERMES ($R=28{,}000$) single-fit spectral audit**: Using public Data Central GALAH DR4 `single_fit_spectrum.fits` products, we measure (i) blue-arm CCD1 (471–490 nm) observed-to-model metal-line depth ratio (`obs/mod`; veiling by a luminous companion depresses this below unity), (ii) the maximum secondary cross-correlation peak (`CCF_2`) over $|\Delta v| \in [25, 250]\,\mathrm{km\,s^{-1}}$ in the primary-subtracted residual spectrum, (iii) quiescent H$\alpha$ core depth (checking for chromospheric or mass-transfer emission), (iv) GALAH DR4 `[Ba/Fe]` (testing for AGB $s$-process pollution typical of massive white-dwarf progenitors), and (v) radial-velocity consistency $\Delta\mathrm{RV} = \mathrm{RV}_{\mathrm{GALAH}} - \mathrm{RV}_{\mathrm{Gaia}}(t)$ with the Gaia DR4 Keplerian orbit.
3. **Empirical SkyMapper DR4 $u/v$ single-giant control locus ($N = 175$)**: We fit an empirical multi-linear regression for $(u-g)$ and $(v-g)$ as a function of $(T_{\mathrm{eff}}, T_{\mathrm{eff}}^2, \log g, [\mathrm{Fe/H}], E(B-V), T_{\mathrm{eff}}[\mathrm{Fe/H}])$ across **175 frozen GALAH+SkyMapper single control giants** ($\sigma_{u-g} = 0.0564$\,mag, $\sigma_{v-g} = 0.0468$\,mag, robust MAD scatter). Positive $z_{u-g} = [(u-g)_{\mathrm{pred}} - (u-g)_{\mathrm{obs}}]/\sigma_{u-g}$ denotes UV excess; all 5 low-extinction ($E(B-V)\le 0.14$) targets are evaluated against both the global locus and their $N=22\text{--}63$ local parameter twins.
4. **Mass sensitivity**: Because giant primary masses carry evolutionary uncertainty, we compute exact Keplerian companion masses $m_2$ for three primary-mass anchors: Gaia DR4 $M_1$, GALAH DR4 `mass_galah`, and an extreme stripped-giant floor $M_1 = 0.8\,M_\odot$.

## Results
All four newly vetted southern candidates exhibit negligible photocenter dilution (`fluxratio` from `-0.014` to `+0.029`, upper limits `0.011–0.038`), blue-arm GALAH DR4 CCD1 line depths of **`0.973–0.986`** (indistinguishable from single-star models and matching `Gaia BH2` at `0.977`), residual secondary CCF peaks of **`-0.05%` to `+0.29%`** (below `Gaia BH2`'s `+0.87%`), deep quiescent H$\alpha$ absorption cores (`0.133–0.253`), solar barium (`[Ba/Fe] = -0.07` to `+0.01`), sub-$\mathrm{km\,s^{-1}}$ RV agreement with Gaia DR4 (`+0.01` to `+0.97 km/s`), and SkyMapper DR4 near-UV residuals strictly inside the single-giant locus (**$z_{u-g} = -1.75$ to $+1.18$, $z_{v-g} = -1.57$ to $+1.08$**).

| Gaia DR4 ID | Alias | Dec / $G$ | $P$ (d) / $e$ | $m_2$ (G4 / GAL / $0.8$) [$M_\odot$] | `fluxratio` [up] | CCD1 | CCF$_2$ | H$\alpha$ | SkyMapper $z_{u-g}$ / $z_{v-g}$ ($N_{\rm tw}$) | Role |
|---|---|---|---|---|---|---|---|---|---|---|
| `5286476512216959232` | `TIC 167525114` | $-63.4^\circ$ / 12.71 | 1217.7 / 0.339 | **1.55** / 1.42 / 1.19 | `-0.014` [`0.011`] | `0.977` | `+0.15%` | `0.215` | **`-1.75` / `-1.57`** (37) | **New** |
| `6362128458495488512` | `TIC 401623248` | $-78.3^\circ$ / 12.34 | 1217.9 / 0.202 | **1.51** / 1.61 / 1.38 | `+0.023` [`0.035`] | `0.980` | `+0.29%` | `0.253` | **`+0.54` / `-0.86`** (43) | **New** |
| `4677064873898524800` | `TYC 8880-00532-1` | $-62.8^\circ$ / 10.65 | 848.6 / 0.542 | **1.50** / 1.43 / 1.18 | `+0.029` [`0.038`] | `0.986` | `-0.05%` | `0.200` | **`+0.33` / `-0.09`** (22) | **New** |
| `5478052665165275776` | `TIC 150247346` | $-62.3^\circ$ / 11.93 | 497.2 / 0.254 | **1.41** / 1.34 / 1.11 | `+0.019` [`0.031`] | `0.973` | `+0.25%` | `0.133` | **`+1.18` / `+1.08`** (32) | **New (3 ep)** |
| `5468674518174169984` | `TIC 193159062` | $-27.5^\circ$ / 12.53 | 1133.7 / 0.024 | **2.13** / 2.27 / 1.69 | `+0.027` [`0.048`] | `0.963` | `+0.35%` | `0.154` | **`+0.64` / `+0.86`** (63) | Indep. (Pieck+26) |
| `5870569352746779008` | `Gaia BH2` | $-59.2^\circ$ / 12.30 | 1276.5 / 0.545 | **8.97** / 9.21 / 8.72 | `+0.022` [`0.084`] | `0.977` | `+0.87%` | `0.192` | N/A ($E(B-V)=1.70$) | Control |

## Discussion
For every one of the five audited southern systems, a single main-sequence companion at $m_2$ would contribute $f_{\rm 1MS} = 15.6\%\text{--}60.6\%$ of the primary's optical light, which is decisively ruled out by Gaia DR4 photocenter `fluxratio`, GALAH DR4 CCD1 line depths (`0.963–0.986`), and SkyMapper DR4 $u/v$ colors. For the independent verification target `5468674518174169984` ($m_2 = 2.13\,M_\odot$, Pieck 2026), even an equal-mass $1.07+1.07\,M_\odot$ G0V+G0V inner binary ($f_{\rm 2MS}\approx 5.2\%$) would induce a $+3.7\text{--}4.5\sigma$ SkyMapper $u/v$ excess that is absent (`z_ug = +0.64, z_vg = +0.86`). For the four new $1.41\text{--}1.55\,M_\odot$ candidates, equal-mass K-dwarf inner binaries ($0.7\text{--}0.78+0.7\text{--}0.78\,M_\odot$, $f_{\rm 2MS}=1.2\%\text{--}3.3\%$) or massive double white dwarfs remain the primary non-compact alternatives, and `5478052665165275776` ($m_2 = 1.41/1.34/1.11\,M_\odot$) sits on the ultra-massive white-dwarf / neutron-star boundary. Bright subgiant **`TYC 8880-00532-1` (`4677064873898524800`, $G=10.65$, $e=0.542$)** and 3-epoch system **`5478052665165275776` ($P=497.2$\,d)** are high-priority southern targets for multi-epoch high-resolution blue/near-IR spectroscopy and X-ray/radio follow-up.

## Acknowledgements
This finding makes use of public data from the European Space Agency (ESA) mission *Gaia* (https://www.cosmos.esa.int/gaia), processed by the *Gaia* Data Processing and Analysis Consortium (DPAC). This work also uses public data from the GALAH Survey (DR4), based on data acquired through the Australian Astronomical Observatory (3.9-m Anglo-Australian Telescope / HERMES spectrograph) and hosted by Astronomy Data and Computing Services (ADACS) / Data Central (https://datacentral.org.au), and public photometry from the SkyMapper Southern Survey (DR4), operated by the Australian National University and hosted at the National Computational Infrastructure (NCI).
