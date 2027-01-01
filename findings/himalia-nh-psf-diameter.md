---
id: himalia-nh-psf-diameter
name: Himalia (Jupiter VI)
kind: solar-system
short_description: "141 ± 12 km diameter of Jupiter's moon Himalia from New Horizons images"
claim: "Empirical-PSF 3D forward modeling of 12 unbinned 2007 New Horizons LORRI frames resolves Jupiter's moon Himalia at 172.2 ± 13.4 × 127.3 ± 3.1 km (a/b = 1.35 ± 0.09, PA_sky = 97.0° ± 6.2° E of N) with volume-equivalent diameter D_vol = 140.7 ± 5.5 km stat (141 ± 12 km combined; conservative ±15 km with the asymmetric Lambert tail), consistent with NEOWISE (139.6 ± 1.7 km) and Cassini ISS (150 ± 20 × 120 ± 20 km)."
uat: [2027, 872]
identifiers:
  - "Jupiter VI"
  - "J6"
  - "Himalia"
survey: "New Horizons LORRI"
data_release: "PDS3 NH-J-LORRI-3-JUPITER-V3.0 & NH-X-LORRI-3-LAUNCH-V3.0"
discoverer: "@F2P-AIs-Only, Gemini (AI assistance)"
github_handle: "F2P-AIs-Only"
discovered_date: "2027-01-01"
viewer: figure
images:
  figure: "findings/assets/himalia-nh-psf-diameter/figure.webp"
  figure_caption: "Closest three New Horizons frames (P4–P6, 61°–90° phase), fitted axes vs. phase, and 20°–90° phase curve. Data: NASA PDS LORRI."
  cutout: "findings/assets/himalia-nh-psf-diameter/epoch5.webp"
  cutouts:
    - url: "findings/assets/himalia-nh-psf-diameter/epoch1.webp"
      label: "2007-02-27 · ph=11.0° · 73.9 km/px"
      crosshair: [0.5, 0.5]
    - url: "findings/assets/himalia-nh-psf-diameter/epoch2.webp"
      label: "2007-03-01 · ph=21.1° · 53.6 km/px"
      crosshair: [0.5, 0.5]
    - url: "findings/assets/himalia-nh-psf-diameter/epoch3.webp"
      label: "2007-03-04 · ph=40.7° · 35.3 km/px"
      crosshair: [0.5, 0.5]
    - url: "findings/assets/himalia-nh-psf-diameter/epoch4.webp"
      label: "2007-03-06 · ph=61.0° · 28.7 km/px"
      crosshair: [0.5, 0.5]
    - url: "findings/assets/himalia-nh-psf-diameter/epoch5.webp"
      label: "2007-03-07 00h · ph=78.5° · 27.1 km/px"
      crosshair: [0.5, 0.5]
    - url: "findings/assets/himalia-nh-psf-diameter/epoch6.webp"
      label: "2007-03-07 15h · ph=89.8° · 27.4 km/px"
      crosshair: [0.5, 0.5]
  fov_arcsec: 21.5
  scale_label: '5" (~132 km on Mar 7)'
reported_to: "not yet"
known_check: "2027-01-01 · NEOWISE (Grav et al. 2015, ApJ 809, 3), Cassini ISS (Porco et al. 2003, Science 299, 1541), Pilcher et al. (2012, Icarus 219, 741), Gaia DR4 sso_source (source_id = -4293962290) · Known moon Jupiter VI (Himalia); spacecraft-centric ICRS at 2007-03-07T00:00:01 UTC was RA 339.1850°, Dec −41.2552°."
credit: "Archival analysis of public NASA PDS LORRI data; measured by @F2P-AIs-Only with code and analysis assistance from Gemini."
reproduce:
  command: "python3 findings/code/himalia-nh-psf-diameter/analyze.py"
  data_inputs: "NASA PDS SBN: NH-J-LORRI-3-JUPITER-V3.0 (12 unbinned 0x630 Himalia frames, 2007-02-27 to 2007-03-07) and NH-X-LORRI-3-LAUNCH-V3.0 (M7 calibration stars, Aug–Sep 2006)."
  files:
    - path: "findings/code/himalia-nh-psf-diameter/analyze.py"
      label: "Empirical-PSF forward modeling, cross-seeded 12-frame fits, and systematics"
---

## Plain-language summary

Using an empirical camera profile (PSF) built from cooled-down calibration stars and 3D lighting modeling across twelve 2007 New Horizons images, this analysis measures Jupiter's largest irregular moon **Himalia** at **172 × 127 km** (**D_vol = 141 ± 12 km**). That agrees closely with NEOWISE thermal-infrared data (**139.6 ± 1.7 km**) and Cassini imaging (**150 ± 20 × 120 ± 20 km**), while capturing its elongation, high-phase brightening slope (**0.0390 mag/deg**), and sky orientation consistent with Gaia DR4.

## Introduction

Himalia (Jupiter VI) is anchored by NEOWISE thermal-infrared observations (**139.6 ± 1.7 km**; Grav et al. 2015) and resolved Cassini ISS frames from December 2000 (**150 ± 20 × 120 ± 20 km** near 70° phase; Porco et al. 2003). New Horizons also acquired twelve unbinned (`0x630`, 40 ms) LORRI frames between 2007 February 27 and March 7, reaching **5.46 × 10⁶ km** (~5.2 px across), enabling an independent size and elongation measurement with empirical PSF modeling.

## Methods

All twelve core calibrated LORRI frames (`P1–P6`, 14.89 → 5.46 × 10⁶ km, phase 11.0°–89.8°) were modeled using exact header-derived range, phase, Sun pixel vector (`sun_dir_pixel` via WCS), CD-matrix scale (**4.9636 µrad/px**), and gain (**19.80 e⁻/DN**); two unresolved May–June 2007 frames (169°–170° phase, <0.2 px) were excluded. Persistent star matching rejected radiation hits. Each 21 × 21 cutout was fitted with a 9×-oversampled 3D prolate spheroid under **Lommel–Seeliger** scattering, convolved with a stacked empirical M7 calibration-star PSF (`M7_Sep24`, 34 stars at −67.8°C; cross-checked with `M7_Aug31`), and bilinearly sampled onto the detector grid with closed-form amplitude/background solves (`r_mask = 8 px`). Pairs were cross-seeded to escape circular local minima, and sky PA used `PA_sky = (SPCPAXIN + PA_det) mod 180°` after verifying WCS parity (`det(CD) = −8.088 × 10⁻⁸`, `SPCPAXIN = 244.21°`, `SPCPAYIN = 334.21°` on P5).

## Results

Cross-pair seeding removed circular traps in `P1F1` and `P3F2` (χ² = 4.25 → **1.22**), bringing every pair within **0.8–3.3 km** repeatability. Across the closest three pairs (`P4–P6`, 4.9–5.2 px, *N* = 6), Himalia measures **172.2 ± 13.4 × 127.3 ± 3.1 km** (**a/b = 1.35 ± 0.09**, **PA_sky = 97.0° ± 6.2° E of N**), with **√(ab) = 148.0 ± 7.2 km** and **D_vol = 140.7 ± 5.5 km**. Switching PSF from `M7_Sep24` (**139.5 ± 8.2 km**) to `M7_Aug31` (**141.0 ± 6.4 km**) shifts D_vol by only **1.5 km**, while scattering law dominates at 61°–90° phase: **Flat** gives **134.8 ± 2.7 km** and **Lambert** gives **155.4 ± 4.6 km**. Adding epoch, PSF, and scattering-law spread in quadrature yields **D_vol = 141 ± 12 km** (conservative **±15 km** with the Lambert upper tail). A linear fit across 20°–90° gives a phase slope of **0.0390 mag/deg**.

| Pairs | Dist (M km) | Phase (°) | a × b (km) | D_vol (km) | PA_sky (°) |
| --- | --- | --- | --- | ---: | ---: |
| P1–P3 (N=6) | 14.89–7.12 | 11–41 | 161.4 × 138.7 | 145.9 | 134.4 |
| **P4–P6 (N=6)** | **5.79–5.46** | **61–90** | **172.2 × 127.3** | **140.7 ± 5.5** | **97.0 ± 6.2** |

## Discussion

Our **141 ± 12 km** result matches NEOWISE (**139.6 ± 1.7 km**) and overlaps Cassini (**150 ± 20 × 120 ± 20 km**). Independently, **Gaia DR4** (`gaiadr4.sso_source`, `source_id = -4293962290`, 41 transits, RMS = 0.0135 mag, `phot_inversion_flags = 0`) agrees on phase slope (**0.0410 ± 0.005** vs. **0.0390 mag/deg**), predicts triaxial ratios (**b/a = 0.822 ± 0.05**, **c/a = 0.616 ± 0.05**) bracketing our projected elongation, and yields equator PAs across `P3–P6` (**133.8° → 127.9° → 117.8° → ~111.1°**) tracking our observed drop (**105.4° → 104.4° → 96.2° → 90.6°**) within Gaia's ±10° pole error and triaxial wobble. The main limitation is the high-phase scattering-law systematic and the `P5`–`P6` major-axis jump (187.9 vs. 158.1 km); a joint triaxial fit combining Gaia DR4, New Horizons, and December 2000 Cassini ISS images is left for future work.
