---
parent: gaia-dr4-bh-impostor-triples
id: three-stellar-spectra
title: Three stellar spectra in each of three candidate triples
kind: follow-up
author: "Ning Ye (@Atlearia)"
date: '2027-01-01'
summary: "In TIC 445479192, TIC 368334842 and HD 333425, two sets of absorption lines move in opposite directions on the eclipse clock. A third spectrum follows a longer orbit. Physical association is less certain for HD 333425."
reproduce:
  command: python3 findings/followups/gaia-dr4-bh-impostor-triples/code/three-stellar-spectra/replay.py --download
  files:
    - path: findings/followups/gaia-dr4-bh-impostor-triples/code/three-stellar-spectra/optical_ccf.csv
      label: The numbers in the chart
    - path: findings/followups/gaia-dr4-bh-impostor-triples/code/three-stellar-spectra/README.md
      label: Results and instructions for reproducing the measurements
    - path: findings/followups/gaia-dr4-bh-impostor-triples/code/three-stellar-spectra/PRIOR.md
      label: Earlier candidates, timing evidence and published velocities
    - path: findings/followups/gaia-dr4-bh-impostor-triples/code/three-stellar-spectra/TESTS.md
      label: Target selection, failed tests and simulated controls
    - path: findings/followups/gaia-dr4-bh-impostor-triples/code/three-stellar-spectra/replay.py
      label: Chronological tests of Gaia spectra
    - path: findings/followups/gaia-dr4-bh-impostor-triples/code/three-stellar-spectra/verify.py
      label: Independent velocity search for the two longer orbits
    - path: findings/followups/gaia-dr4-bh-impostor-triples/code/three-stellar-spectra/calcium.py
      label: Predict two calcium lines from a third
    - path: findings/followups/gaia-dr4-bh-impostor-triples/code/three-stellar-spectra/optical.py
      label: LAMOST forecasts and measurements
    - path: findings/followups/gaia-dr4-bh-impostor-triples/code/three-stellar-spectra/doppler.py
      label: Rebuild the three velocity maps
  data_inputs: "Gaia DR4 epoch RVS spectra, orbits, eclipse parameters, positions and photometry. LAMOST DR8, TESS QLP and full-frame images, SuperWASP, ASAS-SN V3 and WISE."
images:
  figure: findings/followups/gaia-dr4-bh-impostor-triples/assets/three-stellar-spectra/doppler.webp
  figure_caption: "Gaia spectra after removing the long-period spectrum. Bright patches on opposite sides of zero show the two directions of orbital motion. The same scale applies to all three rows."
evidence:
  - label: Gaia spectra
    value: "98 usable spectra of three targets. I reserved 45 for the later tests."
  - label: TIC 445479192
    value: "1.148316 d eclipses. Two predicted optical features recovered on separate LAMOST visits."
  - label: TIC 368334842
    value: "3.544639 d eclipses. Pair motion of 9.49 ± 2.05 km/s against 11.13 km/s from the timing fit."
  - label: HD 333425
    value: "2.851587 d eclipses. Both faint tracks recovered in 13 later spectra across 11 visits."
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gaia-dr4-bh-impostor-triples/code/three-stellar-spectra/optical_ccf.csv", "x": "velocity_kms", "line": ["v1", "v2", "v3"]}
    mode: "scatter"
    x_label: "Line-of-sight velocity (km/s)"
    y_label: "Correlation after removing the dominant star"
    series:
      - label: "28 Dec 2017"
        style: line
        points:
          [[-280, -0.0491], [-272, -0.0504], [-264, -0.0515], [-258, -0.0521], [-250, -0.0526], [-220, -0.0531], [-190, -0.0546], [-182, -0.0544],
           [-178, -0.054], [-174, -0.0532], [-168, -0.0515], [-162, -0.0489], [-158, -0.0467], [-152, -0.0425], [-148, -0.0392], [-142, -0.0336],
           [-138, -0.0296], [-124, -0.0149], [-118, -0.0092], [-114, -0.0059], [-112, -0.0044], [-108, -0.0019], [-106, -0.0008], [-102, 0.0008],
           [-100, 0.0014], [-96, 0.0021], [-92, 0.0022], [-86, 0.0016], [-70, -0.0021], [-66, -0.0026], [-64, -0.0026], [-60, -0.0021],
           [-58, -0.0016], [-56, -0.0009], [-54, 0.0001], [-52, 0.0013], [-50, 0.0028], [-48, 0.0045], [-46, 0.0066], [-44, 0.0089],
           [-42, 0.0114], [-40, 0.0143], [-38, 0.0174], [-36, 0.0208], [-34, 0.0245], [-32, 0.0284], [-30, 0.0326], [-28, 0.037],
           [-24, 0.0464], [-22, 0.0514], [-18, 0.0619], [-12, 0.0786], [0, 0.1126], [4, 0.1235], [6, 0.1288], [10, 0.1388],
           [12, 0.1434], [14, 0.1479], [16, 0.1521], [18, 0.156], [20, 0.1596], [22, 0.1629], [24, 0.1659], [26, 0.1685],
           [28, 0.1708], [30, 0.1727], [32, 0.1742], [34, 0.1753], [36, 0.1761], [38, 0.1764], [40, 0.1763], [42, 0.1758],
           [44, 0.1749], [46, 0.1736], [48, 0.172], [50, 0.1699], [52, 0.1675], [54, 0.1648], [56, 0.1617], [58, 0.1583],
           [60, 0.1547], [62, 0.1507], [64, 0.1465], [66, 0.1421], [70, 0.1326], [72, 0.1276], [76, 0.1173], [90, 0.0796],
           [96, 0.0638], [100, 0.0538], [104, 0.0443], [108, 0.0354], [110, 0.0311], [114, 0.0231], [118, 0.0158], [122, 0.0091],
           [126, 0.003], [130, -0.0024], [134, -0.0073], [138, -0.0116], [142, -0.0153], [148, -0.0201], [154, -0.024], [160, -0.0271],
           [164, -0.0288], [168, -0.0302], [176, -0.0326], [186, -0.035], [208, -0.0396], [220, -0.0418], [228, -0.0427], [234, -0.0431],
           [240, -0.0431], [246, -0.0428], [252, -0.0422], [258, -0.0412], [280, -0.0368]]
      - label: "30 Dec 2017"
        style: line
        points:
          [[-280, -0.0556], [-264, -0.0682], [-254, -0.0758], [-246, -0.0814], [-240, -0.085], [-234, -0.088], [-228, -0.09], [-224, -0.0908],
           [-222, -0.0909], [-218, -0.0908], [-214, -0.0901], [-212, -0.0894], [-208, -0.0877], [-206, -0.0866], [-202, -0.0839], [-200, -0.0822],
           [-196, -0.0786], [-192, -0.0743], [-186, -0.0669], [-180, -0.0587], [-166, -0.0383], [-162, -0.0326], [-156, -0.0247], [-150, -0.0177],
           [-146, -0.0137], [-144, -0.0119], [-142, -0.0102], [-138, -0.0073], [-136, -0.006], [-132, -0.0039], [-126, -0.0017], [-120, -0.0004],
           [-114, 0.0001], [-108, 0.0002], [-88, -0.0003], [-66, 0.0005], [-58, 0.0004], [-50, -0.0003], [-42, -0.0016], [-18, -0.0075],
           [-8, -0.0094], [2, -0.0107], [20, -0.0124], [40, -0.0147], [48, -0.0152], [54, -0.0149], [60, -0.0138], [64, -0.0125],
           [66, -0.0116], [70, -0.0094], [74, -0.0064], [78, -0.0026], [80, -0.0004], [84, 0.0047], [86, 0.0076], [90, 0.0142],
           [92, 0.0178], [94, 0.0217], [98, 0.0302], [102, 0.0396], [106, 0.0498], [108, 0.0551], [112, 0.0663], [126, 0.1072],
           [130, 0.1185], [134, 0.1292], [136, 0.1343], [138, 0.1391], [140, 0.1437], [142, 0.1479], [144, 0.1519], [146, 0.1555],
           [148, 0.1587], [150, 0.1616], [152, 0.1641], [154, 0.1662], [156, 0.1679], [158, 0.1692], [160, 0.17], [162, 0.1704],
           [164, 0.1704], [166, 0.17], [168, 0.1691], [170, 0.1678], [172, 0.1662], [174, 0.1641], [176, 0.1616], [178, 0.1588],
           [180, 0.1556], [182, 0.152], [184, 0.1482], [186, 0.1441], [188, 0.1396], [192, 0.1301], [194, 0.125], [198, 0.1143],
           [204, 0.0973], [214, 0.068], [218, 0.0565], [222, 0.0454], [226, 0.0347], [230, 0.0245], [232, 0.0197], [236, 0.0106],
           [240, 0.0022], [244, -0.0054], [248, -0.0121], [252, -0.0181], [256, -0.0233], [258, -0.0256], [262, -0.0296], [266, -0.033],
           [270, -0.0358], [274, -0.038], [280, -0.0403]]
      - label: "29 Oct 2018"
        style: line
        points:
          [[-280, -0.0374], [-276, -0.0306], [-272, -0.0231], [-268, -0.0147], [-264, -0.0055], [-262, -0.0006], [-258, 0.0098], [-254, 0.0211],
           [-250, 0.0332], [-248, 0.0396], [-244, 0.0529], [-238, 0.0741], [-232, 0.0964], [-216, 0.1579], [-210, 0.1799], [-206, 0.1937],
           [-204, 0.2002], [-200, 0.2125], [-198, 0.2182], [-194, 0.2285], [-192, 0.2331], [-190, 0.2373], [-188, 0.2412], [-186, 0.2445],
           [-184, 0.2475], [-182, 0.25], [-180, 0.252], [-178, 0.2536], [-176, 0.2547], [-174, 0.2553], [-172, 0.2554], [-170, 0.2551],
           [-168, 0.2543], [-166, 0.253], [-164, 0.2512], [-162, 0.249], [-160, 0.2463], [-158, 0.2432], [-156, 0.2397], [-154, 0.2357],
           [-152, 0.2314], [-150, 0.2267], [-146, 0.2162], [-144, 0.2105], [-140, 0.1982], [-138, 0.1917], [-134, 0.1782], [-128, 0.1567],
           [-118, 0.12], [-114, 0.1055], [-110, 0.0915], [-106, 0.078], [-102, 0.0653], [-98, 0.0535], [-94, 0.0425], [-90, 0.0325],
           [-86, 0.0236], [-84, 0.0195], [-80, 0.012], [-76, 0.0055], [-74, 0.0026], [-70, -0.0024], [-66, -0.0066], [-62, -0.01],
           [-58, -0.0126], [-52, -0.0152], [-46, -0.0164], [-40, -0.0165], [-36, -0.016], [-30, -0.0147], [-22, -0.012], [-8, -0.0064],
           [0, -0.0035], [8, -0.0014], [14, -0.0004], [24, 0.0003], [46, 0], [64, 0.0002], [72, -0.0004], [78, -0.0015],
           [84, -0.0037], [88, -0.0057], [92, -0.0082], [98, -0.0129], [102, -0.0167], [108, -0.023], [124, -0.0415], [132, -0.0501],
           [140, -0.0576], [146, -0.0624], [150, -0.0652], [156, -0.0689], [182, -0.0828], [210, -0.0996], [220, -0.1049], [228, -0.1081],
           [234, -0.1097], [240, -0.1106], [248, -0.1105], [254, -0.1096], [262, -0.1073], [270, -0.1039], [280, -0.0986]]
---

## What is in the light?

Anton Wilhelm Doos proposed these triples in the [339-object catalogue](https://doi.org/10.5281/zenodo.25327250). Each has a star moving on a long orbit and eclipses repeating much faster. I used the eclipses to predict when one member of the pair should be coming toward us while the other recedes.

**I identify three stellar spectra in each target.** Each row of the figure shows what remains after removing the long-period spectrum. The bright patches on opposite sides trace two stars in the eclipsing pair. Away from eclipse their speeds imply roughly solar masses for both stars, assuming circular orbits seen nearly edge-on.

- **TIC 445479192.** [Wang et al.](https://doi.org/10.3847/1538-4365/adf2a0) and [Han et al.](https://doi.org/10.3847/1538-4365/aeac2d) measured two velocities at a time. Gaia explains why the isolated LAMOST feature switches from the red side on visit 2 to the blue side on visit 3. The two visits sampled nearly the same eclipse phase. As the bright star changed velocity, it blended with a different member of the pair. A forecast for 29 later TESS eclipses had a timing error of 98 seconds RMS, against 504 seconds for a constant period. A competing orbit did better until a timestamp correction reversed their ranking. A separate test of fading during eclipses failed.
- **TIC 368334842.** [Earlier work](https://doi.org/10.5281/zenodo.25668010) already reported timing evidence. The timing fit predicts how fast the eclipsing pair moves around the wider orbit. I measure 9.49 ± 2.05 km/s opposite to the bright star, close to the predicted 11.13 km/s. A separate ground-based timing test fell short.
- **HD 333425.** Both short-period spectra passed the later test. A different model trained on earlier spectra lost to a two-star fit on five later observations. The original prediction for the wider orbit failed. A revised clock predicted the eclipses in ASAS-SN observations across 664 nights. I leave physical association open here.

Of 119 candidates screened, 112 yielded a numerical early score. Only HD 333425 passed every cut for two short-period spectra in the later Gaia data. TIC 445479192 fell just short against a single added spectrum. TIC 368334842 missed a cut on four well-separated visits. Blind reanalyses support both identifications. Only TIC 445479192 has a second spectrograph in this study. In TIC 445479192 and HD 333425, velocities from one calcium line predicted two others. In all three targets I could remove any two of the moving spectra and still measure calcium absorption on the third path. None passed the original full test for common orbital motion.

In a separate search, a fixed calcium line shape recovered all three eclipse periods. A more flexible model missed all three. Of 294,912 simulations with fewer than three stars, 36 passed an initial calcium test. Each false signal was shallower than the corresponding absorption in the real data. These tests do not give an overall false-alarm probability.

Ning Ye directed this analysis with OpenAI Codex assisting numerical work, checks and writing the report. Separate AI sessions handled blind checks and review. No outside expert has reviewed the result.
