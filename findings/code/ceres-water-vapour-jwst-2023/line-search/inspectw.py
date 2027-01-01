"""Check the sign of the velocity correction by disabling it in memory only."""

from stdatamodels.jwst import datamodels
from astropy.io import fits
import glob
import numpy as np

for path in sorted(glob.glob("data/*00001_nrs2_cal.fits")):
    with datamodels.open(path) as m:
        w = m.meta.wcs
        y, x = np.where((m.wavelength > 2.67) & (m.wavelength < 2.671))
        y, x = y[::20], x[::20]
        a = w(x, y)[2]
        for v in w.get_transform("detector", "slicer").selector.values():
            v["velocity_correction"].amplitude = 1
        b = w(x, y)[2]
        shift = np.nanmedian(a / b - 1) * 299792458.0
        print(path, a[0], b[0], shift, "m/s")
        assert abs(shift + fits.getval(path, "VELOSYS", 1)) < 5
