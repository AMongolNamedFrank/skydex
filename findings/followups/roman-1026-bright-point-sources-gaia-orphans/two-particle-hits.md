---
parent: roman-1026-bright-point-sources-gaia-orphans
id: two-particle-hits
title: Two of the 32 rows, 14388 and 12141, are particle hits on the detector, not sources in the sky
kind: correction
author: KammaKamma (@KammaKamma)
date: '2026-12-31'
summary: In the calibrated image both sources have a saturated core with a hard edge and no stellar halo, while
  30 Gaia stars of similar core size on each detector all show one. The other 30 rows were not examined.
images:
  figure: findings/followups/roman-1026-bright-point-sources-gaia-orphans/assets/two-particle-hits/comparison.webp
  figure_caption: 'Left: the two sources. Right: a Gaia star with a similar number of saturated pixels in the same
    image. Same non-linear stretch, 31 pixels (3.4″) wide.'
evidence:
- label: Row 14388
  value: 'Light 5 to 6.5 pixels from the centre: 0.016 % of the core. Faintest of 30 stars: 0.537 %, typical star:
    0.892 %'
- label: Row 12141
  value: 'Light 5 to 6.5 pixels from the centre: 0.001 % of the core. Faintest of 30 stars: 0.405 %, typical star:
    0.756 %'
- label: Data checked
  value: Calibrated Level-2 images r0102601001001001001_0001_wfi18_f146 and r0102601001001001001_0001_wfi15_f146
reproduce:
  command: python3 findings/followups/roman-1026-bright-point-sources-gaia-orphans/code/two-particle-hits/halo.py
    IMAGE_cal.asdf RA DEC
  data_inputs: Public Roman Level-2 images from MAST; Gaia DR3 positions from IRSA
  files:
  - path: findings/followups/roman-1026-bright-point-sources-gaia-orphans/code/two-particle-hits/halo.py
    label: Measures core and halo of the source and of 30 stars
  - path: findings/followups/roman-1026-bright-point-sources-gaia-orphans/code/two-particle-hits/halo.csv
    label: All measurements
---

## Findings

The entry notes that a single exposure cannot rule out detector effects. For rows 14388 (F146 18.87) and 12141 (18.91) the image shows one: both are charged-particle hits (cosmic rays). That explains why no catalogue lists them.

- **No halo.** A star bright enough to saturate the detector always spreads light around its core. At 5 to 6.5 pixels from the centre these two are at least 33 times fainter than the faintest of 30 comparison stars.
- **Hard edge.** The signal drops from hundreds or more to the sky level within one or two pixels, which the telescope's optics cannot do with light from the sky.
- **Shape.** Row 12141 is a slanted streak a few pixels long, not a round spot.
- **Flags.** The calibration pipeline marked the cores as saturated. Three or more pixels around them carry the flag for a sudden jump, the usual sign of a particle hit.

## Limits

- The comparison stars were matched by the number of saturated pixels, not by color.
- Only these two sources were checked. This says nothing about the rest of the entry.
- The analysis and this text were made with the help of an AI system, Claude (Anthropic).
