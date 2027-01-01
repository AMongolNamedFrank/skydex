---
id: roman-1400-two-moving-t-dwarfs
name: Two cold brown dwarf candidates caught drifting between old sky surveys and Roman
short_description: Two faint, very red points moved 2.5 and 2.8 arcseconds in ten years. They look like cold brown
  dwarfs.
claim: Two point sources in Roman images of 27 December 2026 have no visible-light counterpart at their place, but
  older surveys show a very red object 2.5 and 2.8 arcseconds to the west. They drift by 0.24 and 0.28 arcseconds
  per year and have the colors of methane-bearing (type T) brown dwarfs. There is no spectrum yet.
claim_type: candidate detection
status: candidate
kind: brown-dwarf
uat:
- Brown dwarfs
- T dwarfs
- Proper motions
moving: true
batch_count: 2
discoverer: KammaKamma (@KammaKamma)
discovered_date: '2027-01-01'
viewer: figure
images:
  figure: findings/assets/roman-1400-two-moving-t-dwarfs/figure.webp
  figure_caption: 'Left: the older Dark Energy Survey (z and Y bands added). Middle: Roman at 1.6 micrometres, one
    image, with some particle hits. Orange circle: the place in 2026. Blue square: the place around 2016. Right:
    distance from the Roman place over time. In the upper row a small fixed galaxy sits next to the old place'
coords:
  ra_deg: 33.726237
  dec_deg: -21.140183
  epoch_mjd: 61401.995
identifiers:
- Roman J021454.30-210824.7
- Roman J021548.71-170002.9
- CWISE J021454.06-210823.4
- VHS J021548.51-170002.5
summary_rows:
- label: first
  value: Roman J021454.30-210824.7 · about type T8
  dim: F158 21.34 · drifts 0.24 arcsec per year · very roughly 35 to 55 parsecs (115 to 180 light-years)
- label: second
  value: Roman J021548.71-170002.9 · about type T5 to T7
  dim: F158 21.14, J 19.10 · drifts 0.28 arcsec per year · very roughly 50 to 85 parsecs (160 to 280 light-years)
- label: known one, not counted
  value: WISE J022631.96-203437.3
  dim: already a brown dwarf candidate in SIMBAD · drift measured here over 16 years, 0.67 arcsec per year
- label: chance matches
  value: 0 in three control searches
  dim: for the infrared motion search, down to F158 = 22.3
reproduce:
  command: python3 findings/code/roman-1400-two-moving-t-dwarfs/fit.py
  files:
  - path: findings/code/roman-1400-two-moving-t-dwarfs/fit.py
    label: Motion of each object from its positions
  - path: findings/code/roman-1400-two-moving-t-dwarfs/des_split.py
    label: Separates the first object from its neighbour in the Dark Energy Survey
  - path: findings/code/roman-1400-two-moving-t-dwarfs/blend.py
    label: Separates the two in the WISE images and gives distances
  - path: findings/code/roman-1400-two-moving-t-dwarfs/candidates.csv
    label: Places, brightness and motion
  - path: findings/code/roman-1400-two-moving-t-dwarfs/positions.csv
    label: All positions used
  - path: findings/code/roman-1400-two-moving-t-dwarfs/des_pixels.csv
    label: Dark Energy Survey pixels around the first object
  - path: findings/code/roman-1400-two-moving-t-dwarfs/wise_slices.csv
    label: WISE pixels around the first object, in three time slices
  data_inputs: Public Level 4 source catalogues and Level 2 images of Roman WFI program 1400 (F158) from MAST; DES
    DR2 coadds; VISTA VHS; CatWISE2020 and unWISE
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope, WFI program 1400; Dark Energy Survey; VISTA VHS; WISE
  measured_by: KammaKamma, with the AI system Claude (Anthropic)
  found_by: KammaKamma, with the AI system Claude (Anthropic)
data:
  survey: Roman WFI program 1400, DES, VHS, WISE
  release: Public data as of 1 January 2027
  usage_rules: Public data via MAST, NOIRLab Astro Data Lab, ESO and IRSA
known_check:
  date: '2027-01-01'
  sources:
  - Table of 3,086 L and T dwarf candidates from Backyard Worlds (arXiv 2604.01323)
  - UltracoolSheet (3,890 objects)
  - SIMBAD by position, 32 arcsec around each place (Harvard mirror)
  - All Skydex text and data tables, by position (1 January 2027)
  - NED by position
  - Web search by name
  result: The two are in none of these. Each is in a general catalogue (CatWISE2020, VHS) without a remark that it is
    a brown dwarf. VizieR could not be searched as a whole, so they may be in a published list that was not checked.
reported_to: not yet
---

## Result
Brown dwarfs are balls of gas too light to shine like stars. The coldest ones, type T, glow almost only in the
infrared. Near ones drift across the sky within a few years.

| Object | F158 (AB) | DES z, Y (AB) | Drift east, north (arcsec per year) | Drift measured from |
|---|---|---|---|---|
| J021454.30-210824.7 | 21.34 | blended, see below | +0.222, -0.092 (each ± 0.012) | DES, Roman |
| J021548.71-170002.9 | 21.14 | 23.0, 22.0 | +0.274, -0.020 (each ± 0.010) | DES, VISTA, Roman |

The errors are for the fit only. They do not include small offsets between the surveys.

## J021548.71-170002.9
This is the clean case. The Dark Energy Survey (DES) sees a point 2.7 arcseconds west of the Roman place, at 10
times the noise in z and 8 times in Y. VISTA sees it in J at 19.10 (Vega) in November 2016, 2.9 arcseconds west.
Roman sees nothing at the old place, and the older images show nothing at the new one. It is about 1.1 magnitudes
brighter in J than in F158 (both AB), which ordinary stars are not. WISE does not see it, which fits a type of about
T5 to T7.

## J021454.30-210824.7
A small fixed galaxy stands 3.1 arcseconds from the Roman place, and ten years ago the object passed about 0.6
arcseconds from it. The old spot is therefore a blend:

- DES: the neighbour alone does not fit the spot. A second object 2.3 to 2.4 arcseconds west of the Roman place improves
  chi-square by 50 in z and 48 in Y. Both bands give the same place. The second object is about as bright as the
  neighbour in z and about four times as bright in Y, so it is very red.
- WISE: the W2 light (4.6 micrometres) moves east between 2014 and 2023. CatWISE2020 gives +0.27, -0.11 (± 0.06), which
  agrees with the drift above. All W1 light (3.4 micrometres) stays with the neighbour. That leaves W2 = 16.8 ± 0.2
  for the object and W1 - W2 above 1.8.

Brightness in W2 and F158 together suggest about T8, with T7 to T9 possible.

**What does not fit well.** Our own fit to the WISE images alone prefers a faster drift, +0.32, -0.14, and the AllWISE
position of 2010 lies 2 arcseconds farther west than the drift predicts. WISE images are blurry (6 arcseconds) and the
neighbour disturbs them, so we rely on DES and Roman. The motion itself is not in doubt, its size is less certain.

## A known one, seen again
The search also found J022631.47-203446.9. It is listed in SIMBAD as the brown dwarf candidate WISE
J022631.96-203437.3, so it is not new. AllWISE, CatWISE, DES and Roman positions from 2010 to 2026 lie on one
straight line, with a drift of -0.378, -0.553 (each ± 0.014) arcseconds per year, 0.67 in total. With W1 - W2 = 2.4 it
is probably about T8 and about 33 parsecs away. It would then move sideways at about 100 km/s, fast for a brown dwarf of
the Sun's neighbourhood, which can mean an old object.

## How they were found
We took all point sources seen at least twice in the southern part of program 1400 (RA 30 to 40, Dec -26 to -7) and
measured the older DES images at each place. 524 had no or unexpectedly faint visible light. We compared these with
infrared catalogues and looked for a counterpart nearby that is missing in the Roman image.

As a second way we moved every very red CatWISE source along its catalogued drift to December 2026 and looked for a
Roman point there that is dark in DES. Down to F158 = 22.3 this gave J021454.30-210824.7 and the known one. With the drift
directions turned by 90, 180 and 270 degrees it gave none. At fainter levels real and chance matches could not be told
apart.

Five other brown dwarf candidates in the field, all found before by Backyard Worlds, were recovered by the same search.

## Limits
- No spectrum. The types come from a few colors and can be wrong by one or two classes.
- The distances assume that each object is single and normal for its type.
- F158 is the only Roman filter here.
- The first object is blended in every older image.
