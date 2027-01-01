---
id: gaia-dr4-1820159654887120256-lamost-dr12-dark-companion
name: "Gaia DR4 1820159654887120256 (LAMOST J200054.05+162622.9)"
short_description: "Circular 1,094 d Gaia DR4 AstroSpectroSB1 K4 giant with a 2.07 Msun dark companion vetted via LAMOST DR12 LRS"
claim: "Gaia DR4 1820159654887120256 (G=12.06, b=-7.22 deg) is upgraded from a DR3 SB1 to a 94.2-sigma 3D AstroSpectroSB1 orbit (P=1,093.8 d, e=0.016, i=103.5 deg, fluxratio=+0.0037 <0.030, m2=2.07 [1.96-2.18] Msun; >=1.39 Msun even at M1=0.8 Msun). Public LAMOST DR12 LRS (obsid=1046711178, SNR_g=137) vs 12 twin giants shows zero dilution (Ca II K 0.771 vs 0.760+/-0.015), excluding a 2.07 Msun A2V companion at +17.3 sigma; hi-res follow-up is needed for inner binaries."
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
  ra_deg: 300.225205
  dec_deg: 16.439673

identifiers:
  - "Gaia DR4 1820159654887120256"
  - "LAMOST J200054.05+162622.9"

summary_rows:
  - label: "Gaia DR4 3D orbit (94.2σ)"
    value: "P = 1,093.8 d, e = 0.016"
    dim: "AstroSpectroSB1 (i=103.5°, K1=16.56 km/s, gof=-0.55)"
  - label: "Companion mass m2"
    value: "2.07 [1.96-2.18] M☉"
    dim: "f(M)=0.5148 M☉; remains 1.39 M☉ even at M1=0.8 M☉"
  - label: "Photocenter fluxratio"
    value: "+0.0037 (< 0.0300)"
    dim: "NON_VARIABLE; single A2V MS predicts f2/f1(G) = 0.119"
  - label: "LAMOST DR12 Ca II K audit"
    value: "0.771 vs 0.760 ± 0.015"
    dim: "obsid 1046711178 (SNR_g=137) vs 12 twins; A2V ruled out at +17.3σ"
  - label: "Remaining caveat"
    value: "2 x 1.04 M☉ G-dwarf pair"
    dim: "Only 1.7% G-band / 4% Ca II K flux (+1.4σ); needs hi-res follow-up"

viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/lamost_dr12_line_depths_chart.csv", "x": "cak_depth_pct", "y": ["gband_depth_pct"], "by": "group"}
    mode: "scatter"
    x_label: "Ca II K (3933 A) absorption depth (%)"
    y_label: "CH G-band (4305 A) absorption depth (%)"
    series:
      - label: "12 matched single LAMOST DR12 twin giants"
        style: points
        points:
          [[74.28, 33.76], [77.75, 34.51], [76.87, 31.67], [79.83, 34.03], [69.6, 30.21], [75.85, 30.38], [76.62, 32.94], [76.09, 29.98],
           [77.09, 33.19], [75.33, 33.71], [74.75, 29.75], [75.06, 30.94]]
      - label: "Gaia DR4 1820159654887120256 (LAMOST DR12 obsid 1046711178)"
        style: points
        points:
          [[77.07, 32.49]]
      - label: "Predicted single 2.07 Msun A2V companion (excluded +17.3 sigma)"
        style: points
        points:
          [[51, 23.5]]
      - label: "Predicted 2 x 1.04 Msun G-dwarf inner binary (+1.4 sigma, allowed)"
        style: points
        points:
          [[75, 31.8]]
reproduce:
  command: "python3 findings/code/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/verify_1820159654887120256_lamost_dr12.py"
  files:
    - path: findings/code/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/lamost_dr12_line_depths_chart.csv
      label: The numbers in the chart
    - path: "findings/code/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/target_and_orbit.csv"
      label: "Gaia DR4 AstroSpectroSB1 orbit, mass parameters, and LAMOST DR12 obsid 1046711178 line depths"
    - path: "findings/code/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/lamost_dr12_12twins_metrics.csv"
      label: "Public LAMOST DR12 obsids, stellar parameters, and measured line depths for all 12 matched single twin giants"
    - path: "findings/code/gaia-dr4-1820159654887120256-lamost-dr12-dark-companion/verify_1820159654887120256_lamost_dr12.py"
      label: "Standalone script reproducing f(M), m2(M1) sensitivity, 12-twin comparison, and +17.3 sigma A2V exclusion"
  data_inputs: "ESA Gaia DR4 (nss_two_body_orbit, nss_masses); Guoshoujing Telescope (LAMOST) DR12 v2.0 public LRS archive (obsid 1046711178 and 12 public twin obsids; CSTR: 31118.02.LAMOST)"

credit:
  observed_by: "ESA Gaia DR4, Guoshoujing Telescope (LAMOST, NAOC/CAS)"
  measured_by: "ESA Gaia DPAC, LAMOST DR12 v2.0 Data Processing Pipeline"
  found_by: "Bin Yang (@BinYang-tju) (zero-dilution Gaia DR4 + public LAMOST DR12 twin-giant blue-optical audit)"

data:
  survey: "ESA Gaia DR4 + LAMOST DR12 v2.0 LRS"
  release: "Gaia DR4 (Dec 2026), LAMOST DR12 v2.0 public release (CSTR: 31118.02.LAMOST)"
  usage_rules: "100% public archival catalog and public LAMOST DR12 v2.0 derived line-depth measurements; no proprietary data"

known_check:
  date: "2027-01-01"
  sources:
    - "Gaia DR4 bh_two_body_orbit"
    - "Gaia DR3 nss_two_body_orbit (previously SB1 only at P=1,088.1 d; upgraded to 3D AstroSpectroSB1 in DR4)"
    - "OpenAlex, arXiv, and Skydex llms.txt (checked by Gaia DR4 ID and LAMOST designation: 0 hits)"
  result: "Not in Gaia DR4 bh_two_body_orbit or Skydex. Previously listed in Gaia DR3 as a single-lined spectroscopic binary (SB1, P=1,088.1 d) without an astrometric inclination or photocenter fluxratio; Gaia DR4 newly resolves the full 3D AstroSpectroSB1 orbit (i=103.46 deg, fluxratio=+0.0037) and companion mass (2.07 Msun), and we present the first public LAMOST DR12 blue-optical spectroscopic audit."

reported_to: "not yet"
---

## Plain-language summary
`Gaia DR4 1820159654887120256` (`LAMOST J200054.05+162622.9`) is a bright ($G=12.06$) K4 red giant in a nearly circular 1,093.8-day orbit around an unseen **$2.07\,M_\odot$** companion—right on the heavy neutron-star / lower mass-gap boundary. Gaia DR4 newly resolves its 3D orbit at $94.2\sigma$ with near-zero astrometric photocenter dilution (`fluxratio = +0.0037`, upper limit `0.0300`), and its public LAMOST DR12 v2.0 optical spectrum matches 12 single twin giants across every blue-optical absorption feature, excluding a single $2.07\,M_\odot$ A2V star at **$+17.3\sigma$** in Ca II K.

## Introduction
Low-latitude giant binaries ($|b|<10^\circ$) cannot be vetted with GALEX UV photometry due to Galactic dust extinction ($E(B-V)\approx 0.17$), leaving blue-optical spectroscopy (3800–4500 Å, especially the Ca II K 3933 Å resonance line and CH G-band 4305 Å) as the most powerful public test for hidden hot main-sequence companions. From our all-sky Gaia DR4 zero-dilution giant sample (`fluxratio <= 0.03`, `fluxratio_upper <= 0.08`, `m2_lower >= 1.35 Msun`), `Gaia DR4 1820159654887120256` stands out for combining a high companion mass ($m_2 = 2.07\,[1.96\text{--}2.18]\,M_\odot$), an almost circular long-period orbit ($P=1{,}093.8$\,d, $e=0.0157$), and a high-S/N public LAMOST DR12 v2.0 low-resolution spectrum (`obsid = 1046711178`, $\mathrm{SNR}_g = 136.6$, $\mathrm{SNR}_r = 305.3$).

## Methods
1. **Gaia DR4 3D orbit & primary-mass sensitivity**: Using the Gaia DR4 `AstroSpectroSB1` solution ($P=1{,}093.81\pm 3.20$\,d, $e=0.0157\pm 0.0122$, $i=103.46\pm 0.64^\circ$, $v_0=-34.01\pm 0.14\,\mathrm{km\,s^{-1}}$, $K_1=16.56\pm 0.44\,\mathrm{km\,s^{-1}}$, 28 good Gaia RVS epochs, `significance = 94.2`, `gof = -0.55`, `NON_VARIABLE`), we verify the exact spectroscopic mass function $f(M) = 0.5148\,M_\odot$ and solve $m_2(M_1)$ across primary masses from Gaia DR4's nominal $M_1 = 1.91\,M_\odot$ down to a stripped-giant floor of $M_1 = 0.80\,M_\odot$.
2. **Public LAMOST DR12 v2.0 12-twin empirical comparison**: We select 12 single LAMOST DR12 v2.0 LRS control giants matched closely to the target's LAMOST parameters ($T_{\mathrm{eff}}=4{,}248$\,K, $\log g=2.293$, $[\mathrm{Fe/H}]=+0.168$; twins span $T_{\mathrm{eff}}=4{,}186\text{--}4{,}323$\,K, $\log g=2.12\text{--}2.50$, $[\mathrm{Fe/H}]=+0.03\text{--}+0.29$, $\mathrm{SNR}_g=145\text{--}377$). Both the target and all 12 twins are shifted to rest frame and measured identically across 8 optical indices (`Ca II K`, `Ca II K core`, `CH G-band`, `Hδ`, `Hγ`, `Hβ`, `Mg b`, and `Hα`).
3. **Planck continuum dilution test**: From the Gaia DR4 parallax ($\varpi = 0.3819\pm 0.0086$\,mas, $d\approx 2.62$\,kpc) and $E(B-V)=0.169$, the primary K4 giant has $M_G=-0.50$, $L_1\approx 172\,L_\odot$, and $R_1\approx 24.2\,R_\odot$. Using Pecaut & Mamajek (2013) main-sequence parameters, we compute the exact companion-to-primary flux ratios $f_2/f_1$ at Gaia $G$ (6200 Å), Ca II K (3933 Å), and CH G-band (4305 Å) for both a single $2.07\,M_\odot$ A2V star ($T_2=9{,}206$\,K, $L_2=21.9\,L_\odot$) and an equal-mass $2\times 1.04\,M_\odot$ G-dwarf inner binary ($T_h=5{,}885$\,K, $L_{\rm tot}=2.4\,L_\odot$).

## Results
- **Companion mass stays above the Chandrasekhar limit across primary-mass assumptions**: From $f(M)=0.5148\,M_\odot$ and $\sin i = 0.9725$, $m_2 = \mathbf{2.07\,M_\odot}$ at Gaia DR4 $M_1=1.91\,M_\odot$, $1.84\,M_\odot$ at $M_1=1.50\,M_\odot$, $1.66\,M_\odot$ at $M_1=1.20\,M_\odot$, $1.53\,M_\odot$ at $M_1=1.00\,M_\odot$, and still **$1.39\,M_\odot$** even at an extreme stripped-giant floor $M_1=0.80\,M_\odot$.
- **Zero blue-optical dilution in LAMOST DR12**: Across all 8 measured indices, `obsid = 1046711178` (`2022-10-19`, MJD `59871`) is completely consistent with the 12 matched single K4 twins (`depth_CaK = 0.7707` vs median `0.7597 ± 0.0150`, $+0.73\sigma$ MAD / $+0.53\sigma$ mean-std; `CaK_core = 0.8508` vs `0.8589 ± 0.0139`; `depth_Gband = 0.3249` vs `0.3231 ± 0.0236`; `depth_Halpha = 0.1095` vs `0.1029 ± 0.0112`, zero emission).
- **Decisive exclusion of a single A2V companion**: A single $2.07\,M_\odot$ A2V companion would contribute $f_2/f_1(G) = 11.9\%$ (violating Gaia DR4 `fluxratio_upper = 0.0300` by $4\times$), $f_2/f_1(3933\,\text{\AA}) = 61\%$, and $f_2/f_1(4305\,\text{\AA}) = 41\%$, dragging `depth_CaK` down to `0.510` and `depth_Gband` down to `0.235`. Our LAMOST DR12 observation rules out a single $2.07\,M_\odot$ MS star at **$+17.3\sigma$** in Ca II K ($+14.2\sigma$ at $m_{2,\mathrm{lower}}=1.96\,M_\odot$) and **$+3.8\sigma$** in the CH G-band.
- **Single-epoch LRS RV check**: The single LAMOST DR12 LRS radial velocity on MJD 59871 is $-29.64\,\mathrm{km\,s^{-1}}$ versus the Gaia DR4 Keplerian prediction of $-19.82\,\mathrm{km\,s^{-1}}$ ($\Delta v = -9.8\,\mathrm{km\,s^{-1}}$, within $\sim 1.6\sigma$ of typical LAMOST LRS $\sim 6\,\mathrm{km\,s^{-1}}$ single-epoch RV precision and zero-point offset).

| Diagnostic | `1820159654887120256` | 12 LAMOST DR12 Twins (Med ± MAD) | Single $2.07\,M_\odot$ A2V Pred. | $2\times 1.04\,M_\odot$ Inner Binary Pred. |
|---|---|---|---|---|
| Gaia $G$ `fluxratio` | **`+0.0037`** (`< 0.0300`) | 0 (single) | `0.119` (**excluded**) | `0.017` (allowed) |
| Ca II K depth (3933 Å) | **`0.7707`** ($+0.73\sigma$) | `0.7597 ± 0.0150` | `0.510` (**excluded, $+17.3\sigma$**) | `0.750` ($+1.4\sigma$, allowed) |
| CH G-band depth (4305 Å) | **`0.3249`** ($+0.08\sigma$) | `0.3231 ± 0.0236` | `0.235` (**excluded, $+3.8\sigma$**) | `0.318` ($+0.3\sigma$, allowed) |
| H$\alpha$ absorption depth | **`0.1095`** ($+0.59\sigma$) | `0.1029 ± 0.0112` | Filled / veiled | Minimal |

## Discussion
While Gaia DR4 photocenter zero-dilution and LAMOST DR12 blue-optical spectroscopy decisively eliminate a single $2.07\,M_\odot$ main-sequence star, we emphasize an important physical caveat: because the K4 primary is intrinsically luminous ($L_1 \approx 172\,L_\odot$), a close equal-mass inner binary of two $1.04\,M_\odot$ G-dwarfs ($L_{\rm tot} \approx 2.4\,L_\odot$) contributes only $1.7\%$ of the $G$-band light and $4\%$ at 3933 Å—inducing only a $1.4\sigma$ Ca II K dilution and $0.3\sigma$ G-band dilution that **cannot** be excluded by single-epoch LAMOST DR12 LRS alone. Similarly, a massive double white dwarf cannot be excluded optically. Nonetheless, `Gaia DR4 1820159654887120256` is an unusually clean, nearly circular ($e=0.016$), $2.07\,M_\odot$ dark-companion candidate accessible from northern observatories ($\text{Dec}=+16.4^\circ$, $G=12.06$), warranting multi-epoch high-resolution optical/near-IR spectroscopy (to test for faint G-dwarf SB2/SB3 lines and verify the Keplerian RV curve at sub-$\mathrm{km\,s^{-1}}$ precision) as well as radio/X-ray follow-up.

## Acknowledgements
Guoshoujing Telescope (the Large Sky Area Multi-Object Fiber Spectroscopic Telescope, LAMOST) is a National Major Scientific Project built by the Chinese Academy of Sciences. Funding for the project has been provided by the National Development and Reform Commission. LAMOST is operated and managed by the National Astronomical Observatories, Chinese Academy of Sciences. This finding makes use of public LAMOST DR12 v2.0 low-resolution spectroscopic data (`CSTR: 31118.02.LAMOST`). This finding also makes use of public data from the European Space Agency (ESA) mission *Gaia* (https://www.cosmos.esa.int/gaia), processed by the *Gaia* Data Processing and Analysis Consortium (DPAC).
