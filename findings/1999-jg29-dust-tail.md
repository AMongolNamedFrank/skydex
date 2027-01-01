---
id: 1999-jg29-dust-tail
name: "(312978) 1999 JG29: an asteroid with a tail"
short_description: "An asteroid known since 1999 had a thin tail pointing away from the Sun in February 2025"
claim: "Six public Dark Energy Camera images from 1 February 2025 show a narrow, straight tail on the asteroid (312978) 1999 JG29. It is at least 17 arcsec long, at position angle 300 +- 1 deg, and points directly away from the Sun. I found no earlier report of it. It is only one night, so this is a candidate until somebody confirms it."
claim_type: new discovery
status: candidate
kind: cometary-activity-candidate
uat:
  - Comets
  - Asteroids
  - Comet tails
moving: true
discoverer: "LINEAR (the asteroid, 1999); Alexandr Andrushevich (aka Alex Andru) (@QuantGeekDev) (the tail)"
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: "findings/assets/1999-jg29-dust-tail/cutout.webp"
  cutout_label: "DECam, six exposures in i and z lined up on the asteroid, 2025-02-01 (north up, east left). The bright object at the top is in the background"
  crosshair: false
  fov_arcsec: 44
  survey: auto
coords:
  ra_deg: 193.63583
  dec_deg: -27.34875
  epoch_mjd: 60707.3752
identifiers:
  - "(312978) 1999 JG29"
summary_rows:
  - label: tail
    value: "at least 17 arcsec long, position angle 300 +- 1 deg"
    dim: "directly away from the Sun was 300.9 deg, back along the orbit 270.4 deg"
  - label: light in the tail
    value: "about 6% of the asteroid's"
    dim: "3 to 18 arcsec out, 4.7 to 7.3% in the six images"
  - label: coma
    value: "none seen"
    dim: "the asteroid is as sharp as the stars on the same chip"
  - label: orbit
    value: "a 3.46 au, e 0.42, i 19.8 deg"
    dim: "Tisserand parameter 2.90; 2.05 au from the Sun, 5 weeks before perihelion on 11 March 2025"
viewer_data:
  plot:
    made_from: {"file": "findings/code/1999-jg29-dust-tail/light_by_direction.csv", "x": "direction_deg", "y": ["light_percent"], "by": "object"}
    mode: "scatter"
    x_label: "Direction from the asteroid (degrees, 0 is north, 90 is east)"
    y_label: "Light in a thin strip (% of the asteroid's)"
    series:
      - label: "1999 JG29"
        style: points
        points:
          [[0, -0.18], [5, 0.06], [10, 0.47], [15, 0.7], [20, 0.41], [25, -0.07], [30, 0.29], [35, 0.69], [40, 0.08],
           [45, 0.31], [50, -0.19], [55, 0.06], [60, -0.23], [65, -0.24], [70, 0.21], [75, -0.16], [80, -0.05], [85, 0.01],
           [90, 0.07], [95, -0.19], [100, 0.16], [105, 0.05], [110, 0.54], [115, 0.3], [120, 0.17], [125, 0.17], [130, -0.47],
           [135, -0.41], [140, 0.25], [145, 0.65], [150, 0.19], [155, 0.06], [160, 0.58], [165, 0.19], [170, 0.15], [175, 0.36],
           [180, 0.06], [185, 0.19], [190, 0.07], [195, -0.13], [200, 0.38], [205, 0.09], [210, -0.1], [215, -0.15], [220, -0.36],
           [225, 0.24], [230, 0.37], [235, 0.35], [240, 0.28], [245, -0.35], [250, -0.02], [255, 0.61], [260, 0.19], [265, -0.58],
           [270, -0.7], [275, -0.23], [280, 0.76], [285, 0.83], [290, -0.46], [295, 2.69], [300, 6.42], [305, 3.89], [310, 1.18],
           [315, 0.48], [320, 0.1], [325, 0.19], [330, 0.03], [335, -0.1], [340, 0.25], [345, 0.29], [350, 0.84], [355, 0.31]]
      - label: "stars"
        style: points
        points:
          [[0, 0.29], [5, 0.13], [10, 0.09], [15, 0.15], [20, 0.04], [25, 0.17], [30, 0.16], [35, 0.12], [40, 0.1],
           [45, 0.2], [50, 0.17], [55, 0.08], [60, 0.12], [65, 0.11], [70, 0.11], [75, 0.16], [80, 0.1], [85, 0.08],
           [90, 0.15], [95, 0.13], [100, 0.09], [105, 0.18], [110, 0.21], [115, 0.14], [120, 0.03], [125, -0.03], [130, 0.07],
           [135, 0.14], [140, 0.16], [145, 0.18], [150, 0.19], [155, 0.19], [160, 0.11], [165, 0.1], [170, 0.17], [175, 0.1],
           [180, 0.08], [185, 0.2], [190, 0.14], [195, 0.14], [200, 0.18], [205, 0.18], [210, 0.19], [215, 0.18], [220, 0.18],
           [225, 0.19], [230, 0.23], [235, 0.07], [240, 0.07], [245, 0.08], [250, 0.13], [255, 0.19], [260, 0.17], [265, 0.18],
           [270, 0.15], [275, 0.11], [280, 0.14], [285, 0.16], [290, 0.1], [295, 0.13], [300, 0.12], [305, 0.11], [310, 0.08],
           [315, 0.18], [320, 0.13], [325, 0.2], [330, 0.14], [335, 0.09], [340, 0.05], [345, 0.16], [350, 0.17], [355, 0.21]]
reproduce:
  command: null
  files:
    - path: findings/code/1999-jg29-dust-tail/measurements.csv
      label: "Time, position, magnitude and tail brightness in each of the six images"
    - path: findings/code/1999-jg29-dust-tail/light_by_direction.csv
      label: "The numbers in the chart: light in a strip 3 to 18 arcsec out, every 5 degrees"
  repo: https://github.com/QuantGeekDev/1999-JG29-tail
  data_inputs: "DECam exposures 1362683, 1362684, 1362686, 1362687, 1362689 and 1362690 from the NOIRLab archive, asteroid positions from JPL Horizons (site W84)"
credit:
  observed_by: "Dark Energy Camera on the Blanco 4-meter telescope at Cerro Tololo, program 2024B-614257 (PI Monteiro-Oliveira)"
  measured_by: "Alexandr Andrushevich (aka Alex Andru)"
  found_by: "Alexandr Andrushevich (aka Alex Andru)"
data:
  survey: "DECam, ZTF"
  release: "NOIRLab archive, public since July 2026"
  usage_rules: "Public data with credit"
known_check:
  date: "2027-01-01"
  sources:
    - "comets-ml and MPML archives"
    - "NASA ADS full text, SkyDex, Zenodo (searched in December 2026)"
    - "JPL: listed as a normal asteroid"
    - "Mommert et al. 2020: on a list of possible dormant comets, no activity seen"
    - "BAA Comet Section: listed since 30 December 2026, from my comets-ml post"
  result: "I found no earlier report of a tail."
reported_to: "Central Bureau for Astronomical Telegrams and comets-ml (2026-12-30), Minor Planet Center activity form (2027-01-01). No answer yet."
---

## Plain-language summary

I noticed that an asteroid known since 1999 has a dust tail in public images from 1 February 2025. That means it may really be a comet.

## Introduction

1999 JG29 is listed as a normal asteroid, about 6 km across if its surface is dark, but the orbit looks a lot like a comet's. Mommert et al. (2020) had it on a list of possible dormant comets and saw no activity.

## Methods

The images were taken for a galaxy cluster study and the asteroid just happened to cross the field. I lined up the six images on the asteroid and measured the light in a thin strip in every direction. Then I did the same with 100 sets of stars from the same images.

## Results

You can see the tail in all six images, which were taken over 21 minutes. It's narrow and straight and has about 6% of the light of the asteroid. Away from the tail no direction has more than 0.9%, and the strongest strip in any of the 100 sets of stars has 3.2%.

It isn't a galaxy in the background - the asteroid moved 13 arcsec between the first and the last image and the tail moved with it. Legacy Survey images of the same spot are empty too. It also isn't a motion trail, which would be only 1.6 arcsec long in one exposure.

## Discussion

I tried ZTF as a second telescope and stacked its images from March to May 2025. There is extra light on the side away from the Sun on 22 of 26 nights, but it's much weaker, so I only count it as support. DECam images from November 2023 and August 2025 show no tail, but they are too shallow to rule out one this faint.

I don't know how long it was active, or if it does this every time it gets close to the Sun. The next perihelion is in August 2031. If you have images of it from January to June 2025 I'd love to see them!

AI was used as part of this project.

## Corrections

- 1 January 2027: my name now stands as Alexandr Andrushevich (aka Alex Andru).
