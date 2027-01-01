# Gas model behind the kg per second figures

`sim.py` follows water molecules leaving Ceres under its gravity. `cases.py` fits sources and temperatures to the JWST line brightness, and `herschel.py` runs the same gas through Herschel's 557 GHz line. Output is in `results.txt`.

These are the scripts as used. They read intermediate files too large to attach, which `psf.py`, `cells_lv.py`, `rot.py` and `eff.py` make from the calibrated exposures, kept in a folder called `cache`. Herschel's line shapes were read off published plots, and those readings are not attached.
