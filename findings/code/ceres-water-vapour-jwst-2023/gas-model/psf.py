"""Telescope blur from Ceres's own light: uniform disc (radius 0.33 arcsec) through Gaussian core + Moffat wing, fitted to the radial light profile 2.6-2.8 um."""
from gasfit import *; from scipy.signal import fftconvolve; from scipy.optimize import least_squares
C="cache"; r=[];f=[];sat=0
for n in (1,2,3):
    D=load(C,"o001","h2o",n); k=D["good"]&(D["lam"]>2.6)&(D["lam"]<2.8); r.append(D["r"][k]); f.append(D["f"][k]); q=(D["r"]<.25); print(n,"flagged share inside 0.25:",(~D["good"][q]).mean())
r=np.concatenate(r);f=np.concatenate(f); E=np.r_[np.arange(0,.6,.05),np.arange(.6,2.5,.1)]; c=.5*(E[1:]+E[:-1]); I=np.array([np.median(f[(r>=a)&(r<b)]) for a,b in zip(E[:-1],E[1:])])
h=.025; x=np.arange(-4,4+h/2,h); X,Y=np.meshgrid(x,x); rr=np.hypot(X,Y); disc=(rr<.3295).astype(float)
def psf(p): s,w,a,b=p; g=np.exp(-.5*(rr/s)**2); m=(1+(rr/a)**2)**-b; return (1-w)*g/g.sum()+w*m/m.sum()
def mod(p): M=fftconvolve(disc,psf(p[:4]),mode="same"); return p[4]*np.interp(c,x[len(x)//2:],M[len(x)//2,len(x)//2:])
s=least_squares(lambda p:np.log(mod(p)/I),[.07,.15,.1,1.5,I[0]],bounds=([.03,.01,.03,1.05,0],[.15,.9,.6,3,np.inf])); print("sigma,w,a,beta,peak",s.x.round(4))
for a,b,d in zip(c,I,mod(s.x)): print("%.3f  %.0f  model %.0f"%(a,b,d))
np.savez("psf.npz",p=s.x[:4],r=c,I=I,mod=mod(s.x)); p=psf(s.x[:4]); print("light share within .1,.3,1 arcsec",[round(float(p[rr<q].sum()),3) for q in(.1,.3,1)])
