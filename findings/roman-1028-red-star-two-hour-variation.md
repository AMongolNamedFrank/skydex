---
id: roman-1028-red-star-two-hour-variation
name: A faint red star in Ursa Minor that brightens and fades every two hours
short_description: A star of magnitude 21 varies by about 2.3 percent up and down every 2.007 hours, in one 14-hour
  Roman series.
claim: A faint red star at RA 228.88869, Dec +71.95947 varied by about 2.3 percent up and down with a period of
  2.007 ± 0.009 hours in a 14-hour Roman series on 20 and 21 October 2026. If it is a close pair, the orbit is 4.01
  hours.
claim_type: candidate detection
status: candidate
kind: variable-star
uat:
- Variable stars
- M dwarf stars
moving: false
discoverer: KammaKamma (@KammaKamma)
discovered_date: '2026-12-31'
viewer: data-plot
coords:
  ra_deg: 228.88869
  dec_deg: 71.95947
  epoch_mjd: 61334.19
identifiers:
- Roman program 1028, WFI02, source 246 (this work)
summary_rows:
- label: period
  value: 2.007 ± 0.009 hours
  dim: or 4.01 hours for a close pair · one series of about six cycles
- label: size of the variation
  value: 2.3 percent up and down
  dim: 59 of 72 exposures, F129
- label: brightness
  value: 21.2 mag AB (F129)
  dim: 'Euclid: g 24.6, r 23.1, i 22.1, z 21.5, H 21.0'
- label: not an effect of the camera
  value: 88 percent of the scatter follows the period
  dim: position within the pixel explains 10 percent · ten similar stars on the detector do not show it
reproduce:
  command: python3 findings/code/roman-1028-red-star-two-hour-variation/period.py
  files:
  - path: findings/code/roman-1028-red-star-two-hour-variation/star_used.csv
    label: The numbers in the chart
  - path: findings/code/roman-1028-red-star-two-hour-variation/light_curve.csv
    label: All 72 brightness measurements; used = 0 marks the first 2.2 hours
  - path: findings/code/roman-1028-red-star-two-hour-variation/period.py
    label: Period, error and amplitude
  data_inputs: Public Roman WFI single-exposure source catalogues, program 1028, F129, from MAST
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope, WFI program 1028
  measured_by: KammaKamma, with the AI system Claude (Anthropic)
  found_by: KammaKamma, with the AI system Claude (Anthropic)
data:
  survey: Roman WFI
  release: Public commissioning data, 20 and 21 October 2026
  usage_rules: Public data via STScI MAST
known_check:
  date: '2027-01-01'
  sources:
  - AAVSO variable star index (VSX), 6 arcmin around the star, 1 January 2027
  - Gaia DR3 (18 arcsec around the star)
  - Euclid DR1 wide survey catalogue
  - All Skydex data tables
  result: Not in Gaia DR3. Euclid DR1 lists it as a point source, without variability. Not in Skydex. Not in VSX,
    where the nearest entry is another star 282 arcsec away. SIMBAD could not be reached and was not checked.
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-1028-red-star-two-hour-variation/star_used.csv", "x": "hours_since_2026_10_20_21ut", "y": ["relative_flux"], "fold": 2.007}
    mode: "phase"
    x_label: "Phase, period 2.007"
    y_label: "Relative brightness"
    series:
      - label: "Relative brightness"
        style: points
        points:
          [[0.0018, 0.99436], [0.0385, 0.97915], [0.0492, 0.97724], [0.0625, 0.97684], [0.0753, 0.98572], [0.0915, 0.98267], [0.1287, 0.97141], [0.1389, 0.97036],
           [0.1522, 0.97925], [0.165, 0.96929], [0.1816, 0.98298], [0.2188, 0.97024], [0.2286, 0.99114], [0.2423, 0.97924], [0.2547, 0.97026], [0.2666, 0.97505],
           [0.2713, 0.9864], [0.3089, 0.97587], [0.3187, 0.98301], [0.332, 0.98941], [0.3444, 1.00242], [0.3564, 0.98974], [0.361, 0.99804], [0.3991, 1.00336],
           [0.4089, 0.99047], [0.4341, 1.01343], [0.4461, 1.00236], [0.4622, 1.01464], [0.4888, 1.02055], [0.4986, 1.01069], [0.5238, 1.02308], [0.5358, 1.01312],
           [0.5524, 1.02094], [0.5785, 1.02689], [0.5887, 1.01721], [0.6135, 1.02451], [0.6259, 1.01568], [0.6425, 1.02462], [0.6682, 1.02896], [0.6788, 1.01971],
           [0.7037, 1.02126], [0.7156, 1.0167], [0.7322, 1.01184], [0.7579, 1.01371], [0.769, 1.01227], [0.7796, 1.01377], [0.7934, 1.01612], [0.8053, 1.0038],
           [0.8219, 1.01811], [0.8476, 1.00379], [0.8587, 0.99341], [0.8698, 1.00298], [0.8831, 1.00616], [0.895, 1], [0.9116, 0.99852], [0.9484, 0.99824],
           [0.9595, 0.98897], [0.9728, 0.98969], [0.9852, 0.99411]]
---

## Plain-language summary

A faint red star in the constellation Ursa Minor gets slightly brighter and dimmer about every two hours. The Roman telescope saw this over about six cycles. It is either a small star that spins very fast or two stars in a very close orbit.

## Introduction

In October 2026 Roman photographed the same field 72 times within 14 hours as a camera test. We searched the 4283 sources in it for regular changes. Three other variables in the field were already in Gaia and are not claimed here.

## Methods

The star's brightness in each exposure was compared with steady stars on the same detector. The first 2.2 hours were left out because a slowly fading hot pixel lay under the star. A period search on the remaining 59 exposures gives 2.007 hours. The error comes from repeating the search on 400 random redraws of the data.

## Results

The chart shows the 59 exposures folded on the period. The colors measured by Euclid are those of a red dwarf.

## Discussion

- **Spin or orbit:** a spotted star turning once in 2.007 hours and a close pair orbiting in 4.01 hours fit about equally well.
- **One series only:** the variation has not been seen on another date.
- **Red dwarf is inferred from the colors.** There is no spectrum.
- **Novelty:** the star is not in VSX, the main catalogue of variable stars. SIMBAD could not be checked, so an earlier report elsewhere is still possible.
- **Method:** the search and this text were made with the help of an AI system.

**What would settle it:** a second series on another night, or a spectrum. At i = 22 this needs a large telescope.

## Corrections

- 2026-12-31: The claim gave the orbit of a close pair as 4.02 hours. Twice the measured period is 4.01 hours, as in the rest of the entry.
- 2027-01-01: Checked VSX. The star is not listed there.
