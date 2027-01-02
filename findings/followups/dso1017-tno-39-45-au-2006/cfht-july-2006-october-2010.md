---
parent: dso1017-tno-39-45-au-2006
id: cfht-july-2006-october-2010
title: Two CFHT stacks extend DSO1017 from three days to more than four years
kind: follow-up
author: Frank Liao (@AMongolNamedFrank)
date: '2027-01-02'
summary: A July 2006 image stack and an October 2010 stack fit the eleven original positions. A possible link to five Subaru detections in 2016 remains uncertain.
evidence:
- label: July 26, 2006
  value: 5 CFHT g exposures, 2,500 seconds total
- label: October 4, 2010
  value: 2 CFHT i exposures, 820 seconds total
- label: CFHT alone
  value: 13 positions over 1,531 days, radial RMS 0.061 arcsec
- label: Including H344452
  value: 18 positions over 3,632 days, radial RMS 0.110 arcsec
- label: MPC
  value: MPC submission 2027-01-02T09:56:25.004_0000CURk by F. Liao. Accepted at intake. Identification and credit remain with the MPC.
reproduce:
  files:
  - path: findings/followups/dso1017-tno-39-45-au-2006/code/cfht-july-2006-october-2010/positions.psv
    label: Reviewed ADES positions and exposure identifiers
  - path: findings/followups/dso1017-tno-39-45-au-2006/code/cfht-july-2006-october-2010/residuals.csv
    label: Fit residuals in arcseconds with comparison positions labeled
  - path: findings/followups/dso1017-tno-39-45-au-2006/code/cfht-july-2006-october-2010/holdouts.csv
    label: Errors at withheld epochs, with the omitted dates identified
  data_inputs: Retrieve the exposures in the ADES file from CADC or NOIRLab. Use the UTC times, observatory codes and per-coordinate errors. Include light travel time and planetary perturbations. The residual table uses predicted minus measured positions. Refit without the dates in the omit column, then predict those dates. Compare the original DSO1017 positions and MPC isolated tracklet H344452 separately.
---

## New observations

Frank Liao’s original report used eleven exposures from August 19–22, 2006. A search of the CADC archive found two additional dates with the same telescope. The July stack combines MegaPrime images 860077–860081 on CCD 30. On October 4, 2010, images 1248376 and 1248377 on CCD 07 show the later position. Only these two measurements were included in the new submission.

## Checks on the proposed link

Four clean July frames give a position within 0.013 arcsec of the five-frame result despite masking in the fifth frame. The CFHT measurements alone fit a common path over 4.19 years.

The isolated tracklet H344452 contains five Subaru observations on July 5, 2016. When included, these points give a plausible joint fit. A fit leaving out the July 2006 point predicts it within 0.20 arcsec. Leaving out October 2010 instead yields a 6.26 arcsec miss. Withholding the entire Subaru night gives a 32.4 arcsec RMS prediction error.

## Limits and credit

The errors above omit orbit-prediction uncertainty. The small joint residual does not independently verify the Subaru association. Another season could distinguish the solutions. The Subaru positions belong to the original reporters. The 2016 link is a proposal for MPC review. The earlier MPC receipt is 2026-12-31T08:36:34.898_0000CTTg. Frank Liao used Claude and Codex for the archival search and orbit checks.
