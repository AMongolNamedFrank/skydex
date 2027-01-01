# Three stellar spectra in each of three candidate triples

Ning Ye (@Atlearia) · 1 January 2027

The [original SkyDex report](https://skydex.org/gaia-dr4-bh-impostor-triples) flagged 339 candidate triples. I screened 119 of them, obtained numerical scores for 112 and followed up the most promising cases. The three discussed here each show two very different periods in the same patch of sky. I used the short period to look for absorption lines shifting first toward the blue and then toward the red. In each object I identify two sets of lines doing this in opposite directions, in addition to the spectrum of the star on the long orbit.

| Object | Useful Gaia spectra | Eclipse period | Strongest additional check | Limit |
|---|---:|---:|---|---|
| TIC 445479192 | 40 | 1.148316 d | Two optical features in separate LAMOST visits. The times of 29 later eclipses follow an advance forecast. | Individual features had already been measured. No unique dynamical solution. |
| TIC 368334842 | 32 | 3.544639 d | Eclipse timing predicts a common velocity amplitude of 11.13 km/s for the pair. Spectra give 9.49 ± 2.05 km/s. | No independent spectrograph. The ASAS-SN forecast fell short. |
| HD 333425 | 26 | 2.851587 d | Two faint spectra reappear in the later Gaia data. ASAS-SN follows a revised eclipse forecast on 664 nights. | The original orbital tests failed. Another moving pair along the line of sight is harder to exclude. |

I find light from at least three stars per target. This identifies the extra starlight in three systems selected by Anton Wilhelm Doos. Physical association has stronger support in the first two. No separate image of a third star, discovery of a new sky position or outside expert confirmation is claimed. [Earlier work](PRIOR.md) and [selection, failures and controls](TESTS.md) are integral to this interpretation.

## Run the spectral tests

Use a fresh Python 3.12 environment. The versions I used are in [requirements.txt](requirements.txt). For a machine with multiple numerical libraries I suggest setting `OPENBLAS_NUM_THREADS=1`, `MKL_NUM_THREADS=1` and `OMP_NUM_THREADS=1` to avoid redundant work. Run these commands **from this directory**.

```sh
python3 -m pip install -r requirements.txt
python3 replay.py --download
python3 verify.py --spectra spectra
python3 calcium.py --spectra spectra
python3 optical.py
python3 doppler.py --spectra spectra --out doppler.webp
python3 optical.py --chart chart_check.csv
```

The first data command retrieves the three Gaia time series and 18 Sco. It processes the first and second time blocks separately and checks their results against [tests.csv](tests.csv). The word “failed” or a named cut in the output is expected for some targets. A mismatch to the recorded results raises an exception. For the 12 targets with the same two-track tests and all 6,790 simulated cases, run `python3 replay.py --download --all-tests --controls`. The two-track calibration checks part of the selection. It cannot give an overall discovery probability.

I used [Gaia DR4](https://gea.esac.esa.int/archive/) epoch RVS spectra and catalogue solutions for stellar orbits and eclipses. Source IDs must remain integers or strings. The [manifest](manifest.csv) includes retrieval dates, row counts and SHA-256 values of ordered, decompressed CSV files. The archive can return more than one packaging format. The downloader checks the exact snapshot and fails on a change in content or row order. For an offline replay place `<source_id>.csv.gz` in `spectra` and omit `--download`. The [orbital inputs](orbits.csv) include a fixed spectral search recipe per target. The two columns `nullseed` and `calseed` set random seeds. [Verification](VERIFY.md) describes the independent methods, their different target lists and the negative result for a subset of HD 333425 spectra.

The Doppler map is calculated from all accepted Gaia spectra. The optical chart is the correlation with a solar reference after removing the dominant star in each LAMOST visit. Its peaks are comparisons with a template, not three direct velocity measurements on a single date. The graphic and chart can be rebuilt offline from [doppler.csv](doppler.csv) and [optical_profiles.csv](optical_profiles.csv) by omitting the spectra argument to `doppler.py` and running `optical.py --chart chart_check.csv`.

## Check the observations behind the interpretation

| Command | What it checks | Details |
|---|---|---|
| `python3 precedent.py --download` | Which velocities were already published, including the corrected Han tables | [Priority](PRIOR.md) |
| `python3 optical.py --spectra optical_data --download --atmospheres` | Nine LAMOST exposures of TIC 445479192 and template-mismatch trials | [Optical spectra](OPTICAL.md) |
| `python3 dynamic.py` | TESS sector 85 timing forecast before and after a timestamp correction | [Timing](DYNAMIC.md) |
| `python3 pixel_replay.py --pixels cutouts --download` | Independent extraction from TESS full-frame images | [Pixel tests](PIXELS.md) |
| `python3 past_wasp.py --fetch` | 2007 SuperWASP eclipses | [Historical test](DYNAMIC.md#the-2007-eclipse-test) |
| `python3 ground_predict.py` and `python3 ground.py` | Predictions and ASAS-SN V3 measurements for all three objects | [Ground test](GROUND.md) |
| `python3 recoil.py --spectra spectra --photometry photometry` | Motion of the eclipsing pair in TIC 368334842. Requires the nine QLP files in [recoil_inputs.csv](recoil_inputs.csv) | [Velocity test](RECOIL.md) |
| `python3 wise_visits.py` | Weaker infrared timing evidence for TIC 368334842 | [Ground and infrared timing](GROUND.md) |
| `python3 ground_orbit.py` and `python3 linked.py` | Revised clock of HD 333425 and Gaia positions in eclipse | [Position test](LINKED.md) |
| `python3 hd_diagnostic.py --spectra spectra --trials 256` | Why a different orbit fails to cure the separated-visit discrepancy | [Diagnostic](VERIFY.md) |
| `python3 ir_check.py` | Infrared timing of HD 333425 from extracted WISE photometry | [Infrared measurements](ir_readme.md) |
| `python3 adjacent.py` | Sensitivity to the nearest shifted eclipse in infrared comparisons | [Event assignment](ir_readme.md) |
| `python3 colour.py --gaia DIR` | Could colour changes explain the apparent motion in HD 333425? | [Chromaticity](LINKED.md) |
| `python3 apertures.py --spectra spectra` | Measure each calcium signal after fitting away the other two spectra, without a reference star | [Aperture measurements](TESTS.md) |
| `python3 false_pairs.py --spectra spectra` | Two-star simulations on all three observed schedules. Requires all 13 files | [False hits](TESTS.md) |
| `python3 apertures.py --period-scan --spectra spectra` | Two retrospective searches for the eclipse period from the calcium lines | [Periods and aliases](TESTS.md) |
| `python3 apertures.py --field --spectra spectra` | Gaia scan-angle restrictions and matching the red neighbor's own spectra | [Field tests](TESTS.md) |
| `python3 linked.py --supplement` | A second single-line Gaia solution for TIC 368334842 | [Comparison](RECOIL.md) |
| `python3 projected.py` | Opposite velocities away from eclipse and the implied stellar mass scale | [Short orbits](TESTS.md) |
| `python3 eclipse_lines.py --photometry photometry` | Unsuccessful test for the lines fading in eclipse | [Depth test](TESTS.md) |

The timing, sky-position and infrared replays without data paths use derived tables. The notes distinguish checks of those tables from fits to original observations. In particular the WISE check starts from extracted photometry. A second analysis of the same pixels does not add a telescope.

## Credit and review

I used observations from ESA's Gaia mission processed by the Gaia Data Processing and Analysis Consortium. DPAC funding comes from national institutions, particularly the institutions participating in the Gaia Multilateral Agreement. The linked notes credit LAMOST, TESS, ASAS-SN, SuperWASP, WISE and the template archives. Original data retain the terms of their providers.

Ning Ye directed this analysis with OpenAI Codex assisting numerical work, checks and writing the report. Separate AI sessions conducted blind reanalyses and skeptical reviews. No outside expert has reviewed the result.
