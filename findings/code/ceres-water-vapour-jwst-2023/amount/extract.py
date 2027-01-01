"""cal file -> compact pixel table (npz): wavelength, sky offset, slice, detector x/y, flux, err, dq. Usage: extract.py OUTDIR cal.fits ..."""
import sys,os,warnings,numpy as np
warnings.filterwarnings("ignore")
from stdatamodels.jwst import datamodels
from jwst.assign_wcs import nirspec
from gwcs import wcstools
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
for f in sys.argv[2:]:
    o=f"{out}/{os.path.basename(f).replace('_cal.fits','.npz')}"
    if os.path.exists(o): continue
    with datamodels.open(f) as m:
        g=m.meta
        info=dict(target=g.target.proposer_name,grating=g.instrument.grating,det=g.instrument.detector,t=g.exposure.start_time,vhel=float(g.wcsinfo.velosys or 0),
            bunit=str(g.bunit_data),crds=str(g.ref_file.crds.context_used),ver=str(g.calibration_software_version),pixar=g.photometry.pixelarea_steradians,
            ra0=g.wcsinfo.ra_ref,dec0=g.wcsinfo.dec_ref,pa=g.aperture.position_angle,steps={k:str(getattr(g.cal_step,k,None)) for k in("msa_flagging","nsclean","clean_flicker_noise","flat_field","pathloss","barshadow","photom","saturation","jump","persistence")})
        print(os.path.basename(f),info)
        sci=np.asarray(m.data,"f4"); err=np.asarray(m.err,"f4"); dq=np.asarray(m.dq)
        C={k:[] for k in("lam","ra","dec","sl","x","y","f","e","dq")}
        for s,w in enumerate(nirspec.nrs_ifu_wcs(m)):
            x,y=wcstools.grid_from_bounding_box(w.bounding_box); ra,dec,lam=w(x,y)
            x=x.astype(int);y=y.astype(int); k=np.isfinite(lam)&np.isfinite(ra)&(x>=0)&(y>=0)&(x<2048)&(y<2048)
            x,y=x[k],y[k]
            for n,v in zip(C,(lam[k],ra[k],dec[k],np.full(x.size,s),x,y,sci[y,x],err[y,x],dq[y,x])): C[n].append(v)
        C={k:np.concatenate(v) for k,v in C.items()}
    lam=C["lam"]; lam=lam*(1e6 if np.nanmedian(lam)<1e-3 else 1)
    np.savez(o,lam=lam.astype("f8"),ra=C["ra"],dec=C["dec"],sl=C["sl"].astype("i1"),x=C["x"].astype("i2"),y=C["y"].astype("i2"),f=C["f"],e=C["e"],dq=C["dq"].astype("u4"),info=repr(info))
    print(" pixels",lam.size,"lam",lam.min().round(4),lam.max().round(4),"finite",np.isfinite(C["f"]).mean().round(3),flush=True)
