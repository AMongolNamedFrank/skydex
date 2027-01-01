"""One residual spectrum (each pixel scaled to Q by 1/rho), half-pixel bins; local baseline + gaussian per line. Then T, LSF, shuffles."""
import sys; from gasfit import *; from scipy.optimize import curve_fit, nnls
C=sys.argv[1]; obs=sys.argv[2]; step=BAND["h2o"][3]; l1,l2=2.5,2.92; geo=GEO[obs]; Ds=[load(C,obs,"h2o",n) for n in(1,2,3)]; Dg=template_D(Ds,l1,l2,step,min(.25,geo["dia"]/2+.05))[:2]
R=Ring(Ds,geo,Dg,l1,l2,step,.5,2.0); km=R.R*R.km; y=np.concatenate([p["y"]/p["W"] for p in R.parts]); W=np.concatenate([p["W"]**2 for p in R.parts])
u=1000/km; bins=np.arange(l1,l2,step*.75); j=np.digitize(R.L,bins)-1; k=(j>=0)&(j<len(bins)-1); a=np.bincount(j[k],(W*u*y)[k],len(bins)-1); b=np.bincount(j[k],(W*u*u)[k],len(bins)-1)
x=.5*(bins[1:]+bins[:-1]); S=a/np.maximum(b,1e-30); E=np.maximum(b,1e-30)**-.5    # MJy/sr at rho=1000 km
np.savez(f"spec1d_{geo['name']}.npz",x=x,S=S,E=E)
z0=1+(geo["dd"]-R.vm)/c; G=lambda T,sh=0,fw=2.2,**kw:gas_template("h2o",T,geo,R.vm,x,1000.,sh,step=step,fw=fw,**kw)
t20=G(20); wl,g,q=fluor.lines("h2o",20); near=np.array([np.abs(wl[g>.015*g.sum()]*z0-v).min() for v in x])
def local(t,cen,half=.006):
    m=(abs(x-cen)<half)&(E<np.median(E)*3); X=np.c_[t[m]/max(t[m].max(),1e-9),np.ones(m.sum()),x[m]-cen]; w=1/E[m]; cv=np.linalg.inv((X*w[:,None]).T@(X*w[:,None])); p=cv@((X*w[:,None]).T@(S[m]*w)); return p[0],cv[0,0]**.5
sg=2.2*step/2.3548; ga=lambda cen:np.exp(-.5*((x-cen)/sg)**2)
fs=np.array([np.divide(*local(ga(v),v)) for v in x[(near>.0022)&(x>2.56)&(x<2.86)][::2]]); print(geo["name"],"false places n=%d rms %.2f max %.2f min %.2f"%(fs.size,fs.std(),fs.max(),fs.min())); n=fs.std()
print("rest um  transition  share(20K) | peak MJy/sr at 1000 km | SNR | model peak at Q=9.8 | own velocity km/s (pipeline frame, minus expected Ceres)")
ks=[i for i in np.argsort(-g) if g[i]>.012*g.sum()]; ob=[];mo=[];er=[]; vv=[]
for i in sorted(ks,key=lambda i:wl[i]):
    cen=wl[i]*z0; p,e=local(ga(cen),cen); m=(abs(x-cen)<.0016); P=None
    try: P,cv=curve_fit(lambda x,a,v,b:a*np.exp(-.5*((x-cen*(1+v/c))/sg)**2)+b,x[m],S[m],[p,0,0],E[m]); v=P[1]; ve=cv[1,1]**.5*n
    except Exception: v=ve=np.nan
    M=np.interp(cen,x,t20)*9.8; print("%.4f %-18s %.3f | %6.1f +- %4.1f | %5.1f | %5.1f | %s"%(wl[i],q[i][0][6:]+" > "+q[i][1][6:],g[i]/g.sum(),p,e*n,p/e/n,M,"%.0f +- %.0f"%(v,ve) if p/e/n>3 else "-"))
    if p/e/n>4: vv.append((v,ve))
if vv: vv=np.array(vv); w=vv[:,1]**-2; print("mean line velocity offset %.1f +- %.1f, scatter %.1f"%((vv[:,0]*w).sum()/w.sum(),w.sum()**-.5,vv[:,0].std()))
# global fits with a smooth baseline (knots .012) on 2.58-2.76
m=(x>2.58)&(x<2.78); B=spl(x[m],2.58,2.78,.012); w=1/E[m]
def gfit(t): X=np.c_[t[m],B]*w[:,None]; p,_,_,_=np.linalg.lstsq(X,S[m]*w,rcond=None); r=S[m]*w-X@p; cv=np.linalg.pinv(X.T@X); return p[0],cv[0,0]**.5,(r**2).sum()
c0=gfit(np.zeros(x.size))[2]; print("no gas chi2 %.0f / %d"%(c0,m.sum()))
for T in(5,8,10,12,15,20,25,30,40,50,75,100,200): A,e,ch=gfit(G(T)); print("T%3d Q=%.2f +- %.2f chi2 %.0f"%(T,A,e*n,ch))
for fw in(1.5,1.8,2.,2.2,2.5,3.): A,e,ch=gfit(G(15,fw=fw)); print("LSF %.1f pix Q=%.2f chi2 %.0f"%(fw,A,ch))
for sh in range(-60,61,10): A,e,ch=gfit(G(15,sh=sh)); print("shift %d Q=%.2f chi2 %.0f"%(sh,A,ch))
best=c0-gfit(t20)[2]; sh=[]
for i in range(300): sh.append((lambda r:(c0-r[2])*np.sign(r[0]))(gfit(G(20,shuffle=lambda n,i=i:np.random.default_rng(i).permutation(n)))))
print("chi2 gain true %.0f; shuffled strengths (300): max %.0f, median %.0f"%(best,max(sh),np.median(sh)))
