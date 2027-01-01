"""Recompute the dips from the Roman light curves and test the periods with the ZTF data (needs numpy).

Shape and time of the eclipse come from Roman only; the ZTF data then only have to answer which period fits.
"""
import csv,os,collections,numpy as np
H=os.path.dirname(os.path.abspath(__file__))
R=lambda n:list(csv.DictReader(open(os.path.join(H,n))))
L=collections.defaultdict(list);Z=collections.defaultdict(list)
for r in R('light_curves.csv'):L[r['id']].append((float(r['mjd_utc_mid']),float(r['flux']),float(r['error'])))
for r in R('ztf.csv'):Z[r['id']].append((float(r['hjd']),r['filter'],float(r['mag']),float(r['magerr'])))
def template(n):
    a=np.array(L[n]);i=a[:,1].argmin();k=abs(a[:,0]-a[i,0])<3.6/24;t,y=(a[k,0]-a[i,0])*24,a[k,1]
    base=np.median(y[abs(t)>2.2]);b=np.round(t/.1);u=np.unique(b)
    tx=np.array([t[b==q].mean() for q in u]);ty=1-np.array([np.median(y[b==q]) for q in u])/base;ty[ty<.05*ty.max()]=0
    c=(tx*ty**2).sum()/(ty**2).sum();return a[i,0]+c/24,tx-c,ty
def score(n,periods):
    t0,tx,ty=template(n);z=Z[n];h=np.array([q[0] for q in z])-2400000.5;fl=np.array([q[1] for q in z]);m=np.array([q[2] for q in z]);e=np.array([q[3] for q in z])/1.0857;f=np.zeros(len(z))
    for x in set(fl):
        k=fl==x;f[k]=10**(-.4*(m[k]-np.median(m[k])))-1;e[k]=np.maximum(e[k],1.48*np.median(abs(f[k]-np.median(f[k]))))
    f=np.clip(f,-1,4*e);best=(0,0,0,0)
    for p in periods:
        dt=(((h-t0)/p+.5)%1-.5)*p*24;M=np.interp(dt,tx,ty,left=0,right=0);q=(M*M/e**2).sum()
        if q>0:
            s=-(M*f/e**2).sum()/np.sqrt(q)
            if s>best[0]:best=(s,p,-(M*f/e**2).sum()/q,int((M>.3*ty.max()).sum()))
    return best
def near(p,w=.002):return np.arange(p*(1-w),p*(1+w),p*p*2e-6)
for c in R('catalog.csv'):
    n=c['id'];y=[q[1] for q in L[n]];print(n,len(y),'Roman points, lowest',round(min(y),3),end='; ')
    if c['period_from']=='ZTF':
        s=score(n,near(float(c['period_d'])));print('ZTF: significance %.1f at %.5f d, depth ratio ZTF/Roman %.2f, %d points in eclipse'%s)
    else:print('no ZTF period')
print('EB3 near the Gaia DR4 period of 12.42 d: significance %.1f at %.4f d'%score('EB3',near(12.4216,.003))[:2])
