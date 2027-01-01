"""Join the F184 and F158 images of 4 and 5 December (program 1097) with the light curves of 18 to 20 December (program 1098)."""
import csv,os
import numpy as np
H=os.path.dirname(os.path.abspath(__file__));R=lambda n:list(csv.DictReader(open(H+'/'+n)))
def load(k):
    X=[np.array([(float(r['mjd_utc_mid']),float(r['flux_psf'])) for r in R('light_curves.csv') if r['id']==k])];F=['F129']
    E=[r for r in R('images_4_5_december.csv') if r['id']==k]
    for f in ('F158','F184'):
        a=np.array([(float(r['mjd_utc_mid']),float(r['flux_njy'])) for r in E if r['filter']==f])
        if len(a)>3:X.append(np.c_[a[:,0],a[:,1]/np.median(a[:,1])]);F.append(f);print(k,f,len(a),'images, median brightness AB %.2f'%(31.4-2.5*np.log10(np.median(a[:,1]))))
    return X,F
for k,P0 in (('F2-17-1559',2.0629),('F2-15-1342',2.8594)):
    X,F=load(k);T=np.concatenate([a[:,0] for a in X]);Y=np.concatenate([a[:,1] for a in X]);S=np.concatenate([np.full(len(a),i) for i,a in enumerate(X)]);h=(T-X[0][0,0])*24
    def fit(P,H=(1,2,3,4)):
        A=np.c_[tuple((S==i)*1. for i in range(len(X)))+tuple(g(2*np.pi*n*h/P) for n in H for g in (np.sin,np.cos))];c=np.linalg.lstsq(A,Y,rcond=None)[0];return ((Y-A@c)**2).sum(),c,A
    G=np.arange(P0-.02,P0+.02,.00001);c=np.array([fit(P)[0] for P in G]);b=G[c.argmin()];n=len(Y)-12;w=G[c<c.min()*(1+1/n)]
    loc=sorted((c[i]/c.min(),round(G[i],4)) for i in range(1,len(G)-1) if c[i]<c[i-1] and c[i]<c[i+1])
    print(k,'orbit %.5f h, range %.5f to %.5f'%(b,w.min(),w.max()),'; next best',loc[1] if len(loc)>1 else 'none',' (ratio of leftover scatter)')
    _,q,A=fit(b);wave=A[:,len(X):]@q[len(X):]
    for i,f in enumerate(F):
        m=S==i;s=np.linalg.lstsq(np.c_[np.ones(m.sum()),wave[m]],Y[m],rcond=None)[0];print('   size of the variation in',f,'relative to the joint fit: %.2f'%(s[1]/s[0]))
