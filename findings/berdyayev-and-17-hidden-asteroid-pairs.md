---
id: berdyayev-and-17-hidden-asteroid-pairs
name: "Berdyayev and 15 more asteroids that look like hidden pairs"
short_description: "Asteroids listed as single slow spinners seem to be two bodies taking turns to block each other's light"
claim: "Sixteen main-belt asteroids listed as single rotators with periods of 14 to 55 hours are candidate binaries: their TESS light curves show two short dips per orbit, too short for one turning rock. For seven, including (4184) Berdyayev, the dips return in a later TESS season and ZTF alone finds the same orbit. About 3.2% (95% range 1.9 to 5.1%) of asteroids that look slow in TESS are pairs."
claim_type: new candidates
kind: binary asteroid candidate
uat: ["Asteroid satellites", "Main belt asteroids", "Eclipses", "Light curves"]
moving: true
discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: null
identifiers: ["4184 Berdyayev", "16659", "47399", "115170", "16675 Torii", "15027", "35120", "16627", "20967", "12120 Rebeccagrella", "31472", "81152", "41753", "98530", "27543", "43540"]
summary_rows:
  - label: "New candidates"
    value: "16"
    dim: "7 very strong, 9 more graded in the table"
  - label: "Clearest pair"
    value: "(4184) Berdyayev, 17.14 hours"
    dim: "Two bodies of nearly equal size"
  - label: "Searched"
    value: "4,087 asteroids"
    dim: "Listed periods of 10 to 100 hours"
  - label: "Slow-looking asteroids that are pairs"
    value: "About 3.2%"
    dim: "95% range 1.9 to 5.1%, periods of 20 to 100 hours"
viewer_data:
  plot:
    made_from: {"file": "findings/code/berdyayev-and-17-hidden-asteroid-pairs/chart.csv", "x": "turns", "y": ["tess_2018", "tess_2023"]}
    mode: "scatter"
    x_label: "Turns of the 17.1-hour orbit"
    y_label: "Relative brightness of Berdyayev"
    series:
      - label: "TESS 2018"
        style: points
        points:
          [[0.01, 1.1765], [0.03, 1.1835], [0.05, 1.1244], [0.07, 1.108], [0.09, 1.0581], [0.11, 0.9949], [0.13, 0.9938], [0.15, 0.96],
           [0.17, 0.9111], [0.19, 0.8548], [0.21, 0.6777], [0.23, 0.4664], [0.25, 0.4567], [0.27, 0.5661], [0.29, 0.7157], [0.31, 0.8478],
           [0.33, 0.8968], [0.35, 0.9309], [0.37, 1.0039], [0.39, 1.0348], [0.41, 1.0753], [0.43, 1.126], [0.45, 1.1778], [0.47, 1.1994],
           [0.49, 1.1533], [0.51, 1.1992], [0.53, 1.1421], [0.55, 1.1547], [0.57, 1.1585], [0.59, 1.0886], [0.61, 1.0697], [0.63, 0.9764],
           [0.65, 0.9648], [0.67, 0.9262], [0.69, 0.8331], [0.71, 0.6737], [0.73, 0.5727], [0.75, 0.4851], [0.77, 0.5198], [0.79, 0.6932],
           [0.81, 0.8029], [0.83, 0.8919], [0.85, 0.971], [0.87, 0.9822], [0.89, 1.0371], [0.91, 1.0726], [0.93, 1.1142], [0.95, 1.1493],
           [0.97, 1.1456], [0.99, 1.1759]]
      - label: "TESS 2023"
        style: points
        points:
          [[0.01, 1.1754], [0.03, 1.1232], [0.05, 1.1103], [0.07, 1.0835], [0.09, 1.0484], [0.11, 1.0139], [0.13, 0.9958], [0.15, 0.9735],
           [0.17, 0.9393], [0.19, 0.8531], [0.21, 0.7309], [0.23, 0.6074], [0.25, 0.5793], [0.27, 0.6535], [0.29, 0.7244], [0.31, 0.8354],
           [0.33, 0.9107], [0.35, 0.9475], [0.37, 0.9943], [0.39, 1.0381], [0.41, 1.0708], [0.43, 1.1204], [0.45, 1.1239], [0.47, 1.1568],
           [0.49, 1.1595], [0.51, 1.158], [0.53, 1.1497], [0.55, 1.1351], [0.57, 1.0886], [0.59, 1.0707], [0.61, 1.0069], [0.63, 0.9567],
           [0.65, 0.9315], [0.67, 0.9002], [0.69, 0.8317], [0.71, 0.7284], [0.73, 0.6317], [0.75, 0.5524], [0.77, 0.6167], [0.79, 0.7266],
           [0.81, 0.8179], [0.83, 0.9084], [0.85, 0.9622], [0.87, 0.9833], [0.89, 1.0259], [0.91, 1.0523], [0.93, 1.1053], [0.95, 1.0959],
           [0.97, 1.1422], [0.99, 1.127]]
reproduce:
  command: "python3 findings/code/berdyayev-and-17-hidden-asteroid-pairs/analyze.py"
  files:
    - path: findings/code/berdyayev-and-17-hidden-asteroid-pairs/chart.csv
      label: The numbers in the chart
    - path: findings/code/berdyayev-and-17-hidden-asteroid-pairs/pairs.csv
      label: "All 16 candidates with grades, and 7 possible ones"
    - path: findings/code/berdyayev-and-17-hidden-asteroid-pairs/analyze.py
      label: "Folds Berdyayev's light on its orbit"
    - path: findings/code/berdyayev-and-17-hidden-asteroid-pairs/berdyayev_tess.csv
      label: "Berdyayev's TESS brightness in 2018 and 2023"
    - path: findings/code/berdyayev-and-17-hidden-asteroid-pairs/ztf_blind_search.txt
      label: "ZTF search made without the TESS answer"
    - path: findings/code/berdyayev-and-17-hidden-asteroid-pairs/pair_search.py
      label: "The dip and spin search"
    - path: findings/code/berdyayev-and-17-hidden-asteroid-pairs/pair_fraction.py
      label: "Share of slow-looking asteroids that are pairs"
  repo: null
  data_inputs: "TESS light curves of Pal et al. 2020 (TSSYS-DR1), TESS full-frame images, ZTF photometry through Fink, Gaia DR4, Minor Planet Center observations"
credit:
  observed_by: "NASA TESS, ZTF, ESA Gaia, and ATLAS, Catalina, Pan-STARRS and other surveys reporting to the Minor Planet Center"
  measured_by: "Analysis largely by Claude (Anthropic), directed by Naelis; not checked by a professional astronomer"
  found_by: "Light curves and single-body periods: Pal et al. 2020. The pairs: Claude (Anthropic), directed by Naelis. Earlier wide pairs of this kind: Warner, Stephens and Harris. Jancis: first suspected by Barotin and Behrend"
data:
  survey: "TESS, ZTF, Gaia, MPC"
  release: "Public archive data"
  usage_rules: "Public"
known_check:
  date: "2027-01-01"
  sources: ["Johnston's Archive", "Asteroid Lightcurve Database", "JPL Small-Body Database", "Gaia DR4 possible pairs", "Skydex", "arXiv", "web search"]
  result: "None of the 16 is listed as a pair. The Minor Planet Bulletin was checked through lists and web searches, not in full."
reported_to: "not yet"
---

## Plain-language summary

Some asteroids seem to turn very slowly, taking 10 hours to several days. We searched about 4,000 of them in NASA TESS data and found 16 that look like two asteroids circling each other instead. The clearest is Berdyayev, whose light dropped by 30 to 40% twice in every 17.1-hour orbit.

## Introduction

In 2023 the Lucy spacecraft flew past Dinkinesh, which had looked like one slow asteroid, and found a small moon beside it. Our earlier candidate, [Takoyaki](https://skydex.org/6562-takoyaki-binary-candidate), also turned up among the slow spinners. We wanted to know how many others are pairs. Warner, Stephens and Harris found the first such wide pairs from the ground, one at a time.

## Methods

We searched [TESS light curves](https://arxiv.org/abs/2001.05822) of 2,580 asteroids with listed periods of 20 to 100 hours, and 1,507 with 10 to 20 hours. We looked for two short dips per orbit, too short for one turning rock, and for a second, faster spin. We planted fake pairs to measure what the search misses. Then we checked the best ones in later TESS data, Gaia and ground surveys. As a separate test, we searched ZTF measurements for each asteroid's rhythm without using the TESS answer.

## Results

Seven are the strongest. Their dips came back in a later TESS season, and ZTF alone finds the same orbit:

| Asteroid | Orbit | What it looks like |
|---|---|---|
| (4184) Berdyayev | 17.14 hours | Two bodies of nearly equal size |
| (16659) 1993 UH1 | 13.93 hours | Nearly equal |
| (47399) 1999 XK116 | 32.10 hours | Nearly equal |
| (115170) 2003 SF81 | 36.66 hours | Nearly equal |
| (16675) Torii | 20.51 hours | One body turns every 4.73 hours |
| (15027) 1998 UF8 | 23.98 hours | One body turns every 5.45 hours |
| (35120) 1992 EN7 | 28.93 hours | One body turns every 2.86 hours |

Nine more are graded in the attached table, and ZTF finds the orbit of five of them. Seven weaker cases are listed only as possible. For five, the other archives did not back them up. The other two, (34806) 2001 SJ69 and (41107) Ropakov, have dips that are too wide or that a single rock might explain. The search also recovered Takoyaki and three known pairs, and backs up (5420) Jancis, first suspected in 2020.

Allowing for the pairs we would miss, about 3.2% of asteroids that look slow in TESS are pairs (95% range 1.9 to 5.1%).

## Discussion

Most slow asteroids really are single. The pairs we can see are the ones whose orbits happen to line up with us, so many more must be hidden.

Nobody has seen a second body directly, and a few of the fainter candidates may be tumbling rocks. We tightened one of the search rules after seeing some of the curves, and 2003 SF81 scored just below our original cut before later data backed it up.

A telescope of 0.4 to 1 metre could check the best ones. Good chances are 1998 UF8 in March 2027, Torii in August 2027 and Berdyayev in October 2027.
