# Where does the light disappear in HD 333425?

When the inner pair dims, the center of light moves away from that pair and toward the other star. A chance blend can do this too. The useful test is whether the *direction and size* of the shift change from eclipse to eclipse as the measured orbit predicts.

I carried out this test after inspecting these data. It is an additional physical check. It uses no positions measured in eclipse to choose the predicted displacement, but those observations had been examined before. The test reuses Gaia and ASAS-SN.

## Calculation

I started from the local fit to ASAS-SN eclipse times in [GROUND.md](GROUND.md), then fixed those orbital elements and fitted position, proper motion, parallax, inclination, node and angular scale to 71 Gaia scans outside the eclipse windows. I used the light-time amplitude to derive the orbit of the eclipsing pair in angular units. The phase convention points along the orbit of the star on the opposite side. Positive x on this line corresponds to the center of light moving away from the dimming pair.

For an eclipse removing a fraction d of the total flux, the displacement is d/(1−d) times the projected vector from the dimming pair to the center of light before the eclipse. I represent that vector by its nominal angular scale B and a time-dependent orbit projected onto each Gaia scan. All 18 eclipse positions in 14 groups are excluded from the fit above. The observed value of B comes from a one-coefficient regression against this predicted shape.

| Check | Result |
|---|---:|
| Angular scale of the center-of-light orbit | 1.58 mas |
| Angular scale of the eclipsing pair orbit from light travel | 4.31 mas |
| Predicted B | 5.90 mas |
| B from the eclipse displacements | 6.02 mas |
| RMS with no eclipse correction | 0.493 mas |
| RMS using the predicted shift | 0.109 mas |

B is the scale before multiplying by the fractional light-loss factor and projecting onto the scan. Gaia did not resolve two images 6 mas apart. Omitting each group in turn gave 5.88–6.13 mas for B. Allowing an independent position, proper motion and parallax for the dimming pair gave 7.87 mas instead, with a formal 0.79 mas uncertainty conditional on the fitted orbit.

A blend with an unrelated pair moving at constant space velocity fits worse, but the difference is much smaller after omitting one influential group. Residuals can be correlated within visits. In particular, changing color and Gaia instrument configuration around eclipses could bias position measurements. An unresolved system with two different long orbits can also mimic some of the motion. There is no independent mass determination here. The original catalogue-period timing test and the originally specified displacement of the two short-period spectra relative to the brighter one both failed.

## Replay

Run `python linked.py` from this directory. The position table combines measurements with matching transit identifiers from Gaia DR4 epoch astrometry and photometry. For each transit I excluded the first entry, averaged valid along-scan positions and scan directions and used the listed parallax factor. The main reduction used entries accepted by the astrometric solution. I also ran it with that filter lifted. Along-scan errors include a 0.065 mas floor. I applied a 0.10 mas floor as a stress check.

For an archive replay save the [astrometric data](https://gea.esac.esa.int/data-server/data?ID=2029399505107197952&RELEASE=Gaia+DR4&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&DATA_STRUCTURE=DATAMODEL_GAIA&FORMAT=csv) as `2029399505107197952_epoch_astrometry.csv` and the [photometry](https://gea.esac.esa.int/data-server/data?ID=2029399505107197952&RELEASE=Gaia+DR4&RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&DATA_STRUCTURE=DATAMODEL_GAIA&FORMAT=csv) as `2029399505107197952_epoch_photometry.csv`. Run `python linked.py --gaia DIR` to validate all 135 transit rows before applying the cuts in `observe`.

## Could changing colour move the image?

In 17 of the 18 eclipse measurements there is enough information for a [first-order colour check](colour.py). The missing position lacks a usable colour or sensitivity term. With these 17 and their available reference points, the RMS before fitting an eclipse displacement is 0.495 mas. The predicted motion leaves 0.114 mas.

For each transit I used the mean of [Gaia's along-scan colour factors](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_astrometry/ssec_dm_epoch_astrometry.html) on the same CCDs as the positions. I multiplied this derivative by the change in effective wavenumber estimated from BP−RP using [Lindegren et al., equation 3](https://arxiv.org/abs/2012.03380). This relation describes an average star in EDR3 and only estimates the scale of this effect in DR4.

The largest change in BP−RP from its uneclipsed median was 0.0056 mag. The estimated shift from the colour change was 0.0013 mas RMS. Even fitting an arbitrary multiple of this colour term alone left 0.493 mas RMS. Using the assumed astrometric colour as the reference instead gave a larger scale of 0.018 mas. Across both signs at one and three times the estimated correction, two ground reductions, stricter and looser position cuts, two noise floors and individual group omissions on the main fit, the change in B from the matched baseline was at most 5.1%. These tests do not address every instrument effect or settle membership.

Run `python colour.py --gaia DIR` using the same two archive files as above. The comparison reuses these data and the earlier orbital analysis.
