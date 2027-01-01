"""Two-disc fit to the light curve. Prints every number quoted in the entry (about one minute)."""
import csv,os,sys
import numpy as np
from scipy.optimize import least_squares
H=os.path.dirname(os.path.abspath(__file__))
rows=list(csv.DictReader(open(H+'/light_curve.csv')));S={r['parameter']:float(r['value']) for r in csv.DictReader(open(H+'/fit_start.csv'))}
t=np.array([(float(r['mjd_utc_mid'])-S['first_mjd'])*24 for r in rows]);y=np.array([float(r['flux_psf']) for r in rows]);e=float(rows[0]['error'])
o=np.argsort(t);t,y=t[o],y[o]
OFF=(np.arange(7)-3)/7*284.6/3600   # spread the model over the 284.6 s exposure
def overlap(d,a,b):
    d=abs(d);A=np.zeros_like(d);full=d<=abs(a-b);A[full]=np.pi*min(a,b)**2;p=(d<a+b)&~full;x=d[p]
    A[p]=a*a*np.arccos(np.clip((x*x+a*a-b*b)/(2*x*a),-1,1))+b*b*np.arccos(np.clip((x*x+b*b-a*a)/(2*x*b),-1,1))-.5*np.sqrt(np.maximum((-x+a+b)*(x+a-b)*(x-a+b)*(x+a+b),0))
    return A
def model(p,t):
    P,t0,r1,r2,ci,s,c1,c2,s1,l0=p;ph=2*np.pi*(t[:,None]+OFF-t0)/P
    A=overlap(np.hypot(np.sin(ph),np.cos(ph)*ci),r1,r2);f1=np.pi*r1**2;f2=s*np.pi*r2**2
    F=(f1+f2-np.where(np.cos(ph)>0,A,s*A))/(f1+f2);return l0*(F*(1+c1*np.cos(ph)+c2*np.cos(2*ph)+s1*np.sin(ph))).mean(1)
x0=np.array([v for k,v in list(S.items())[:10]])
lb=[x0[0]*.99,x0[1]-.2,.02,.02,0,0,-.2,-.2,-.2,.9];ub=[x0[0]*1.01,x0[1]+.2,.7,.7,.8,1.5,.2,.2,.2,1.2];sc=[.001,.01,.05,.05,.05,.1,.01,.01,.01,.01]
def fit(y,x0=x0,ub=ub):return least_squares(lambda p:(model(p,t)-y)/e,x0,bounds=(lb,ub),loss='soft_l1',x_scale=sc,max_nfev=80)
b=fit(y);x=b.x;chi=lambda x:float((((model(x,t)-y)/e)**2).sum())
print('points',len(t),'error',e,'chi2',round(chi(x),1))
print('period %.4f h, mid-eclipse MJD %.4f'%(x[0],S['first_mjd']+x[1]/24),'r1/a %.3f r2/a %.3f sum %.3f cos i %.3f'%(x[2],x[3],x[2]+x[3],x[4]))
ph=((t-x[1])/x[0]+.25)%1-.25;print('primary eclipses with a point in the middle:',len(set(np.round((t-x[1])/x[0])[abs(ph)<.03])))
m=model(x,x[1]+np.array([0.,x[0]/2,x[0]*.25,x[0]*.75]));q=(m[2]+m[3])/2;print('main dip %.3f, second dip %.3f below the quarter phases'%(1-m[0]/q,1-m[1]/q))
ub0=list(ub);ub0[5]=1e-6;x1=x.copy();x1[5]=5e-7;n=fit(y,x1,ub0);print('no light from the second body: chi2',round(chi(n.x),1),'worse by',round(chi(n.x)-chi(x),1))
w=abs(ph-.5)<.035;nb=(abs(ph-.5)>.09)&(abs(ph-.5)<.17);print('second dip measured directly: %.3f +/- %.3f (%d points in %d orbits)'%(np.median(y[nb])-y[w].mean(),np.hypot(y[w].std(ddof=1)/w.sum()**.5,1.25*y[nb].std(ddof=1)/nb.sum()**.5),w.sum(),len(set(np.floor((t[w]-x[1])/x[0])))))
print('time within 5%% of the deepest level: %.0f min; whole main dip %.0f min'%((lambda g:((g<g.min()*1.05).sum()*.0005*x[0]*60,(g[:]<g.max()*0+np.interp(0,[0],[q])*.985).sum()*.0005*x[0]*60))(model(x,x[1]+np.arange(-.12,.12,.0005)*x[0]))))
c=lambda x:3*np.pi/(6.674e-8*(x[0]*3600)**2*(x[2]**3+x[3]**3));print('mean density of the pair %.0f g/cm3'%c(x))
rng=np.random.default_rng(0);B=[]
res=y-model(x,t)
for k in range(int(sys.argv[1]) if len(sys.argv)>1 else 40):
    s=x.copy();s[2:4]=rng.uniform(.1,.3,2);s[5]=rng.uniform(.1,.9);B.append(fit(model(x,t)+rng.choice(res,len(res)),s).x)
B=np.array(B);pc=lambda v:np.round(np.percentile(v,[2.5,50,97.5]),4)
print('bootstrap 95%% ranges: period',pc(B[:,0]),'r1+r2',pc(B[:,2]+B[:,3]),'r1',pc(B[:,2]),'r2',pc(B[:,3]),'density',pc([c(v) for v in B]))
