---
id: eight-euclid-cluster-arc-candidates
name: "8 More Lensed-Arc Candidates in Euclid Clusters"
batch_count: 8
short_description: "Eight clusters in Euclid DR1 with blue streaks beside the central galaxy, possibly background galaxies bent by gravity"
claim: "Eight galaxy clusters in Euclid DR1 imaging show blue curves or streaks 2.6 to 4.7 arcsec from the central galaxy; they are strong-lens candidates picked by eye, none passes a strict shape test and no streak has a distance; no match was found in the lists checked on 2 January 2027."
claim_type: new discovery
status: candidate
kind: strong-lens-candidate
uat:
  - Strong gravitational lensing
  - Galaxy clusters
moving: false
discoverer: "Siddharth Bansal (@Sidsolegend)"
discovered_date: "2027-01-02"
viewer: figure
images:
  cutout: null
  fov_arcsec: 14.4
  survey: legacy
  figure: findings/assets/eight-euclid-cluster-arc-candidates/figure.webp
  figure_caption: "E7 to E14 in Euclid, 14.4 arcsec across, north up, east left. Detail is from the VIS image, colour from VIS and H. The galaxy's glow was partly subtracted, which leaves the dark patches."
coords:
  ra_deg: 33.5751
  dec_deg: -51.08965
  epoch_mjd: null
summary_rows:
  - label: "E7 (33.5751 -51.0896)"
    value: "curved blue piece below the galaxy, more pieces farther out"
    dim: "3.1 arcsec out; cluster z 0.46"
  - label: "E8 (56.2054 -50.0620)"
    value: "thin blue curve above"
    dim: "4.2 arcsec out; cluster z 0.44"
  - label: "E9 (79.2649 -50.2994)"
    value: "long blue streak above"
    dim: "4.2 arcsec out; cluster z 0.36"
  - label: "E10 (55.2072 -29.2621)"
    value: "curve at lower left, faint piece opposite"
    dim: "2.6 arcsec out; cluster z 0.34"
  - label: "E11 (65.5836 -45.9620)"
    value: "streak at upper left"
    dim: "3.1 arcsec out; cluster z 0.40"
  - label: "E12 (62.3373 -47.1683)"
    value: "short blue curve at upper right"
    dim: "4.7 arcsec out; cluster z 0.50"
  - label: "E13 (30.1041 -54.1315)"
    value: "faint curve below"
    dim: "3.7 arcsec out; cluster z 0.56"
  - label: "E14 (46.2844 -38.2368)"
    value: "short piece above"
    dim: "2.7 arcsec out; cluster z 0.38"
  - label: "Strict shape test in Euclid VIS"
    value: "0 of 8 pass"
    dim: "E7 and E8 have the bend of a circle around the galaxy, but are too short to pass"
  - label: "Shape grade (A to D)"
    value: "B: E7, E8, E10; C: E11; D: E9, E12, E13, E14"
    dim: "My own scale for Euclid; A needs a redshift or matching images, and none has one"
reproduce:
  command: null
  files:
    - path: findings/code/eight-euclid-cluster-arc-candidates/catalog.csv
      label: "Positions, cluster redshifts and shape measurements"
  repo: null
  data_inputs: "Euclid DR1 VIS and NISP H mosaics; Wen & Han (2024) cluster catalogue; ECLIPSE lens catalogue and Ma et al. (arXiv 2612.39596) for training"
credit:
  observed_by: "ESA Euclid"
  measured_by: "Siddharth Bansal, with AI-assisted analysis (Claude)"
  found_by: "Siddharth Bansal"
data:
  survey: "Euclid"
  release: "Euclid DR1"
  usage_rules: "Public archive data"
known_check:
  date: "2027-01-02"
  sources:
    - "lenscat, DES, DESI, KiDS and ACT lens lists"
    - "ECLIPSE Euclid DR1 lens catalogue"
    - "Euclid DR1 faint-lens catalogue (arXiv 2612.10219)"
    - "Euclid DR1 cluster-lens catalogue (arXiv 2612.39596) and its 33,101 searched fields"
    - "VizieR, 77 strong-lens catalogues within 60 arcsec"
    - "NED"
    - "Web search"
    - "Skydex findings"
  result: "No lens listed within 60 arcsec in the saved lens lists, and no lens entry in NED or VizieR. The galaxies and clusters themselves are catalogued. SIMBAD (Harvard mirror, checked 2 January 2027) lists no lens within 60 arcsec of E7 to E14."
reported_to: null
---

## Plain-language summary
A cluster of galaxies is heavy enough to bend light, so a galaxy far behind it can look stretched into a thin arc. These are eight clusters where sharp pictures from the Euclid space telescope show blue streaks that could be that. I could not find an earlier report of any of them. None is confirmed, and some may turn out to be ordinary galaxies.

## Introduction
This follows [five earlier candidates](https://skydex.org/five-euclid-cluster-arc-candidates) from the same 9,919 clusters. Those clusters lie more than 1 arcmin from every field searched by Ma et al. (arXiv 2612.39596). The first ranking I used was weak, so I replaced it.

## Methods
I trained an image classifier on Euclid pictures of known lens candidates and of ordinary clusters. No training lens was within 1 arcmin of any of the 9,919 clusters. The test was fixed before I saw any result: 133 clusters whose lens was graded A or B by the ECLIPSE experts, against about 2,000 clusters picked at random.

| Ranking | Area under the ROC curve | Graded lenses in the top 5.25% |
|---|---|---|
| Old | 0.549 | 10 of 133 |
| New | 0.983 | 88 of 133 |

Most ECLIPSE lenses are small and sit close to one galaxy, so this test says less about wide arcs.

I then looked at the 210 highest-ranked clusters that I had not seen before and that ECLIPSE does not list. About 65 had something that looked like an arc. 14 of those were already in other lens lists, and I kept these eight as the best of the rest. The image service can return a picture of the wrong place, so I fetched all eight again and checked the position in each file.

Each streak went through the shape test used for the earlier candidates. To pass, a streak must curve around the galaxy, be at least 3.5 arcsec long and be at least 6 times longer than wide.

## Results
| ID | Cluster z | Distance out (arcsec) | Length x width (arcsec) | Bend (a circle gives 1) | Why it does not pass |
|---|---|---|---|---|---|
| E7 | 0.46 | 3.1 | 2.97 x 0.44 | 1.11 +- 0.15 | Middle cut only; at the two lower cuts it merges with the galaxy |
| E8 | 0.44 | 4.2 | 3.45 x 0.34 | 0.85 +- 0.09 | 0.05 arcsec too short to pass |
| E9 | 0.36 | 4.2 | 4.50 x 0.39 | -0.02 +- 0.06 | Straight at the lowest cut |
| E10 | 0.34 | 2.6 | not separable |  | Merges with the galaxy at every cut |
| E11 | 0.40 | 3.1 | 3.25 x 0.39 | 0.43 +- 0.23 | Merges with the galaxy at the lowest cut |
| E12 | 0.50 | 4.7 | 2.96 x 0.42 | 1.94 +- 0.23 | Bends more than a circle around the galaxy would |
| E13 | 0.56 | 3.7 | 2.02 x 0.34 | 0.32 +- 0.11 | Seen at the lowest cut only |
| E14 | 0.38 | 2.7 | 2.14 x 0.25 | 0.38 +- 0.39 | Merges with the galaxy at the two lower cuts |

The Euclid catalogue does not split these streaks from the central galaxies well enough to give any of them a redshift.

## Shape grades
I graded these arcs on 2 January 2027 with my own scale for Euclid images. It is not the scale used by any published lens catalogue.

| Grade | Meaning | Here |
|---|---|---|
| A | A redshift puts the streak behind the cluster, or matching images prove a lens | none |
| B | Good arc shape at 2 or 3 of 3 brightness cuts | E7, E8, E10 |
| C | Good arc shape at 1 cut | E11 |
| D | Looks like an arc by eye only | E9, E12, E13, E14 |

A good shape here means a bend of 0.5 to 1.6 (a circle around the galaxy gives 1) that is at least 3 times its error, a length of at least 2 arcsec, and a length at least 5 times the width. Each streak is measured with and without the central galaxy's light, and the better result counts. The strict test above was run with the central galaxy's light left in. With that light removed, E7 passes it at the lowest cut (5.1 x 0.50 arcsec, bend 0.85 +- 0.13) and E10 at the middle cut (4.4 x 0.52 arcsec, bend 1.30 +- 0.13).

I tested the scale on pictures not used to set it. The expert grades are from Ma et al. (arXiv 2612.39596), for arcs 2 to 6.5 arcsec from the lens. The ordinary clusters are random ones from my own list that I had not looked at.

| Group | Pictures | Grade B | Grade C | Grade D |
|---|---|---|---|---|
| Arcs graded A by experts | 39 | 19 | 5 | 15 |
| Arcs graded B by experts | 30 | 8 | 9 | 13 |
| Ordinary clusters | 50 | 2 | 6 | 42 |

The grades have limits. They measure shape only, so a B is not proof of a lens. About 4% of ordinary clusters get a B, and I looked at several hundred clusters, so some B grades could be chance. Many real arcs get a D, so a D does not rule a lens out. I changed the scale once after seeing how these arcs scored, because removing the galaxy's light was breaking up faint arcs. The thresholds stayed the same, and the test above was run on new pictures after that change.

## Discussion
E7 and E8 are the strongest. Their bends match a circle around the galaxy, and E7 has several blue pieces on the same side. E9 is long but straight, so it could be an edge-on galaxy. E13 and E14 are the faintest and least certain.

The shape test was set up for arcs 6 to 16 arcsec from the galaxy, and these are closer in, where a real arc is shorter. That may be why E7 and E8 fail on length, but it is not evidence that they are arcs. These eight were picked by eye, and I have not measured how often such picks are wrong. A redshift for each streak, higher than its cluster's, would settle it.
