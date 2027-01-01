---
id: two-giants-hidden-by-spinning-discs
name: "Two giant stars regularly hidden by spinning discs"
short_description: "Every 392 and 299 days, something dark crosses each star, and Gaia's spectra show gas turning inside it"
claim: "Gaia DR4 5350828522636862976 dims by about 0.6 magnitudes for about 90 days every 391.87 days, and ATO J117.0976-34.3848 by about 0.3 magnitudes for about 70 days every 299.38 days, when an unseen companion of more than 5 solar masses passes in front. During eclipse, Gaia's single-visit spectra show extra hydrogen and nitrogen absorption moving away from us before the middle and towards us after it, as a disc turning round the companion would. A hot star inside the disc is the likeliest reading, which is an inference."
claim_type: new eclipses of one star and new disc evidence for two
kind: eclipsing binary
uat: ["Eclipsing binary stars", "Interacting binary stars", "Circumstellar disks", "Giant stars"]
moving: false
discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
coords:
  ra_deg: 159.55484
  dec_deg: -57.73741
identifiers: ["Gaia DR4 5350828522636862976", "ASASSN-V J103813.17-574414.7", "Gaia DR4 5593826360487373696", "ATO J117.0976-34.3848", "Gaia-BHOI-105"]
summary_rows:
  - label: "Eclipses repeat every"
    value: "391.87 and 299.38 days"
    dim: "About 90 and 70 days long, 40% and 25% of the light"
  - label: "Turning gas seen"
    value: "In 6 of 7 and 13 of 14 visits during eclipse"
    dim: "Gaia DR4 single-visit spectra"
  - label: "Unseen companions"
    value: "At least 5.5 and 5.1 Suns"
    dim: "95% limits; heavier if the visible stars are heavy"
  - label: "Next eclipses, middle"
    value: "8 to 11 October and about 13 September 2027"
    dim: "392-day star and 299-day star"
viewer_data:
  plot:
    made_from: {"file": "findings/code/two-giants-hidden-by-spinning-discs/chart.csv", "x": "days", "y": ["star_392", "star_299"]}
    mode: "scatter"
    x_label: "Days from the middle of the eclipse"
    y_label: "Magnitudes fainter than normal"
    invert_y: true
    series:
      - label: "392-day star"
        style: points
        points:
          [[-100, -0.023], [-98, -0.042], [-96, -0.024], [-94, -0.001], [-92, -0.044], [-90, 0.023], [-88, -0.01], [-84, -0.036],
           [-82, -0.036], [-80, -0.049], [-78, 0.052], [-76, -0.044], [-74, -0.016], [-72, 0.029], [-70, -0.024], [-68, -0.005],
           [-66, -0.067], [-64, 0.009], [-62, -0.098], [-60, -0.007], [-58, -0.031], [-56, -0.028], [-54, -0.042], [-52, -0.037],
           [-50, -0.02], [-48, -0.056], [-46, -0.03], [-44, 0.048], [-42, 0.008], [-40, 0.027], [-38, 0.048], [-36, 0.1],
           [-34, 0.062], [-32, 0.199], [-30, 0.28], [-28, 0.22], [-26, 0.36], [-24, 0.343], [-22, 0.405], [-20, 0.47],
           [-18, 0.545], [-16, 0.546], [-14, 0.563], [-12, 0.558], [-10, 0.546], [-8, 0.591], [-6, 0.56], [-4, 0.541],
           [-2, 0.617], [0, 0.578], [2, 0.591], [4, 0.514], [6, 0.567], [8, 0.535], [10, 0.572], [14, 0.512],
           [16, 0.554], [18, 0.458], [20, 0.448], [22, 0.422], [28, 0.233], [30, 0.143], [32, 0.195], [34, 0.115],
           [36, 0.04], [38, 0.076], [42, 0.053], [44, 0.046], [46, -0.019], [48, 0.052], [52, 0.033], [54, 0.004],
           [58, 0.034], [60, 0.045], [62, 0.001], [64, -0.017], [66, 0.037], [68, -0.009], [70, 0.009], [72, -0.041],
           [74, -0.001], [76, -0.039], [78, 0.009], [80, -0.018], [82, -0.016], [84, 0.059], [86, -0.045], [88, -0.035],
           [90, -0.012], [92, 0.041], [96, 0.009], [98, -0.275], [100, -0.024]]
      - label: "299-day star"
        style: points
        points:
          [[-100, 0.036], [-98, 0.143], [-96, 0.025], [-94, -0.015], [-92, 0.078], [-90, 0.129], [-88, 0.052], [-86, -0.004],
           [-84, 0.075], [-82, 0.099], [-80, 0.046], [-74, -0.002], [-72, 0.018], [-70, -0.086], [-68, -0.011], [-66, 0.084],
           [-62, 0.184], [-58, 0.043], [-56, 0.034], [-54, 0.005], [-52, 0.058], [-50, 0.117], [-48, 0.067], [-46, -0.064],
           [-44, 0.054], [-42, -0.024], [-38, 0.017], [-36, 0.083], [-34, 0.026], [-32, 0.051], [-30, -0.032], [-28, 0.135],
           [-26, 0.09], [-22, 0.025], [-20, 0.13], [-18, 0.101], [-16, 0.175], [-14, 0.223], [-12, 0.253], [-10, 0.276],
           [-8, 0.341], [-6, 0.478], [-4, 0.362], [-2, 0.382], [0, 0.317], [2, 0.42], [4, 0.301], [6, 0.247],
           [8, 0.246], [10, 0.278], [12, 0.171], [14, 0.216], [16, 0.141], [18, 0.105], [20, 0.236], [22, 0.115],
           [24, 0.064], [28, 0.12], [30, 0.007], [32, 0.071], [34, 0.077], [36, 0.031], [38, 0.16], [42, -0.079],
           [44, -0.017], [48, -0.048], [50, -0.051], [52, -0.042], [54, 0.024], [58, -0.032], [60, 0.002], [62, -0.066],
           [64, -0.024], [66, -0.022], [68, 0.061], [70, -0.042], [72, 0.017], [74, -0.1], [76, 0.047], [78, -0.035],
           [80, 0.021], [82, 0.036], [84, 0.035], [86, -0.019], [88, 0.045], [90, 0.03], [92, 0.075], [94, 0.065],
           [96, 0.03], [98, 0.015], [100, 0.179]]
reproduce:
  command: "python3 findings/code/two-giants-hidden-by-spinning-discs/analyze.py"
  files:
    - path: findings/code/two-giants-hidden-by-spinning-discs/chart.csv
      label: The numbers in the chart
    - path: findings/code/two-giants-hidden-by-spinning-discs/analyze.py
      label: "Eclipse depths, gas speeds, mass limits and the chart data"
    - path: findings/code/two-giants-hidden-by-spinning-discs/light_curves.csv
      label: "Brightness of both stars against time"
    - path: findings/code/two-giants-hidden-by-spinning-discs/gas_speeds.csv
      label: "Gas speed in each Gaia visit during eclipse"
  repo: null
  data_inputs: "Gaia DR4 epoch photometry, orbits and single-visit RVS spectra, ASAS-SN, ASAS-3, TESS, NEOWISE, SPHEREx, DASCH DR7"
credit:
  observed_by: "ESA Gaia DR4, ASAS-SN, ASAS-3, TESS, NEOWISE, SPHEREx, Harvard College Observatory plates (DASCH)"
  measured_by: "Analysis largely by Claude (Anthropic), directed by Naelis; not checked by a professional astronomer"
  found_by: "Eclipses of the 392-day star and turning gas in both: Claude (Anthropic), directed by Naelis. Orbits of both: El-Badry et al. 2026. Eclipses of the 299-day star: Gaia Collaboration 2026. 299-day star as a possible gas-passing pair: Garcia-Moreno et al. 2026. Both in an earlier Skydex audit: Brian Jordan"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public data"
known_check:
  date: "2027-01-01"
  sources: ["Skydex", "SIMBAD", "VSX", "OpenAlex", "arXiv", "web search"]
  result: "No earlier report of the 392-day star's eclipses or of the turning gas in either star found. Orbits, and the fact that the 299-day star eclipses, were published before. SIMBAD and VSX were read through copies. ADS full text was not searched. We know of no high-resolution spectrum of either star."
reported_to: "not yet"
---

## Plain-language summary

Two giant stars in our Galaxy dim at regular intervals, every 392 and every 299 days. Each has an unseen companion more than five times as heavy as the Sun, and the star dims when that companion passes in front. Spectra from the Gaia spacecraft show gas that first moves away from us and then towards us as it crosses. That is what a spinning disc around the companion would do.

## Introduction

A few giant stars are regularly covered by a disc of dust and gas around a companion. The famous one is epsilon Aurigae, which is eclipsed every 27 years. A closer match to these two is W Crucis, with a period of 198 days. Such stars are thought to be feeding their companion, or to have fed it in the past.

## Methods

We used the orbits in Gaia DR4 to predict when unseen companions should pass in front of their stars, and then looked for dimming on those dates. [An earlier search on Skydex](https://skydex.org/gaia-dr4-astrometric-eclipses) used the same idea to find 31 eclipsing pairs. Ours led us to the 392-day star, Gaia DR4 5350828522636862976. The 299-day star, ATO J117.0976-34.3848, came up when we looked for others like it.

We measured the gas in Gaia's spectra from single visits. This was repeated with separate code, with the expected pattern written down before looking. A third check measured the orbits again.

## Results

**The 392-day star:**

- **Period:** 391.87 days.
- **Dimming:** About 0.6 magnitudes (40%), about the same in every colour from violet to near infrared. Each eclipse lasts about 90 days.
- **History:** Harvard photographic plates, mostly from 1929 to 1952, show the same period when searched on their own.
- **Gas:** Seen in 6 of 7 visits during eclipse.
- **Next:** Middle of eclipse around 8 to 11 October 2027.

**The 299-day star:**

- **Period:** 299.38 days.
- **Dimming:** About 0.3 magnitudes (25%), with no change of colour. Each eclipse lasts about 70 days.
- **Gas:** Seen in 13 of 14 visits during eclipse.
- **Next:** Middle of eclipse around 13 September 2027.

In both stars the gas moves away from us at 50 to 80 km/s before the middle of the eclipse, and towards us at 60 to 70 km/s after it. We did not see this on other dates, or in 16 comparison stars.

![Top: both stars dimming. Bottom: gas speed during the eclipse, red moving away from us and blue moving towards us.](findings/assets/two-giants-hidden-by-spinning-discs/figure.webp)

Both stars are yellow-white giants, about 75 and 57 times as wide as the Sun, and roughly 17,000 and 15,000 light-years away. Their companions weigh at least 5.5 and 5.1 Suns.

## Discussion

The likeliest explanation is a hot star hidden inside a thick disc seen edge-on. A black hole with a disc is not ruled out, but nothing we found requires one.

Our companion masses are higher than Gaia's own orbits suggest. Part of the calcium in each spectrum comes from gas that hardly moves, which makes the star seem slower than it is. We left calcium out.

We do not know how much the visible stars weigh, so the companions could be heavier than these limits. All the gas measurements come from Gaia, so spectra from a larger telescope during the 2027 eclipses would be the best test.

Parts of this were known. [El-Badry and colleagues](https://arxiv.org/abs/2612.30798) published the orbits of both stars in December 2026. [Gaia's team](https://arxiv.org/abs/2612.04279) had listed the 299-day star as a black hole candidate and rejected it because it eclipses, and [Garcia-Moreno and colleagues](https://arxiv.org/abs/2509.08118) had listed it as a pair that may be passing gas. On Skydex, [Brian Jordan's audit of 6,362 orbits](https://skydex.org/gaia-dr4-6d-dark-companion-audit-and-rv-swings) includes both stars, and marked the 299-day star as a strong black hole candidate. We found no earlier report of the 392-day star's eclipses, or of the turning gas in either star.
