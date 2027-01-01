---
id: gaia-dr4-wrong-asteroid-periods
name: 320 asteroid rotation periods in Gaia DR4 that need a second look
batch_count: 320
short_description: For 320 asteroids the new Gaia catalogue lists a day length that Gaia's own brightness data do not support.
claim: For 320 asteroids, Gaia's own magnitudes favour a different rotation period than the one listed in Gaia DR4.
  Where an independent 2026 catalogue has a period, it agrees with ours in 137 of 149 cases and with DR4 in 10.
claim_type: correction
status: candidate
kind: correction
uat:
- Asteroids
- Asteroid rotation
- Light curves
moving: true
discoverer: KammaKamma (@KammaKamma)
discovered_date: '2026-12-31'
summary_rows:
- label: asteroids with a different period
  value: '320'
  dim: 2.6 to 154 hours
- label: independent 2026 periods agree with
  value: 'ours 137, DR4 10'
  dim: of 149; 2 agree with neither
- label: ZTF brightness, December 2026
  value: 'ours fits better in 44 of 50'
  dim: asteroids with 14 or more ZTF points
- label: no published period to compare
  value: '93'
  dim: neither the 2026 catalogue nor SsODNet
reproduce:
  command: python3 findings/code/gaia-dr4-wrong-asteroid-periods/periods.py
  files:
  - path: findings/code/gaia-dr4-wrong-asteroid-periods/periods.py
    label: Finds the periods again from the Gaia magnitudes and compares them with DR4 (needs numpy)
  - path: findings/code/gaia-dr4-wrong-asteroid-periods/catalog.csv
    label: The 320 asteroids with our period, the DR4 period and all published ones
  - path: findings/code/gaia-dr4-wrong-asteroid-periods/photometry_1.csv
    label: Gaia DR4 magnitudes, first 160 asteroids
  - path: findings/code/gaia-dr4-wrong-asteroid-periods/photometry_2.csv
    label: Gaia DR4 magnitudes, other 160 asteroids
  data_inputs: Gaia DR4 sso_source and sso_observation; ZTF alert archive, December 2026
credit:
  observed_by: ESA Gaia; Zwicky Transient Facility
  measured_by: KammaKamma, with the AI system Claude (Anthropic)
  found_by: Found with the help of KammaSpin v1.0 (KAMMA-ROT-01) by KammaKamma, https://github.com/KammaKamma/kamma-models
data:
  survey: Gaia
  release: DR4
  usage_rules: Public data; ESA/Gaia/DPAC acknowledgement
known_check:
  date: '2026-12-31'
  sources:
  - Durech and Hanus 2026, spins from survey photometry (Zenodo 22812438)
  - SsODNet (IMCCE), published periods
  - Cellino et al. 2026, the Gaia DR4 asteroid photometry paper (arXiv 2612.05482)
  - Texts and names in all Skydex entries
  result: The DR4 paper reports that 76% of its periods match well-known ones, but we found no list saying which of the others are
    wrong. For 227 of our 320 a published period exists, given in the table; for 93 we found none.
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-wrong-asteroid-periods/catalog.csv", "x": "durech2026_h", "y": ["period_h", "dr4_period_h"], "log": "xy"}
    mode: "scatter"
    x_label: "Period in the independent 2026 catalogue (hours)"
    y_label: "Period (hours)"
    x_log: true
    y_log: true
    series:
      - label: "Our period from Gaia DR4 magnitudes"
        style: points
        points:
          [[19.393, 19.402], [3.102, 3.102], [3.699, 3.699], [3.133, 3.133], [3.122, 3.122], [3.771, 3.771], [4.182, 4.182], [3.83, 3.83],
           [3.085, 3.085], [3.387, 3.388], [4.277, 4.276], [3.207, 3.207], [3.771, 3.77], [3.386, 3.386], [3.409, 3.409], [3.406, 3.406],
           [3.648, 3.648], [3.104, 3.103], [3.885, 3.885], [3.589, 3.589], [4.935, 4.934], [4.202, 4.202], [173.427, 86.957], [4.153, 4.153],
           [4.209, 4.208], [3.445, 3.444], [3.502, 3.503], [4.155, 4.156], [3.218, 3.217], [3.154, 3.154], [3.772, 3.773], [3.115, 3.115],
           [3.755, 3.755], [3.627, 3.627], [3.732, 3.732], [3.338, 3.338], [2.886, 2.886], [3.833, 3.832], [2.829, 2.829], [3.34, 3.34],
           [3.854, 3.855], [3.149, 3.149], [3.64, 3.64], [3.789, 3.789], [3.591, 3.591], [2.841, 2.841], [2.858, 2.858], [3.2, 3.2],
           [3.212, 3.212], [3.577, 3.576], [3.631, 3.632], [3.13, 3.13], [3.451, 3.451], [3.261, 3.261], [68.876, 68.768], [3.407, 3.407],
           [49.08, 49.18], [3.509, 3.508], [3.256, 3.256], [3.714, 3.714], [3.166, 3.167], [3.665, 3.666], [2.923, 2.923], [87.701, 87.464],
           [4.781, 4.782], [4.823, 4.823], [3.686, 3.687], [3.318, 3.318], [3.26, 3.26], [3.638, 3.639], [3.148, 3.148], [3.087, 3.087],
           [3.646, 3.646], [3.667, 3.668], [3.681, 3.682], [3.622, 3.622], [2.837, 2.837], [3.767, 3.767], [445.829, 86.957], [3.115, 3.115],
           [3.278, 3.278], [3.809, 3.809], [3.142, 3.141], [3.139, 3.139], [2.929, 2.929], [4.178, 4.178], [3.736, 3.735], [2.938, 2.937],
           [3.739, 3.739], [3.723, 3.725], [3.356, 3.356], [32.087, 32.551], [82.293, 82.079], [3.337, 3.336], [3.238, 3.238], [3.248, 3.247],
           [3.675, 3.676], [3.339, 3.339], [3.561, 3.561], [4.387, 4.386], [3.483, 3.483], [3.179, 3.179], [3.243, 3.243], [6.571, 6.569],
           [3.682, 3.682], [3.23, 3.23], [454.732, 135.593], [16.036, 3.201], [13.714, 13.709], [4.311, 4.31], [2.974, 2.974], [6.781, 6.779],
           [3.359, 3.359], [4.644, 4.644], [7.397, 7.398], [3.364, 3.364], [3.755, 3.754], [4.663, 4.662], [4.286, 4.286], [3.648, 3.648],
           [3.3, 3.3], [3.707, 3.708], [3.503, 3.503], [3.331, 3.331], [4.965, 4.965], [72.652, 72.771], [83.804, 84.034], [2.768, 2.768],
           [4.69, 4.69], [72.69, 72.771], [4.907, 22.749], [4.235, 4.235], [3.664, 3.664], [3.227, 3.227], [3.478, 26.687], [3.771, 3.771],
           [6.812, 6.337], [23.242, 35.982], [4.837, 4.836], [3.696, 3.697], [3.699, 3.699], [3.128, 3.128], [3.726, 56.272], [4.826, 4.827],
           [4.798, 4.798], [21.388, 4.918], [6.501, 6.499], [42.659, 45.369], [3.38, 3.379]]
      - label: "Period listed in Gaia DR4"
        style: points
        points:
          [[19.393, 5.049], [3.102, 13.755], [3.699, 48.132], [3.133, 14.217], [3.122, 75.783], [3.771, 3.703], [4.182, 467.572], [3.83, 84.73],
           [3.085, 13.507], [3.387, 3.477], [4.277, 50.249], [3.207, 3.686], [3.771, 66.155], [3.386, 21.872], [3.409, 22.729], [3.406, 22.355],
           [3.648, 20.673], [3.104, 97.872], [3.885, 131.111], [3.589, 3.712], [4.935, 5.009], [4.202, 411.023], [173.427, 173.436], [4.153, 106.165],
           [4.209, 923.441], [3.445, 24.195], [3.502, 27.873], [4.155, 61.663], [3.218, 3.671], [3.154, 14.772], [3.772, 284.326], [3.115, 15.356],
           [3.755, 61.535], [3.627, 3.253], [3.732, 54.652], [3.338, 3.592], [2.886, 74.032], [3.833, 92.571], [2.829, 48.88], [3.34, 3.464],
           [3.854, 3.09], [3.149, 13.915], [3.64, 3.32], [3.789, 68.956], [3.591, 3.63], [2.841, 4.357], [2.858, 4.292], [3.2, 15.799],
           [3.212, 46.188], [3.577, 33.897], [3.631, 39.562], [3.13, 73.6], [3.451, 25.208], [3.261, 17.708], [68.876, 3.26], [3.407, 33.585],
           [49.08, 3.815], [3.509, 28.645], [3.256, 574.846], [3.714, 51.519], [3.166, 3.739], [3.665, 69.928], [2.923, 10.447], [87.701, 1426.09],
           [4.781, 28.967], [4.823, 21.066], [3.686, 47.218], [3.318, 3.549], [3.26, 37.7], [3.638, 42.133], [3.148, 14.796], [3.087, 104.892],
           [3.646, 15.514], [3.667, 3.224], [3.681, 46.419], [3.622, 37.816], [2.837, 4.335], [3.767, 78.548], [445.829, 445.767], [3.115, 3.15],
           [3.278, 27.718], [3.809, 35.23], [3.142, 66.143], [3.139, 13.58], [2.929, 10.951], [4.178, 87.652], [3.736, 56.7], [2.938, 11.071],
           [3.739, 138.799], [3.723, 3.157], [3.356, 20.856], [32.087, 32.087], [82.293, 107.634], [3.337, 20.401], [3.238, 3.612], [3.248, 20.98],
           [3.675, 42.339], [3.339, 20.057], [3.561, 32.632], [4.387, 9.28], [3.483, 26.695], [3.179, 15.398], [3.243, 41.203], [6.571, 6.99],
           [3.682, 46.835], [3.23, 17.122], [454.732, 84.57], [16.036, 16.037], [13.714, 5.654], [4.311, 13.147], [2.974, 11.604], [6.781, 6.949],
           [3.359, 20.886], [4.644, 29.143], [7.397, 10.165], [3.364, 3.495], [3.755, 3.684], [4.663, 9.008], [4.286, 59.552], [3.648, 51.496],
           [3.3, 18.896], [3.707, 50.916], [3.503, 3.459], [3.331, 19.775], [4.965, 5.137], [72.652, 57.517], [83.804, 85.279], [2.768, 8.998],
           [4.69, 15.09], [72.69, 55.202], [4.907, 4.907], [4.235, 75.999], [3.664, 43.834], [3.227, 34.435], [3.478, 3.478], [3.771, 3.65],
           [6.812, 6.812], [23.242, 23.242], [4.837, 26.224], [3.696, 3.175], [3.699, 49.307], [3.128, 300.149], [3.726, 41.755], [4.826, 22.786],
           [4.798, 21.11], [21.388, 21.388], [6.501, 10.162], [42.659, 42.66], [3.38, 3.533]]
---

## Plain-language summary

Asteroids brighten and fade as they turn, so their brightness reveals the length of their day. The new Gaia catalogue lists this for 55,000 asteroids. For 320 of them, the same Gaia measurements clearly point to a different answer.

## Introduction

The Gaia team found that about three quarters of its periods match well-established ones ([Cellino et al. 2026](https://arxiv.org/abs/2612.05482)). A user cannot tell which of the rest are wrong. We name 320 doubtful cases and give our own period for each.

## Methods

KammaSpin, a small neural network, picked the most likely period from the DR4 magnitudes of each asteroid. It was confident (score above 0.75) for 17,480 asteroids that also have a DR4 period, and agreed with DR4 within 1% for 14,680. For the others we ran a second, classical fit over all periods from 2 to 200 hours. We kept an asteroid only if both methods agreed within 1% and the best period beat every unrelated one by a margin above 15 (the number of measurements times the logarithm of the ratio of leftover variances).

## Results

| Judge | Agrees with ours | Agrees with DR4 | Neither |
|---|---:|---:|---:|
| Independent catalogue of 2026 (149 asteroids) | 137 | 10 | 2 |
| Published periods, where that catalogue has none (78) | 57 | 5 | 11 |

Five more published cases have several values or lie close to both. In ZTF data from December 2026, taken years after Gaia's, our period fits better for 44 of 50 asteroids. In 135 of the 320 cases the two answers differ by 5.5 to 6.5 turns per day. Such a preferred spacing points to Gaia's regular rhythm of observation, which can make a wrong period look right.

## Discussion

Expect errors here too. Where a judge exists, about 1 in 8 of our periods is not confirmed, and the table shows every case where a judge sides with DR4.

- **Less certain:** the 93 asteroids without any published period. ZTF can test 11 of them and prefers our period in only 7.
- **Assumption:** two brightness peaks per turn, as for an elongated body. With one or four peaks the true period would be half or double. In a few cases this is the whole difference from DR4.
- **Judges are not fully independent:** the 2026 catalogue used older Gaia data together with ground-based surveys. ZTF is independent.
- **The margin of 15** was chosen after comparing several limits with the 2026 catalogue.
- **Not a general verdict on DR4:** in most cases where we could compare, its period is confirmed.
- **Method:** the analysis and this text were made with the help of an AI system.

**What would settle it:** one or two nights of brightness measurements for each of the 93 asteroids without any published period.
