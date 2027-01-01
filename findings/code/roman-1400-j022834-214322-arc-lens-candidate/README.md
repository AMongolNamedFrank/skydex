# Blue arc beside J022834.2-214322

`python3 verify.py` recomputes the quoted numbers from the tables here. It needs only the standard library.

## Data

- Roman WFI F158, program 1400, 17 December 2026: level 3 file set `r01400_p_v01142024001002_038m21x62y41_f158`; level 2 file sets `r0140001142024001002_0001_wfi16_f158`, `r0140001142024001002_0002_wfi16_f158`, `r0140001142024001002_0003_wfi14_f158` (MAST).
- Legacy Surveys DR10: colour image, catalogue (`ls_dr10.tractor`) and photometric redshifts (`ls_dr10.photo_z`) through the Astro Data Lab, read on 1 January 2027.

## Method

1. Search: for each extended galaxy in the level 3 catalogues, a stamp of 8.9 arcsec was cut. A model made of medians in elliptical rings was subtracted, and separately the stamp turned by 180 degrees; the smaller of the two leftovers was kept. Connected leftovers above 3 sigma that are long, thin and lie across the direction to the galaxy were scored. Stamps with diffraction spikes or trails were dropped.
2. Check: each level 2 exposure was put on a north-up grid of 0.055 arcsec with a local linear fit to the 50 nearest catalogue sources. Single pixels more than 5 sigma above their neighbours were replaced by the local median.
3. Arc outline: the connected region above 2.5 sigma in the smoothed median of the three exposures (556 pixels).
4. Light and error: sum of the model-subtracted picture inside the outline, for each exposure. Error: 1.48 times the median absolute deviation of the same sum with the outline moved to blank places (smoothed signal below 2 sigma on at least 97 percent of the outline, more than 1.1 arcsec from the galaxy).
5. Because the outline comes from the median of the same three exposures, the single-exposure numbers are somewhat too high.
6. Lens estimate in verify.py: a singular isothermal sphere, flat universe with H0 = 67.7 and matter density 0.31.

## Further tests (1 January 2027)

7. Curvature (`arc_ridge.csv`): the mean of the three model-subtracted exposures was cut into slices 0.275 arcsec wide along the arc's long axis. In each slice the ridge is the light-weighted centre within 3 pixels of the peak across the arc. A parabola was fitted to the slices with at least a quarter of the peak light, weighted by the square root of the light. The range of the radius comes from the scatter of the three single exposures (radii 3.9, 4.0 and 10.9 arcsec).
8. Width: profile across the straightened arc, full width at half maximum 0.27 to 0.35 arcsec; eight stars on the same exposure give a median of 0.18 arcsec.
9. Ground image: DECam g minus 0.032 times z (z blurred to the g seeing) removes the red galaxy. The Roman arc, blurred to 1.34 arcsec and put on the DECam pixels, was fitted to this image in a window of 5.5 arcsec radius: amplitude over its error is 18.9 at zero shift. The same shape turned by 90, 180 and 270 degrees around the galaxy gives 2.6, -2.3 and 4.1. Neighbouring DECam pixels are not independent, so 18.9 is somewhat too high; the DR10 catalogue gives 16.7 for its source at the arc.
10. Counter-image (`counter_image_test.csv`): a singular isothermal sphere with Einstein radius tE images an arc at radius r on the other side at radius 2 tE - r, with the same surface brightness and the same range of angles. This template was fitted to the model-subtracted image for tE from 1.10 to 2.00 arcsec. The error is the larger of the pixel noise and the scatter of the three exposures. Inside 0.5 arcsec the leftovers of the galaxy subtraction dominate and the test says nothing.
11. Colours (`colour_matched_redshifts.csv`): Legacy Surveys DR10 sources in the COSMOS field (RA 149.4 to 150.8, Dec 1.5 to 2.9) with a spectroscopic redshift in the DR10 photometric-redshift table and r between 22.6 and 24.2 (34,771). Kept: g-r within 0.18 of 0.415, r-z within 0.33 of 0.112, r-i within 0.30 of -0.151 (726). The spectroscopic sample is not complete, so the shares are a guide, not a probability.
12. Neighbours (`neighbour_counts.csv`): DR10 galaxies brighter than z = 22.5 with photometric redshift 0.70 to 0.85 in a field of 0.6 by 0.6 degrees around the target (1,623); counts around the target against 20,000 random places.
13. Einstein radius from the bend: a straight source behind a singular isothermal sphere is imaged with radius of curvature r squared over tE, where r is the distance of the image from the lens.

## Limits

- No spectrum of the galaxy or the arc.
- One Roman filter. The colour is from DECam, which does not resolve the arc.
- The hit rate of the search was not measured with artificial lenses.
- The counter-image test assumes a round lens. A flattened lens or a nearby mass changes where a second image would fall.
- The Einstein radius from the bend assumes a straight source.
- An earlier draft named four neighbours within 72 arcsec as a possible group. The counts against random places do not support a group.

## Checks for earlier reports, 1 January 2027

- Skydex: no position within 300 arcsec in the text and tables of all 4,317 entries (state of 1 January 2027, 16:50 UTC).
- lenscat (32,838 entries): nothing within 60 arcsec.
- NED within 30 arcsec: only WISEA J022834.20-214321.3, with no references.
- arXiv:2612.29317 (lens list at Zenodo 25235257, 579 entries): nearest entry 19 degrees away. arXiv:2612.33956: its nine commissioning fields are far from here.
- Other telescopes: Roman has only these three exposures of the place (MAST, 1 January 2027). No Hubble or Webb image (MAST). Euclid DR1 wide and deep mosaics do not cover it (IRSA).
- Not reached: SIMBAD, VizieR, SLED, NASA ADS.

## Acknowledgements

This work is based in part on observations made with the NASA Nancy Grace Roman Space Telescope. The data were obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, which is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS5-26555. The observations are associated with program 1400.

The Legacy Surveys (legacysurvey.org) provided the ground images, the catalogue and the redshifts, the latter through the Astro Data Lab at NSF NOIRLab. The lens compilation is lenscat (github.com/lenscat/lenscat).

Search, measurements and text were made with the AI system Claude (Anthropic). No astronomer has checked the candidate yet.
