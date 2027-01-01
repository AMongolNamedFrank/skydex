---
id: roman-1098-stare-shallow-dips
name: Eight stars with shallow, planet-like dips in two Roman stare fields
short_description: Eight stars dim by 3 to 11%, four of them repeatedly. Planets are possible, small or blended
  stars more likely.
claim: Eight stars in two fields watched by Roman for two days each in December 2026 show short dips of only 3 to
  11%. Four dip repeatedly. A large planet could cause some of them, but small companion stars or hidden star pairs
  are more likely.
claim_type: candidate detection
status: candidate
kind: transit-like-dips
uat:
- Transit photometry
- Eclipsing binary stars
moving: false
batch_count: 8
discoverer: KammaKamma (@KammaKamma)
discovered_date: '2026-12-31'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/roman-1098-stare-shallow-dips/normal.webp
    label: F2-8-151 · outside the dips · average of 8 images
  - src: findings/assets/roman-1098-stare-shallow-dips/dip.webp
    label: F2-8-151 · in the dips · average of 8 images
  fov_arcsec: 5.6
  scale_label: 5.6 arcsec
coords:
  ra_deg: 136.134868
  dec_deg: -69.879671
  epoch_mjd: 61392.7188
identifiers:
- Gaia DR4 5222787301176265600
- F2-8-151 (working name of the star shown)
summary_rows:
- label: stars
  value: '8'
  dim: 6 near RA 136, Dec -70 · 2 near RA 84, Dec -34
- label: dip repeatedly
  value: 4 stars
  dim: every 6.1, 7.8, 10.1 and 14.1 hours, or twice that
- label: dip once
  value: 4 stars
  dim: three seen from start to end
- label: depth
  value: 3 to 11%
  dim: 'a Jupiter in front of the Sun: 1%; in front of a small red star: a few %'
- label: brightness
  value: 17.1 to 20.8 mag (F129, AB)
  dim: 5 of the 8 are in Gaia DR4
reproduce:
  command: python3 findings/code/roman-1098-stare-shallow-dips/check.py
  files:
  - path: findings/code/roman-1098-stare-shallow-dips/check.py
    label: Recomputes every dip from the light curves
  - path: findings/code/roman-1098-stare-shallow-dips/catalog.csv
    label: The eight stars, with periods and Gaia data
  - path: findings/code/roman-1098-stare-shallow-dips/dips.csv
    label: All 19 dips, with time, depth and length
  - path: findings/code/roman-1098-stare-shallow-dips/earlier.py
    label: Times the dip of 4 December
  - path: findings/code/roman-1098-stare-shallow-dips/light_curves.csv
    label: Light curves of the eight stars
  - path: findings/code/roman-1098-stare-shallow-dips/images_4_5_december.csv
    label: Brightness in the images of 4 and 5 December
  - path: findings/code/roman-1098-stare-shallow-dips/lead_folded.csv
    label: The star in the chart, folded on 7.761 hours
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
  result: None of the eight is in the Gaia DR4 table of eclipsing binaries or in any Skydex table. Gaia DR4 flags
    F2-8-151 and F2-1-147 as variable; it sorts F2-1-147 under stars with spots or flares and gives no type for
    F2-8-151. Its table of planet transits lists neither. SIMBAD, VizieR and the AAVSO variable star index (VSX)
    could not be reached and were not checked.
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-1098-stare-shallow-dips/lead_folded.csv", "x": "orbit_fraction", "y": ["flux_psf"], "err": "error"}
    mode: "scatter"
    x_label: "Fraction of the orbit"
    y_label: "Brightness (normal = 1)"
    series:
      - label: "Measured"
        style: points
        points:
          [[-0.2465, 0.99941, 0.0042], [-0.2464, 1.0043, 0.0042], [-0.2407, 1.00476, 0.0042], [-0.2358, 1.00508, 0.0042], [-0.2357, 1.00675, 0.0042], [-0.23, 0.99961, 0.0042], [-0.225, 0.99925, 0.0042], [-0.2193, 1.00048, 0.0042],
           [-0.2151, 0.99679, 0.0042], [-0.2143, 1.00126, 0.0042], [-0.2085, 1.00939, 0.0042], [-0.2043, 0.9977, 0.0042], [-0.2035, 1.01139, 0.0042], [-0.1978, 1.01097, 0.0042], [-0.1936, 1.00348, 0.0042], [-0.1928, 1.00097, 0.0042],
           [-0.187, 1.00979, 0.0042], [-0.1828, 1.00509, 0.0042], [-0.182, 1.00682, 0.0042], [-0.1814, 0.99345, 0.0042], [-0.1763, 0.99709, 0.0042], [-0.1721, 1.00709, 0.0042], [-0.1713, 1.00396, 0.0042], [-0.1707, 1.00037, 0.0042],
           [-0.1655, 1.00743, 0.0042], [-0.1613, 1.00416, 0.0042], [-0.1606, 0.99835, 0.0042], [-0.1599, 0.99677, 0.0042], [-0.1548, 1.00254, 0.0042], [-0.1506, 0.99943, 0.0042], [-0.1498, 1.00716, 0.0042], [-0.1492, 0.99634, 0.0042],
           [-0.1399, 1.00007, 0.0042], [-0.1391, 0.99792, 0.0042], [-0.1384, 1.0125, 0.0042], [-0.1291, 1.01115, 0.0042], [-0.1283, 1.00032, 0.0042], [-0.1277, 1.00244, 0.0042], [-0.1259, 0.99926, 0.0042], [-0.1183, 1.00314, 0.0042],
           [-0.1176, 0.99914, 0.0042], [-0.1169, 0.99761, 0.0042], [-0.1152, 1.00833, 0.0042], [-0.1076, 1.00513, 0.0042], [-0.1068, 1.00339, 0.0042], [-0.1062, 0.99676, 0.0042], [-0.1044, 1.00109, 0.0042], [-0.0969, 0.99699, 0.0042],
           [-0.0961, 0.9989, 0.0042], [-0.0954, 1.01255, 0.0042], [-0.0937, 1.00968, 0.0042], [-0.0861, 1.00201, 0.0042], [-0.0853, 0.99739, 0.0042], [-0.0847, 1.00032, 0.0042], [-0.0829, 1.00248, 0.0042], [-0.074, 0.99745, 0.0042],
           [-0.0722, 1.00061, 0.0042], [-0.0632, 1.00873, 0.0042], [-0.0614, 0.99984, 0.0042], [-0.0608, 0.99879, 0.0042], [-0.06, 0.9992, 0.0042], [-0.0569, 1.00531, 0.0042], [-0.0524, 1.00464, 0.0042], [-0.0507, 0.9995, 0.0042],
           [-0.0501, 0.99511, 0.0042], [-0.0461, 0.99825, 0.0042], [-0.0399, 1.00099, 0.0042], [-0.0393, 0.99231, 0.0042], [-0.0354, 0.99187, 0.0042], [-0.0325, 0.99749, 0.0042], [-0.0292, 0.98607, 0.0042], [-0.0286, 0.99105, 0.0042],
           [-0.0246, 0.97945, 0.0042], [-0.0218, 0.9862, 0.0042], [-0.0185, 0.98284, 0.0042], [-0.0179, 0.98189, 0.0042], [-0.0139, 0.98691, 0.0042], [-0.0111, 0.96822, 0.0042], [-0.0077, 0.97107, 0.0042], [-0.0071, 0.96992, 0.0042],
           [-0.0032, 0.97138, 0.0042], [-0.0013, 0.96717, 0.0042], [-0.0003, 0.96531, 0.0042], [0.0037, 0.97475, 0.0042], [0.0076, 0.9736, 0.0042], [0.0094, 0.9782, 0.0042], [0.0104, 0.96983, 0.0042], [0.0144, 0.96826, 0.0042],
           [0.0183, 0.97432, 0.0042], [0.0202, 0.97182, 0.0042], [0.0212, 0.97297, 0.0042], [0.0251, 0.98322, 0.0042], [0.0255, 0.98529, 0.0042], [0.0291, 0.97931, 0.0042], [0.0309, 0.98532, 0.0042], [0.0319, 0.97989, 0.0042],
           [0.0359, 0.98381, 0.0042], [0.0362, 0.98777, 0.0042], [0.0398, 1.00006, 0.0042], [0.0417, 0.9984, 0.0042], [0.0427, 0.99323, 0.0042], [0.0466, 0.99532, 0.0042], [0.047, 1.00332, 0.0042], [0.0506, 1.00164, 0.0042],
           [0.0524, 0.99623, 0.0042], [0.0534, 0.99334, 0.0042], [0.0574, 1.00222, 0.0042], [0.0577, 0.99716, 0.0042], [0.0632, 1.00792, 0.0042], [0.0642, 1.00982, 0.0042], [0.0681, 0.99615, 0.0042], [0.0685, 0.99856, 0.0042],
           [0.0739, 0.99442, 0.0042], [0.0749, 1.00509, 0.0042], [0.0773, 1.0005, 0.0042], [0.0789, 1.00336, 0.0042], [0.0792, 0.99922, 0.0042], [0.0847, 0.99858, 0.0042], [0.0857, 1.00803, 0.0042], [0.0896, 1.00622, 0.0042],
           [0.09, 1.00896, 0.0042], [0.0954, 1.00496, 0.0042], [0.0964, 0.99724, 0.0042], [0.1004, 0.99986, 0.0042], [0.1007, 1.00138, 0.0042], [0.1061, 1.00224, 0.0042], [0.1072, 0.99217, 0.0042], [0.1111, 0.99921, 0.0042],
           [0.1115, 0.99823, 0.0042], [0.1146, 0.99428, 0.0042], [0.1169, 1.00998, 0.0042], [0.1219, 1.00932, 0.0042], [0.1222, 0.99685, 0.0042], [0.1276, 1.00043, 0.0042], [0.1326, 0.99815, 0.0042], [0.133, 1.00048, 0.0042],
           [0.1353, 0.99965, 0.0042], [0.1384, 0.99911, 0.0042], [0.1437, 1.00856, 0.0042], [0.1461, 1.00404, 0.0042], [0.1491, 1.00645, 0.0042], [0.1545, 1.00213, 0.0042], [0.1568, 1.00729, 0.0042], [0.1676, 0.99808, 0.0042],
           [0.1776, 1.00313, 0.0042], [0.178, 0.99404, 0.0042], [0.1783, 0.99617, 0.0042], [0.1887, 0.99408, 0.0042], [0.1891, 0.99978, 0.0042], [0.1995, 0.99614, 0.0042], [0.1998, 1.00475, 0.0042], [0.2102, 0.99586, 0.0042],
           [0.2106, 0.9976, 0.0042], [0.221, 1.00401, 0.0042], [0.2213, 0.99729, 0.0042], [0.2317, 1.00929, 0.0042], [0.2321, 0.99453, 0.0042], [0.2425, 0.99984, 0.0042], [0.2428, 1.002, 0.0042], [0.2532, 1.00767, 0.0042],
           [0.2536, 1.00158, 0.0042], [0.264, 0.99531, 0.0042], [0.2643, 0.99512, 0.0042], [0.2747, 0.99544, 0.0042], [0.2751, 1.00013, 0.0042], [0.2855, 1.01151, 0.0042], [0.2858, 1.01122, 0.0042], [0.2962, 1.00215, 0.0042],
           [0.2966, 0.99764, 0.0042], [0.307, 0.9979, 0.0042], [0.3073, 1.00445, 0.0042], [0.3177, 0.99395, 0.0042], [0.318, 0.99486, 0.0042], [0.3285, 1.00559, 0.0042], [0.3288, 0.99979, 0.0042], [0.345, 1.00068, 0.0042],
           [0.3558, 1.00192, 0.0042], [0.3558, 0.99901, 0.0042], [0.3665, 1.00887, 0.0042], [0.3773, 1.0039, 0.0042], [0.388, 0.99886, 0.0042], [0.3988, 0.99891, 0.0042], [0.3988, 1.01224, 0.0042], [0.4095, 0.99901, 0.0042],
           [0.4095, 0.99848, 0.0042], [0.4203, 1.00018, 0.0042], [0.4203, 1.00902, 0.0042], [0.431, 1.01977, 0.0042], [0.431, 1.00314, 0.0042], [0.4418, 1.00737, 0.0042], [0.4418, 1.00712, 0.0042], [0.4525, 1.00906, 0.0042],
           [0.4525, 1.00044, 0.0042], [0.4633, 0.9981, 0.0042], [0.4633, 0.99963, 0.0042], [0.474, 1.00986, 0.0042], [0.474, 1.00242, 0.0042], [0.4848, 1.00695, 0.0042], [0.4848, 0.9951, 0.0042], [0.4955, 1.00944, 0.0042],
           [0.4955, 0.99922, 0.0042], [0.5115, 0.9996, 0.0042], [0.5187, 0.99675, 0.0042], [0.5222, 1.00987, 0.0042], [0.5243, 0.99556, 0.0042], [0.5294, 1.01289, 0.0042], [0.533, 0.99997, 0.0042], [0.5351, 0.99813, 0.0042],
           [0.5402, 1.00227, 0.0042], [0.5437, 1.01373, 0.0042], [0.5458, 0.99545, 0.0042], [0.5509, 1.0064, 0.0042], [0.5545, 1.00081, 0.0042], [0.5566, 0.99842, 0.0042], [0.5616, 1.00287, 0.0042], [0.5652, 1.00674, 0.0042],
           [0.5673, 1.00003, 0.0042], [0.5724, 1.00035, 0.0042], [0.5759, 0.99566, 0.0042], [0.5781, 0.99669, 0.0042], [0.5831, 1.00106, 0.0042], [0.5867, 1.00178, 0.0042], [0.5888, 1.00281, 0.0042], [0.5939, 1.00045, 0.0042],
           [0.5975, 1.0016, 0.0042], [0.5996, 0.99709, 0.0042], [0.6046, 1.01514, 0.0042], [0.6082, 0.9997, 0.0042], [0.6103, 1.00119, 0.0042], [0.6154, 1.01271, 0.0042], [0.6189, 1.00015, 0.0042], [0.6211, 1.00827, 0.0042],
           [0.6318, 1.00831, 0.0042], [0.639, 0.99835, 0.0042], [0.6426, 1.00195, 0.0042], [0.6461, 1.00354, 0.0042], [0.6533, 0.99751, 0.0042], [0.6569, 1.01136, 0.0042], [0.6641, 0.99781, 0.0042], [0.6676, 0.9997, 0.0042],
           [0.6748, 1.012, 0.0042], [0.6784, 0.99905, 0.0042], [0.6856, 0.99516, 0.0042], [0.6891, 0.9972, 0.0042], [0.6963, 1.00069, 0.0042], [0.6999, 1.01716, 0.0042], [0.7071, 0.99553, 0.0042], [0.7106, 1.00126, 0.0042],
           [0.7178, 1.00161, 0.0042], [0.7214, 0.99612, 0.0042], [0.7321, 1.00098, 0.0042], [0.7378, 0.99549, 0.0042], [0.7428, 1.0002, 0.0042], [0.7485, 1.01028, 0.0042]]
---

## Plain-language summary

When a planet passes in front of its star, the star gets a little dimmer. These eight stars do that. Something small seems to cross them, about a sixth to a third as wide as the star. That could be a giant planet, but also a brown dwarf or a very small star. So this is a list worth checking, not a list of new planets.

## Introduction

Roman watched two fields for two days each: one near RA 84.1, Dec -33.9 on 29 to 31 December 2026 (226 images), and one near RA 136.3, Dec -70.2 on 18 to 20 December 2026 (254 images), taking a 285-second image in the F129 filter (near-infrared, 1.3 micrometres) about every five minutes, with longer gaps. The images and their source catalogues are public. This is enough to catch dips of a few percent in small red stars that are too faint for planet surveys such as TESS.

## Methods

I matched the public catalogues of all images in both fields, for all 18 detectors, and built a light curve for every object. Shifts common to all stars on a detector were removed using neighbouring steady stars. I searched the light curves for single dips and for dips that repeat. I looked at every candidate by eye and averaged the images in and outside the dips. In each case the star itself dims in the images. Stars known as eclipsing in Gaia DR4 were removed.

## Results

| star | depth | dips seen | repeats every |
|---|---|---|---|
| F1-3-44 | 10% | 3 | 10.13 or 20.26 hours |
| F1-3-230 | 2 to 3% | 3 | 14.13 or 28.27 hours |
| F2-18-723 | 3 to 5% | 4 | 12.293 hours, less likely 6.147 |
| F2-8-151 (chart) | 3% | 5 | 7.76 or 15.52 hours |
| F2-1-147 | 4% | 1 | unknown |
| F2-2-287 | 3% | 1, cut by a gap | unknown |
| F2-9-593 | 3% | 1 | unknown |
| F2-14-108 | 3% | 1 | unknown |

F2-18-723 was seen again. On 4 December 2026, two weeks earlier, Roman program 1097 imaged it in the F158 filter (1.6 micrometres), and it dipped by 3.5%. All five dips fit a rhythm of 6.1465 hours to within a minute. The dip is about as deep as in F129, so the crossing body blocks both colors alike.

F2-1-147 has the clearest planet-like shape. Its single dip lasted 2.3 hours and has a flat bottom, as expected when a small body crosses the whole face of a star.

## Discussion

The square root of the depth gives the width of the crossing body compared with the star: about 0.17 to 0.33. Around a star half as wide as the Sun, that is roughly the size of Jupiter or larger. Brown dwarfs and the smallest stars have the same size, so size alone cannot tell them apart.

Two other causes are common. Two similar stars may only graze each other, and then the true period is the longer one. This is favoured for F2-18-723. Or a faint eclipsing pair may lie so close to a brighter star that their light mixes. Roman's images are sharp, but I cannot exclude this. F2-8-151 has a neighbour of similar brightness 1.3 arcseconds away; a small measuring circle around F2-8-151 alone shows the full dip.

None of these would be friendly to life. The repeating ones orbit so closely that they would be extremely hot. Speed measurements of the two brightest stars, F2-1-147 and F2-8-151, would settle their nature, but they are faint and need a large telescope.

## Corrections

None so far.
