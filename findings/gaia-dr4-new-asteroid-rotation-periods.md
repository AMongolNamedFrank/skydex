---
id: gaia-dr4-new-asteroid-rotation-periods
name: Rotation periods for 143 asteroids that had none
batch_count: 143
short_description: We measured the length of the day on 143 asteroids where no earlier value could be found.
claim: Gaia DR4 magnitudes give candidate rotation periods of 2.6 to 137 hours for 143 asteroids that have none in Gaia DR4,
  in SsODNet or in the largest recent period catalogue. The same method recovered 104 of 104 known periods.
claim_type: new measurement
status: candidate
kind: asteroid
uat:
- Asteroids
- Asteroid rotation
- Light curves
moving: true
discoverer: KammaKamma (@KammaKamma)
discovered_date: '2026-12-31'
summary_rows:
- label: asteroids with a first period
  value: '143'
  dim: 2.6 to 137 hours, median 5.3
- label: known periods recovered
  value: 104 of 104
  dim: same cuts, within 1%
- label: expected chance results
  value: about 4
  dim: from the same search on shuffled magnitudes
- label: supported by ZTF
  value: 12 of 15
  dim: asteroids with 14 or more points in December 2026
reproduce:
  command: python3 findings/code/gaia-dr4-new-asteroid-rotation-periods/periods.py
  files:
  - path: findings/code/gaia-dr4-new-asteroid-rotation-periods/periods.py
    label: Finds all 143 periods again from the Gaia magnitudes (needs numpy)
  - path: findings/code/gaia-dr4-new-asteroid-rotation-periods/catalog.csv
    label: The 143 asteroids with period, amplitude, scores and ZTF test
  - path: findings/code/gaia-dr4-new-asteroid-rotation-periods/photometry.csv
    label: Their 6,645 Gaia DR4 magnitudes
  - path: findings/code/gaia-dr4-new-asteroid-rotation-periods/controls.csv
    label: The 104 test asteroids with a known period
  - path: findings/code/gaia-dr4-new-asteroid-rotation-periods/94040_turn.csv
    label: The points in the chart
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
  - Gaia DR4 sso_source, spin periods
  - SsODNet (IMCCE), live query for each asteroid
  - Durech and Hanus 2026, spins from survey photometry (Zenodo 22812438), full and partial solutions
  - Texts and names in all Skydex entries
  result: No period for any of the 143. SsODNet lists a rough spin axis for some of them, without a period. Papers that are
    not yet in SsODNet could have been missed.
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-new-asteroid-rotation-periods/94040_turn.csv", "x": "turn", "y": ["brightness"], "by": "telescope"}
    mode: "scatter"
    x_label: "Part of one 5.199-hour turn"
    y_label: "Change in magnitude (up is brighter)"
    invert_y: true
    series:
      - label: "Gaia, 2015-2019"
        style: points
        points:
          [[0.8781, -0.2072], [0.2197, 0.1317], [0.8604, -0.1865], [0.202, 0.2429], [0.0152, -0.0782], [0.3568, -0.2246], [0.2338, 0.1365], [0.0468, 0.0452],
           [0.3887, -0.205], [0.202, 0.1749], [0.7785, 0.2004], [0.12, 0.0296], [0.7665, 0.2952], [0.9845, -0.2932], [0.9068, -0.3062], [0.0616, -0.1259],
           [0.4031, -0.1509], [0.9495, -0.2212], [0.326, -0.1327], [0.6679, 0.4063], [0.6182, 0.1226], [0.9597, -0.2323], [0.5286, -0.1761], [0.8679, -0.202],
           [0.2099, 0.3037], [0.9356, -0.3234], [0.0903, 0.1062], [0.2453, 0.1691], [0.8851, -0.2165], [0.3584, -0.307], [0.9267, -0.0894], [0.1005, 0.1539],
           [0.4424, -0.2502]]
      - label: "ZTF, December 2026"
        style: points
        points:
          [[0.8061, 0.0068], [0.1964, 0.2976], [0.9626, -0.3482], [0.9401, -0.2638], [0.2314, 0.2055], [0.1301, 0.2223], [0.3169, -0.0443], [0.5637, 0.0905],
           [0.6666, 0.3319], [0.8285, -0.0187], [0.7756, 0.0506], [0.0473, -0.0614], [0.3054, -0.0237], [0.5356, -0.0574], [0.2569, 0.0606], [0.5881, 0.1869]]
---

## Plain-language summary

An asteroid brightens and fades as it turns, so careful brightness measurements reveal the length of its day. We found that length for 143 asteroids where nobody seems to have published one, from 2.6 hours to almost six days.

## Introduction

The new Gaia catalogue lists rotation periods for about 55,000 asteroids and leaves out many others whose brightness was measured just as well. We looked at 41,806 asteroids with no period in any source we checked.

## Methods

KammaSpin, a small neural network, chose the most likely period from the Gaia magnitudes. A second, classical fit then searched all periods from 2 to 200 hours. We kept an asteroid only if KammaSpin's score was above 0.75, both methods agreed within 1%, and the best period beat every unrelated one by a margin above 15 (the number of measurements times the logarithm of the ratio of leftover variances).

## Results

The table in the files gives all 143. Their median period is 5.3 hours; 22 turn more slowly than once a day, and five are as far from the Sun as Jupiter.

| Test | Result |
|---|---|
| Asteroids with a period in the 2026 catalogue but none in DR4 | 104 of 104 recovered |
| Magnitudes shuffled in time, two runs | 2 false periods in 20,972 tries, so about 4 expected here |
| ZTF data of December 2026, 15 asteroids | 12 fit our period better than 95% of other periods; fewer than 1 expected by chance |

The chart shows 94040 (2000 XE52), which turns once in 5.199 hours. The ZTF points were taken more than seven years after Gaia's and follow the same curve.

## Discussion

These are candidates, and a few are probably wrong.

- **Assumption:** two brightness peaks per turn, as for an elongated body. With one or four peaks the true period would be half or double.
- **Weaker cases:** long periods. The ZTF data do not support 25118 Kevlin (65.8 hours) and 225615 (16.1 hours), and are undecided on 50781.
- **Chart:** the turn at which ZTF starts was fitted, because the count of turns is lost over the years between. Shape and period were not.
- **Cuts:** the limits were set after looking at these same tests. Looser limits gave 330 periods with about 10% chance results, so we left those out.
- **Precision:** about 0.1% or better, judged from the known periods.
- **Method:** the search and this text were made with the help of an AI system.

**What would settle it:** one or two nights of brightness measurements for each asteroid. At their best about 28 of them are brighter than magnitude 18, within range of larger amateur telescopes.
