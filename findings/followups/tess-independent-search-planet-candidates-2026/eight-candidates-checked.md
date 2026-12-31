---
parent: tess-independent-search-planet-candidates-2026
id: eight-candidates-checked
title: "A second check of the eight candidates, and two earlier dates"
kind: follow-up
author: "Naelis (@NaelisSegal)"
date: "2026-12-31"
summary: "Five of the eight pass a separate set of checks and three stay unclear. TIC 229616260 looks weaker in five sectors that weren't searched. Two of the listed rediscoveries were public earlier."
repo: https://github.com/NaelisSegal/planet-search
reproduce:
  command: "python3 findings/followups/tess-independent-search-planet-candidates-2026/code/eight-candidates-checked/qlp_depths.py 229616260 63.393 1718.1284 7.2 59,73,75,80,82"
  files:
    - path: findings/followups/tess-independent-search-planet-candidates-2026/code/eight-candidates-checked/qlp_depths.py
      label: "Measures each dip in QLP light, with shifted clocks as a control"
    - path: findings/followups/tess-independent-search-planet-candidates-2026/code/eight-candidates-checked/dips_229616260.csv
      label: "The dips of TIC 229616260, sector by sector"
    - path: findings/followups/tess-independent-search-planet-candidates-2026/code/eight-candidates-checked/checks.csv
      label: "Result and reasons for all eight stars"
  data_inputs: "TESS-SPOC and QLP light curves and TESS images from MAST, sectors 1 to 86"
evidence:
  - label: Pass
    value: "TIC 149600256, 459981676, 264402311, 356699892 and 140864913"
  - label: Unclear
    value: "TIC 154906775, 229616260 and 424426625"
  - label: TIC 229616260
    value: "0.027 ± 0.019% deep in five sectors not searched, 0.087 ± 0.012% in the searched ones"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tess-independent-search-planet-candidates-2026/code/eight-candidates-checked/dips_229616260.csv", "x": "btjd", "y": ["depth_percent"], "err": "error_percent", "by": "group"}
    mode: "scatter"
    x_label: "Time of the predicted dip (BTJD, days)"
    y_label: "Depth of the dip (%)"
    series:
      - label: "Sectors searched before"
        style: points
        points:
          [[1718.1, 0.1104, 0.0374], [1781.5, 0.0826, 0.0496], [1844.9, 0.0692, 0.0271], [1908.3, 0.0824, 0.052], [1971.7, 0.0338, 0.0341], [2415.4, 0.0809, 0.0348], [2605.6, 0.0558, 0.0346], [2732.4, 0.2062, 0.0558],
           [2859.2, 0.1411, 0.0342], [3619.9, 0.0986, 0.0465]]
      - label: "Sectors not searched before"
        style: points
        points:
          [[2922.6, 0.0509, 0.0373], [3302.9, -0.1314, 0.0618], [3366.3, 0.0429, 0.0377], [3493.1, 0.1102, 0.0583], [3556.5, 0.0138, 0.0333]]
---

I put the eight candidates through a separate set of checks, using TESS data up to sector 86. They compare each dip with the star's own noise and use the TESS images to find which star dims.

| Star | Result | Which star dims | Why |
|---|---|---|---|
| TIC 149600256 | Pass | The target | 15 of 18 clean dips seen |
| TIC 459981676 | Pass | The target | 14 of 26 clean dips seen |
| TIC 264402311 | Pass | The target | 13 of 15 clean dips seen |
| TIC 356699892 | Pass | The target | 10 of 15 clean dips seen |
| TIC 140864913 | Pass | The target | 6 of 9 clean dips seen |
| TIC 154906775 | Unclear | Can't tell | Weak dips, and a star 8.6 arcsec away could be the source |
| TIC 229616260 | Unclear | The target | Weak dips |
| TIC 424426625 | Unclear | The target | Weak dips |

Unclear means these checks can't settle it. It isn't evidence against a planet. A pass doesn't confirm one.

## TIC 229616260

Five predicted dips fall in sectors that have a QLP light curve but no TESS-SPOC one, so the original search didn't use them. I fixed the test before opening them. Together they are 0.027 ± 0.019% deep. The same QLP measurement gives 0.087 ± 0.012% in the sectors that were searched.

The light in those five sectors is noisy, and the dip in sector 73 comes out as a brightening. Without that sector the depth is 0.043 ± 0.020%. I'd treat this as a reason for more checking. It doesn't rule the planet out.

## Two earlier dates

The rediscoveries list credits TIC 315906324 to Jütte and HIP 98645 (TIC 233297754) to Oberg. Both were on [my GitHub](https://github.com/NaelisSegal/planet-search) first, as far as I can tell:

- HIP 98645, 70.94 days: 27 December 2026, 09:13 UTC. The Skydex entry is from 31 December.
- TIC 315906324, 62.648 days: 30 December 2026, 19:14 UTC. Jütte's Zenodo record was created at 19:24 UTC the same day.

These were independent finds, and three searches agreeing is good news for both signals.

Claude (Anthropic) helped with the analysis.
