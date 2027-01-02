---
id: four-euclid-cluster-arc-candidates
name: "4 More Lensed-Arc Candidates in Euclid Clusters"
batch_count: 4
short_description: "Four clusters in Euclid DR1 with thin curves beside the central galaxy, possibly galaxies bent by gravity"
claim: "Four galaxy clusters in Euclid DR1 imaging show thin curves or streaks 2.6 to 3.9 arcsec from the central galaxy; they are strong-lens candidates picked by eye, none passes a strict shape test and no streak has a distance; no match was found in the lists checked on 2 January 2027."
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
  figure: findings/assets/four-euclid-cluster-arc-candidates/figure.webp
  figure_caption: "E15 to E18 in Euclid, 14.4 arcsec across, north up, east left. Detail is from the VIS image, colour from VIS and H. The galaxy's glow was partly subtracted, which leaves the dark patches."
coords:
  ra_deg: 50.15041
  dec_deg: -34.52153
  epoch_mjd: null
summary_rows:
  - label: "E15 (50.1504 -34.5215)"
    value: "blue and orange curve at lower right"
    dim: "3.3 arcsec out; cluster z 0.40"
  - label: "E16 (46.9825 -48.6620)"
    value: "short curve at lower left"
    dim: "3.3 arcsec out; cluster z 0.48"
  - label: "E17 (61.1103 -34.9913)"
    value: "two thin streaks at right, one above and one below"
    dim: "3.4 arcsec out; cluster z 0.35"
  - label: "E18 (59.9383 -34.8018)"
    value: "wide shallow curve just below the galaxy"
    dim: "2.6 arcsec out; cluster z 0.34"
  - label: "Strict shape test in Euclid VIS"
    value: "0 of 4 pass"
    dim: "E15 bends most consistently around the galaxy, but is too short to pass"
reproduce:
  command: null
  files:
    - path: findings/code/four-euclid-cluster-arc-candidates/catalog.csv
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
    - "Web search by name (E15 and E16 only)"
    - "SIMBAD (Harvard mirror), every object within 60 arcsec"
    - "Skydex findings"
  result: "No lens listed within 60 arcsec in the saved lens lists, the VizieR lens catalogues or SIMBAD. SIMBAD has no entry at all near E15, E16 and E17, and one ordinary galaxy 47 arcsec from E18. The clusters themselves are in the Wen & Han catalogue."
reported_to: null
---

## Plain-language summary
A cluster of galaxies is heavy enough to bend light, so a galaxy far behind it can look stretched into a thin arc. These are four clusters where sharp pictures from the Euclid space telescope show thin curves that could be that. I could not find an earlier report of any of them. None is confirmed, and some may turn out to be ordinary galaxies.

## Introduction
This follows [five](https://skydex.org/five-euclid-cluster-arc-candidates) and then [eight](https://skydex.org/eight-euclid-cluster-arc-candidates) earlier candidates from the same 9,919 clusters. Those clusters lie more than 1 arcmin from every field searched by Ma et al. (arXiv 2612.39596).

## Methods
The clusters were ranked by an image classifier trained on Euclid pictures of known lens candidates and of ordinary clusters. For this round I trained it again after checking the sky position of every picture, because the image service sometimes returns the wrong place. On 133 clusters whose lens was graded A or B by the ECLIPSE experts, against about 2,000 picked at random, it has an area under the ROC curve of 0.982 and puts 86 of the 133 in the top 5.25%. Most of those lenses are small and sit close to one galaxy, so this test says less about wide arcs.

I looked at the next 200 clusters in the ranking, leaving out those I had seen before or that ECLIPSE lists. 36 had something that looked like an arc. One of them was already a known lens, J0435-4943. I picked six of the rest as the best, and these are the four I trust most.

Each streak went through the shape test used for the earlier candidates. To pass, a streak must curve around the galaxy, be at least 3.5 arcsec long and be at least 6 times longer than wide. I ran it at three brightness cuts, with and without the central galaxy's light removed.

## Results
| ID | Cluster z | Distance out (arcsec) | Length x width (arcsec) | Bend (a circle gives 1) | Bend over all usable cuts | Why it does not pass |
|---|---|---|---|---|---|---|
| E15 | 0.40 | 3.3 | 3.04 x 0.52 | 0.71 +- 0.13 | 0.71 to 0.93 | Too short; merges with the galaxy at the two lower cuts unless the galaxy's light is removed |
| E16 | 0.48 | 3.3 | 3.00 x 0.46 | 0.33 +- 0.16 | 0.18 to 0.98 | Too short; the bend depends on the brightness cut |
| E17 | 0.35 | 3.4 | 1.70 x 0.28 | 0.44 +- 0.12 | 0.44 to 0.74 | Lower streak too short, and seen at the lowest cut only; upper streak (3.9 arcsec out) not separable |
| E18 | 0.34 | 2.6 | not separable |  |  | Not separable from the galaxy at any cut |

Lengths, widths and bends are from the lowest brightness cut with the galaxy's light removed. None of the streaks has a redshift.

## Discussion
E15 is the strongest, because its bend stays close to that of a circle around the galaxy at every cut where it can be measured. E16 looks similar but its bend is not stable. E17 rests on two short, faint streaks. E18 is a clear curve by eye, but it sits so close to the galaxy that its shape could not be measured, and it could be part of the galaxy itself.

These four come from further down the ranking than the earlier eight and are weaker as a group. They were picked by eye, and I have not measured how often such picks are wrong. A redshift for each streak, higher than its cluster's, would settle it.
