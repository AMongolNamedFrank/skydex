"""Herschel's 556.9 GHz water line against Ceres's own glow, from the same test-particle gas as the JWST model.
Output: line area (divided by continuum, km/s) as a function of rate; inverted for the published areas. Gas in front absorbs; gas beside the disc inside the 38 arcsec beam emits."""
import numpy as np, sys, time; from sim import *
A10=3.458e-3; LAM=2.99792458e8/556.936e9; X=26.7275; J=lambda T:X/(np.exp(X/T)-1); DEL=2.17*725.27
RE=RC*np.r_[0,.3,.5,.7,.85,1.,1.15,1.35,1.6,2,2.6,3.5,5,7,10,15,22,32,46,66]; VE=np.arange(-2.5,2.51,.1); ZE=np.r_[0,60,120,200,300,450,700,1100,2000,1e7]
def pops(tab,r,age): RB,TB,pl,pu=tab; i,j=np.clip(np.digitize(r,RB)-1,0,len(RB)-2),np.clip(np.digitize(age,TB)-1,0,len(TB)-2); return pl[i,j],pu[i,j]
def gas(kind,T,hop,tab,n,h=30.,hours=40.,seed=5):
    rng=np.random.default_rng(seed); x=draw(kind,n,rng,T)*RC*1.0001; v=launch(x/RC,T,rng); m=len(x); al=np.ones(m,bool); age=np.zeros(m); H=np.zeros((2,len(RE)-1,len(ZE)-1,len(VE)-1)); esc=0
    for t,hh in steps(h,hours):
        x,v=step(x,v,hh); age+=hh; r=np.sqrt((x*x).sum(1)); hit=al&(r<RC)
        if hop and hit.any():
            nn=x[hit]/r[hit,None]; dark=nn@SUN<.05
            if dark.any():     # waits on the cold side, leaves at dawn
                q=nn[dark]; la=q@POLE; ss=SUN@POLE; HH=np.arccos(np.clip((.05-la*ss)/np.maximum(np.sqrt(1-la**2)*np.sqrt(1-ss**2),1e-6),-1,1)); s0=SUN-POLE*ss; s0/=np.linalg.norm(s0); w0=lcross(POLE,s0); nn[dark]=la[:,None]*POLE+np.sqrt(1-la**2)[:,None]*(np.cos(HH)[:,None]*s0-np.sin(HH)[:,None]*w0)
            x[hit]=nn*RC*1.0001; v[hit]=launch(nn,T,rng); age[hit]=0; r[hit]=RC*1.0001
        else: al&=~hit
        rho=np.hypot(x[:,0],x[:,1]); k=al&~((x[:,2]<0)&(rho<RC)); pl,pu=pops(tab,r[k],age[k]); w=hh*np.exp(-t/TAU)/m; f=rho[k]<RC
        hgt=np.where(f,x[k,2]-np.sqrt(np.maximum(RC**2-rho[k]**2,0)),0.); c=np.c_[rho[k],np.clip(hgt,0,9e6),np.clip(-v[k,2],-2.49,2.49)]
        for q,p in enumerate((pl,pu)): H[q]+=np.histogramdd(c,(RE,ZE,VE),weights=p*w)[0]
    return H                                            # molecules per (molecule/s)
def line(H,Q,TC=180.,beam=38.1):
    ar=np.pi*np.diff(RE**2)*1e6; N=H*Q/ar[None,:,None,None]/(.1*1e3); nl,nu=N; d_=A10*LAM**3/(8*np.pi)*(nl-nu); d_=np.maximum(d_,0); Jx=X*nu/np.maximum(nl-nu,1e-30*1e20); nd=5; S=np.zeros(len(VE)-1); rm=.5*(RE[1:]+RE[:-1]); bw=np.exp(-4*np.log(2)*(rm/DEL/beam)**2); ab=np.zeros_like(S); em=np.zeros_like(S)
    for i in range(len(ar)):
        I=np.full(len(S),J(TC)) if i<nd else np.zeros(len(S))
        for z in range(len(ZE)-1): t=d_[i,z]; I=I*np.exp(-t)+np.where(t>0,Jx[i,z],0)*(1-np.exp(-t))
        (ab if i<nd else em).__iadd__(ar[i]*bw[i]*(I-(J(TC) if i<nd else 0)))
    nrm=ar[:nd].sum()*J(TC); return .5*(VE[1:]+VE[:-1]),ab/nrm,em/nrm
def table(T,trap=''):
    d_=np.load("rot_%s%d_200.npz"%(trap,T)); import json; P=d_["P"].copy(); cnt=d_["cnt"]
    for i in range(P.shape[0]):
        g=np.where(cnt[i]>0)[0]; P[i]=P[i][g[np.abs(np.arange(P.shape[1])[:,None]-g).argmin(1)]]
    return d_["RB"],d_["TB"],P[:,:,1],P[:,:,3]      # levels 1_01 and 1_10
QG=np.logspace(25,28,61)
def invert(H,area,**k):
    a=np.array([(lambda o:(o[1]+o[2]).sum()*.1)(line(H,q,**k)) for q in QG]); ok=-a; i=np.argmax(ok); f=ok[:i+1]; return [float(np.exp(np.interp(-x,f,np.log(QG[:i+1]),left=np.nan,right=np.nan)))/1e27 if f.max()>=-x else np.inf for x in area],a
OB=np.load("herschel_obs.npz")
def prof(H,day,Q,**k):
    v,ab,em=line(H,Q,**k); S=1+ab+em; c=OB["v"]; return np.array([np.interp(np.linspace(a-.14,a+.14,9),v,S).mean() for a in c])
def pfit(H,day,**k):
    """rate range from the whole line shape. Free continuum level (+-3%). Noise doubled in variance because channels are linked."""
    c=OB["v"]; w=abs(c)<2.2; o=OB[day][w]; s=OB[day+"_s"]*2**.5; chi=[]
    for q in QG:
        m=prof(H,day,q,**k)[w]; b=((o*m).sum()/s**2+1/.03**2)/((m*m).sum()/s**2+1/.03**2); chi.append((((o-b*m)/s)**2).sum()+((b-1)/.03)**2)
    chi=np.array(chi); i=chi.argmin(); g=QG[chi<chi[i]+4]/1e27; return QG[i]/1e27,g.min(),g.max(),chi[i],chi[np.argmin(abs(QG-.6e27))]-chi[i],chi[np.argmin(abs(QG-.9e27))]-chi[i]
if __name__=="__main__":
    quick="quick" in sys.argv; areas=(-.73,-.58,-.88,-.25,-.17,-.33,-.29,-.25,-.13,-.06); print("rates in 1e27/s for published areas: 11 Oct -0.73 (-0.58,-0.88) | 24 Oct -0.25 (-0.17,-0.33) | Mar mean -0.29, -0.25 ; own reading of Fig 2c -0.13 | -0.06")
    for kind in (("globe",) if quick else ("globe","day","ice","noon")):
        for hop in ((False,) if quick else (False,True)):
            for T in ((200.,) if quick else (150.,200.,240.)):
                if kind in ("ice","noon") and T==240: continue
                t0=time.time(); H=gas(kind,T,hop,table(T),(8000 if quick else 60000)*(1 if kind=="globe" else 4 if kind=="day" else 12 if kind=="ice" else 25),h=60. if quick else 30.); q,a=invert(H,areas); v,ab,em=line(H,2e26); S=1+ab+em
                print("%-5s %-5s T%3d |"%(kind,"hop" if hop else "stick",T)," ".join("%.2f"%x for x in q),"| at 2e26: area %.3f (absorb %.3f emit %.3f) deepest %.2f at %.2f, top %.2f ; at 1e27 area %.3f"%(a[np.argmin(abs(QG-2e26))],ab.sum()*.1,em.sum()*.1,S.min(),v[S.argmin()],S.max(),a[np.argmin(abs(QG-1e27))]),"| continuum 160/200 K:"," ".join("%.2f"%invert(H,(-.29,),TC=c)[0][0] for c in (160.,200.)),"| %.0fs"%(time.time()-t0),flush=True)
                print("     line shape fit, 1e27/s best (2 sigma range) chi2, worse at 0.6, at 0.9:"," | ".join("%s %.2f (%.2f-%.2f) %.1f, +%.1f, +%.1f"%((dd,)+pfit(H,dd)) for dd in ("oct11","oct24","mar06")),flush=True)
                if kind in ("globe","day") and T==200: 
                    H2=gas(kind,T,hop,table(T,"trap_"),(8000 if quick else 60000)*(1 if kind=="globe" else 4),h=60. if quick else 30.); print("     with trapped 557 GHz light:"," | ".join("%s %.2f (%.2f-%.2f) %.1f, +%.1f, +%.1f"%((dd,)+pfit(H2,dd)) for dd in ("oct11","oct24","mar06")),flush=True)
                if quick: print("profile 2e26",[(round(float(a_),2),round(float(b_),2)) for a_,b_ in zip(v,S) if abs(a_)<1.3]); print("area vs Q",[(round(float(q_/1e27),3),round(float(x),3)) for q_,x in zip(QG[::4],a[::4])])
