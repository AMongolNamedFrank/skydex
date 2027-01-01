# Independent checks on HD 27562

These checks use the same archived observations as the main analysis. A different analyst derived the optical velocities before seeing the other fits. The Gaia comparison was devised after the orbital solution was shown. Neither check constitutes outside peer review.

## Replay

Place spectral_review.py beside earlyResult.csv and lateResult.csv. Use the same Python environment as reproduce.py. After the archive step has verified the cache, run

```sh
python spectral_review.py --cache cache --save review_output
```

The optional output directory must be new. The script runs offline. Pass `--tables path/to/tables` if the tables are elsewhere, or `--feros-only` for just the optical analysis. The latter requires only the FITS product ADP.2016-09-27T07:02:45.422.fits in the cache. The stellar line mask is in the script. The output feros_profiles.npz contains the 118 rest wavelengths in air Å, the velocity grid in km/s and an array of 118 filtered absorption profiles. Its keys are `air`, `vel` and `profile`. The unweighted mean of the profiles is the curve fitted here.

## Optical spectrum

The principal autocorrelation peak away from zero lies near 60 km/s. An approximate mask of strong optical stellar lines, excluding several conspicuously contaminated regions, shows three features. Each line is interpolated onto a velocity grid after dividing by a local continuum and suppressing both very sharp noise and broad structure. This filtering changes the absolute depths. The mask is a pattern detector rather than a precision velocity standard.

Fit the mean profiles over −45 to +96 km/s using two or three positive Gaussian features with a sloping background. Repeat with a quadratic baseline and a rotational broadening kernel per component. The positions in the fits are restricted to windows chosen after inspecting the mask peaks. A subsequent check lets both centers of a two-feature model range over −80 to +128 km/s. The best solution again uses the two strongest peaks. The third feature remains visible even if the two main lines can broaden independently.

| Optical range in Å | Lines | A | C | B |
|---|---:|---:|---:|---:|
| Full mask | 118 | −6.0 | +17.4 | +52.5 |
| Below 4550 | 28 | −5.6 | +17.6 | +53.7 |
| 4550–5150 | 20 | −5.9 | +16.9 | +51.7 |
| 5150–5650 | 36 | −6.2 | +17.9 | +52.6 |
| Above 5650 | 34 | −6.2 | +17.8 | +52.3 |

These are rotational-profile centers in km/s. The letters identify spectral tracks only. The summed squared residual for three features in the full mask is 6.3% of the two-feature value. With 9 km/s offsets to either side, the absorption depth near +19 km/s exceeds the average of its flanks in 101 of 118 lines. Removing neighbors within 220 km/s gives 74 of 84 near +18 km/s. No one of 30,000 randomized masks per test reaches the measured curvature. This checks coherence across lines. Selection of the velocity region after inspecting this spectrum, correlations, and the lack of a full two-star simulation prevent interpreting the randomization as a false-alarm probability.

## Gaia test after unblinding

The velocity hypotheses come from the main analysis. The fit here needs neither a stellar spectral template nor velocities measured on the late spectra. Interpolate each flux deficit onto a common log-wavelength grid. Suppress the continuum with an eight-pixel Gaussian, taper both edges and retain Fourier modes 12 to 190. For each mode, fit independent complex coefficients for the chosen tracks on the early transits by linear least squares. The velocity determines a phase shift. Predict all late spectra using the early coefficients without refitting. A and B follow the inner orbit, C includes the scan-dependent displacement, and F replaces C by a constant +18 km/s. The latter is a diagnostic of a model that ignores the slitless projection.

| Data subset | Early | Late | ABC | AB | AC | BC | ABF |
|---|---:|---:|---:|---:|---:|---:|---:|
| All uncontaminated | 12 | 5 | 0.330 | 0.463 | 0.422 | 0.906 | 0.514 |
| Zero deblended CCDs | 9 | 4 | 0.371 | 0.559 | 0.513 | 1.096 | 0.613 |
| As above, masking the Ca triplet and 862.3 nm | 9 | 4 | 0.681 | 0.801 | 0.825 | 1.235 | 0.988 |

The numbers are summed late squared errors divided by late spectral power in the retained modes. All five late spectra are included in row one, even the blended visit excluded by the main separation test. Model ABC has the smallest error on every listed visit in all three selections. Closely spaced visits are correlated. The subsets overlap. This tests the main velocity tracks against specific missing-component explanations, with no claim of an independent period fit or a survey-wide error probability.
