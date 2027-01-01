"""Same test on any G235H s3d cube: ring light minus (smooth curve x core spectrum); five cold-water lines fitted together at a scanned shift.
Frames: shift 0 = target at rest with its own gas-free expected velocity is NOT assumed; shift is km/s relative to lab wavelengths in the file's barycentric frame."""
import sys,numpy as np,warnings; warnings.filterwarnings("ignore")
from astropy.io import fits; from scipy.interpolate import BSpline
c=299792.458; W0=np.array([2.63060,2.64586,2.67943,2.69585,2.71117]); 
def spl(x,dk):
    a,b=x.min(),x.max()+1e-9; n=max(2,int(round((b-a)/dk))); t=np.linspace(a,b,n+1); return BSpline.design_matrix(x,np.r_[[a]*3,t,[b]*3],3).toarray()
f=sys.argv[1]; r1,r2=float(sys.argv[2]),float(sys.argv[3]); mode=sys.argv[4] if len(sys.argv)>4 else "core"
with fits.open(f,memmap=False) as H:
    h=H["SCI"].header; lam=(np.arange(h["NAXIS3"])+1-h["CRPIX3"])*h["CDELT3"]+h["CRVAL3"]; k=(lam>2.56)&(lam<2.78); lam=lam[k]; i0,i1=np.where(k)[0][[0,-1]]
    S=np.array(H["SCI"].data[i0:i1+1],"f8"); E=np.array(H["ERR"].data[i0:i1+1],"f8"); dq=np.array(H["DQ"].data[i0:i1+1]); pix=abs(h["CDELT2"])*3600
    vel=H["SCI"].header.get("VELOSYS",H[0].header.get("VELOSYS",np.nan)); tgt=H[0].header.get("TARGPROP"); vb=vel/1e3 if vel is not None else np.nan; date=H[0].header.get("DATE-BEG")
S[(dq&1)>0]=np.nan; S[S==0]=np.nan
im=np.nanmedian(S,0); yy,xx=np.indices(im.shape); q=np.where(np.isfinite(im),im,0); q=np.where(q>np.nanmax(q)*.15,q,0); cy,cx=(q*yy).sum()/q.sum(),(q*xx).sum()/q.sum()
if mode=="sky": cy,cx=[(n-1)/2 for n in im.shape]
R=np.hypot(yy-cy,xx-cx)*pix; rng=(R>=r1)&(R<r2)&np.isfinite(im); core=R<.2
with np.errstate(all="ignore"): D=np.nanmean(S[:,core],1)
D=np.where(np.isfinite(D),D,np.interp(lam,lam[np.isfinite(D)],D[np.isfinite(D)])); D/=np.median(D)
# ring spectrum: every spaxel minus its own smooth x core model, then weighted mean
idx=np.argwhere(rng); num=np.zeros(lam.size); den=np.zeros(lam.size); B=spl(lam,.03)
X=B*D[:,None] if mode!="sky" else B
if mode!="sky": X=np.c_[X,np.gradient(D),np.ones(lam.size)]
for y,x in idx:
    s=S[:,y,x]; ok=np.isfinite(s)
    if ok.sum()<.7*lam.size: continue
    for _ in range(4):
        p=np.linalg.lstsq(X[ok],s[ok],rcond=None)[0]; r=s-X@p; sc=1.4826*np.nanmedian(abs(r[ok])); ok=np.isfinite(s)&(abs(r)<5*sc)
    num[ok]+=r[ok]/sc**2; den[ok]+=1/sc**2
y=num/np.maximum(den,1e-30); cont=np.nanmedian(im[rng]); sg=2.2*.000396/2.3548
def fit(v,lines=W0,w=(.14,.065,.21,.13,.21)):
    t=sum(a*np.exp(-.5*((lam-l*(1+v/c))/sg)**2) for a,l in zip(w,lines))/.21; t=t-np.convolve(t,np.ones(61)/61,"same")*0
    M=np.c_[t,spl(lam,.012)]; wt=den**.5; p=np.linalg.lstsq(M*wt[:,None],y*wt,rcond=None)[0]; C=np.linalg.pinv((M*wt[:,None]).T@(M*wt[:,None])); return p[0],C[0,0]**.5
V=np.arange(-3000,3001,15.); A=np.array([fit(v) for v in V]); z=A[:,0]/A[:,1]; off=abs(V)>260; n=z[off].std(); m=z[off].mean(); z=(z-m)/n; near=abs(V)<150
j=np.where(near)[0][z[near].argmax()]; print("%-10s %s ring %.2f-%.2f core/ring %s light %.0f MJy/sr, core %.0f | velosys %.1f km/s | best |v|<150: %.1f sigma at %+.0f km/s, peak %.2f MJy/sr = %.2f%% of ring light | 1 sigma %.2f | false max %.1f min %.1f"%(tgt,date,r1,r2,mode,cont,np.nanmedian(im[core]),vb,z[j],V[j],A[j,0],100*A[j,0]/cont,A[j,1]*n,z[off].max(),z[off].min()))
print("    telescope rest frame (%+.0f): %.1f sigma; lab/Sun rest frame (0): %.1f sigma"%(-vb,np.interp(-vb,V,z),np.interp(0,V,z)))
one=[]
for l in W0:
    a=np.array([fit(v,[l],[.21]) for v in np.r_[V[j],V[off][::8]]]); zz=a[:,0]/a[:,1]; one.append("%.3f:%.1f"%(l,(zz[0]-zz[1:].mean())/zz[1:].std()))
print("    lines one by one at that shift:",*one); np.savez("raw/"+f.split("/")[-1][:12]+"_%s.npz"%mode,lam=lam,y=y,e=np.maximum(den,1e-30)**-.5,V=V,z=z)
