---
parent: roman-1043-pooled-period-search
id: sid-549071-no-steady-period
title: 'sid 549071: the variation is confirmed in seven filters, but a steady 3.16-hour cycle explains only half
  of it'
kind: follow-up
author: KammaKamma (@KammaKamma)
date: '2026-12-31'
summary: 293 measurements made directly in the Roman images confirm that sid 549071 varies, by more than 0.2 mag in
  45 minutes. The best single period is again 3.16 hours, but it leaves three times the measurement scatter, so
  the period should not be taken as settled.
evidence:
- label: Data checked
  value: Program 1043, 7 filters, 293 images on 10 dates from 18 October to 6 December 2026
- label: Fastest change
  value: '31 October: about 0.23 mag brighter within 43 minutes'
- label: Single period
  value: Best at 3.158 to 3.159 h; explains 45 to 51 % of the variance and leaves 0.043 to 0.046 mag, against 0.016
    mag between repeats
- label: Quiet date
  value: '11 November: 0.05 mag range in 1.8 hours'
reproduce:
  command: python3 findings/followups/roman-1043-pooled-period-search/code/sid-549071-no-steady-period/steady_period_test.py
  data_inputs: Public Roman Level-2 images, program 1043, from MAST
  files:
  - path: findings/followups/roman-1043-pooled-period-search/code/sid-549071-no-steady-period/steady_period_test.py
    label: Period search and what it leaves unexplained
  - path: findings/followups/roman-1043-pooled-period-search/code/sid-549071-no-steady-period/light_curve.csv
    label: All 293 measurements
  - path: findings/followups/roman-1043-pooled-period-search/code/sid-549071-no-steady-period/four_dates.csv
    label: The four dates in the chart
viewer_data:
  plot:
    made_from: {"file": "findings/followups/roman-1043-pooled-period-search/code/sid-549071-no-steady-period/four_dates.csv", "x": "hours_since_first", "y": ["mag_change"], "by": "utc_date"}
    mode: "scatter"
    x_label: "Hours since the first image of the date"
    y_label: "Change in magnitude (fainter is down)"
    invert_y: true
    series:
      - label: "31 October"
        style: points
        points:
          [[0, 0.1061], [0.046, 0.1104], [0.07, 0.1258], [0.106, 0.1016], [0.13, 0.0718], [0.151, 0.0984], [0.175, 0.0655], [0.216, 0.0164],
           [0.238, 0.0196], [0.262, 0.0111], [0.283, -0.0214], [0.322, -0.0222], [0.343, -0.0206], [0.367, -0.0284], [0.389, -0.0154], [0.552, -0.0953],
           [0.574, -0.0906], [0.598, -0.1086], [0.643, -0.1334], [0.667, -0.0807], [0.689, -0.1354], [0.713, -0.1468]]
      - label: "11 November"
        style: points
        points:
          [[0, -0.0353], [0.024, -0.0354], [0.106, -0.0395], [0.127, -0.0272], [0.173, -0.0037], [0.211, -0.0089], [0.233, -0.0037], [0.257, -0.004],
           [0.278, -0.0194], [0.319, -0.0218], [0.341, -0.0335], [0.365, -0.0128], [0.386, -0.0027], [0.422, 0.0189], [0.446, 0], [0.492, 0.0212],
           [0.626, 0.0133], [0.648, 0.0023], [0.672, -0.0099], [0.694, 0.014], [0.737, 0.0167], [0.758, 0.0694], [0.782, 0.0068], [0.804, 0.054],
           [1.109, -0.0095], [1.133, 0.0163], [1.154, -0.0095], [1.178, -0.004], [1.214, 0.0241], [1.236, 0.0122], [1.26, 0.0043], [1.282, 0.0048],
           [1.32, 0.0075], [1.344, 0.0028], [1.366, 0.0057], [1.39, -0.0083], [1.426, 0.0047], [1.447, -0.0109], [1.471, 0.0071], [1.493, -0.0348],
           [1.627, 0.0102], [1.651, -0.008], [1.673, 0.0117], [1.697, -0.0194], [1.738, -0.0165], [1.762, -0.0188], [1.783, -0.006], [1.807, -0.0066]]
      - label: "18 November"
        style: points
        points:
          [[0, -0.0041], [0.034, 0.025], [0.079, -0.0057], [0.103, -0.0033], [0.139, -0.1383], [0.185, -0.1639], [0.242, -0.1012], [0.264, -0.0936],
           [0.31, -0.0726], [0.348, -0.0646], [0.372, -0.0684], [0.418, -0.0579], [0.451, -0.0263], [0.475, -0.0403], [0.497, -0.0416], [0.521, -0.0054],
           [0.653, 0.0006], [0.674, -0.0168], [0.698, -0.0357], [0.72, -0.0245], [0.766, 0.0246], [0.787, 0.0133], [0.811, 0.0476]]
      - label: "30 November"
        style: points
        points:
          [[0, -0.0189], [0.034, -0.0392], [0.055, 0.0234], [0.079, -0.071], [0.101, 0.0004], [0.137, -0.178], [0.161, -0.1622], [0.182, -0.1795],
           [0.206, -0.1836], [0.242, -0.1113], [0.264, -0.1182], [0.288, -0.102], [0.31, -0.09], [0.348, -0.0811], [0.372, -0.0903], [0.394, -0.1064],
           [0.475, -0.0711], [0.499, -0.0536], [0.521, -0.0737], [0.655, -0.0668], [0.679, -0.021], [0.701, -0.0594], [0.725, -0.0203], [0.768, -0.0133],
           [0.79, -0.0368], [0.814, -0.0369], [0.835, 0.0392]]
---

## Findings

The entry lists sid 549071 (RA 294.86668, Dec +46.42858) with a period of 0.13157 days, found in two filters. We came across the same star independently and measured it in the images themselves, in seven filters, against about 110 to 290 neighbors per image.

- **The variation is real.** It appears on most dates and on three detectors. None of 210 neighbors of similar brightness behaves like this.
- **The period is not settled.** The strongest signal is again at 3.16 hours. A steady cycle of that length, with one or two harmonics, leaves about three times the scatter seen between repeated exposures.
- **The behavior changes from date to date.** On 31 October the star brightened by about 0.23 mag in 43 minutes. On 11 November it stayed within about 0.05 mag for 1.8 hours, more than half of the supposed cycle.

Possible reasons are several periods at once, a changing amplitude or irregular activity. These data do not tell them apart.

## Limits

- A repeating curve with a more complex shape was not tested.
- Each visit goes through the filters one after another, so changes in color and in time are mixed.
- There is no spectrum, and the kind of star is unknown.
- The analysis and this text were made with the help of an AI system, Claude (Anthropic).

**What would settle it:** one unbroken series of six hours or more in a single filter.
