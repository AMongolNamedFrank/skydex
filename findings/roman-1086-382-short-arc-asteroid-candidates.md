---
id: roman-1086-382-short-arc-asteroid-candidates
name: 382 short-arc asteroid candidates in the Roman ecliptic test field
batch_count: 382
short_description: 382 faint moving dots in Roman test images of 9 October 2026 match no asteroid in the JPL list.
claim: In Roman program 1086 images of 9 October 2026, 382 moving sources match no asteroid in the JPL list. Most
  were followed for under 20 minutes, so they are candidates without orbits.
claim_type: candidate detection
status: candidate
kind: moving-object-tracklet
uat:
- Main belt asteroids
- Asteroids
moving: true
discoverer: KammaKamma (@KammaKamma)
discovered_date: '2026-12-31'
viewer: data-plot
images:
  figure: findings/assets/roman-1086-382-short-arc-asteroid-candidates/random-sample.webp
  figure_caption: Twenty candidates drawn at random, three exposures each, brightest first. The number is the one
    in the candidate name. Two or three of the twenty are doubtful.
coords:
  ra_deg: 312.32
  dec_deg: -20.13
  epoch_mjd: 61322.35
identifiers:
- KK1086-0005 to KK1086-3328 (working names, not consecutive)
summary_rows:
- label: candidates
  value: '382'
  dim: 1160 positions · 357 followed for under 20 minutes, 25 for 31 to 132 minutes
- label: brightness
  value: 22.6 to 24.7 mag AB (F106)
  dim: median 23.9
- label: motion
  value: 3.6 to 34 arcsec per hour
  dim: median 13.5
- label: known asteroids found again
  value: '362'
  dim: about half of the known ones with V 20 to 23 that were covered
- label: image check
  value: 17 to 18 of 20 convincing
  dim: random sample, looked at by eye
reproduce:
  files:
  - path: findings/code/roman-1086-382-short-arc-asteroid-candidates/candidates.csv
    label: 'The 382 candidates: position, time, motion, brightness'
  - path: findings/code/roman-1086-382-short-arc-asteroid-candidates/positions.csv
    label: All 1160 positions with visit, exposure and detector
  data_inputs: Public Roman WFI single-exposure source catalogues and calibrated images, program 1086, F106, from
    MAST
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope, WFI program 1086
  measured_by: KammaKamma, with the AI system Claude (Anthropic)
  found_by: KammaKamma, with the AI system Claude (Anthropic)
data:
  survey: Roman WFI
  release: Public commissioning data, 9 October 2026
  usage_rules: Public data via STScI MAST
known_check:
  date: '2026-12-31'
  sources:
  - JPL Small-Body Identification, as seen from Roman, all 32 visits (December 2026)
  - All Skydex data tables (31 December)
  result: No JPL match. One further track was the published R1086-01 and was removed. The entry with R1086-01 lists
    eight asteroids but gives a position only for that one, so up to seven others may be among these 382. The Minor
    Planet Center file of unlinked observations was not checked.
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-1086-382-short-arc-asteroid-candidates/candidates.csv", "x": "rate_arcsec_h", "y": ["f106_ab_mag"]}
    mode: "scatter"
    x_label: "Speed (arcseconds per hour)"
    y_label: "Brightness, F106 (AB magnitude)"
    invert_y: true
    series:
      - label: "Brightness, F106 (AB magnitude)"
        style: points
        points:
          [[18.25, 24.22], [9.84, 22.61], [12.64, 22.91], [10.93, 23.93], [10.09, 23.31], [13.18, 23.78], [6.87, 23.2], [10.6, 23.94],
           [17.15, 23.93], [21, 23.57], [7.88, 23.98], [11.13, 24.61], [3.62, 24.5], [4.85, 24.17], [8.62, 24.09], [8.04, 23.05],
           [11.49, 24.29], [8.89, 24.22], [14.54, 24.06], [9.46, 24.53], [14.21, 23.76], [10.39, 24.09], [5.67, 23.91], [7.14, 23.75],
           [15.24, 23.83], [13.63, 24.47], [17.97, 23.46], [9.77, 23.74], [13.7, 23.03], [10.09, 23.51], [15.6, 23.44], [11.19, 24],
           [11.34, 23.98], [10.67, 24.05], [4.55, 24.04], [9.42, 23.57], [14.07, 23.69], [4.59, 23.99], [18.57, 23.98], [17.12, 24.27],
           [14.85, 24.07], [16.73, 24.62], [15.71, 23.92], [17.91, 23.85], [11.29, 23.53], [10.32, 23.21], [17.1, 23.17], [9.4, 23.65],
           [9.55, 24.58], [17.74, 24.09], [11.87, 23.89], [4.46, 23.82], [15.24, 23.25], [19.81, 24.45], [8.83, 23.74], [13.74, 24.13],
           [17.82, 24.15], [13.78, 24.36], [18.68, 23.89], [9.71, 23.37], [10.59, 24.21], [11.95, 24.36], [16.64, 24.15], [11.92, 24.17],
           [12.17, 23.67], [18.08, 23.5], [10.81, 24.19], [14.59, 24.66], [10.48, 24.51], [20.08, 24.09], [10.26, 23.73], [13.89, 24.44],
           [11.4, 24.15], [17.88, 23.19], [17.06, 23.72], [10.48, 23.65], [14.25, 23.82], [8.81, 23.45], [25.36, 23.59], [31.88, 23.8],
           [19.84, 23.92], [24.7, 23.65], [13.02, 23.84], [17.74, 23.52], [12.89, 22.9], [16.58, 23.9], [6.16, 24.18], [10.88, 23.61],
           [10.48, 23.92], [14.71, 23.36], [8, 23.67], [5.2, 23.91], [16.43, 24.03], [12.24, 24.22], [12.53, 24.69], [10.23, 23.92],
           [10.41, 24.63], [11.08, 23.1], [9.15, 24.26], [21.83, 23.27], [16.97, 23.82], [10.85, 22.98], [11.98, 24.1], [8.59, 24.07],
           [10.2, 24.17], [8, 23.88], [11.86, 23.64], [11.43, 23.11], [14.22, 23.74], [19.64, 23.89], [10.17, 23.86], [7.05, 23.87],
           [8.76, 23.91], [18.21, 24.17], [13.51, 24.32], [13.23, 24.37], [19.17, 24.17], [17.08, 23.45], [23.1, 23.68], [13.09, 23.92],
           [6.66, 23.89], [17.35, 24.36], [13.1, 23.89], [29.13, 23.84], [16.07, 23.32], [17.03, 24.22], [10.91, 23.47], [11.54, 23.56],
           [10.34, 23.78], [10.22, 23.63], [18.88, 23.95], [14.44, 23.88], [6.75, 24.07], [16.5, 24.06], [9.9, 23.94], [10.36, 23.6],
           [11.18, 23.85], [8.63, 24.09], [10.39, 23.87], [16.77, 23.31], [18.54, 23.89], [19.19, 23.18], [14.39, 23.59], [10.91, 23.32],
           [18.99, 23.12], [19.94, 24.1], [17.34, 23.61], [19.58, 24.53], [14.67, 24.42], [10.4, 23.66], [13.19, 23.56], [14.13, 24.54],
           [13.41, 23.3], [7.3, 23.83], [14.09, 23.36], [13.58, 23.46], [16.67, 24.41], [11.11, 24.02], [13.27, 23.99], [7.79, 23.35],
           [13.5, 24.17], [16.95, 23.83], [9.37, 23.87], [5.16, 24.47], [9.09, 24.16], [17.47, 23.12], [12.69, 24.59], [16.45, 22.91],
           [14.09, 23.6], [9.65, 22.77], [15.83, 23.85], [10.34, 23.97], [15.94, 24.06], [7.44, 24.22], [8.81, 24.44], [12.41, 23.03],
           [24.18, 23.27], [14.84, 24.45], [10.35, 24.48], [15.99, 23.91], [23.62, 23.02], [13.05, 23.76], [17.93, 23.45], [16.63, 24.12],
           [14.1, 24.56], [13.65, 23.61], [16.94, 23.58], [10.93, 24.24], [17.44, 24.65], [12.72, 23.14], [15.2, 23.16], [9.59, 23.41],
           [11.86, 23.71], [15.58, 24.22], [10.18, 24.37], [13.14, 23.81], [10.35, 23.72], [8.91, 24.56], [12.4, 23.02], [10.12, 24.58],
           [14.36, 23.48], [25.8, 23.38], [20.15, 24.09], [25.14, 23.6], [9.73, 23.44], [6.49, 24.47], [15.27, 23.49], [10.39, 23.22],
           [18.83, 24.01], [14.52, 23.23], [34.17, 23.76], [12.04, 23.95], [10.75, 24.25], [12.29, 23.71], [14.61, 23.75], [15.5, 23.91],
           [12.35, 22.97], [14.82, 23.76], [17.87, 23.89], [12.63, 24.46], [19.22, 23.75], [11.38, 24.21], [10.45, 23.37], [12.03, 23.88],
           [14.23, 23.74], [12.07, 24.14], [14.94, 23.26], [10.42, 22.77], [5.67, 24.36], [15.93, 24.59], [10.39, 24.06], [16.21, 23.46],
           [15.84, 23.55], [16.04, 24.05], [10.16, 23.96], [19.95, 23.43], [16.4, 23.41], [16.04, 23.96], [15.08, 23.43], [15.4, 24.29],
           [21.21, 23.75], [10.16, 24.6], [8.43, 23.1], [14.72, 24.22], [16.24, 24.16], [8.69, 24.44], [7.51, 24.43], [10.54, 23.93],
           [15.76, 24.06], [17.26, 24.31], [14.18, 23.07], [18.8, 23.6], [13.05, 23.49], [9.93, 23.88], [16.93, 23.71], [8.95, 23.82],
           [11.69, 23.44], [8.03, 23.1], [17, 22.91], [14.09, 24], [9.61, 23.91], [19.89, 23.76], [13.6, 24.1], [15.44, 24.34],
           [10.67, 24.3], [19.16, 23.94], [13.76, 23.01], [4.86, 23.79], [12.75, 23.69], [19.28, 24.24], [27.22, 23.7], [15.12, 24.16],
           [19.66, 24.35], [11.34, 24.24], [14.06, 24.32], [11.57, 24.06], [10.65, 24.26], [13.53, 23.83], [13.51, 24.26], [6.24, 24.25],
           [17.92, 24.44], [15.96, 23.72], [8.45, 23.76], [16.6, 23.96], [18.06, 24.19], [13.34, 24.31], [19.65, 24.2], [11.15, 24.31],
           [15.65, 23.55], [16.31, 23.58], [10.22, 24.49], [12.27, 23.81], [15.03, 23.64], [10.92, 23.8], [14.79, 23.94], [19.67, 23.38],
           [17.64, 24.6], [15.17, 23.8], [16.76, 24.09], [16.82, 24.36], [16.1, 24.26], [14.5, 24.45], [14.6, 24.45], [16.8, 23.34],
           [13.97, 23.95], [10.12, 23.46], [18.52, 23.37], [18.91, 23.94], [14.78, 24.21], [16.38, 23.92], [20.15, 23.39], [12.22, 23.52],
           [10.25, 24.04], [9.93, 23.45], [15.46, 24.39], [8.42, 24.17], [24.06, 23.27], [16.5, 24.12], [15.39, 23.94], [12.68, 24.19],
           [6.87, 23], [20.04, 23.98], [7.36, 22.81], [16.34, 23.5], [10.9, 24.14], [11.98, 24.42], [17.06, 23.71], [16.09, 23.96],
           [16.12, 23.59], [13.02, 24.58], [14.43, 23.7], [12.46, 24.49], [16.06, 23.8], [17.91, 24.44], [13.28, 23.08], [18, 24],
           [12.86, 24.06], [10.28, 24.47], [26.53, 23.35], [16.83, 23.68], [16.17, 24.43], [12.92, 23.39], [20.53, 23.06], [12.89, 22.79],
           [25.17, 24.01], [16, 23.65], [19.28, 23.74], [11.48, 24.2], [19.1, 23.88], [23.8, 23.96], [18.64, 23.87], [12.03, 23.58],
           [9.58, 23.91], [13.38, 23.34], [11.09, 23.72], [11.39, 24.12], [12.01, 23.73], [13.18, 23.96], [16.67, 23.82], [16.11, 24.03],
           [6.7, 23.4], [12.84, 23.91], [11.48, 24.3], [9.14, 24.44], [15.85, 23.74], [12.05, 24.37], [9.8, 23.63], [14.11, 23.99],
           [11.92, 22.94], [18.97, 23.6], [19.62, 23.8], [12.73, 24.22], [15.49, 23.6], [16.53, 23.42], [10.84, 24.66], [11.12, 23.83],
           [10.14, 24.09], [19.8, 23.73], [10.67, 24.28], [17.19, 24.13], [19.74, 24.18], [12.06, 24.31]]
---

## Plain-language summary

On 9 October 2026 the Roman telescope photographed a strip of sky where many asteroids pass. We followed 754 moving dots through the pictures. The orbit list at JPL explains 362 of them. This entry gives 382 that it does not explain.

## Introduction

Program 1086 took 32 visits of three exposures over five and a half hours, close to the plane of the planets. Two teams have already used it:

- Wilson C. W. Fung published [eight asteroids](https://skydex.org/roman-1086-ecliptic-asteroids) that were checked in the images.
- Another entry gives [three candidates beyond Neptune](https://skydex.org/roman-1086-tno-candidates-cross-visit). Our search ignores such slow objects.

## Methods

We removed every source that stays in place, then linked the rest into straight, steady tracks of at least three exposures. A track had to keep its brightness, move in the direction usual for asteroids in this field, and show an image trail that fits its speed.

Each visit was compared with the known asteroids as seen from the telescope's own position. That matters here: Roman is 1.5 million kilometres from Earth, which shifts a main-belt asteroid by many arcminutes.

## Results

The full list is in the attached tables. The chart shows speed against brightness. Speeds around 13 arcseconds per hour are normal for the main asteroid belt.

## Discussion

These are candidates, and nothing has been sent to the Minor Planet Center.

- **No orbits:** arcs of a few minutes give a direction and a speed, not a distance or a path. The objects cannot be found again from these data alone.
- **Some are false:** in a random sample of 20, two or three were doubtful. For all 382 that would mean roughly 40 to 60.
- **Some may be known:** an asteroid with a poor orbit can be far from its predicted place. Nine tracks with a possible match nearby and one already published were left out, but others may remain.
- **Many are missed:** among asteroids faster than 30 arcseconds per hour only about 11 percent of the known ones were found.
- **Method:** the search and this text were made with the help of an AI system.

**What would settle it:** other observations of the same strip from the nights around 9 October 2026, linked to these positions.

## Corrections
