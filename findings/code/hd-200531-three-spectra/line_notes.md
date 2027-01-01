# Independent checks of the three spectra in HD 200531

Run `python line_check.py --spectra raw` with NumPy, pandas and SciPy. Use the same Gaia epoch spectra as the reference spectrum check, with files `1868150077570725504.csv.gz` and `4345775217221821312.csv.gz` in `raw`. The output is shown in `line_results.txt`. This analysis used the same observations and was designed after the original results were known. It tests sensitivity to the method.

## Do both periods show up without a model of the stars?

At each wavelength, fit sinusoids with periods from 1 to 250 days. Sum the reduction in squared residuals over wavelengths. Remove the strongest term and repeat. The first three periods are about 53 days, 3.053 days and half of 3.053 days. This holds both close to the calcium lines and more than 310 km/s from them. The half-period signal can arise when two lines repeatedly approach and separate. The search alone cannot count stars.

## Do the directions of motion follow from each line?

Fit each calcium line separately with a Gaussian core and broader wing for each star. Start near the proposed velocities. Keep the two trial periods and let each star have its own amplitude and phase at each frequency. The fit allows either sign. Across the three calcium lines, A and B have fast cosine coefficients near +72 and −86 km/s. Their slow terms are both near −23 km/s, opposite C at roughly +46 km/s. These are coefficients in a harmonic model. Their values depend on the phase convention and differ from orbital semiamplitudes.

Using only the first 40 spectra to predict the final 20, each calcium line favors three moving profiles over fits with two, and over fits that remove the slow motion of the pair or of C. The comparison uses summed squared residuals. The observing groups are separated by gaps longer than one day.

## Can a blended pair explain the weaker lines?

The check takes ten weaker features from 18 Sco. Three predicted velocities come from the early 850.035 nm calcium line alone, with fixed Gaussian widths for the weaker features. The two-star comparison can choose new velocities and widths at every transit from that calcium line. Both models learn the depth of each weak line on early spectra. The three-star model gives lower total error on later spectra, including after any one group is removed. C is never more than 80 km/s from both other stars in this test, so it requires a joint fit.

Giving the two-star model new depths for every line in every later spectrum beats the fixed three-star prediction. Giving both models this freedom restores the advantage for three. These comparisons test specific alternatives. They provide no survey-wide false-alarm probability, independent telescope confirmation or precise orbital solution.
