---
parent: roman-1007-kepler-field-1p96h-eclipsing-binary
id: program-1043-refines-period
title: 49 days of Roman data favor the 3.91-hour orbit and fix the eclipse spacing to 0.02 seconds
kind: follow-up
author: KammaKamma (@KammaKamma)
date: '2026-12-31'
summary: Program 1043 extends the eclipse record from 13 hours to 49 days. The spacing is 1.956109 ± 0.000006 hours.
  In the same filter, alternate eclipses differ in depth by 0.044 ± 0.009 mag, which favors an orbit of 3.912 hours.
evidence:
- label: Data checked
  value: 860 points, 16 filter and program sets; 14 eclipses from 18 October to 6 December 2026, programs 1007 and
    1043
- label: Eclipse spacing
  value: 1.956109 ± 0.000006 h; T0 = BJD_TDB 2461359.05958
- label: Alternate eclipses
  value: Even ones deeper by 0.044 ± 0.009 mag, compared within each filter
- label: Independent point
  value: 'One F146 exposure from 10 October (program 1087): 0.47 ± 0.04 mag fainter, 0.50 predicted'
reproduce:
  command: python3 findings/followups/roman-1007-kepler-field-1p96h-eclipsing-binary/code/program-1043-refines-period/refit.py
  data_inputs: Public Roman WFI single-exposure source catalogues, programs 1007, 1043 and 1087, from MAST
  files:
  - path: findings/followups/roman-1007-kepler-field-1p96h-eclipsing-binary/code/program-1043-refines-period/refit.py
    label: Period fit and depth comparison
  - path: findings/followups/roman-1007-kepler-field-1p96h-eclipsing-binary/code/program-1043-refines-period/eclipse_times.csv
    label: Times and depths of 14 eclipses
  - path: findings/followups/roman-1007-kepler-field-1p96h-eclipsing-binary/code/program-1043-refines-period/program_1087_check.csv
    label: The single exposure of 10 October 2026
  - path: findings/followups/roman-1007-kepler-field-1p96h-eclipsing-binary/code/program-1043-refines-period/light_curve.csv
    label: All 860 brightness measurements
viewer_data:
  plot:
    made_from: {"file": "findings/followups/roman-1007-kepler-field-1p96h-eclipsing-binary/code/program-1043-refines-period/eclipse_times.csv", "x": "eclipse", "y": ["observed_minus_predicted_s"], "err": "error_s"}
    mode: "scatter"
    x_label: "Eclipse number"
    y_label: "Early or late (seconds)"
    series:
      - label: "Early or late (seconds)"
        style: points
        points:
          [[-333, -17.7, 15.6], [-265, -11.9, 55.2], [-225, 21.5, 19.2], [-168, 6.9, 8.4], [-33, -0.9, 15.6], [0, 1.3, 10.2], [1, 10.9, 22.2], [2, 1.3, 9.6],
           [3, 0.1, 12], [4, -5.9, 9.6], [5, 6.1, 8.4], [6, -15.5, 9.6], [201, 2.4, 13.2], [270, 0.7, 9]]
---

## Findings

R1007-01 was discovered by Ruturaj Bhosale. This follow-up adds public Roman data from program 1043 and answers one of the open questions in the entry: is the orbit 1.956 or 3.912 hours?

- **Spacing:** 14 eclipses over 49 days fit one steady clock, with 1.956109 ± 0.000006 hours between eclipses. The first estimate, 1.95582 ± 0.00047 hours, agrees and is now about 80 times tighter.
- **Orbit:** the entry found the even eclipses deeper but could not separate that from the change of filter. With two visits, the same filter covers both kinds. Within single filters the even eclipses are deeper by 0.044 ± 0.009 mag on average. Two slightly different stars that eclipse each other in turn explain this, so the orbit is probably 3.912218 hours.
- **Check on another date:** a single exposure from 10 October, not used in the fit, shows the star fainter by the amount predicted.

## Limits

- The depth difference depends on one eclipse shape being used for all filters. Several filters cover one kind of eclipse only on its flank.
- There is no spectrum. Two red dwarfs remain the most likely reading, not a measured fact.
- The analysis and this text were made with the help of an AI system, Claude (Anthropic).
- Our own earlier search, which also came across this star, used AI models run locally by KammaKamma. Which of them took part was not recorded.
