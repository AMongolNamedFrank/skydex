# What was already known about HD 197906?

Checked on 31 December 2026. **The new identification is the third star within the unresolved source and the 6.105-day orbit of its inner pair.** The system, the long orbit and spectra containing light from all three stars were already public. The history check found no earlier identification of these three stars in this source, even as a proposed triple. An earlier matching catalogue row, provisional report or two assigned orbits requiring the same third body would change this conclusion.

## The strongest objection

Gaia measured velocities near **all three tracks** before this analysis. The [RVS double-velocity product](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_spectroscopy/ssec_dm_rvs_epoch_parameters_double.html) supplies 41 pairs for this source. Each is flagged as an assumed double-lined system. The archive uses two slots per transit. Slot order can change.

After fitting the three spectra, I assigned each published pair to the closest two distinct model velocities by minimizing the sum of absolute errors over both assignments and every possible pair. The best assignments gave A+B on 33 dates and A+C on eight. The latter includes two dates with all predicted speeds well separated. See [the catalogue values](published.csv) and [the comparison code](reproduce.py). This retrospective labelling is an interpretation of the earlier measurements.

A separate reviewer could recover most of the short clock from the public velocity pairs alone. The absolute velocity gap has a peak near 3.0525 days. Doubling that period gives about 6.105 days. The [sky orbit](sky.csv) also predates this analysis. One can infer a useful hypothesis from those tables. I found no record in which the short cycle was already assigned to a pair of stars orbiting one another inside the longer orbit.

## Position and aliases

[SIMBAD](https://simbad.idia.ac.za/simbad/sim-id?Ident=HD+197906) gives the J2000 position 312.38732972°, −60.01890609°. Propagating the position to the DR4 epoch with DR3 motion gives agreement to about 3 mas. The chart uses the DR4 position at epoch 2017.5. The nearest other DR4 source in the checked field is 22.05 arcsec away at G = 20.23, compared with G = 9.70 for HD 197906. These checks reduce the chance of a neighbour in the window. The opposite long-term motions are stronger evidence for association.

Queries included HD 197906, HD197906, TIC 341004156, Gaia 6454667205379624704, RAVE J204933.0−600108, 20071003_2044m61_081, 2MASS J20493296−6001081, TYC 9100-1403-1, CD−60 7547, CPD−60 7425, GSC 09100-01403 and position variants. Search terms included triple, SB3, SB2, third spectrum, hierarchical, orbital, TESS, eclipsing, rotation, Gaia DR4, RAVE and radial velocity. Searches used identifiers and sky positions where available.

## Other plausible matches

* [Green et al.](https://arxiv.org/abs/2211.06194) list a 5.879061-day trial in the [all-input table](https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=J%2FMNRAS%2F522%2F29%2Ftable2&TIC=341004156). Its score of 0.079476 falls below the 0.6 cut. The source is missing from [the candidate table](https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=J%2FMNRAS%2F522%2F29%2Ftable3&TIC=341004156).
* The [December rotation table](https://zenodo.org/records/25397634/files/Tab1.csv) puts a 5.8810023-day rotation period next to the long Gaia orbit. [Gao et al.](https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=J%2FApJS%2F276%2F57%2Ftable5&TIC=341004156) classify a 5.973598-day signal as rotation. [TARS](https://doi.org/10.5281/zenodo.19917941) gives 5.7539 ± 0.1948 days and a possible binary flag. These are important precedents for a signal near six days. They do not assign an inner pair to this source.
* The [GAMS entry](https://gams-triage.org/object/6454667205379624704/) lists P_MS and P_TR equal to one. Per its [definitions](https://gams-triage.org/columns/), they measure probabilities of lying below mass-function limits. P_TR is not a probability that the system is triple.

* [Kovalev’s RAVE table](https://content.cld.iop.org/journals/0067-0049/287/2/72/revision1/apjsaebf86t2_mrt.txt) includes observation 20071003_2044m61_081 at line 447753. The SB2 field in bytes 372–375 is blank. The inclusion of a two-template fit does not assign a third star.

## Coverage and open limits

* The checks included the [Multiple Star Catalog](https://www.ctio.noirlab.edu/~atokovin/stars/) as retrieved for June 2026, [Washington Double Star Catalog](https://crf.usno.navy.mil/wds), its supplementary lists, INT4, ORB6, [SB9](https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=B%2Fsb9), Gaia DR3 and DR4 orbital and resolved-pair tables and both lists in the [Gaia epoch-image survey](https://doi.org/10.5281/zenodo.25717994). The live SBX rows were inaccessible. The CDS coverage map excluded this position in the version checked. A coverage map is weaker than a live row check.
* The search included the [TESS eclipsing binary catalogue](https://stdatu.stsci.edu/hlsp/tess-ebs), [ExoFOP](https://exofop.ipac.caltech.edu/tess/target.php?id=341004156), arXiv, OpenAlex, DataCite and Zenodo. One review scanned 111 attachments across 71 Zenodo version identifiers and checked the large TARS file separately. Coverage of unindexed files, new releases and the full TESS field catalogue is incomplete.
* I also checked [SkyDex](https://skydex.org/), its [repository](https://github.com/dexes-org/skydex) and [pull requests](https://github.com/dexes-org/skydex/pulls), including changed files and coordinate matches. These checks cover what was public and accessible on the search date. Unpublished work and material missing from indexes remain possible.

## SkyDex cross-checks

SkyDex's checker flags WISEA J204932.98−600108.2 at 0.23 arcsec. The [NED table](https://ned.ipac.caltech.edu/tap/) has blank physical type and redshift for this entry. The word “Extragalactic” comes from the checker's default for a missing type. The [AllWISE record](https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=II%2F328%2Fallwise&-c=312.387525%20-60.018999&-c.rs=30) has extension flag zero. Its associated [2MASS point source](https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=II%2F246%2Fout&-c=312.387525%20-60.018999&-c.rs=30) is 0.121 arcsec away and matches the SIMBAD alias of HD 197906. These data are consistent with the known unresolved source.

The checker also recovered the long orbit. Some automated services were unavailable. Separate queries returned the SIMBAD record, no [VSX row within 30 arcsec](https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=B%2Fvsx%2Fvsx&-c=312.387525%20-60.018999&-c.rs=30) and no exact source match in the Gaia DR4 exoplanet table. None of these checks alone tests whether three moving spectra are present.
