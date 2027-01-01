---
id: gaia-dr4-outer-belt-basalt-candidates
name: 3 outer-belt asteroids with basalt-like Gaia spectra
batch_count: 3
short_description: Three far asteroids look like cooled lava to Gaia, while many similar signals in the new data are false.
claim: Asteroids 48807 Takahata, 18850 and 99081 are candidates for basaltic (V-type) bodies beyond 2.82 au, with a 0.9 micron
  dip in both Gaia DR4 and DR3. Outside the inner belt, about half of such strong DR4 dips are absent from the DR3 spectra.
claim_type: candidate detection
status: candidate
kind: asteroid
uat:
- Asteroids
- Main belt asteroids
- Spectroscopy
moving: true
discoverer: KammaKamma (@KammaKamma)
discovered_date: '2026-12-31'
identifiers:
- (48807) Takahata
- (18850) 1999 RO81
- (99081) 2001 FR21
summary_rows:
- label: new candidates
  value: '3'
  dim: a = 2.98, 3.11 and 3.09 au
- label: dip confirmed, inner belt
  value: 94%
  dim: 2,179 of 2,308 asteroids
- label: dip confirmed, 2.5 to 2.82 au
  value: 47%
  dim: 35 of 75
- label: dip confirmed, beyond 2.82 au
  value: 63%
  dim: 19 of 30
- label: independent SDSS colours agree
  value: 34 of 35
  dim: asteroids beyond 2.5 au with good SDSS data
reproduce:
  command: python3 findings/code/gaia-dr4-outer-belt-basalt-candidates/bands.py
  files:
  - path: findings/code/gaia-dr4-outer-belt-basalt-candidates/bands.py
    label: Recomputes the DR3 depths and the counts (standard library only)
  - path: findings/code/gaia-dr4-outer-belt-basalt-candidates/bands.csv
    label: All 3,061 asteroids with a strong dip in DR4, with the DR3 test
  - path: findings/code/gaia-dr4-outer-belt-basalt-candidates/spectra.csv
    label: DR4 and DR3 spectra of the 38 asteroids beyond 2.82 au
  - path: findings/code/gaia-dr4-outer-belt-basalt-candidates/depths.csv
    label: The points in the chart
  data_inputs: Gaia DR4 sso_reflectance_spectrum and Gaia DR3 sso_reflectance_spectrum, from the ESA Gaia archive
credit:
  observed_by: ESA Gaia; Sloan Digital Sky Survey
  measured_by: KammaKamma, with the AI system Claude (Anthropic)
  found_by: Found with the help of KammaSpectra v1.0 (KAMMA-MAT-02) by KammaKamma, https://github.com/KammaKamma/kamma-models. KammaFamily v1.0 (KAMMA-FAM-01) checked family membership.
data:
  survey: Gaia
  release: DR4 and DR3
  usage_rules: Public data; ESA/Gaia/DPAC acknowledgement
known_check:
  date: '2026-12-31'
  sources:
  - SsODNet (IMCCE), taxonomy of each candidate, live query
  - Oszkiewicz et al. 2023, V-type candidates in Gaia DR3 (arXiv 2211.12313)
  - AstDyS family list
  - Titles, texts and names in all Skydex entries
  result: None of the three has a spectral class in SsODNet or appears in the lists we checked. We could not check the DR3
    class catalogue of Delbo et al. 2026 (arXiv 2602.22816) object by object, because its server did not answer.
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-outer-belt-basalt-candidates/depths.csv", "x": "depth_dr4", "y": ["depth_dr3"], "by": "group"}
    mode: "scatter"
    x_label: "Depth of the dip in Gaia DR4"
    y_label: "Depth of the dip in Gaia DR3"
    series:
      - label: "middle belt, 2.5-2.82 au"
        style: points
        points:
          [[0.156, 0.128], [0.162, 0.084], [0.299, 0.167], [0.171, 0.024], [0.196, 0.194], [0.224, -0.005], [0.241, 0.207], [0.219, 0.119],
           [0.395, -0.036], [0.465, -0.045], [0.261, 0.242], [0.212, 0.018], [0.28, 0.241], [0.342, 0.277], [0.223, 0.064], [0.19, 0.032],
           [0.323, 0.308], [0.207, 0.104], [0.181, 0.043], [0.25, 0.008], [0.289, 0.052], [0.429, -0.04], [0.207, 0.193], [0.245, 0.086],
           [0.277, 0.13], [0.397, 0.293], [0.297, 0.172], [0.203, 0.189], [0.157, 0.113], [0.18, 0.173], [0.387, 0.07], [0.246, 0.035],
           [0.232, 0.195], [0.188, 0.171], [0.269, 0.039], [0.288, 0.18], [0.495, -0.05], [0.261, 0.005], [0.206, 0.108], [0.412, 0.019],
           [0.289, 0.045], [0.186, 0.099], [0.152, 0.108], [0.162, -0.077], [0.171, 0.042], [0.238, 0.023], [0.165, 0.051], [0.151, 0.16],
           [0.264, 0.223], [0.295, 0.248], [0.259, 0.138], [0.152, 0.077], [0.219, 0.202], [0.205, -0.069], [0.251, -0.008], [0.38, 0.025],
           [0.253, 0.01], [0.18, -0.024], [0.272, 0.172], [0.249, -0.019], [0.215, 0.151], [0.155, 0.075], [0.156, 0.041], [0.459, 0.074],
           [0.187, 0.06], [0.211, 0.015], [0.181, 0.139], [0.275, 0.008], [0.153, 0.079], [0.274, 0.029], [0.196, -0.039], [0.152, 0.076],
           [0.224, 0.18], [0.271, 0.027], [0.209, 0.149], [0.279, 0.143], [0.283, 0.235], [0.22, 0.006], [0.24, 0.159], [0.236, 0.145],
           [0.285, 0.081], [0.224, 0.027]]
      - label: "outer belt, beyond 2.82 au"
        style: points
        points:
          [[0.465, 0.001], [0.204, 0.13], [0.282, 0.26], [0.376, 0.363], [0.321, -0.101], [0.363, -0.108], [0.226, 0.177], [0.291, 0.235],
           [0.327, 0.278], [0.293, 0.262], [0.213, 0.075], [0.275, 0.186], [0.214, 0.2], [0.191, 0.182], [0.169, 0.018], [0.371, 0.069],
           [0.328, 0.046], [0.23, 0.142], [0.187, 0.166], [0.28, 0.231], [0.26, 0.187], [0.308, 0.286], [0.338, 0.048], [0.249, 0.053],
           [0.274, -0.067], [0.299, 0.22], [0.353, 0.141], [0.363, -0.044]]
      - label: "our three candidates"
        style: points
        points:
          [[0.237, 0.132], [0.198, 0.132], [0.23, 0.194]]
---

## Plain-language summary

Some asteroids are pieces of worlds that once melted, and their surfaces are cooled lava. Nearly all known ones circle close to the asteroid Vesta. We found three candidates much farther out, and learned that the newest Gaia spectra often show this lava signal where there is none.

## Introduction

Basalt absorbs light near 0.9 microns. Beyond 2.82 au only a handful of basaltic asteroids are known, such as [1459 Magnya](https://en.wikipedia.org/wiki/1459_Magnya), and they cannot easily have come from Vesta. We searched Gaia DR4 for others.

## Methods

KammaSpectra, a small neural network trained on asteroid spectra, scored 99,941 DR4 spectra. We kept those with a V-type score above 0.7 and a dip deeper than 15% and five times its error: 3,061 asteroids. The depth compares the reflectance near 0.9 and 0.75 microns. We then measured the same dip in the older DR3 spectra and called it confirmed if it was deeper than 10%. As an independent test we used the SDSS colour i-z ([Sergeyev and Carry 2021](https://arxiv.org/abs/2108.05749)), which becomes strongly negative when the band is real. The search recovered known objects such as Magnya and 2452 Lyot.

## Results

| Asteroid | a (au) | Depth DR4 | Depth DR3 | Albedo |
|---|---:|---:|---:|---:|
| 48807 Takahata | 2.98 | 0.23 ± 0.04 | 0.19 ± 0.06 | 0.25 |
| 18850 (1999 RO81) | 3.11 | 0.20 ± 0.02 | 0.13 ± 0.03 | not known |
| 99081 (2001 FR21) | 3.09 | 0.24 ± 0.04 | 0.13 ± 0.03 | not known |

In the inner belt, home of Vesta's family, 94% of the dips are confirmed. Between 2.5 and 2.82 au it is 47%, and beyond that 63%. In DR4's own class 32 only 30 of 69 are confirmed, against 97% in class 33. SDSS supports this split. Beyond 2.5 au, i-z is below -0.15 for all 19 confirmed asteroids with good SDSS data (99081 is one of them), but for only 1 of 16 unconfirmed ones. So most of the unconfirmed dips there are false signals in DR4. Among the candidates, only 99081 has SDSS colours: i-z = -0.19 ± 0.05, on the basalt side.

## Discussion

These are candidates. DR4 contains the DR3 observations, so the two spectra are not independent, and the DR3 dips are only 3.5 to 4.7 times their errors.

- **SDSS limit:** we chose -0.15 after seeing the colours; the two groups barely overlap.
- **Other explanations:** some stony asteroids (S, Q, R or O types) have a dip here too. Gaia stops near 1 micron and cannot separate them.
- **Takahata:** its DR3 error is just above our limit, so the percentages leave it out. Its high albedo supports it.
- **No family:** the AstDyS list and our model KammaFamily place all three in the background.
- **Left out:** 19997 (1990 WM1), which has an odd red end and stony colours in the literature; 59530, 34910, 31456, 23512 and 15677, already published as V-type candidates.
- **Method:** the search and this text were made with the help of an AI system.

**What would settle it:** one infrared spectrum of each from 0.8 to 2.5 microns. Basalt shows a second deep band near 1.9 microns.
