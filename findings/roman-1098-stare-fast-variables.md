---
id: roman-1098-stare-fast-variables
name: 15 fast, regular variable stars in two Roman stare fields, one a likely 2.06-hour pair
short_description: 15 stars vary like clockwork every 1.0 to 3.6 hours; one looks like two bodies circling in 2.06
  hours.
claim: 15 stars in two fields watched by Roman for two days each in December 2026 vary smoothly every 1.0 to 3.6
  hours. In 7 of them every second dip differs, as in a tight pair of stars with twice that period. The shortest
  such orbit would be 2.0629 hours; images in another filter from two weeks earlier show the same rhythm.
claim_type: candidate detection
status: candidate
kind: variable-star
uat:
- Periodic variable stars
- Close binary stars
moving: false
batch_count: 15
discoverer: KammaKamma (@KammaKamma)
discovered_date: '2026-12-31'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/roman-1098-stare-fast-variables/bright.webp
    label: F2-17-1559 · at its brightest · average of 10 images
  - src: findings/assets/roman-1098-stare-fast-variables/faint.webp
    label: F2-17-1559 · at its faintest · average of 10 images
  fov_arcsec: 5.6
  scale_label: 5.6 arcsec
coords:
  ra_deg: 136.336775
  dec_deg: -70.452981
  epoch_mjd: 61392.4333
identifiers:
- Roman J090520.83-702710.7
- F2-17-1559 (working name of the star shown)
summary_rows:
- label: stars
  value: '15'
  dim: 13 near RA 136, Dec -70 · 2 near RA 84, Dec -34
- label: star in the chart
  value: F2-17-1559 · 21.9 mag (F129, AB)
  dim: likely orbit 2.0629 ± 0.0001 hours; light changes by about 20% in all
- label: likely pairs
  value: 7 stars
  dim: orbits of 2.06, 2.86, 3.81, 4.59, 5.82, 6.53 and 7.27 hours
- label: seen again
  value: 2 stars
  dim: F2-17-1559 and F2-15-1342 kept the same rhythm on 4 and 5 December 2026
- label: other stars
  value: '8'
  dim: every 1.02 to 2.93 hours; pulsating stars or pairs with equal dips
- label: brightness
  value: 19.4 to 22.8 mag (F129, AB)
  dim: 4 of the 15 are in Gaia DR4
reproduce:
  command: python3 findings/code/roman-1098-stare-fast-variables/check.py
  files:
  - path: findings/code/roman-1098-stare-fast-variables/check.py
    label: Measures every period and the unequal dips from the light curves
  - path: findings/code/roman-1098-stare-fast-variables/catalog.csv
    label: The 15 stars, with periods and Gaia data
  - path: findings/code/roman-1098-stare-fast-variables/earlier.py
    label: Joins the images of 4 and 5 December
  - path: findings/code/roman-1098-stare-fast-variables/light_curves.csv
    label: Light curves of the 15 stars
  - path: findings/code/roman-1098-stare-fast-variables/images_4_5_december.csv
    label: Brightness in the images of 4 and 5 December
  - path: findings/code/roman-1098-stare-fast-variables/lead_folded.csv
    label: The star in the chart, folded on 2.0629 hours
  data_inputs: Public Level 4 source catalogues of Roman WFI programs 1098 (F129) and 1097 (F106, F158, F184), from
    MAST
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope, WFI programs 1097 and 1098
  measured_by: KammaKamma, with the AI system Claude (Anthropic)
  found_by: KammaKamma, with the AI system Claude (Anthropic)
data:
  survey: Roman WFI programs 1097 and 1098
  release: Public data as of 31 December 2026
  usage_rules: Public data via MAST
known_check:
  date: '2026-12-31'
  sources:
  - Gaia DR4 source table, eclipsing binary table and variability classes
  - All Skydex data tables, by position
  - The public roman-1400 lists on GitHub (phyous)
  result: No earlier report found. None of the 15 is in the Gaia DR4 table of eclipsing binaries or in any Skydex
    table. Gaia DR4 flags three as variable. Its automatic classifier sorts F1-7-207 under pulsating and F2-5-791
    under eclipsing stars, without a period. SIMBAD, VizieR and the AAVSO variable star index (VSX) could not be
    reached and were not checked.
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-1098-stare-fast-variables/lead_folded.csv", "x": "orbit_fraction", "y": ["flux_psf"], "line": ["model"], "err": "error"}
    mode: "scatter"
    x_label: "Fraction of the 2.063-hour orbit"
    y_label: "Brightness (normal = 1)"
    series:
      - label: "Measured"
        style: points
        points:
          [[-0.2481, 1.0972, 0.0087], [-0.2407, 1.1, 0.0087], [-0.2362, 1.1058, 0.0087], [-0.2342, 1.0761, 0.0087], [-0.2318, 1.0886, 0.0087], [-0.2258, 1.0955, 0.0087], [-0.224, 1.0834, 0.0087], [-0.2076, 1.0654, 0.0087],
           [-0.2033, 1.0433, 0.0087], [-0.1984, 1.039, 0.0087], [-0.1958, 1.0474, 0.0087], [-0.1938, 1.0558, 0.0087], [-0.1913, 1.0445, 0.0087], [-0.1853, 1.0582, 0.0087], [-0.1835, 1.0561, 0.0087], [-0.1672, 1.0501, 0.0087],
           [-0.1628, 1.0313, 0.0087], [-0.1579, 0.9981, 0.0087], [-0.1553, 1.0277, 0.0087], [-0.1533, 1.0186, 0.0087], [-0.1509, 1.0066, 0.0087], [-0.1456, 1.0324, 0.0087], [-0.1449, 1.0253, 0.0087], [-0.1412, 1.0106, 0.0087],
           [-0.1268, 0.9991, 0.0087], [-0.1224, 0.9682, 0.0087], [-0.1175, 0.9575, 0.0087], [-0.1129, 0.9805, 0.0087], [-0.1105, 0.957, 0.0087], [-0.1052, 0.979, 0.0087], [-0.1045, 0.9707, 0.0087], [-0.1007, 0.9647, 0.0087],
           [-0.0863, 0.9585, 0.0087], [-0.082, 0.924, 0.0087], [-0.0771, 0.9141, 0.0087], [-0.0749, 0.9303, 0.0087], [-0.0725, 0.9362, 0.0087], [-0.07, 0.9331, 0.0087], [-0.0647, 0.9449, 0.0087], [-0.064, 0.9232, 0.0087],
           [-0.0603, 0.9028, 0.0087], [-0.0586, 0.9146, 0.0087], [-0.0459, 0.9185, 0.0087], [-0.0415, 0.8854, 0.0087], [-0.0366, 0.8705, 0.0087], [-0.0345, 0.8953, 0.0087], [-0.0321, 0.922, 0.0087], [-0.0296, 0.8833, 0.0087],
           [-0.0243, 0.9257, 0.0087], [-0.0236, 0.898, 0.0087], [-0.0198, 0.9082, 0.0087], [-0.0181, 0.9018, 0.0087], [-0.01, 0.8938, 0.0087], [-0.0055, 0.908, 0.0087], [-0.0011, 0.8998, 0.0087], [0.0038, 0.8819, 0.0087],
           [0.006, 0.8959, 0.0087], [0.0084, 0.8858, 0.0087], [0.0108, 0.8947, 0.0087], [0.0161, 0.9219, 0.0087], [0.0168, 0.8919, 0.0087], [0.0206, 0.9216, 0.0087], [0.0223, 0.9231, 0.0087], [0.035, 0.9174, 0.0087],
           [0.0393, 0.9015, 0.0087], [0.0442, 0.8985, 0.0087], [0.0464, 0.8968, 0.0087], [0.0488, 0.9094, 0.0087], [0.0566, 0.9388, 0.0087], [0.0573, 0.9313, 0.0087], [0.0592, 0.9293, 0.0087], [0.061, 0.913, 0.0087],
           [0.0627, 0.9506, 0.0087], [0.0754, 0.9296, 0.0087], [0.0798, 0.9394, 0.0087], [0.0847, 0.9347, 0.0087], [0.0868, 0.9421, 0.0087], [0.097, 0.9833, 0.0087], [0.0977, 0.9704, 0.0087], [0.0996, 0.96, 0.0087],
           [0.1014, 0.9628, 0.0087], [0.1032, 0.9819, 0.0087], [0.1071, 0.9679, 0.0087], [0.1158, 0.9799, 0.0087], [0.1169, 0.9716, 0.0087], [0.1202, 0.9805, 0.0087], [0.1251, 0.9693, 0.0087], [0.127, 0.9926, 0.0087],
           [0.1273, 0.9945, 0.0087], [0.1374, 1.0158, 0.0087], [0.1381, 0.9911, 0.0087], [0.1401, 1.0073, 0.0087], [0.1419, 1.0146, 0.0087], [0.1436, 1.0299, 0.0087], [0.1436, 1.0278, 0.0087], [0.1439, 1.0091, 0.0087],
           [0.1475, 1.0152, 0.0087], [0.1563, 1.0345, 0.0087], [0.1573, 1.0262, 0.0087], [0.1606, 1.0215, 0.0087], [0.1655, 1.0519, 0.0087], [0.1674, 1.0647, 0.0087], [0.1677, 1.0542, 0.0087], [0.1779, 1.0617, 0.0087],
           [0.1786, 1.069, 0.0087], [0.1805, 1.0621, 0.0087], [0.1823, 1.0631, 0.0087], [0.184, 1.0663, 0.0087], [0.184, 1.0772, 0.0087], [0.1879, 1.0715, 0.0087], [0.1967, 1.0741, 0.0087], [0.1977, 1.0728, 0.0087],
           [0.206, 1.1018, 0.0087], [0.2079, 1.1054, 0.0087], [0.2081, 1.0675, 0.0087], [0.2183, 1.0936, 0.0087], [0.219, 1.1007, 0.0087], [0.2209, 1.0953, 0.0087], [0.2227, 1.1072, 0.0087], [0.2245, 1.0895, 0.0087],
           [0.2245, 1.0899, 0.0087], [0.2284, 1.1079, 0.0087], [0.2382, 1.0948, 0.0087], [0.2454, 1.0862, 0.0087], [0.2464, 1.1131, 0.0087], [0.2483, 1.0812, 0.0087], [0.2486, 1.0896, 0.0087], [0.2494, 1.0975, 0.0087],
           [0.2587, 1.1089, 0.0087], [0.2594, 1.1079, 0.0087], [0.2614, 1.1077, 0.0087], [0.2632, 1.1174, 0.0087], [0.2649, 1.1168, 0.0087], [0.2649, 1.1031, 0.0087], [0.2688, 1.0892, 0.0087], [0.2741, 1.1071, 0.0087],
           [0.2786, 1.081, 0.0087], [0.2858, 1.0937, 0.0087], [0.2868, 1.0862, 0.0087], [0.2888, 1.0845, 0.0087], [0.289, 1.0715, 0.0087], [0.2992, 1.073, 0.0087], [0.3018, 1.0678, 0.0087], [0.3053, 1.076, 0.0087],
           [0.3053, 1.0845, 0.0087], [0.3092, 1.0623, 0.0087], [0.3145, 1.0413, 0.0087], [0.319, 1.0576, 0.0087], [0.3262, 1.0664, 0.0087], [0.3273, 1.0478, 0.0087], [0.3292, 1.0529, 0.0087], [0.3294, 1.0509, 0.0087],
           [0.3396, 1.0457, 0.0087], [0.3422, 1.0417, 0.0087], [0.3457, 1.0383, 0.0087], [0.3458, 1.0375, 0.0087], [0.3497, 1.0169, 0.0087], [0.355, 1.0309, 0.0087], [0.3595, 1.0246, 0.0087], [0.3666, 1.0139, 0.0087],
           [0.3677, 1.0258, 0.0087], [0.3696, 1.0046, 0.0087], [0.3699, 1.0054, 0.0087], [0.3717, 1.0171, 0.0087], [0.38, 1.0084, 0.0087], [0.3827, 1.0233, 0.0087], [0.3862, 1.0084, 0.0087], [0.3862, 1.0292, 0.0087],
           [0.3901, 0.9829, 0.0087], [0.3954, 0.9841, 0.0087], [0.3999, 0.99, 0.0087], [0.4071, 0.9632, 0.0087], [0.4101, 0.964, 0.0087], [0.4103, 0.9573, 0.0087], [0.4121, 0.9673, 0.0087], [0.4205, 0.9731, 0.0087],
           [0.4231, 0.9735, 0.0087], [0.4266, 0.956, 0.0087], [0.4266, 0.956, 0.0087], [0.4305, 0.9584, 0.0087], [0.4359, 0.9698, 0.0087], [0.4403, 0.9403, 0.0087], [0.4423, 0.9385, 0.0087], [0.4475, 0.9586, 0.0087],
           [0.4505, 0.9498, 0.0087], [0.4526, 0.953, 0.0087], [0.4609, 0.952, 0.0087], [0.467, 0.9422, 0.0087], [0.4708, 0.9472, 0.0087], [0.471, 0.923, 0.0087], [0.4763, 0.9521, 0.0087], [0.4808, 0.9173, 0.0087],
           [0.4828, 0.9492, 0.0087], [0.4852, 0.9308, 0.0087], [0.4879, 0.9386, 0.0087], [0.4909, 0.9268, 0.0087], [0.493, 0.9198, 0.0087], [0.5013, 0.9312, 0.0087], [0.5075, 0.9168, 0.0087], [0.5114, 0.916, 0.0087],
           [0.5137, 0.9435, 0.0087], [0.5167, 0.9369, 0.0087], [0.5212, 0.9327, 0.0087], [0.5232, 0.922, 0.0087], [0.5256, 0.9352, 0.0087], [0.5284, 0.9363, 0.0087], [0.5314, 0.9163, 0.0087], [0.5316, 0.9437, 0.0087],
           [0.5334, 0.9443, 0.0087], [0.5418, 0.9403, 0.0087], [0.5479, 0.9397, 0.0087], [0.5572, 0.9451, 0.0087], [0.5616, 0.9344, 0.0087], [0.5636, 0.9421, 0.0087], [0.5661, 0.9453, 0.0087], [0.5688, 0.9666, 0.0087],
           [0.5718, 0.943, 0.0087], [0.5721, 0.953, 0.0087], [0.5739, 0.9685, 0.0087], [0.5822, 0.9716, 0.0087], [0.5883, 0.9435, 0.0087], [0.5976, 0.9793, 0.0087], [0.6021, 0.9753, 0.0087], [0.6041, 0.9749, 0.0087],
           [0.6065, 0.9693, 0.0087], [0.6093, 0.998, 0.0087], [0.612, 0.9857, 0.0087], [0.6122, 0.997, 0.0087], [0.6125, 1.0009, 0.0087], [0.6143, 1.0052, 0.0087], [0.6288, 1.0019, 0.0087], [0.638, 1.0232, 0.0087],
           [0.6425, 1.0166, 0.0087], [0.6445, 1.0122, 0.0087], [0.647, 1.0237, 0.0087], [0.6497, 1.0528, 0.0087], [0.6527, 1.0126, 0.0087], [0.6529, 1.0423, 0.0087], [0.6548, 1.0236, 0.0087], [0.6692, 1.0361, 0.0087],
           [0.6784, 1.0605, 0.0087], [0.6829, 1.0539, 0.0087], [0.6849, 1.0595, 0.0087], [0.6874, 1.0614, 0.0087], [0.6931, 1.0313, 0.0087], [0.6934, 1.0774, 0.0087], [0.6952, 1.0805, 0.0087], [0.7096, 1.0729, 0.0087],
           [0.7189, 1.0939, 0.0087], [0.7234, 1.0808, 0.0087], [0.7254, 1.066, 0.0087], [0.7278, 1.0822, 0.0087], [0.7338, 1.095, 0.0087], [0.7356, 1.0934, 0.0087]]
      - label: "Smooth curve"
        style: line
        points:
          [[-0.2481, 1.0879], [-0.2407, 1.0866], [-0.2362, 1.0854], [-0.2318, 1.0839], [-0.224, 1.0805], [-0.2076, 1.0707], [-0.2033, 1.0674], [-0.1984, 1.0635],
           [-0.1938, 1.0596], [-0.1835, 1.0501], [-0.1672, 1.0331], [-0.1533, 1.0175], [-0.1268, 0.9865], [-0.1175, 0.9758], [-0.1105, 0.9679], [-0.1007, 0.9574],
           [-0.0863, 0.9428], [-0.082, 0.9387], [-0.0725, 0.9303], [-0.064, 0.9235], [-0.0586, 0.9195], [-0.0459, 0.9114], [-0.0415, 0.909], [-0.0366, 0.9065],
           [-0.0321, 0.9045], [-0.0243, 0.9017], [-0.0181, 0.9], [-0.01, 0.8985], [-0.0055, 0.8981], [-0.0011, 0.8979], [0.0038, 0.898], [0.0084, 0.8984],
           [0.0108, 0.8987], [0.0168, 0.8998], [0.0223, 0.9013], [0.035, 0.9062], [0.0393, 0.9085], [0.0442, 0.9113], [0.0488, 0.9142], [0.0566, 0.9197],
           [0.0627, 0.9246], [0.0754, 0.9361], [0.0798, 0.9404], [0.0868, 0.9479], [0.0977, 0.9602], [0.1071, 0.9716], [0.1158, 0.9826], [0.1436, 1.0187],
           [0.1573, 1.0362], [0.1677, 1.0487], [0.1779, 1.06], [0.1805, 1.0628], [0.1879, 1.0702], [0.1967, 1.078], [0.206, 1.0852], [0.2081, 1.0867],
           [0.2183, 1.0927], [0.2227, 1.0947], [0.2284, 1.0969], [0.2382, 1.0994], [0.2454, 1.1002], [0.2494, 1.1002], [0.2587, 1.0993], [0.2649, 1.0979],
           [0.2688, 1.0967], [0.2741, 1.0947], [0.2786, 1.0927], [0.2868, 1.0883], [0.289, 1.087], [0.2992, 1.0801], [0.3018, 1.0781], [0.3092, 1.0721],
           [0.319, 1.0636], [0.3294, 1.0537], [0.3396, 1.0436], [0.3717, 1.0106], [0.38, 1.0023], [0.3901, 0.9925], [0.3999, 0.9834], [0.4101, 0.9746],
           [0.4205, 0.9662], [0.4266, 0.9617], [0.4359, 0.9553], [0.4423, 0.9513], [0.4475, 0.9483], [0.4526, 0.9455], [0.4609, 0.9416], [0.467, 0.939],
           [0.4763, 0.9359], [0.4828, 0.9341], [0.4879, 0.933], [0.493, 0.9322], [0.5013, 0.9314], [0.5075, 0.9312], [0.5114, 0.9313], [0.5167, 0.9317],
           [0.5212, 0.9323], [0.5256, 0.9331], [0.5334, 0.9349], [0.5418, 0.9376], [0.5479, 0.9401], [0.5572, 0.9445], [0.5636, 0.9482], [0.5721, 0.9536],
           [0.5822, 0.9609], [0.5883, 0.9659], [0.5976, 0.9739], [0.6041, 0.9798], [0.6143, 0.9898], [0.6288, 1.0047], [0.6548, 1.0321], [0.6692, 1.0466],
           [0.6784, 1.0553], [0.6874, 1.0629], [0.6952, 1.069], [0.7096, 1.0783], [0.7189, 1.0827], [0.7234, 1.0844], [0.7278, 1.0858], [0.7356, 1.0875]]
---

## Plain-language summary

These 15 stars get brighter and fainter again and again, as regularly as a clock, some of them every hour. There are two common reasons. Some stars swell and shrink. Others are two stars so close together that gravity stretches them into egg shapes, and we see them from the side and from the end in turn. In seven of the stars every second dip looks different, which points to the second reason. The fastest of these pairs would need only about two hours for one orbit.

## Introduction

Roman watched two fields for two days each: one near RA 84.1, Dec -33.9 on 29 to 31 December 2026 (226 images), and one near RA 136.3, Dec -70.2 on 18 to 20 December 2026 (254 images), taking a 285-second image in the F129 filter (near-infrared, 1.3 micrometres) about every five minutes, with longer gaps. The images and their source catalogues are public. That covers 13 to 47 cycles for each of these stars. Ordinary pairs of touching stars almost never orbit faster than once in about 5.3 hours, so shorter orbits are of special interest.

## Methods

I matched the public catalogues of all images in both fields, for all 18 detectors, and built a light curve for every object. Shifts common to all stars on a detector were removed using neighbouring steady stars. I searched the point-like stars for smooth, repeating changes. I kept stars with a clear period below four hours and removed those with a period in Gaia DR4. One of these, Gaia DR4 5222184562649890176, served as a check: Gaia gives 1.1982 hours, and I measured 1.1983. To test for unequal dips I compared a model with equal dips and one with unequal dips, separately in the first and second half of the data. I counted a star as a likely pair only if both halves showed the same difference at the same point of the orbit. I also measured each star in the original images at its brightest and faintest; the changes agree with the catalogue values to about 1%.

For some stars Roman program 1097 took images on 4 and 5 December 2026 in other filters. I measured these stars there as a separate test.

## Results

| star | period | likely orbit |
|---|---|---|
| F2-17-1559 (chart) | 1.031 h | 2.0629 h |
| F2-15-1342 | 1.430 h | 2.8594 h |
| F2-4-1037 | 1.907 h | 3.814 h |
| F2-6-1488 | 2.294 h | 4.588 h |
| F1-4-223 | 2.909 h | 5.818 h |
| F2-5-791 | 3.264 h | 6.528 h |
| F2-2-618 | 3.634 h | 7.267 h |

The dips of F2-17-1559 reach 10 and 7% below its average light. On 5 December, 13 days earlier, 17 images in the F184 filter (1.8 micrometres) show the same up and down, almost equally strong (94%). Only one period fits both dates: 2.0629 ± 0.0001 hours for the full orbit. F2-15-1342 was also seen again, on 4 December in two filters, and 2.8594 hours fits all of its data best. F2-5-791 has dips with a flat bottom, so one star seems to pass completely in front of or behind the other. The other eight stars are in `catalog.csv`.

## Discussion

In a 2.06-hour orbit there is only room for small, dense bodies. F2-17-1559 could be two of the smallest stars, or one small star stretched by an unseen white dwarf. The data cannot tell these apart. The star is about as bright in F184 (21.95 mag) as in F129 (21.92 mag), so its light comes from a cool star; a hot star would be several tenths of a magnitude fainter in F184. That, the alternating dips and the equal strength in both filters speak against a pulsating star, which would be hotter and bluer at such a short period.

F1-7-207 and F2-6-569 vary every 1.0 and 1.6 hours and are rather blue in Gaia. That fits pulsating stars. The alternation in F1-4-223 is small and is the weakest of the seven.

There is no spectrum and no distance. An image in blue or ultraviolet light, or a spectrum, would show whether F2-17-1559 contains a white dwarf.

## Corrections

None so far.
