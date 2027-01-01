# The three stellar spectra of HD 27562

**Ning Ye (@Atlearia)**

HD 27562 is the visual pair WDS 04212+0614 (A 1834, ADS 3144). The result here is the separation of **three** stellar spectra and the identification of a 5.169-day pair. The visual double and hints of spectroscopic binarity were already known. Membership of all three stars in a bound hierarchy and the assignment to a particular visual component remain open. No claim is made to discovery of either previously catalogued double signature by itself.

## Reproduce

Use Python 3.12, NumPy, pandas, SciPy, Astropy and requests. Tested versions are in requirements.txt. Run these commands from this directory. The first two commands use only the supplied tables.

```sh
python reproduce.py
python robustness.py
python reproduce.py --cache ../hd27562-data --download --controls
```

The third command downloads eight public inputs sequentially, about 35 MB in total. Rerun without `--download` for an offline check of those inputs. The cache is separate from the report. Nothing is uploaded. If an archive times out, rerun with the same cache. The URLs, local filenames and expected digests are in `inputs.csv`. A second PHOENIX mirror is allowed. The ESA server can supply a plain CSV or a single CSV in a ZIP. Keep the unzipped CSV for manual retrieval. Gaia hashes use the relevant columns in a fixed order sorted by transit ID, allowing row reordering and ignoring unused fields. The ESO digest masks the retrieval timestamp in one recognized hotfly COMMENT card. All other FITS bytes enter the digest.

The table replay refits the period from the reported velocities, checks predictions, eligibility and acceptance across all transits, and reports the number of dates. The raw replay also measures the FEROS velocities, re-extracts Gaia velocities, checks the coefficients and scores, and can run the injections. `robustness.py` supplies additional checks after the locked test. Input spectra and atmosphere models remain at their archives.

## Data and method

* [ESO FEROS, programme 090.D-0133(A)](https://archive.eso.org/dataset/ADP.2016-09-27T07:02:45.422), 2012 Dec 23, 900 s, resolving power 48,000. The file names HD-27562 and supplies a barycentric wavelength scale. The pipeline correction is −13.49 km/s. [Datson et al.](https://arxiv.org/abs/1412.8168) discuss continuum problems in this observing run. We divide out the broad shape and high-pass filter 23 nonoverlapping wavelength intervals from 4320 to about 6791 Å.
* `feros.py` cross-correlates with an air-wavelength [PHOENIX](https://doi.org/10.1051/0004-6361/201219058) 5400 K model. The first three peaks are positive in all 23 bands. A joint broadened-template fit with 5800, 5400 and 5000 K models returns −6.40, +52.28 and +17.85 km/s. `feros.csv` gives the peak and fit diagnostics. The side-lag RMS is a contrast scale. These intervals share a single exposure. Temperatures, widths and fitted amplitudes serve as template parameters.
* [ESA Gaia DR4](https://gea.esac.esa.int/archive/) source 3285079167403507584. The DR3 counterpart is 3285079167403296000. Times are barycentric JD in TCB minus 2455197.5. Velocities are km/s, positive for recession. `gaia.py` uses Gaia RVS samples from 846 to 870 nm at 0.025 nm spacing. It derives a template from clean early visits of 18 Sco, source 4345775217221821312. Calcium cores set the reference zero point. The astrometry product supplies scan angles joined by exact transit ID.
* The known visual pair can shift lines in a slitless spectrum. The working forecast for the apparent velocity of the third spectrum is 18 − 73 cos(scan angle − 291°). This approximates a half-arcsecond displacement at 8.75 km/s per 0.059 arcsec pixel. The early spectra set the sign and helped select the approximation. Do not interpret that apparent velocity swing as another fast orbit.
* Training used the FEROS observation and all 12 Gaia transits before day 3000. `earlyFits.csv` records three velocities a, b and c with template scales x, y and z. The fits have soft constraints on strengths, the projected third velocity and the pair centre of mass. Columns ea, eb and ec are local fit diagnostics conditional on those constraints. `clockfit.py` searches a circular pair over 0.02 to 1 cycle/day, then refines by least squares. The ESO time uses the barycentric midpoint and its input velocities are rounded to 0.001 km/s. The fitted period is 5.16872 days. Leaving out one date group at a time gives 5.16867–5.16887 days, a sensitivity range. Omitting deblended early transits gives 5.16866 days. The fit from early Gaia alone extrapolates the primary to −2.45 km/s at the FEROS epoch, about 4 km/s from the measurement. The joint fit uses that epoch.
* For the frozen `orbit.csv` let θ = 2π(t − 2200)/period and h = sine × sin θ + cosine × cos θ. The predictions are a = systemic + h and b = systemic − h/q. Model precision in the CSV is for reproducibility. Systematic velocity and timing uncertainty, blending and model choice limit physical precision.

## Test on later spectra

This target was selected in an exploratory search. A screen of 48 individual ESO spectra on a Gaia-selected list marked five hits. HD 27562 was the only one advanced to this later Gaia test. Its early spectra, along with the known visual pair, suggested a model for the moving third set of lines. This repository reproduces the selected target analysis.

The criteria were fixed before testing the five later Gaia spectra. The combined-mask fit searches three velocities on a grid from −98 to +121 km/s in 3 km/s steps, without using the clock or scan angle. Relative template weights are fixed at 0.46, 0.29 and 0.23. The three fitted velocities are sorted for comparison with the three predictions. They can coincide. A second fit at the predicted velocities estimates amplitudes and diagnostic scores for calcium and other lines separately.

Eligibility requires a scan angle, over 780 usable pixels, no contamination flag and all three predicted velocities at least 30 km/s apart. A pass requires maximum velocity error at most 12 km/s, every combined coefficient at least 0.09, and every score at least 3 in each separate mask. Require at least two dates separated by a day, at least one pass with no deblended CCDs, and two thirds of eligible visits passing. In the result tables, db counts deblended CCDs, pa is in degrees, all1 through all3 are ordered by template weight, and ca and met identify the separately fitted masks.

| Later data | Outcome |
|---|---|
| Five transits | Four eligible. Day 3356.33 excluded because two predictions were 3.57 km/s apart |
| Four eligible | All four passed across three date groups. Three had no deblended CCDs |
| Largest velocity discrepancy | 4.88 km/s combined, 4.88 km/s with the metal mask alone |
| Sorted three-velocity RMS | 1.96 km/s. Omitting the visual projection gives 18.71 km/s |
| Substituting the [published preliminary visual orbit](https://www.astro.gsu.edu/wds/bsl/cir215.pdf#page=2) | 2.17 km/s RMS using the same eligible visits |

The mask fits share spectra and a template. The scores use residual scatter or the median quoted noise, whichever is larger. Filtered pixels and adjacent transits can be correlated. The geometry and phase variants in `robustness.py` are descriptive. A half-cycle shift partly interchanges the pair and gives 5.03 km/s RMS. The quarter-cycle shifts give about 29 km/s.

`controls.py` injects shifted and broadened 18 Sco templates with correlated noise matched to the observed scale and masks. At the four eligible later geometries, zero of 400 trials with the second contribution removed and zero of 400 with the third removed met the pass criteria. With the third template assigned weights of 0.06, 0.12 and 0.20 before normalization, 2, 34 and 91 of 96 trials passed respectively. These conditional simulations reuse a matched template. They do not model every extraction artifact or establish a survey false-alarm probability. The weights do not measure physical light fractions.

## Prior evidence

[WDS](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=B/wds) lists one visual pair. The [Geneva–Copenhagen Survey](https://www.aanda.org/articles/aa/pdf/2004/18/aa0959.pdf#page=32) flags spectroscopic binarity for HD 27562 AB in V/117A, with a systemic velocity of 26 ± 5 km/s from one CORAVEL visit. Gaia had already supplied double velocities. Finding a binary by itself would add little. The distinguishing evidence here is the simultaneous separation of three spectra, two following one short clock and the other tracking the projection expected for the visual companion. Archival checks cannot guarantee absolute priority or exclude all line-of-sight blends.

Ning Ye directed this analysis with OpenAI Codex assisting numerical work, checks and writing the report.

## Independent analysis and figure

See [prior work and identity](PRIOR.md) and [independent tests](spectral_review.md). After the raw replay above run the commands below.

```sh
python spectral_review.py --cache ../hd27562-data --save review_output
python geometry.py
python figure.py --cache ../hd27562-data
```

The position check substitutes the measured Gaia separation and angle for the early prediction. At 8.75 km/s per 0.059 arcsec the projected shift has amplitude 72.81 km/s. The four separated tests give 2.44 km/s RMS with these substituted values. This is a check after unblinding.

The left panel is the mean of 118 filtered absorption lines, with negative lobes from the filter. Letters label spectral components only. The right panel folds the spectroscopic velocities at day 2200 modulo 5.16872 days. The two curves use FEROS and the early Gaia data. The four eligible later spectra are assigned to tracks by sorted velocity after fitting without phase constraints. Some points overlap. One test visit had deblended detector crossings. Run `python figure.py` to plot from the tables alone.

The blind optical work and subsequent numerical review used separate AI sessions. No outside expert has reviewed the result.

This work uses data from the [European Space Agency Gaia mission](https://www.cosmos.esa.int/gaia), processed by the [Gaia Data Processing and Analysis Consortium](https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement. Based on observations collected at the European Southern Observatory under programme 090.D-0133(A), retrieved from the [ESO Science Archive Facility](https://doi.org/10.18727/archive/33). This research also used SIMBAD and VizieR at CDS, Strasbourg.
