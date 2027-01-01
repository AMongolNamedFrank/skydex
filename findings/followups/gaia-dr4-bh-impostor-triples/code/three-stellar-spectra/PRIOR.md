# Which observation is new?

I looked for a previous report identifying three distinct sets of moving absorption lines at each of these positions. I found earlier suggestions of triples at all three, earlier timing evidence and, in one case, published velocities for two components at a time. I found no earlier assignment of three stellar spectra to the long and short motions in these objects in the sources checked through 1 January 2027. That is a limited search result. It cannot establish absolute priority.

## The candidates

[Anton Wilhelm Doos](https://skydex.org/gaia-dr4-bh-impostor-triples) proposed all three in the [10 December 2026 catalogue](https://doi.org/10.5281/zenodo.25047082) and [17 December release](https://doi.org/10.5281/zenodo.25327250). Both periods were available before this analysis. The rows below count data rows from one, omitting the header. Each is marked untested for TESS in that main table. None is one of its seven highlighted systems.

| TIC | Gaia DR4 source ID | Other names | Row | Eclipse period, days | Catalogue outer period, days |
|---|---|---|---:|---:|---:|
| 445479192 | 505476629519002112 | TYC 3692-723-1, 2MASS J01582057+5800556 | 129 | 1.148316 | 44.764 |
| 368334842 | 536205054631910784 | TYC 4303-206-1, 2MASS J00453004+7130108 | 225 | 3.544639 | 1459.73 |
| 244286141 | 2029399505107197952 | HD 333425, TYC 2153-1941-1, 2MASS J20034523+2920358 | 251 | 2.851587 | 2278.31 |

The last column reports input catalogue solutions. The values for the two long periods need particular caution. An orbit from one visible star can be uncertain when the observations span only part of the orbit.

## The closest spectroscopic precedent

**TIC 445479192 has published double lines.** [Zhang et al., ApJS 258, 26](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJS/258/26), [Zheng et al., ApJS 266, 18, table 5](https://vizier.cfa.harvard.edu/viz-bin/VizieR-3?-source=J%2FApJS%2F266%2F18) and [Kovalev et al., appendix B](https://arxiv.org/abs/2310.11673) all give reason to suspect more than one visible star.

[Wang et al.](https://doi.org/10.3847/1538-4365/adf2a0) reported both isolated features in combined exposures in 2025. In their table 5, data rows 2643 and 2644 have the exact Gaia source ID, spectrograph and fibre. Plate HIP1033101 (visit 2) gives −83.88 ± 0.29 and +159.17 ± 1.35 km/s. Plate NT021558N581737C02 (visit 3) gives +55.28 ± 0.34 and −179.83 ± 1.17 km/s. Table 6, row 4710, lists G16869845133045 without an orbit. These measurements establish two visible spectra at a time.

[Han et al.](https://doi.org/10.3847/1538-4365/ae518f) go further. In [their corrected table 3](https://doi.org/10.3847/1538-4365/aeac2d), G16869845133045 matches eight of the nine exposures by plate, spectrograph, fibre and exposure time code. They measured two velocities at a time. On visit 2 they report +151.62 to +155.45 km/s opposite a peak near −83. On visit 3 they report −172.77 to −165.28 km/s opposite a peak near +57. Their nearest entry in the triple-line table is 98.91 arcsec away. It used the same fibre on another plate and date, on Gaia source 505476384695558656.

I matched both sets of published velocities after fitting the [optical spectra](OPTICAL.md). Both studies predate this work. The two visits sample nearly the same inner phase, but the long orbit shifts the dominant star from one side of the blended profile to the other. The three-spectrum interpretation assigns the two isolated peaks to **different members** of the eclipsing pair. It predicts where to look for each using Gaia. There are no three cleanly separated LAMOST peaks on one visit, and different reductions of the same spectra count as one set of observations.

I checked tables 3 and 4 of [Li et al. 2025](https://doi.org/10.3847/1538-4365/ad9010), Wang tables 5 and 6 and the corrected Han tables 3–7 within 10 arcsec. Only the double-line rows described above matched. From this directory run `python precedent.py --download` for the crossmatch against the full published tables. Omit `--download` and set `--tables DIR` to use local copies. If the publisher limits automated access, save the two machine-readable CSV files from the [Wang article](https://iopscience.iop.org/article/10.3847/1538-4365/adf2a0) under their original names in the tables directory.

I did not find a complete machine-readable list of the 132 triple candidates in the [2021 LAMOST study](https://doi.org/10.3847/1538-4365/ac22a8). Combining the printed examples with subsets in [He et al. 2023](https://doi.org/10.3847/1538-4357/acf8c4) and [He et al. 2025](https://doi.org/10.3847/1538-3881/ad9915) gave 69 distinct positions after merging within 10 arcsec. None matches. Of the three targets only TIC 445479192 lies in the relevant [DR7](https://www.lamost.org/dr7/v2.0/vo) medium-resolution fields. Its nine exposures pass the input checks I could reproduce, so I cannot exclude a previous triple-line flag. That study sorted velocities by value without assigning them by eclipse phase.

## Gaia records beyond the main orbit table

I checked the [Gaia DR4 bulk tables](https://cdn.gea.esac.esa.int/Gaia/gdr4/) by exact integer source ID in regions 03200, 0323 and 320110. None of the three has a matching row in the double-line epoch parameters, RVS two-body or main multiple-orbit tables. The main and supplementary spectroscopic orbit solutions here list zero secondary velocity observations. That says what was in those catalogues. It does not show that nobody could have seen additional lines.

- For TIC 368334842 the [supplementary solution](https://cdn.gea.esac.esa.int/Gaia/gdr4/Non-single_stars/NssTwoBodyOrbitSupp/data/region=0323/sector_001/NssTwoBodyOrbitSupp_0323_001_001.parquet) combines astrometry with a single set of velocities. It gives 1502.67 ± 75.22 days. This and the 1459.73-day main solution use the same mission.
- For HD 333425 the [resolved-pair table](https://cdn.gea.esac.esa.int/Gaia/gdr4/Non-single_stars/NssResolvedPair/data/region=320110/sector_001/NssResolvedPair_320110_001_001.parquet) links a star 3.991 arcsec away, Gaia 2029399505107894912. The [DiverseJerk model](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu4nss/sec_cu4nss_resolved/ssec_cu4nss_resolved_model.html) already indicates possible higher multiplicity. The [individual sources](https://cdn.gea.esac.esa.int/Gaia/gdr4/GaiaSource/data/region=320110/sector_001/GaiaSource_320110_001_001.parquet) have very different proper motions and G magnitudes of 11.360 and 19.463. The neighbor supplies just 0.057% as much G light. A separate red star 5.87 arcsec away matters more at long wavelengths. I do not assume the wider pair is bound or equate either neighbor with a particular spectrum. [Gaia's known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues) also limit reconstruction of the resolved-pair fit.

## Timings and previous interpretations

- [Roberts, version 2](https://doi.org/10.5281/zenodo.25149326) selected TIC 368334842 as a timing candidate. It remained in [version 6](https://doi.org/10.5281/zenodo.25668010), combined table row 2078, and in the [compendium](https://doi.org/10.5281/zenodo.25623996), row 467, outside the clean subset. HD 333425 was tested but unselected in the earlier release. TIC 445479192 occurs in earlier target metadata. I claim no priority for a timing signal or for the possibility of a triple.
- [Boubée](https://doi.org/10.5281/zenodo.25597508) tested all three in `ltte_all_fits.csv`, rows 5158, 18 and 15 respectively. None passed that timing selection. The negative fixed-orbit results matter. My independent clocks allow additional dynamics or revised orbital parameters.
- I excluded TIC 29677793 from the new identifications here. The [first Roberts release](https://doi.org/10.5281/zenodo.25131255) already listed it in a confirmed-triples table, even though later work qualified that claim. I retain it in the test set for transparency.

I searched SkyDex reports, follow-ups and repository material, SIMBAD identifiers and references, accessible VizieR tables and literature using names, positions, orbit periods and spectral terminology. Earlier variable-star, eclipsing-binary and single-line orbit entries are expected. Individual non-detections in a survey with unknown coverage say little. Unpublished results, incomplete lists, different aliases or coordinate epochs and unindexed tables remain gaps. I make no claim of a new sky position, a first triple proposal, a black hole or a population result.

## Other checks on the day of this draft

[Kovalev et al.](https://arxiv.org/abs/2504.21287) measured three stellar velocities and used eclipse timing for a different system, J04+25. The contribution here is specific to the three objects in the table.

I also checked the 19 June 2026 [Multiple Star Catalogue snapshot](https://arxiv.org/abs/2612.15874). No target matched in its 13,151 component rows or under the aliases tested. Access to an up-to-date online catalogue was incomplete.

I found no additional targeted spectra in searches of the Keck Observatory Archive (HIRES, KPF, NIRSPEC, NIRES, LRIS and ESI) or PolarBase. I queried 36 arcsec half-width fields adjusted for declination at Keck and 0.018 degree SSA fields at PolarBase. HD 189733 returned control observations in both. The smaller MAST cones returned only images and time series. Access to several other archives was incomplete. A missing match does not rule out usable spectra elsewhere.

The [earlier SkyDex study of changes in the centre of light during eclipses](https://skydex.org/gaia-dr4-eclipsing-triple-photocentre-response) used a related method. Its [24-system list](https://github.com/Belzedar94/gaia-dr4-eclipsing-triple-photocentre-response/blob/main/replay/targets.csv) contains none of the three targets. The closest of its [input positions](https://github.com/Belzedar94/gaia-dr4-eclipsing-triple-photocentre-response/blob/main/input/al_sample.csv) is more than six degrees from any of them.

I checked the SkyDex index and the original catalogue's follow-ups again on 1 January 2027. Searches of the upstream repository turned up TIC 445479192 in a timing control table, the two longer-period targets in an eclipsing-binary exclusion table and HD 333425 in a list of single-lined orbital solutions. I found no competing assignment of these three sets of lines. This search cannot cover every unpublished analysis, alternate designation or submission in progress.
