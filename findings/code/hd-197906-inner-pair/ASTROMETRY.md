# HD 197906 · Does the position follow the fast orbit?

**Gaia’s position measurements did not independently confirm the 6.105-day orbit.** The expected motion of the combined centre of light could be only 0.011–0.021 milliarcseconds (mas), or smaller if the fast stars have similar light and mass ratios. In simulations, the initial test detected only 1.83% and 9.29% of signals at those two amplitudes. This sensitivity is too low to rule out the proposed pair.

## Offline replay

Use the [Gaia DR4 epoch astrometry CSV](https://gea.esac.esa.int/data-server/data?RELEASE=Gaia+DR4&ID=6454667205379624704&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&FORMAT=csv&DATA_STRUCTURE=DATAMODEL_GAIA) for source `6454667205379624704`. Extract the single CSV first if the response is an archive. With Python 3.12, NumPy and SciPy, run either command.

```sh
python astrometry.py hd197906.csv
python astrometry.py hd197906.csv --full
```

The script reads only the supplied data file and prints its results. The second command adds the null and injection simulations. Agreement with the archived values means the numerical replay succeeded. The scientific detection criterion failed.

## The fixed test

The [along-scan positions](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_astrometry/ssec_dm_epoch_astrometry.html) came from a different detector on the same spacecraft as the spectra. The analysis removed positions more than three reported standard errors from the transit median. Of 135 transits, 118 retained at least five usable CCD positions. The 1,009 retained positions gave 40 groups separated by gaps of at least four days. The script includes the 47 public spectroscopic transit times as a timing check. There were 44 matches.

The fit included position, proper motion, parallax and the [slow astrometric orbit](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_non--single_stars/ssec_dm_nss_two_body_orbit.html), allowing local changes in its elements. It recovered a slow semimajor axis of 1.39764 mas and parallax of 3.25712 mas. This checks the coordinate and time conventions. The catalogue orbit draws on the same astrometry.

Before opening the epoch positions, the test fixed a circular inner period of 6.10509904 days and phase of 0.61915629 radians at barycentric JD 2457797.5 TCB. At the conditional inclination of 57.59°, the two senses of motion fitted semimajor axes of 0.01971 and 0.01113 mas. The probability adjusted for both senses was 0.54471. A wild bootstrap reversing residual signs by visit group gave 0.45319, with 29,700 of 65,536 trials at least as large. Both had to be at most 0.01.

| Motion at the specified period | Primary 95% upper bound | Largest bound across checks |
| --- | --- | --- |
| Predicted geometry, either sense | 0.05656 mas | 0.06959 mas |
| Any projected sinusoidal ellipse | 0.08771 mas | 0.10112 mas |

The bounds enclose the simultaneous confidence region for the fitted cosine and sine coefficients. They depend on the assumed errors. The model added 0.040 mas per transit and 0.030 mas shared within a group in quadrature. Separate checks fixed the slow period, periastron time and eccentricity, substituted the early spectroscopic clock, added scan-dependent terms and omitted groups one at a time. One group contained 42 transits.

Each simulation used 8,192 trials per amplitude. The initial screen passed 0.46% of Gaussian null trials and 1.71% with additional field offsets and heavier-tailed noise. Under Gaussian errors, recovery rose to 80.49% at 0.050 mas. Random seeds are 6519706 for the bootstrap and 19790613 for the simulations.

The bounds conditionally exclude a single coherent 0.30 mas displacement at the tested period. A steady blend, variability at other periods or cancellation between multiple signals can evade this test.
