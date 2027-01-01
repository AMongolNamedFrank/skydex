---
id: two-giants-closing-in-since-1992
name: "Two giant stars have been closing in on each other since at least 1992"
short_description: "Old sky surveys take the record back 31 years. The orbit shrinks at a nearly steady pace, with no sign of a merger soon"
claim: "Eclipse times of OGLE-LMC-ECL-17185 from MACHO, OGLE-II, III, IV and Gaia DR4 show that its orbit shrank from 8.976 days in late 1992 to 8.908 days in early 2024, by 0.00217 +- 0.00007 days a year. The shrinking over 2010 to 2024 was found by OGLE (Glowacki et al. 2024); this extends it back by 18 years. No speeding up is seen, and a slowing is only hinted at (2.3 sigma)."
claim_type: extension of a known result
kind: eclipsing binary
uat: ["Eclipsing binary stars", "Contact binary stars", "Stellar mergers", "Giant stars"]
moving: false
discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2027-01-02"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 82.34722
  dec_deg: -69.53150
identifiers: ["OGLE-LMC-ECL-17185", "Gaia DR4 4658019404240640512"]
summary_rows:
  - label: "Orbit"
    value: "8.976 days in 1992, 8.908 days in 2024"
    dim: "1,281 turns, 61 eclipse times"
  - label: "Shrinks by"
    value: "About 3 minutes a year"
    dim: "0.00217 +- 0.00007 days a year, close to steady"
  - label: "Speeding up"
    value: "Not seen"
    dim: "A merger like V1309 Scorpii's before about 2110 fits much worse"
viewer_data:
  plot:
    made_from: {"file": "findings/code/two-giants-closing-in-since-1992/eclipse_times.csv", "x": "year", "y": ["late_vs_steady_clock_days"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Days late (+) or early (-) against a steady clock"
    series:
      - label: "Main eclipses"
        style: points
        points:
          [[1992.8, -6.035], [1993.19, -5.499], [1993.58, -4.973], [1994.05, -4.374], [1994.44, -3.884], [1994.79, -3.473], [1995.25, -2.95], [1995.7, -2.469],
           [1996.09, -2.034], [1996.51, -1.622], [1996.9, -1.222], [1997.17, -0.973], [1997.32, -0.827], [1997.73, -0.469], [1997.83, -0.404], [1998.15, -0.106],
           [1998.18, -0.097], [1998.62, 0.28], [1998.84, 0.43], [1999.01, 0.58], [1999.25, 0.755], [1999.35, 0.831], [1999.84, 1.162], [1999.87, 1.189],
           [2000.19, 1.399], [2000.78, 1.774], [2002, 2.442], [2003.03, 2.911], [2003.89, 3.23], [2004.16, 3.312], [2004.82, 3.502], [2005.11, 3.58],
           [2005.97, 3.737], [2006.83, 3.854], [2007.88, 3.905], [2008.2, 3.902], [2008.88, 3.831], [2009.15, 3.834], [2010.28, 3.639], [2010.89, 3.47],
           [2011.21, 3.359], [2011.84, 3.136], [2012.19, 3.012], [2012.82, 2.711], [2013.21, 2.537], [2014.83, 1.565], [2015.14, 1.362], [2015.53, 1.037],
           [2015.88, 0.847], [2016.17, 0.626], [2016.85, 0.081], [2017.15, -0.138], [2017.42, -0.408], [2018.83, -1.627], [2019.1, -1.892], [2019.15, -1.926],
           [2019.91, -2.664], [2022.91, -6.124], [2023.15, -6.433], [2023.88, -7.415], [2024.15, -7.784]]
reproduce:
  command: "python3 findings/code/two-giants-closing-in-since-1992/analyze.py"
  files:
    - path: findings/code/two-giants-closing-in-since-1992/eclipse_times.csv
      label: "Eclipse times, errors and count of turns"
    - path: findings/code/two-giants-closing-in-since-1992/analyze.py
      label: "Simple fits of the shrinking orbit"
  repo: null
  data_inputs: "MACHO, OGLE-II, OGLE-III, OGLE-IV and Gaia DR4 light curves"
credit:
  observed_by: "MACHO Project, OGLE, ESA Gaia DR4"
  measured_by: "Analysis largely by Claude (Anthropic), directed by Naelis; not checked by a professional astronomer"
  found_by: "Shrinking orbit: Glowacki et al. 2024 (OGLE). Also named by Akbari et al. 2026. V1309 Scorpii: Tylenda et al. 2011. Record from 1992 to 2009: Claude (Anthropic), directed by Naelis"
data:
  survey: "MACHO, OGLE and Gaia"
  release: "Gaia DR4, OGLE-II to IV public catalogues, MACHO public light curves"
  usage_rules: "Public data"
known_check:
  date: "2027-01-02"
  sources: ["Skydex", "SIMBAD", "arXiv", "web search"]
  result: "The shrinking over 2010 to 2024 is known (Glowacki et al. 2024; Akbari et al. 2026). No earlier use of the 1992 to 2009 data for this star's orbit found. SIMBAD was read through a copy. Not searched: ADS, OpenAlex (daily limit), VizieR (down)."
reported_to: "not yet"
---

## Plain-language summary

OGLE-LMC-ECL-17185 is a pair of giant stars in the Large Magellanic Cloud, a small galaxy next to ours. The OGLE team found that their orbit is shrinking. We used older observations to follow it back to 1992. It has been shrinking all that time, at close to the same pace, and nothing so far points to a merger this century.

## Introduction

In 2008 two stars merged in a burst of light called V1309 Scorpii. Older pictures showed that their orbit had been shrinking faster and faster in the years before. Astronomers would like to catch another pair before it merges.

In 2024, [Glowacki and colleagues](https://arxiv.org/abs/2503.15596) of the OGLE team reported that this pair's orbit had been shrinking from 2010 to 2024, and compared it with V1309 Scorpii. [Akbari and colleagues](https://arxiv.org/abs/2612.45095) listed it in December 2026 among the fastest secure cases. We asked whether the shrinking is speeding up.

## Methods

The two stars pass in front of each other on every turn, which works like a clock. We measured 61 eclipse times in public data from MACHO, OGLE-II, OGLE-III, OGLE-IV and Gaia DR4, from late 1992 to spring 2024. Where two surveys watched at the same time, their clocks agree to about a quarter of an hour.

We then compared a steady loss, a changing loss, and a speeding-up loss like that of V1309 Scorpii.

## Results

- **Orbit:** 8.976 days in late 1992 and 8.908 days in early 2024, over 1,281 turns.
- **Pace:** A loss of about 0.0022 days, or 3 minutes, every year.
- **Speeding up:** Not seen. A merger like V1309 Scorpii's before about 2110 fits the times much worse than a steady loss.
- **Slowing down:** A hint only. The loss may have become a little smaller since the 1990s, but random drift could also look like this.
- **Wandering:** The eclipses come up to about 4 hours early or late against a steady loss.

![Top: eclipses against a clock that never changes. Bottom: the same after taking off a steady loss, with the curve that a merger like V1309 Scorpii in 2110 would leave.](findings/assets/two-giants-closing-in-since-1992/figure.webp)

## Discussion

At today's pace the orbit would need thousands of years to shrink away. That does not rule out a merger later, because the pace could change, and 31 years is a very short part of a star's life.

We do not know why the orbit is shrinking. Gas passing from one star to the other, or leaving and carrying spin away with it, would fit. A third star cannot explain the whole change.

Spectra would give the weights of the two stars, and show whether gas is escaping. More eclipse times over the next ten years would show whether the pace is really changing.
