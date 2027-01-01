---
id: roman-j090623-694549-2p2h-eclipsing-pair
name: A faint pair of small stars eclipsing every 2.2 hours
short_description: Two very small, dense objects circle each other in 2.207 hours; one could be a brown dwarf, but
  that is unproven.
claim: A magnitude 23.3 point source at RA 136.59602, Dec -69.76370 loses 40% of its near-infrared light every 2.2070
  ± 0.0002 hours, with a second, shallower dip halfway between. The dips fit two small, dense bodies in a very tight
  orbit.
claim_type: candidate detection
status: candidate
kind: eclipsing-binary
uat:
- Eclipsing binary stars
- Close binary stars
- Low mass stars
moving: false
discoverer: KammaKamma (@KammaKamma)
discovered_date: '2026-12-31'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/roman-j090623-694549-2p2h-eclipsing-pair/normal.webp
    label: Outside the dips · average of 10 images · F129
  - src: findings/assets/roman-j090623-694549-2p2h-eclipsing-pair/dip.webp
    label: In the main dip · average of 10 images · F129
  fov_arcsec: 5.6
  scale_label: 5.6 arcsec
coords:
  ra_deg: 136.596018
  dec_deg: -69.763703
  epoch_mjd: 61392.5671
identifiers:
- Roman J090623.04-694549.3
summary_rows:
- label: orbit
  value: 2.2070 ± 0.0002 hours
  dim: 10 main dips observed over 48 hours
- label: mid-eclipse
  value: MJD 61392.5671 (UTC)
  dim: 18 December 2026; not corrected to the Sun's centre
- label: main dip
  value: 40% deep
  dim: about half an hour from start to end
- label: second dip
  value: 7.5 ± 0.6%
  dim: halfway between main dips, seen over 11 orbits
- label: mean density
  value: 108 g/cm³ (58 to 123)
  dim: about 75 times the Sun's; from the orbit and the fitted sizes
- label: brightness
  value: 23.3 mag (F129, AB)
  dim: no color and no spectrum
reproduce:
  command: python3 findings/code/roman-j090623-694549-2p2h-eclipsing-pair/fit.py
  files:
  - path: findings/code/roman-j090623-694549-2p2h-eclipsing-pair/fit.py
    label: The fit, with error ranges
  - path: findings/code/roman-j090623-694549-2p2h-eclipsing-pair/light_curve.csv
    label: All 254 measurements and the model
  - path: findings/code/roman-j090623-694549-2p2h-eclipsing-pair/fit_start.csv
    label: Starting values
  data_inputs: Public Level 4 source catalogues of Roman WFI program 1098 (F129), from MAST
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope, WFI program 1098
  measured_by: KammaKamma, with the AI system Claude (Anthropic)
  found_by: KammaKamma, with the AI system Claude (Anthropic)
data:
  survey: Roman WFI program 1098
  release: Public data as of 31 December 2026
  usage_rules: Public data via MAST
known_check:
  date: '2026-12-31'
  sources:
  - Gaia DR4 source table, eclipsing binary table and variability classes
  - All Skydex data tables, by position
  - The public roman-1400 lists on GitHub (phyous)
  result: No earlier report found. The object is not in Gaia DR4 and not in any Skydex table. SIMBAD, VizieR and
    the AAVSO variable star index (VSX) could not be reached and were not checked.
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-j090623-694549-2p2h-eclipsing-pair/light_curve.csv", "x": "orbit_fraction", "y": ["flux_psf"], "line": ["model"], "err": "error"}
    mode: "scatter"
    x_label: "Fraction of the 2.207-hour orbit"
    y_label: "Brightness (normal = 1)"
    series:
      - label: "Measured"
        style: points
        points:
          [[-0.2497, 1.026, 0.0183], [-0.2495, 1.0029, 0.0183], [-0.249, 1.0084, 0.0183], [-0.2489, 0.9724, 0.0183], [-0.2477, 1.0594, 0.0183], [-0.243, 1.0319, 0.0183], [-0.2392, 1.0201, 0.0183], [-0.2374, 1.012, 0.0183],
           [-0.2286, 1.0079, 0.0183], [-0.2273, 0.9775, 0.0183], [-0.2119, 1.034, 0.0183], [-0.2117, 1.0587, 0.0183], [-0.2112, 1.0041, 0.0183], [-0.2111, 1.0383, 0.0183], [-0.2099, 1.019, 0.0183], [-0.2014, 1.0497, 0.0183],
           [-0.1996, 1.0032, 0.0183], [-0.1908, 1.0047, 0.0183], [-0.1895, 0.9921, 0.0183], [-0.1741, 1.0521, 0.0183], [-0.1739, 0.976, 0.0183], [-0.1734, 1.0289, 0.0183], [-0.1733, 1.0044, 0.0183], [-0.1721, 0.9943, 0.0183],
           [-0.1636, 1.0154, 0.0183], [-0.1618, 1.0048, 0.0183], [-0.153, 0.9764, 0.0183], [-0.1517, 0.9999, 0.0183], [-0.1509, 0.9973, 0.0183], [-0.1416, 1.008, 0.0183], [-0.1363, 1.0247, 0.0183], [-0.1361, 1.0312, 0.0183],
           [-0.1356, 0.9899, 0.0183], [-0.1258, 1.0056, 0.0183], [-0.124, 1.0039, 0.0183], [-0.1139, 1.013, 0.0183], [-0.1131, 0.9974, 0.0183], [-0.1038, 0.9723, 0.0183], [-0.1036, 0.9667, 0.0183], [-0.0983, 0.9889, 0.0183],
           [-0.0978, 0.9819, 0.0183], [-0.088, 1.0066, 0.0183], [-0.0781, 0.9818, 0.0183], [-0.0779, 0.9567, 0.0183], [-0.0761, 0.9784, 0.0183], [-0.0753, 0.9912, 0.0183], [-0.07, 0.9854, 0.0183], [-0.066, 0.9276, 0.0183],
           [-0.0658, 0.9902, 0.0183], [-0.0605, 0.97, 0.0183], [-0.06, 0.9603, 0.0183], [-0.0502, 0.8417, 0.0183], [-0.0474, 0.8562, 0.0183], [-0.0401, 0.8417, 0.0183], [-0.0383, 0.7987, 0.0183], [-0.0375, 0.8308, 0.0183],
           [-0.0282, 0.7383, 0.0183], [-0.028, 0.7299, 0.0183], [-0.0227, 0.6678, 0.0183], [-0.0226, 0.697, 0.0183], [-0.0222, 0.7162, 0.0183], [-0.0124, 0.6324, 0.0183], [-0.0096, 0.6502, 0.0183], [-0.0023, 0.5955, 0.0183],
           [-0.0005, 0.6057, 0.0183], [0.0003, 0.6046, 0.0183], [0.0096, 0.626, 0.0183], [0.0097, 0.6431, 0.0183], [0.0151, 0.6216, 0.0183], [0.0152, 0.6617, 0.0183], [0.0156, 0.6471, 0.0183], [0.0254, 0.739, 0.0183],
           [0.0282, 0.732, 0.0183], [0.0355, 0.801, 0.0183], [0.0373, 0.7829, 0.0183], [0.0381, 0.8191, 0.0183], [0.0474, 0.8945, 0.0183], [0.0475, 0.8844, 0.0183], [0.053, 0.8998, 0.0183], [0.0534, 0.9015, 0.0183],
           [0.0632, 0.9612, 0.0183], [0.066, 0.953, 0.0183], [0.0733, 1.0089, 0.0183], [0.0751, 0.9601, 0.0183], [0.0759, 0.9733, 0.0183], [0.0851, 0.9864, 0.0183], [0.0852, 1.0273, 0.0183], [0.0853, 0.9592, 0.0183],
           [0.0908, 0.9652, 0.0183], [0.0912, 0.9729, 0.0183], [0.101, 0.9662, 0.0183], [0.1038, 0.9947, 0.0183], [0.1111, 1.032, 0.0183], [0.1129, 0.9923, 0.0183], [0.1136, 1.0198, 0.0183], [0.1229, 0.9958, 0.0183],
           [0.123, 0.9948, 0.0183], [0.1231, 1.0073, 0.0183], [0.1286, 0.9816, 0.0183], [0.129, 1.0255, 0.0183], [0.1388, 1.0285, 0.0183], [0.1416, 1.0157, 0.0183], [0.1489, 1.0098, 0.0183], [0.1506, 1.0179, 0.0183],
           [0.1514, 0.998, 0.0183], [0.1607, 1.0215, 0.0183], [0.1608, 1.0241, 0.0183], [0.1609, 1.0132, 0.0183], [0.1664, 0.9863, 0.0183], [0.1668, 1.031, 0.0183], [0.1794, 1.0075, 0.0183], [0.1867, 1.0143, 0.0183],
           [0.1884, 0.9964, 0.0183], [0.1892, 1.0233, 0.0183], [0.1985, 0.9946, 0.0183], [0.1986, 1.0157, 0.0183], [0.1987, 1.0314, 0.0183], [0.2042, 1.0454, 0.0183], [0.2046, 1.0171, 0.0183], [0.2172, 1.0009, 0.0183],
           [0.2245, 1.0133, 0.0183], [0.2262, 1.0419, 0.0183], [0.227, 1.0078, 0.0183], [0.2279, 1.0204, 0.0183], [0.2363, 1.0204, 0.0183], [0.2363, 1.0382, 0.0183], [0.2365, 1.0489, 0.0183], [0.2402, 1.054, 0.0183],
           [0.242, 1.0291, 0.0183], [0.2424, 0.9959, 0.0183], [0.255, 1.0413, 0.0183], [0.2622, 1.0181, 0.0183], [0.2648, 1.035, 0.0183], [0.2656, 0.9983, 0.0183], [0.2741, 1.0349, 0.0183], [0.2741, 1.0179, 0.0183],
           [0.2743, 1.0324, 0.0183], [0.278, 1.0136, 0.0183], [0.2798, 1.0271, 0.0183], [0.2802, 1.0278, 0.0183], [0.2927, 0.9873, 0.0183], [0.3, 1.0193, 0.0183], [0.3026, 1.0467, 0.0183], [0.3034, 1.0592, 0.0183],
           [0.3076, 1.0146, 0.0183], [0.3119, 1.0078, 0.0183], [0.3119, 1.0354, 0.0183], [0.3121, 1.0098, 0.0183], [0.3158, 0.9765, 0.0183], [0.3176, 1.0153, 0.0183], [0.318, 1.0176, 0.0183], [0.3305, 1.0314, 0.0183],
           [0.3378, 1.0401, 0.0183], [0.3404, 1.0104, 0.0183], [0.3412, 1.0219, 0.0183], [0.3496, 1.0294, 0.0183], [0.3497, 0.998, 0.0183], [0.3499, 1.0254, 0.0183], [0.3536, 1.007, 0.0183], [0.3554, 0.9927, 0.0183],
           [0.3558, 1.0439, 0.0183], [0.3683, 1.0209, 0.0183], [0.3782, 1.0207, 0.0183], [0.379, 1.0401, 0.0183], [0.3874, 0.9844, 0.0183], [0.3875, 0.9882, 0.0183], [0.3877, 1.0092, 0.0183], [0.3914, 0.9717, 0.0183],
           [0.3931, 1.0313, 0.0183], [0.4061, 0.9953, 0.0183], [0.4102, 0.9998, 0.0183], [0.416, 0.9887, 0.0183], [0.4168, 0.9901, 0.0183], [0.4252, 0.9831, 0.0183], [0.4255, 1.0235, 0.0183], [0.4292, 0.9891, 0.0183],
           [0.4309, 0.9789, 0.0183], [0.4439, 1.0023, 0.0183], [0.448, 1.0382, 0.0183], [0.4486, 1.004, 0.0183], [0.45, 0.9739, 0.0183], [0.4546, 0.9607, 0.0183], [0.463, 1.002, 0.0183], [0.467, 0.9473, 0.0183],
           [0.4687, 0.9663, 0.0183], [0.4817, 0.9447, 0.0183], [0.4839, 0.9383, 0.0183], [0.4858, 0.9525, 0.0183], [0.4864, 0.9169, 0.0183], [0.4878, 0.936, 0.0183], [0.4924, 0.9358, 0.0183], [0.5008, 0.9162, 0.0183],
           [0.5048, 0.9408, 0.0183], [0.5049, 0.9155, 0.0183], [0.5065, 0.9146, 0.0183], [0.5069, 0.9481, 0.0183], [0.5195, 0.9745, 0.0183], [0.5236, 0.9013, 0.0183], [0.5242, 0.9697, 0.0183], [0.5256, 0.91, 0.0183],
           [0.5302, 0.9653, 0.0183], [0.5358, 0.9909, 0.0183], [0.5365, 0.97, 0.0183], [0.5386, 0.9557, 0.0183], [0.5426, 0.98, 0.0183], [0.5443, 0.9686, 0.0183], [0.5447, 1.0091, 0.0183], [0.5573, 0.9925, 0.0183],
           [0.5614, 0.9708, 0.0183], [0.5616, 1.0001, 0.0183], [0.562, 1.0066, 0.0183], [0.5634, 1.0075, 0.0183], [0.568, 1.0026, 0.0183], [0.5736, 1.0242, 0.0183], [0.5764, 0.9494, 0.0183], [0.5804, 0.9938, 0.0183],
           [0.5821, 1.0095, 0.0183], [0.5825, 0.9961, 0.0183], [0.5951, 1.0136, 0.0183], [0.5992, 1.0154, 0.0183], [0.5994, 1.0282, 0.0183], [0.5998, 1.0443, 0.0183], [0.6011, 1.0139, 0.0183], [0.6058, 1.0192, 0.0183],
           [0.6114, 0.9987, 0.0183], [0.6181, 0.9992, 0.0183], [0.6199, 1.0163, 0.0183], [0.6203, 1.0071, 0.0183], [0.6329, 0.9979, 0.0183], [0.637, 0.9847, 0.0183], [0.6371, 1.0365, 0.0183], [0.6376, 1.0046, 0.0183],
           [0.639, 1.0043, 0.0183], [0.6436, 1.0249, 0.0183], [0.6492, 1.0177, 0.0183], [0.6559, 1.0025, 0.0183], [0.6577, 1.0298, 0.0183], [0.6581, 0.9922, 0.0183], [0.6748, 1.0185, 0.0183], [0.6749, 1.0167, 0.0183],
           [0.6754, 0.9992, 0.0183], [0.6755, 0.996, 0.0183], [0.6767, 1.0114, 0.0183], [0.6814, 0.981, 0.0183], [0.687, 1.0272, 0.0183], [0.6958, 0.9949, 0.0183], [0.7126, 1.0372, 0.0183], [0.7127, 1.0226, 0.0183],
           [0.7132, 0.995, 0.0183], [0.7133, 1.0269, 0.0183], [0.7145, 0.9887, 0.0183], [0.7192, 1.0079, 0.0183], [0.7248, 1.0368, 0.0183], [0.7336, 1.0074, 0.0183]]
      - label: "Two-body model"
        style: line
        points:
          [[-0.2497, 1.0179], [-0.2273, 1.0161], [-0.2099, 1.0139], [-0.1908, 1.0108], [-0.1636, 1.0053], [-0.1131, 0.9938], [-0.088, 0.9884], [-0.0779, 0.985],
           [-0.0753, 0.9826], [-0.07, 0.9745], [-0.0658, 0.9649], [-0.0605, 0.9475], [-0.06, 0.9454], [-0.0502, 0.8967], [-0.0474, 0.8788], [-0.0401, 0.8266],
           [-0.0282, 0.736], [-0.0226, 0.6955], [-0.0222, 0.6927], [-0.0124, 0.6369], [-0.0096, 0.6257], [-0.0023, 0.6093], [-0.0005, 0.6084], [0.0003, 0.6083],
           [0.0096, 0.6259], [0.0151, 0.6502], [0.0156, 0.6531], [0.0254, 0.7159], [0.0282, 0.7366], [0.0381, 0.8124], [0.0474, 0.8801], [0.053, 0.9146],
           [0.0534, 0.9168], [0.0632, 0.959], [0.066, 0.9675], [0.0733, 0.9825], [0.0759, 0.9858], [0.0851, 0.9908], [0.1038, 0.9951], [0.1506, 1.007],
           [0.1867, 1.0152], [0.2046, 1.0186], [0.2172, 1.0205], [0.2424, 1.0232], [0.255, 1.0239], [0.2743, 1.0241], [0.2927, 1.0235], [0.3026, 1.0228],
           [0.3305, 1.0197], [0.3554, 1.0159], [0.4168, 1.005], [0.4252, 1.0029], [0.4309, 1.0006], [0.4439, 0.9914], [0.4486, 0.9865], [0.4546, 0.9792],
           [0.4687, 0.9595], [0.4817, 0.9427], [0.4839, 0.9405], [0.4878, 0.9369], [0.4924, 0.9338], [0.5008, 0.9317], [0.5048, 0.9324], [0.5069, 0.9332],
           [0.5195, 0.9434], [0.5256, 0.9508], [0.5447, 0.9767], [0.5573, 0.9905], [0.5634, 0.995], [0.568, 0.9977], [0.5736, 1], [0.5821, 1.002],
           [0.6436, 1.0112], [0.6748, 1.0153], [0.6958, 1.0173], [0.7126, 1.0182], [0.7336, 1.0185]]
---

## Plain-language summary

Two very small stars, or a small star and a failed star called a brown dwarf, seem to race around each other once every 2.2 hours. From Earth we see their orbit nearly edge-on, so each blocks the other's light in turn. The main dip takes away 40% of the light. The pair is so faint that no earlier survey I could check lists it.

## Introduction

Roman watched one field in Carina near RA 136.3, Dec -70.2 for 48 hours on 18 to 20 December 2026 (254 images), taking a 285-second image in the F129 filter (near-infrared, 1.3 micrometres) about every five minutes, with longer gaps. The images and their source catalogues are public. Most stars in tight pairs with periods this short include a white dwarf, the burnt-out core of a star. Pairs of two ordinary small stars, or of a star and a brown dwarf, are known at about two hours but are rare. One example is [ZTF J2020+5033](https://arxiv.org/abs/2307.15729), a brown dwarf circling a small star every 1.9 hours.

## Methods

I built a light curve for every object in the field from Roman's source catalogues and searched for repeating dips. This object was then checked in the images themselves. I fitted a model of two evenly bright discs on a circular orbit, including the 285-second exposure time and a smooth change over the orbit. Error ranges come from refitting 40 resampled light curves.

## Results

- The main dip repeats every 2.2070 hours. Ten were observed.
- The second dip is 7.5 ± 0.6% deep. A dark companion fits much worse (chi-squared 377 against 282 for 254 points).
- The two radii add up to 0.42 of the distance between the bodies (0.40 to 0.46).
- Orbit and sizes give a mean density of 108 g/cm³, with a range of 58 to 123.
- In the images the star keeps its position during the dip, and its light falls by the same 40%.

## Discussion

A white dwarf is about the size of Earth and would be covered or uncovered almost at once. Here the dips are gradual and both bodies are large compared with the orbit, so a white dwarf in the eclipse does not fit. The density matches stars near the lowest possible stellar mass, roughly a tenth of the Sun's.

The cooler body gives off much less light for its size, so it could be a brown dwarf. **This is not proven.** There is no spectrum, no color and no distance, and the data allow either body to be the larger one. An unrelated star hidden in the same point of light would also change the sizes somewhat.

Images in a second filter would show how cool the fainter body is. A spectrum would need one of the largest telescopes.

## Corrections

None so far.
