# Three stellar spectra in HD 200531

Ning Ye (@Atlearia)

To verify the published tables, run `python run.py` from this directory. To retrieve the public data and repeat the fits, use the commands below in a Python 3.12 environment. The two raw files stay outside the report. For offline use, omit `--download` and supply the files described in [template_notes.md](template_notes.md). The optional controls run more slowly.

```sh
python -m pip install -r requirements.txt
python run.py --cache ../hd200531-data --download --controls
python figure.py
```

## What each calculation tests

1. [Template forecast](template_notes.md) fits 40 spectra and tests 20 later ones. The longer clock failed one test. Small frequency changes in the randomized comparison are clipped to ±0.3%, which places many trials exactly at those boundaries. Fifteen of the 26 successful full-band alternatives lie there. Their number is a diagnostic only.
2. [Independent line analysis](line_notes.md) starts with pixel variation, fits each calcium line and tests ten weaker features. The reviewer knew the proposed periods and limitations. The data are the same Gaia spectra.
3. [Fourier analysis](fourier.py) learns the component line shapes from the observations. No stellar template enters this fit. Starting near the initial orbital solution, it estimates the three velocities relative to arbitrary constant component zero points. The inner orbit is circular. The outer one is eccentric. For every trial orbit it solves for the three complex Fourier coefficients at each retained frequency by regularized least squares. The passband includes wavelengths of 41–465 km/s in velocity space.
4. The comparison fits two unknown line shapes with freely adjustable velocities at each early epoch. It tries ten initializations and a grid search with local refinement. The two profiles then remain fixed, but their velocities can change freely on each later visit. For three profiles everything is fixed in advance of the comparison. Both models learn their profiles only from the same first 40 spectra. These are exploratory tests devised with knowledge of earlier analyses, including examples of later velocities. They reuse the time split. There is no guarantee of a global minimum.

Fourier squared errors are 0.9925 for three and 1.2175 for two, a reduction of 18.5%. Away from calcium they are 0.6845 and 0.7307. Summing by groups separated by gaps longer than one day gives an advantage in all 15 groups in both bands. If the two-component model instead learns new profiles from the test set, its error falls to 1.0004 overall and 0.6111 away from calcium. It then wins the latter comparison. Relearning all three line shapes too gives 0.7852 and 0.5390 respectively. See [full spectrum](cv_all.csv) and [weaker lines](cv_weak.csv) for the comparison with profiles held fixed. The units depend on filtering. No direct comparison of error magnitudes between bands is intended.

An additional blind analysis required three separate, coincident peaks in calcium and weaker lines in the same visit. Only three of the first 40 and none of the last 20 met that rule. A single-visit simulation with a third template of weight 0.21 recovered 134/500, falling to 15/500 at 0.14. These weights are specific to that test. The negative result limits claims about individual spectra. The identification rests on repeatable motion across observations. No outside spectrograph has confirmed it.

## Reading the figure

The graph shows selected visits 12, 48 and 55 (zero-based, time sorted), chosen to show different velocity orders. The white curve averages the three calcium lines on a common velocity grid and subtracts a broad Gaussian smoothing from a narrow one (37 and 5 km/s). Negative lobes are a filtering effect. Dashed lines come from the early model. Some velocities appear as shoulders. The graphic does not independently measure the velocities. Dates are rounded down on the Gaia barycentric time scale. Rebuild the profiles with `python figure.py --spectra ../hd200531-data --verify`.

## Credits

Based on data from the [European Space Agency Gaia mission](https://www.cosmos.esa.int/gaia), processed by the [Gaia Data Processing and Analysis Consortium](https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement. The work also used SIMBAD and VizieR at CDS, Strasbourg. See [PRIOR.md](PRIOR.md) for context and limits on priority.

Ning Ye directed this analysis with OpenAI Codex assisting numerical work, checks and writing the report. Separate AI sessions handled blind checks and review. No outside expert has reviewed the result.

The separate blind peak test is reproducible with `python peak_test.py ../hd200531-data --controls`. It prints the total number, the count passing calcium criteria alone, the count passing the combined criterion, and the median weakest additional-line score among the calcium selections. The controls simulate 500 transits per strength. Their weights are internal to that simulation.
