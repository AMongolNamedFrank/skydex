---
parent: roman-1046-four-eclipsing-pairs
id: eb2-second-eclipse
title: EB2 has a second, shallow eclipse, so its 6.6466-day orbit is confirmed
kind: follow-up
author: KammaKamma (@KammaKamma)
date: '2027-01-01'
summary: 'ZTF images from 2018 to 2025 show a second eclipse of EB2, 0.046 magnitudes deep. It comes about 1.5 hours before the halfway point of the orbit, so the orbit is slightly stretched.'
reproduce:
  command: python3 findings/followups/roman-1046-four-eclipsing-pairs/code/eb2-second-eclipse/check.py
  files:
  - path: findings/followups/roman-1046-four-eclipsing-pairs/code/eb2-second-eclipse/folded.csv
    label: The numbers in the chart
  - path: findings/followups/roman-1046-four-eclipsing-pairs/code/eb2-second-eclipse/check.py
    label: Folds the ZTF points and measures both eclipses
  - path: findings/followups/roman-1046-four-eclipsing-pairs/code/eb2-second-eclipse/ztf_eb2.csv
    label: ZTF brightness of EB2 in g and r
  data_inputs: ZTF light curves from IRSA
coords:
  ra_deg: 65.53460
  dec_deg: 77.23582
evidence:
- label: Data checked
  value: 1,195 ZTF points in g and r
- label: Period
  value: 6.64662 ± 0.00002 days
- label: Main eclipse
  value: about 0.14 mag deep, centred on HJD 2459306.523 ± 0.003
- label: Second eclipse
  value: 0.046 ± 0.004 mag deep at 0.49 of the orbit, 24 points on 17 nights
viewer_data:
  plot:
    made_from: {"file": "findings/followups/roman-1046-four-eclipsing-pairs/code/eb2-second-eclipse/folded.csv", "x": "orbit_fraction", "y": ["change_mag"], "err": "error"}
    mode: "scatter"
    x_label: "Fraction of the orbit"
    y_label: "Change in magnitude (fainter is down)"
    invert_y: true
    series:
      - label: "Change in magnitude (fainter is down)"
        style: points
        points:
          [[-0.0452, 0.0226, 0.0118], [-0.034, -0.0069, 0.0077], [-0.03, -0.0015, 0.0063], [-0.0253, -0.0094, 0.0117], [-0.0206, -0.0015, 0.0081], [-0.0155, 0.0226, 0.0102], [-0.0097, 0.0364, 0.0074], [-0.0053, 0.1204, 0.0063],
           [0.0006, 0.1415, 0.0067], [0.0045, 0.1276, 0.0114], [0.011, 0.0207, 0.012], [0.0152, 0.0107, 0.0062], [0.0205, 0.0253, 0.0118], [0.0246, -0.011, 0.007], [0.0306, 0.0006, 0.0078], [0.0344, -0.0072, 0.0093],
           [0.0452, -0.0061, 0.0086], [0.0668, 0.0034, 0.004], [0.0925, -0.0014, 0.0036], [0.1198, 0.0007, 0.0042], [0.156, -0.0067, 0.0035], [0.1862, -0.0052, 0.0041], [0.2149, -0.0003, 0.0036], [0.2424, -0.0082, 0.005],
           [0.2771, 0.0075, 0.0033], [0.3021, -0.0028, 0.0033], [0.3324, 0.0006, 0.004], [0.3658, -0.0047, 0.0037], [0.3932, 0.0008, 0.0031], [0.4258, 0.0003, 0.0031], [0.4383, -0.0168, 0.0079], [0.445, 0.0087, 0.0104],
           [0.4501, 0.0096, 0.0073], [0.4544, -0.0018, 0.0099], [0.4602, 0.014, 0.0164], [0.4665, 0.016, 0.0094], [0.4703, -0.0048, 0.007], [0.4749, -0.0043, 0.0083], [0.4807, -0.0201, 0.0089], [0.4855, 0.0403, 0.0081],
           [0.4892, 0.043, 0.009], [0.495, 0.0549, 0.0066], [0.4999, 0.0094, 0.008], [0.5052, 0.0226, 0.0105], [0.511, 0.0143, 0.0091], [0.515, -0.0107, 0.0079], [0.5201, -0.0127, 0.0094], [0.5253, 0.0205, 0.0075],
           [0.531, -0.0041, 0.0093], [0.5337, -0.0128, 0.0098], [0.5426, 0.0049, 0.0052], [0.5667, 0.0022, 0.0043], [0.5965, -0.0043, 0.0043], [0.6252, -0.0007, 0.0032], [0.655, -0.005, 0.0048], [0.6865, 0.0044, 0.0034],
           [0.7169, 0.0017, 0.0034], [0.7441, -0.0093, 0.0035], [0.7756, 0.0032, 0.0034], [0.8085, 0.0047, 0.0035], [0.8332, -0.0007, 0.0033], [0.8661, 0.0054, 0.0036], [0.8931, -0.0001, 0.0037], [0.9241, -0.0064, 0.0039]]
---

## Findings

- The entry gave EB2 (Gaia DR3 551576948741168128) one eclipse per orbit. The same ZTF data also hold a second, shallower one. A blind scan of the rest of the orbit finds it with a signal-to-noise ratio of 11. Nothing else there gets above 3.
- Two eclipses of different depth fit a period of 6.6466 days. Half that period would mix both into one. Even and odd main eclipses are equally deep, which speaks against twice the period.
- The second eclipse comes at 0.4905 of the orbit instead of 0.5. That points to a slightly stretched orbit.
- The main eclipse has the same depth in g and r within the errors. Each eclipse lasts about 3% of the orbit, or 5 hours.
- On 1 January 2027 the star was not in the AAVSO variable star index (VSX).
- There are still no spectra, so the masses are unknown.

Credit: observations by the Zwicky Transient Facility. Analysis by KammaKamma with the AI system Claude (Anthropic).
