import sys; from gasfit import *
C=sys.argv[1]; VV=[v for v in np.arange(-5000,5001,200.) if abs(v)>300]
for band,qs in(("co2",(0,1)),("co",(0,6))):
    act,l1,l2,step=BAND[band]
    for obs in("o001","o005"):
        geo=GEO[obs]
        for q in qs:
            Ds=[load(C,obs,band,n) for n in(1,2,3)]
            for D in Ds: D["f"]=D["f"]+gas_template(band,100,geo,D["info"]["vhel"]/1e3,D["lam"],np.maximum(D["r"],.1)*geo["d"]*725.27,0,step=step,Q=q*1e26)
            Dg=template_D(Ds,l1,l2,step,.6,.45 if obs=="o001" else .3)[:2]; R=Ring(Ds,geo,Dg,l1,l2,step,.7,1.9)
            for T in((20,100,200) if q==0 else (100,)):
                n=np.array([np.divide(*R.fit(band,T,v)) for v in VV]); best=max((R.fit(band,T,v) for v in np.arange(-100,101,25)),key=lambda a:a[0]/a[1]); A,e=R.fit(band,T,0)
                print("%s %s T%d injected %g: A(0)=%.2f +- %.2f (scaled by false shifts rms %.2f), best within 100 km/s %.2f (%.1f); 3-sigma limit %.2f e26 at .5 km/s"%(geo["name"],band,T,q,A,e*n.std(),n.std(),best[0],best[0]/best[1]/n.std(),max(A,0)+3*e*n.std()),flush=True)
