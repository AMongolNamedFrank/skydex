"""Joint fit of gas lines + scattered target light, per spatial trace, on detector pixels (no cubes)."""
import numpy as np, glob, ast
from scipy.interpolate import BSpline
import fluor
c=2.99792458e5; h=6.62607e-34
GEO={"o001":dict(name="Ceres",r=2.55244,d=2.01652,dd=-20.21,dia=.6593),"o005":dict(name="Pallas",r=2.29785,d=2.10780,dd=-17.84,dia=.3598),"o006":dict(name="Hygiea",r=2.79176,d=2.61700,dd=22.63,dia=.2145)}
# Pallas/Hygiea ephemeris rows are for 22:20-23:20 UT on the date; their exposures were hours earlier. Fine for distance (<0.01%), deldot good to ~0.1 km/s.
BAND={"h2o":("03101",2.50,2.92,0.000396),"co2":("03103",4.15,4.37,0.000665),"co":("03103",4.48,4.87,0.000665),"h2o_hot":("03103",2.88,3.10,0.000665)}
def load(C,obs,band,n):
    act,l1,l2,_=BAND[band]; fs=sorted(glob.glob(f"{C}/pix/jw01244{obs[1:]}001_{act}_0000{n}_nrs{'1' if band=='h2o_hot' else '2'}.npz")); d=np.load(fs[0]); info=ast.literal_eval(str(d["info"]))
    lam=d["lam"]; k=(lam>l1-.01)&(lam<l2+.01); D={q:d[q][k] for q in("lam","ra","dec","sl","x","y","f","e","dq")}
    good=np.isfinite(D["f"])&((D["dq"]&3)==0)&np.isfinite(D["e"])&(D["e"]>0)
    f=D["f"]; cut=np.nanpercentile(f[good],97); b=good&(f>cut)
    sat=(D["dq"]&2)>0   # saturated core: use flagged pixels (any flux) to help find the centre
    wt=np.where(b,f,0.); 
    if (sat&(f!=f)).mean()>.002 or band in("co2","co"):
        m=sat; r0,d0=D["ra"][m].mean(),D["dec"][m].mean()
        for _ in range(8):
            q=sat&(np.hypot((D["ra"]-r0)*np.cos(np.radians(d0)),D["dec"]-d0)*3600<.5); r0,d0=D["ra"][q].mean(),D["dec"][q].mean()
    else: r0,d0=np.average(D["ra"],weights=wt),np.average(D["dec"],weights=wt)
    for _ in range(3):
        if band in("co2","co") : break
        q=b&(np.hypot((D["ra"]-r0)*np.cos(np.radians(d0)),D["dec"]-d0)*3600<.5); r0,d0=np.average(D["ra"][q],weights=f[q]),np.average(D["dec"][q],weights=f[q])
    D["dx"]=(D["ra"]-r0)*np.cos(np.radians(d0))*3600; D["dy"]=(D["dec"]-d0)*3600; D["r"]=np.hypot(D["dx"],D["dy"]); D["good"]=good
    # along-slice coordinate: principal direction inside one slice
    s=D["sl"]==np.bincount(D["sl"]).argmax(); u=np.linalg.svd(np.c_[D["dx"][s]-D["dx"][s].mean(),D["dy"][s]-D["dy"][s].mean()][::7],full_matrices=False)[2][0]; u=u*np.sign(u[1] if abs(u[1])>abs(u[0]) else u[0])
    D["al"]=D["dx"]*u[0]+D["dy"]*u[1]; D["ac"]=-D["dx"]*u[1]+D["dy"]*u[0]
    D["tr"]=D["sl"].astype(int)*1000+np.floor((D["al"]+5)/.1).astype(int); D["info"]=info; D["cen"]=(r0,d0); D["n"]=n
    return D
def spl(lam,l1,l2,dk):
    n=max(2,int(round((l2-l1)/dk))); t=np.linspace(l1,l2,n+1); T=np.r_[[l1]*3,t,[l2]*3]; x=np.clip(lam,l1,l2-1e-9)
    return BSpline.design_matrix(x,T,3).toarray()
def traces(D,k):
    o=np.where(k)[0]; o=o[np.argsort(D["tr"][o],kind="stable")]; t=D["tr"][o]; e=np.r_[0,np.where(np.diff(t))[0]+1,len(t)]
    return [o[a:b] for a,b in zip(e[:-1],e[1:])]
def template_D(Ds,l1,l2,step,rmax=.25,rmin=0.,iters=4):
    """Stack disc pixels: each trace divided by its own smooth throughput, combined on a grid of half a pixel."""
    g=np.arange(l1-.012,l2+.012,step/2); T=np.ones(g.size); seg=[]
    for D in Ds:
        for i in traces(D,D["good"]&(D["r"]<rmax)&(D["r"]>=rmin)):
            if len(i)>200: seg.append((D["lam"][i],D["f"][i],np.maximum(D["e"][i],1e-6)))
    for it in range(iters):
        num=np.zeros(g.size);den=np.zeros(g.size)
        for L,f,e in seg:
            a,b=L.min(),L.max()+1e-6; m=np.interp(L,g,T); B=spl(L,a,b,.03)*m[:,None]; w=1/e; ok=np.ones(L.size,bool)
            for _ in range(3):
                p=np.linalg.lstsq(B[ok]*w[ok,None],f[ok]*w[ok],rcond=None)[0]; z=(f-B@p)*w; ok=abs(z)<4*1.48*np.median(abs(z))
            P=(B@p)/m; y=f/P; W=(P*w)**2*ok; j=np.searchsorted(g,L)-1; fr=(L-g[j])/(g[1]-g[0]); j2=np.clip(j+1,0,g.size-1)
            np.add.at(num,j,y*W*(1-fr));np.add.at(den,j,W*(1-fr));np.add.at(num,j2,y*W*fr);np.add.at(den,j2,W*fr)
        T=np.where(den>0,num/np.maximum(den,1e-30),1.)
    return g,T,den
# frame: the pipeline DIVIDES wavelengths by 1+velosys/c (jwst.assign_wcs.util.velocity_correction)
def gas_template(mol,T,geo,vbary,lam,rho_km,shift=0.,fw=2.2,step=.000396,v_kms=.5,Q=1e26,pick=None,shuffle=None):
    """MJy/sr for outflow Q,v at projected distance rho. Wavelengths in the pipeline's barycentric frame + shift km/s."""
    w,g,_=fluor.lines("h2o" if mol=="h2o_hot" else mol,T)
    if shuffle is not None: g=g[shuffle(len(g))]
    if pick is not None: m=pick(w); w,g=w[m],g[m]
    k=g>g.max()*2e-3; w,g=w[k],g[k]
    z=w*(1+(geo["dd"]-vbary+shift)/c); s=fw*step/2.3548; I=np.zeros(lam.size); o=np.argsort(lam); Ls=lam[o]
    for w0,g0 in zip(z,g/geo["r"]**2):
        a,b=np.searchsorted(Ls,[w0-5*s,w0+5*s]); u=Ls[a:b]
        I[o[a:b]]+=g0*(h*c*1e3/(w0*1e-6))*np.exp(-.5*((u-w0)/s)**2)/(s*2.5066)*w0**2   # photons->W; per um * um^2
    N=Q/(4*v_kms*1e3*rho_km*1e3)                       # m^-2
    return I*N/(4*np.pi)*1e-6/(c*1e3)*1e20             # W/m2/sr/um*um^2 = 1e-6 m -> /c -> W/m2/Hz/sr -> MJy/sr
class Ring:
    """Linear algebra prepared once; then any template can be fitted quickly."""
    def __init__(s,Ds,geo,Dg,l1,l2,step,r1,r2,dk=.03,deriv=True,sel=None,const=True):
        s.geo=geo; s.step=step; g,T=Dg; dT=np.gradient(T,g); s.parts=[]
        for D in Ds:
            vb=D["info"]["vhel"]/1e3; k=D["good"]&(D["r"]>=r1)&(D["r"]<r2)&(D["lam"]>l1)&(D["lam"]<l2)
            if sel is not None: k&=sel(D)
            for i in traces(D,k):
                if len(i)<150: continue
                L=D["lam"][i]; f=D["f"][i].astype(float); m=np.interp(L,g,T); B=[spl(L,L.min(),L.max()+1e-6,dk)*m[:,None]]
                if deriv: B.append((np.interp(L,g,dT)*1e-4)[:,None])
                if const: B.append(np.ones((L.size,1)))
                B=np.hstack(B); ok=np.ones(L.size,bool); e=D["e"][i]; o=np.argsort(L); 
                es=np.empty(L.size); q=np.array_split(o,max(1,len(o)//100)); 
                for a in q: es[a]=np.median(e[a])            # smooth error, so noise spikes do not bias weights
                for _ in range(4):
                    p=np.linalg.lstsq(B[ok]/es[ok,None],f[ok]/es[ok],rcond=None)[0]; z=(f-B@p)/es; sc=max(1e-3,1.4826*np.median(abs(z[ok]))); ok=abs(z)<4.5*sc
                W=1/(es[ok]*sc); q_,_=np.linalg.qr(B[ok]*W[:,None]); y=f[ok]*W; y=y-q_@(q_.T@y)
                s.parts.append(dict(L=L[ok],W=W,Q=q_,y=y,r=D["r"][i][ok],dx=D["dx"][i][ok],dy=D["dy"][i][ok],cont=(B@p)[ok],vb=vb,n=D["n"],rej=1-ok.mean(),sc=sc,ac=np.median(D["ac"][i]),al=np.median(D["al"][i]),x=D["x"][i][ok]))
        if not s.parts: raise ValueError("empty ring")
        s.km=geo["d"]*725.27; s.npix=sum(p["L"].size for p in s.parts); s.cont=np.average(np.concatenate([p["cont"] for p in s.parts]),weights=np.concatenate([p["W"]**2 for p in s.parts]))
        s.L=np.concatenate([p["L"] for p in s.parts]); s.R=np.concatenate([p["r"] for p in s.parts]); s.e=np.r_[0,np.cumsum([p["L"].size for p in s.parts])]; s.vb=np.array([p["vb"] for p in s.parts]); s.vm=s.vb.mean()
    def fit(s,mol,T,shift=0.,parts=False,**kw):
        key=(mol,T,kw.get("fw"),repr(sorted((k,v) for k,v in kw.items() if not callable(v))),id(kw.get("pick")),id(kw.get("shuffle")))
        if getattr(s,"key",None)!=key:          # fine-grid template at rho = 1000 km, zero shift, mean barycentric velocity
            s.key=key; s.G=np.arange(s.L.min()-.08,s.L.max()+.08,s.step/12); s.TG=gas_template(mol,T,s.geo,s.vm,s.G,1000.,0.,step=s.step,**kw)
        t=np.interp(s.L/(1+shift/c),s.G,s.TG)*1000./(s.R*s.km); nu=np.empty(len(s.parts));de=np.empty(len(s.parts))
        for j,p in enumerate(s.parts):
            u=t[s.e[j]:s.e[j+1]]*p["W"]; u=u-p["Q"]@(p["Q"].T@u); nu[j]=u@p["y"]; de[j]=u@u
        return (nu,de) if parts else (nu.sum()/de.sum(),de.sum()**-.5)
    def stack(s,bins,wt=True):
        """residual (data minus fitted scattered light) averaged in wavelength bins, MJy/sr"""
        L=s.L; y=np.concatenate([p["y"]/p["W"] for p in s.parts]); W=np.concatenate([p["W"]**2 for p in s.parts]); j=np.digitize(L,bins)-1; k=(j>=0)&(j<len(bins)-1)
        a=np.bincount(j[k],W[k]*y[k],len(bins)-1); b=np.bincount(j[k],W[k],len(bins)-1); return .5*(bins[1:]+bins[:-1]),a/np.maximum(b,1e-30),np.maximum(b,1e-30)**-.5
def scan(R,mol,T,V=None,**kw):
    V=np.arange(-6000,6001,40.) if V is None else V
    A=np.array([R.fit(mol,T,v,**kw) for v in V]); return V,A[:,0],A[:,1]
def summary(R,mol,T,**kw):
    V,A,S=scan(R,mol,T,**kw); z=A/S; off=abs(V)>300; sc=1.4826*np.median(abs(z[off]-np.median(z[off]))); rms=z[off].std(); i0=np.argmin(abs(V)); near=abs(V)<200; ip=np.where(near)[0][np.argmax(z[near])]
    return dict(A=A[i0],formal=S[i0],snr_formal=z[i0],offmean=z[off].mean(),offrms=rms,offmad=sc,snr=(z[i0]-z[off].mean())/rms,maxoff=z[off].max(),minoff=z[off].min(),vmax_off=V[off][z[off].argmax()],vpeak=V[ip],zpeak=z[ip],V=V,z=z,Av=A,Sv=S)
