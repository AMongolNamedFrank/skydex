---
parent: roman-1007-within-visit-flare-candidates
id: two-particle-hits
title: Both flare candidates are particle hits on the detector, next to faint stars that did not change
kind: correction
author: KammaKamma (@KammaKamma)
date: '2026-12-31'
summary: In the calibrated images both events have a saturated core with a hard edge and no stellar halo, while
  30 stars of similar core size in each image all show one. The faint stars themselves stay equally bright.
images:
  figure: findings/followups/roman-1007-within-visit-flare-candidates/assets/two-particle-hits/comparison.webp
  figure_caption: 'Left: the two sources. Right: a Gaia star with a similar number of saturated pixels in the same
    image. Same non-linear stretch, 31 pixels (3.4″) wide.'
evidence:
- label: Candidate 1 (sid10487605)
  value: 'Light 5 to 6.5 pixels from the centre: 0.022 % of the core. Faintest of 30 stars: 0.385 %, typical star:
    0.748 %'
- label: Candidate 2 (sid7390917)
  value: 'Light 5 to 6.5 pixels from the centre: 0.011 % of the core. Faintest of 30 stars: 0.444 %, typical star:
    0.916 %'
- label: Data checked
  value: Calibrated Level-2 images r0100701001001015005_0003_wfi06_f087 and r0100701001001011007_0004_wfi14_f184
reproduce:
  command: python3 findings/followups/roman-1007-within-visit-flare-candidates/code/two-particle-hits/halo.py IMAGE_cal.asdf
    RA DEC
  data_inputs: Public Roman Level-2 images from MAST; Gaia DR3 positions from IRSA
  files:
  - path: findings/followups/roman-1007-within-visit-flare-candidates/code/two-particle-hits/halo.py
    label: Measures core and halo of the source and of 30 stars
  - path: findings/followups/roman-1007-within-visit-flare-candidates/code/two-particle-hits/halo.csv
    label: All measurements
---

## Findings

The entry already asks whether its two candidates are flares or artefacts. The images answer this: both are charged-particle hits (cosmic rays) that landed close to a faint star.

- **No halo.** A star bright enough to saturate the detector always spreads light around its core. At 5 to 6.5 pixels from the centre these two are at least 17 times fainter than the faintest of 30 comparison stars.
- **Hard edge.** The signal drops from hundreds or more to the sky level within one or two pixels, which the telescope's optics cannot do with light from the sky.
- **The star did not brighten.** The faint star is still visible at its own place beside each hit, with a peak of about 7 units before and during the event. The centre of the hit lies about 4.5 and 3 pixels (0.5″ and 0.35″) away.
- **Flags.** The calibration pipeline marked the cores as saturated. Three or more pixels around them carry the flag for a sudden jump, the usual sign of a particle hit.

## Limits

- The comparison stars were matched by the number of saturated pixels, not by color.
- Only these two sources were checked. This says nothing about the rest of the entry.
- The analysis and this text were made with the help of an AI system, Claude (Anthropic).
