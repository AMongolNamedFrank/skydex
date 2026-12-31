# HD 197906 · Three spectra in a known two-velocity source

The question is whether a third star is needed to explain the light of HD 197906. The most useful test comes from **seven later observations** on which the three speeds were predicted to be well separated. Keep the two dates with a missing peak and the date just beyond the velocity tolerance in that set.

## Check the result

Run the following from this directory. The scripts use Python 3.12. The text files and data tables can also be read on their own.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python reproduce.py --out measurements
```

This checks the supplied measurements against the predictions, tests the six criteria and the sky orbit, compares the catalogue velocities and recreates the figure. The output directory must be new. A successful run ends with “All requested checks passed.” This is a consistency check on derived tables. To do the measurement again, start from Gaia.

```sh
python reproduce.py --archive gaia --download --out refit
```

The two small public downloads go under `gaia/`. Omit `--download` for offline use with both files in place. The code checks the identifiers, timestamps and a digest over each selected numerical array set. It uses no credentials. It writes the new tables and figure under `refit/` and compares them with the supplied values. With a different numerical library, small changes can affect a peak close to a threshold. Preserve any discrepancy.

**Independent check.** The second analysis used different code, separate starting information and the same Gaia observations. Its reviewer received the target, with no supplied periods, labels or fitted solution. It used the full 21 early and 26 late transits. The principal analysis excluded the two with deblended detector data. See [the test description](TESTS.md) for what the two analyses agree on and where they differ. Both analyses were AI-assisted. No outside expert validation is claimed.

## Recheck the public records

```sh
python catalogue.py gaia --download
python independent.py gaia/hd197906.fits
```

The first command checks the original ESA files by SHA-256, selects this exact 64-bit identifier and compares every published field used here at its original precision. The second runs the independent test. See [the blind analysis](INDEPENDENT.md) for its scope and slower options.

| Product | Exact selection |
| --- | --- |
| [Target spectra](https://gea.esac.esa.int/data-server/data?ID=6454667205379624704&RELEASE=Gaia+DR4&RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS&DATA_STRUCTURE=DATAMODEL_GAIA&FORMAT=fits) | HD 197906, source 6454667205379624704. FITS, 47 transits. Save as `hd197906.fits`. |
| [Template spectra](https://gea.esac.esa.int/data-server/data?ID=4345775217221821312&RELEASE=Gaia+DR4&RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS&DATA_STRUCTURE=DATAMODEL_GAIA&FORMAT=csv) | 18 Sco, source 4345775217221821312. Save the single CSV compressed with gzip as `18sco.csv.gz`. Eighteen early visits survive the cuts. |
| [Orbital astrometry](https://cdn.gea.esac.esa.int/Gaia/gdr4/Non-single_stars/NssTwoBodyOrbit/data/region=B030/sector_001/NssTwoBodyOrbit_B030_001_001.parquet) | One row for the target in region B030, sector 001. The selected columns are in `sky.csv`. |
| [Published velocity pairs](https://cdn.gea.esac.esa.int/Gaia/gdr4/Spectroscopy/RvsEpochParametersDouble/data/region=B030/sector_001/RvsEpochParametersDouble_B030_001_001.parquet) | The same region and sector, 41 transits. The selected columns are in `published.csv`. |

For DataLink, use Gaia DR4, EPOCH_SPECTRUM_RVS, DATAMODEL_GAIA. If the response is an archive, extract the member first. Download timestamps can change the FITS header. The checks use the numerical content so such differences are harmless. Archive availability may vary.

## Test the scan geometry and positions

Use the single-source [epoch astrometry CSV](https://gea.esac.esa.int/data-server/data?RELEASE=Gaia+DR4&ID=6454667205379624704&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&FORMAT=csv&DATA_STRUCTURE=DATAMODEL_GAIA). If the service wraps the CSV in an archive, extract it as `hd197906.csv` first.

```sh
python scan.py
python scan.py --epochs hd197906.csv --full
python astrometry.py hd197906.csv --full
```

The first command works with the supplied data. The second verifies the mean scan directions against the archive and adds simulations. The angles in `scan_angles.csv` are circular means in radians over finite entries 1–9 of each zero-indexed scan angle array. Only the 40 transits that also have public velocity pairs and a usable angle enter this comparison. The script prints the expected failure of the strictest [scan test](TESTS.md). The last command checks a different detector. The position data did not independently establish a six-day orbit. See [the sensitivity analysis](ASTROMETRY.md).

## Reading the figure

The seven curves show every later observation with a minimum predicted separation of 35 km/s. The profiles are **derived from the spectra**. For each, the code fits a nonnegative mixture of shifted copies of an empirical 18 Sco spectrum on a grid from −180 to +198 km/s in 3 km/s steps. A Gaussian with a width of 8 km/s smooths the mixture for display. The axes share the same scale. Vertical height represents the contribution of the template at each velocity in arbitrary units. The number of peaks and their locations are free. The letters are added afterwards using the early fit.

Small extra peaks and offsets occur. The figure illustrates the test. The pass count uses the separate automatic search in `checks.py`, with its own cuts. For example, on 3 June 2018 the C measurement missed the tolerance by 0.73 km/s. See [measurements and limitations](TESTS.md) and [the history of the identification](PRIOR.md).

## Data credits

Credit ESA/Gaia/DPAC. This analysis uses [ESA’s Gaia mission](https://www.cosmos.esa.int/gaia) data, processed by the [Gaia Data Processing and Analysis Consortium](https://www.cosmos.esa.int/web/gaia/dpac/consortium). National institutions fund DPAC, especially participants in the Gaia Multilateral Agreement.

* Gaia Collaboration, Prusti et al. (2016), *The Gaia mission*, A&A 595, A1. Gaia Collaboration, Brown & Vallenari (2026), *Gaia Data Release 4, content and properties*. Both are listed in the [official DR4 citation guide](https://gea.esac.esa.int/archive/documentation/GDR4/Miscellaneous/sec_credit_and_citation_instructions/).
* [Blomme et al. on epoch spectra](https://arxiv.org/abs/2612.04042), [Sartoretti et al. on processing](https://arxiv.org/abs/2612.05093) and [Gaia DR4 astrometric binary processing](https://arxiv.org/abs/2612.04623).
* SIMBAD and VizieR are services of CDS, Strasbourg. The secondary checks use RAVE DR6 and NASA TESS data accessed through MAST. The finding chart is supplied by the SkyDex DSS2 viewer.
