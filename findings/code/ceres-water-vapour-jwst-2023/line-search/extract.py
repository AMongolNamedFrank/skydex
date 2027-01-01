"""Map detector samples using the embedded GWCS. No spatial or spectral rebinning."""

from stdatamodels.jwst import datamodels
from astropy.io import fits
import numpy as np
import glob
import os

for p in sorted(glob.glob("data/*nrs1*")):
    with fits.open(p) as f:
        print(p, np.nanmax(f["WAVELENGTH"].data), flush=True)
for i, p in enumerate(sorted(glob.glob("data/*nrs2*"))):
    out = f"work/p{i}.npz"
    if os.path.exists(out):
        continue
    with datamodels.open(p) as m:
        y, x = np.where((m.wavelength > 2.565) & (m.wavelength < 2.785))
        w = m.meta.wcs
        ra, dec, l = w(x, y)
        assert np.nanmax(abs(l - m.wavelength[y, x])) < 2e-7
        a = (ra - np.nanmedian(ra)) * 3600 * np.cos(np.deg2rad(np.nanmedian(dec)))
        b = (dec - np.nanmedian(dec)) * 3600
        d = m.data[y, x].astype(float)
        err = m.err[y, x].astype(float)
        q = m.dq[y, x]
        s = m.regions[y, x]
        mask = np.isfinite(a + b + l + d + err) & (err > 0) & ((q & 3) == 0)
        core = mask & (d > np.percentile(d[mask], 98))
        print(
            p,
            mask.mean(),
            np.percentile(d[mask], [5, 50, 95, 99, 99.9, 100]),
            np.mean(a[core]),
            np.mean(b[core]),
            flush=True,
        )
        np.savez(out, x=x, y=y, a=a, b=b, l=l * 1000, d=d, e=err, q=q, s=s, ok=mask)
