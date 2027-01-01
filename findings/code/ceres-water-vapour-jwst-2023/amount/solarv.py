"""Velocity of reflected sunlight in the disc spectrum against the TSIS-1 HSRS solar spectrum (vacuum), per dither; and of the gas lines one by one."""
import sys; from gasfit import *; from astropy.io import fits; from scipy.ndimage import gaussian_filter1d
import h5py
C=sys.argv[1]; obs=sys.argv[2]
with h5py.File("solar/hybrid_reference_spectrum_c2022-11-30_with_unc.nc") as H:
    K={k:np.array(H[k]) for k in H if H[k].ndim==1}; 
wl=K["Vacuum Wavelength"]/1e3; s=K["SSI"]; print("solar to",wl.max())
q=(wl>1.6)&(wl<2.73); wl,s=wl[q],s[q]; geo=GEO[obs]; step=.000396
def run(l1,l2,nrs,lab):
    BAND["tmp"]=("03101",l1,l2,step); out=[]
    for n in(1,2,3):
        D=load(C,obs,"tmp",n) if nrs==2 else None
        g=np.arange(l1,l2,step/2); G=np.arange(l1-.01,l2+.01,2e-5); S=gaussian_filter1d(np.interp(G,wl,s),2.2*step/2.3548/2e-5)
        V=np.arange(-250,251,5.); chi=np.zeros(V.size); k=D["good"]&(D["r"]<.22)
        for i in traces(D,k):
            L=D["lam"][i]; f=D["f"][i].astype(float); 
            if len(i)<200: continue
            P=spl(L,L.min(),L.max()+1e-6,.01); ok=np.ones(L.size,bool)
            for it in range(3):
                X=P*np.interp(L/(1+0/c),G,S)[:,None]; w=1/f; p=np.linalg.lstsq(X[ok]*w[ok,None],f[ok]*w[ok],rcond=None)[0]; z=(f-X@p)*w; sc=1.48*np.median(abs(z)); ok=abs(z)<4*sc
            for j,v in enumerate(V):
                X=P*np.interp(L/(1+v/c),G,S)[:,None]; p=np.linalg.lstsq(X[ok]*w[ok,None],f[ok]*w[ok],rcond=None)[0]; chi[j]+=(((f-X@p)*w)[ok]**2).sum()/sc**2
        j=chi.argmin(); a=np.polyfit(V[max(0,j-4):j+5],chi[max(0,j-4):j+5],2); v0=-a[1]/2/a[0]; exp=geo["r"]*0+geo["dd"]+{"Ceres":.27,"Pallas":-3.3,"Hygiea":.13}[geo["name"]]-D["info"]["vhel"]/1e3
        print(lab,"dither",n,"solar lines at %.1f km/s in pipeline frame (expected %.1f): zero-point offset %.1f +- %.1f, dchi2 %.0f"%(v0,exp,v0-exp,a[0]**-.5,np.median(chi)-chi.min())); out.append(v0-exp)
    return out
run(2.50,2.72,2,"2.50-2.72 um")
run(2.56,2.69,2,"2.56-2.69 um")
