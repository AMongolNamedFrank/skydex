import sys; from gasfit import *; from scipy.optimize import curve_fit
C=sys.argv[1]; band="h2o"; act,l1,l2,step=BAND[band]; T=12; v0=0
geo=GEO["o001"]; Ds=[load(C,"o001",band,n) for n in(1,2,3)]; Dg=template_D(Ds,l1,l2,step)[:2]; x=[];y=[];s=[]; VV=[v for v in np.arange(-6000,6001,240.) if abs(v)>300]
ns=lambda R:np.array([np.divide(*R.fit(band,T,v)) for v in VV]).std()
E_=[.4,.55,.7,.9,1.1,1.35,1.6,1.9,2.3]
for a,b in zip(E_[:-1],E_[1:]):
    R=Ring(Ds,geo,Dg,l1,l2,step,a,b); A,e=R.fit(band,T,v0); n=ns(R); rm=np.average(R.R); x.append(rm);y.append(A/rm);s.append(e*n/rm); print("r %.2f-%.2f (%4.0f km): Q %.2f +- %.2f [1e26 at .5 km/s], column %.2e cm-2, light %.0f MJy/sr"%(a,b,rm*1462.5,A,e*n,A*1e26/(4*500*rm*1462.5e3)/1e4,R.cont),flush=True)
x,y,s=map(np.array,(x,y,s)); p,cv=curve_fit(lambda x,a,n:a*x**n,x,y,sigma=s,absolute_sigma=True,p0=[9,-1]); print("index %.2f +- %.2f"%(p[1],cv[1,1]**.5)); p,cv=curve_fit(lambda x,a,b:a/x+b,x,y,sigma=s,absolute_sigma=True); print("1/rho + uniform: uniform as fraction of 1/rho part at 1 arcsec %.3f +- %.3f"%(p[1]/p[0],cv[1,1]**.5/p[0]))
np.savez("falloff.npz",x=x,y=y,s=s)
for a in range(0,360,45):
    R=Ring(Ds,geo,Dg,l1,l2,step,.5,1.4,sel=lambda D,a=a:((np.degrees(np.arctan2(D["dx"],D["dy"]))-a+22.5)%360)<45); A,e=R.fit(band,T,v0); print("PA %3d: Q %.2f +- %.2f"%(a,A,e*ns(R)),flush=True)
geo=GEO["o005"]
for inj in(0,3,9):
    Ds=[load(C,"o005",band,n) for n in(1,2,3)]
    for D in Ds: D["f"]=D["f"]+gas_template(band,T,geo,D["info"]["vhel"]/1e3,D["lam"],np.maximum(D["r"],.1)*geo["d"]*725.27,0,step=step,Q=inj*1e26)
    Dg=template_D(Ds,l1,l2,step,.23)[:2]; R=Ring(Ds,geo,Dg,l1,l2,step,.5,1.1); A,e=R.fit(band,T,0); print("Pallas with %d injected: recovered %.2f +- %.2f"%(inj,A,e*ns(R)),flush=True)
