---
id: euclid-dr1-ten-arcs-in-bright-galaxies
name: Ten possible gravitational lenses hidden in the glow of bright galaxies
batch_count: 10
short_description: Thin arcs 1 to 3 arcsec from ten bright galaxies appear once the galaxy light is removed from Euclid images.
claim: Euclid DR1 images of ten bright galaxies at redshift 0.07 to 0.21 show arcs or spots 1.3 to 3.4 arcsec from the center
  once the galaxy light is removed. They look like background galaxies bent by gravity. None is in the ECLIPSE list of Euclid
  lenses, lenscat or Skydex. No spectrum exists, so all ten are unconfirmed candidates.
claim_type: candidate detection
status: candidate
kind: strong-lens-candidates
uat:
- Strong gravitational lensing
moving: false
discoverer: KammaKamma (@KammaKamma)
discovered_date: '2027-01-01'
viewer: figure
images:
  figure: findings/assets/euclid-dr1-ten-arcs-in-bright-galaxies/arcs.webp
  figure_caption: The ten galaxies in Euclid visible light, each 10 arcsec wide, north up and east left. Below each, the same
    view with the smooth galaxy light removed.
coords:
  ra_deg: 68.11321
  dec_deg: -26.80073
summary_rows:
- label: clearest arc
  value: J043227.2-264803
  dim: thin arc over about 100 degrees, 2.3 arcsec from the center
- label: most complex
  value: J012020.5-562815 and J233054.4-330600
  dim: features on two or more sides of the center
- label: seven weaker cases
  value: one arc each, 2.1 to 3.1 arcsec from the center
- label: galaxies
  value: redshift 0.07 to 0.21
  dim: from NED
- label: arc brightness
  value: 22.0 to 23.4 mag in Euclid VIS (AB)
  dim: uncertain by about 0.3 mag because of the bright galaxy underneath
reproduce:
  command: python3 findings/code/euclid-dr1-ten-arcs-in-bright-galaxies/arcs.py
  files:
  - path: findings/code/euclid-dr1-ten-arcs-in-bright-galaxies/candidates.csv
    label: The ten galaxies, with redshifts and Euclid tiles
  - path: findings/code/euclid-dr1-ten-arcs-in-bright-galaxies/arcs.csv
    label: Measured position, length and brightness of each feature
  - path: findings/code/euclid-dr1-ten-arcs-in-bright-galaxies/arcs.py
    label: Downloads the public images, removes the galaxy light, measures the arcs and draws the figure
  data_inputs: Public Euclid DR1 MER mosaics in VIS and NISP H, from the IRSA copy on AWS
credit:
  observed_by: ESA Euclid, Euclid Consortium
  measured_by: KammaKamma, with the AI system Claude (Anthropic)
  found_by: KammaKamma, with the AI system Claude (Anthropic)
data:
  survey: Euclid DR1, wide survey
  release: Euclid DR1
  usage_rules: Public data, ESA/Euclid/Euclid Consortium/NASA
known_check:
  date: '2027-01-01'
  sources:
  - ECLIPSE catalogue of Euclid DR1 lenses, all 26,662 rows (Zenodo 19654904)
  - lenscat, a collection of published lenses
  - All Skydex data tables, by position
  - NED
  result: No match. The nearest ECLIPSE row is 140 arcsec away, the nearest lenscat row 232 arcsec. NED lists the galaxies,
    without a lens. SIMBAD and VizieR were down and were not checked.
reported_to: not yet
---

## Plain-language summary

A massive galaxy bends the light of whatever lies behind it, and can stretch a distant galaxy into an arc. In bright nearby galaxies such arcs drown in the glow. We removed that glow from Euclid images and found arcs in ten galaxies. They may be such lenses, but other explanations remain possible.

## Introduction

The Euclid team's list of lens candidates was made without first removing the light of the lens galaxy, so faint arcs close to bright centers can be missing from it.

## Methods

- **Search:** we took about 68,000 galaxies brighter than K = 14 from the 2MASS catalogue, subtracted a smooth model from each Euclid image and ranked what was left. For the fainter galaxies, a small neural network trained for this search did the ranking. We looked at roughly 5,000 of the remainders by eye.
- **Second check:** we downloaded the images of the ten again and removed the galaxy light in two other ways: with elliptical rings, and by subtracting the image turned by 180 degrees. All ten show up both ways.

## Results

| Galaxy | Redshift | Feature | Distance from center (arcsec) | Angle covered | VIS mag | Comment |
|---|---|---|---|---|---|---|
| J012020.5-562815 | 0.133 | upper arc | 3.4 | 47° | 22.8 | with a long tail; brightest galaxy of a cluster |
| | | lower arc | 2.0 | 68° | 23.2 | on the opposite side |
| J043227.2-264803 | 0.128 | arc | 2.3 | 103° | 23.0 | thin and smoothly curved |
| J233054.4-330600 | 0.135 | two spots | 1.3 and 1.6 | | 23.7, about 26 | clear in H; the brighter one is redder than the galaxy |
| | | lower arc | 2.4 | 54° | 23.2 | |
| J032222.2-491829 | 0.070 | arc | 3.1 | 34° | 23.2 | faint, seen in visible light only; in a cluster |
| J020301.1-572647 | 0.212 | arc | 2.9 | 114° | 22.0 | bright, red, nearly straight; near a cluster |
| J044605.8-402134 | 0.118 | arc | 2.1 | 117° | 23.0 | |
| J045206.7-352818 | 0.137 | arc | 2.7 | 57° | 23.4 | |
| J040556.8-300040 | 0.121 | arc | 3.0 | 57° | 23.3 | |
| J044519.6-290226 | 0.148 | arc | 2.7 | 126° | 22.4 | broad; could be part of a ring of the galaxy itself |
| J022503.3-590309 | 0.160 | arc | 2.8 | 56° | 22.5 | next to the radio source PKS 0223-592; our galaxy model fits poorly |

Where an arc is clear enough in H to compare, it is mostly bluer than the galaxy around it. The arc of J020301.1-572647 and the bright spot in J233054.4-330600 are redder.

## Discussion

- **No spectrum:** only a redshift higher than the galaxy's would prove that an arc lies behind it.
- **Other explanations:** a torn-apart companion, a shell, a ring or a small galaxy seen edge-on can look similar. This applies most to J020301.1-572647 and J044519.6-290226.
- **Few counter-images:** a lens often shows light on the opposite side too. Only J012020.5-562815 and J233054.4-330600 do, and we have not found a simple model that explains all their features at once.
- **Mass needed:** a ring 2 to 3 arcsec in radius needs stars moving at about 280 to 380 km/s. That is high even for a massive galaxy, so a surrounding group or cluster would have to help, or the arcs lie outside the true ring.
- **Not complete:** of 20 known Euclid candidates among the brighter galaxies, our search flagged 7.
- **Method:** the search and this text were made with the help of an AI system.

**What would settle it:** a spectrum of each arc, best with an instrument that maps the whole center at once, such as MUSE. J043227.2-264803 is the best place to start.

## Corrections
