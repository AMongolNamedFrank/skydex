# Which star did HARPS measure in BD−07 3537?

Ning Ye (@Atlearia) · January 1, 2027

I identify three stellar spectra toward BD−07 3537. Two move with the known eclipsing binary and a third narrow spectrum comes from a distinct star along this sightline. I found no earlier public identification of that third star in the records checked.

The simplest check is to open [the measured profiles](profiles.csv). Columns `spec00` and `spec05` are February 14 and April 8, 2015. The taller peaks exchange sides. The narrower peak remains near −10 km/s. The original HARPS pipeline searched close to that peak on both dates. The [velocity table](blind_peaks.csv) and [original windows](previous.csv) show why this happened on every HARPS visit where all three profiles separate.

- [Earlier evidence](PRIOR.md) explains why first measurement and private recognition are outside the claim.
- [Tests and limitations](TESTS.md) covers the selection, independent analysis, failed contamination comparison and two failed Gaia predictions. We cannot assign an orbit to the third star.
- [Observation log](visits.csv) maps the integer `m` to an ESO identifier `dp_id`. Join the tables by those keys. The columns `n` in the peak and window tables mean different things. Times are UTC where marked by ESO dates or MJD. All velocities in the attached result tables are in km/s.

## Quick check without network access

From the repository root, using Python 3.12 and a fresh virtual environment, run

```sh
python3 -m venv .venv
. .venv/bin/activate
cd findings/code/bd-07-3537-third-star
python3 -m pip install -r requirements.txt
python3 reproduce.py --figure velocities.webp
```

Package installation needs an index or a local wheel cache. The last command requires no downloads. It rebuilds the binary predictions, applies the exposure rules, checks the independent peak selections and historical velocity matches, prints both the favorable and unfavorable comparisons, and redraws the figure from the tables. It does not refit spectra. Keep Python assertions enabled. Use the specified versions for exact numerical comparisons.

## Refit from the archives

From the same directory, choose an empty data directory outside the repository. The following example keeps the downloads in a temporary directory.

```sh
raw=$(mktemp -d)
python3 reproduce.py --archive "$raw" --history --download --figure replay.webp
python3 frames.py --archive "$raw"
python3 gaia.py --archive "$raw" --download
```

The first command downloads approximately 225 MB. It verifies all inputs, checks the original HARPS pipeline windows, refits the 20 exposures by two methods, reruns the controls and compares the results with the attached tables. The next command checks 510 empirical line positions and the infrared tests, including the failed calcium prediction. The last command independently checks four fixed predictions against two public Gaia RVS time series. It replays the weak-line test conditional on [its fixed tracks](gaia_forecast.csv). It omits exploratory fits and does not infer a third orbit. Rerun either command without `--download` to use only verified local files. Omitting `--history` skips the ancillary TAR files and the RVBank comparison against original headers.

Expect 8 of 8 FEROS and 5 of 5 HARPS selected exposures to pass. The independent peak search yields 11 FEROS and 6 HARPS triplets over 15 nights. The largest historical velocity difference from C is 0.3035 km/s when rounded up. The script also reports the failed FEROS comparison. A model with terrestrial contamination fit those data better than adding C alone. The Gaia A and B tracks pass and both extra tracks fail. Each input or numerical discrepancy stops the calculation.

[Input inventory](inputs.csv) lists 20 target spectra, two standards and 11 PHOENIX files. [Historical files](previous.csv) gives the nine archive packages. [archive.py](archive.py) builds download URLs from the identifiers and checks sizes and SHA-256 values. ESO can stamp a new retrieval time in one FITS comment. The stable hash replaces that exact 80-byte comment with spaces and leaves the science data and other cards intact. The literal hashes record the initial files. The RVBank and Gaia hashes are in the download code. A changed archive product needs inspection before reuse.

## Observations and credit

Based on data products from observations made with ESO Telescopes at the La Silla Paranal Observatory under programme IDs 089.D-0097(B), 090.D-0061(B), 091.D-0145(A), 091.D-0145(B), 094.A-9029(R), 094.C-0428(A) and 095.C-0367(A) for A130406. The control spectra are HIP 79672 under 0100.D-0444(A) and HD 10700 under 60.A-9709(G). Credit the original observers and the teams providing the processed observations.

- FEROS — Based on data obtained from the ESO Science Archive Facility with DOI: [10.18727/archive/24](https://doi.eso.org/10.18727/archive/24).
- HARPS — Based on data obtained from the ESO Science Archive Facility with DOI: [10.18727/archive/33](https://doi.eso.org/10.18727/archive/33).

See [FEROS release notes](https://www.eso.org/rm/api/v1/public/releaseDescriptions/94), [HARPS release notes](https://www.eso.org/rm/api/v1/public/releaseDescriptions/72) and Mayor et al. (2003), *The Messenger* 114, 20. The [HARPS-RVBank](https://exo-restart.com/wp-content/uploads/Stellar_parameters/Ver_02/BD-073537_RVs/BD-073537_HARPS_RVBank_ver02.csv) reductions are by [Trifonov et al. (2020)](https://arxiv.org/abs/2001.05942) and [Perdelwitz et al. (2024)](https://arxiv.org/abs/2311.12438). The high-resolution model grid is [PHOENIX, Husser et al. (2013)](https://www.aanda.org/articles/aa/pdf/2013/05/aa19058-12.pdf).

This work uses data from [ESA's Gaia mission](https://www.cosmos.esa.int/gaia), processed by the [Gaia Data Processing and Analysis Consortium](https://www.cosmos.esa.int/web/gaia/dpac/consortium). National institutions fund DPAC, in particular the institutions participating in the Gaia Multilateral Agreement. Credit ESA/Gaia/DPAC. See Gaia Collaboration, Prusti et al. (2016), A&A 595, A1, Vallenari et al. (2023), A&A 674, A1, [Gaia Collaboration, Brown, Vallenari et al. (2026), *Gaia Data Release 4: content and properties*](https://arxiv.org/abs/2612.06191), in the [DR4 citation guide](https://gea.esac.esa.int/archive/documentation/GDR4/Miscellaneous/sec_credit_and_citation_instructions/) and [Blomme et al. on epoch spectra](https://arxiv.org/abs/2612.04042). [orbit.json](orbit.json) transcribes the [Gaia DR3 SB2 row](https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=I%2F357%2Ftbosb2&-c=196.02495161612+-8.07440085042&-c.rs=25&-out.all=1). SIMBAD and VizieR are services of CDS, Strasbourg. The SkyDex finder view uses DSS2.

Ning Ye directed this analysis with OpenAI Codex assisting numerical work, checks and writing the report. Separate AI sessions conducted the independent reductions and critical review. The analysis has not received outside expert review.
