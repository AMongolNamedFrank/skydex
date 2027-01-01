"""Measure period, size and the difference between odd and even dips for every star, straight from the light curves."""
import csv,os,collections
import numpy as np
H=os.path.dirname(os.path.abspath(__file__));R=lambda n:list(csv.DictReader(open(H+'/'+n)))
L=collections.defaultdict(list)
for r in R('light_curves.csv'):L[r['id']].append((float(r['mjd_utc_mid']),float(r['flux_psf'])))
def fit(t,y,P,H):
    A=np.c_[np.ones_like(t),*[g(2*np.pi*h*t/P) for h in H for g in (np.sin,np.cos)]];c=np.linalg.lstsq(A,y,rcond=None)[0];return ((y-A@c)**2).sum(),c
C=R('catalog.csv');print(len(C),'stars;',sum(r['every_second_dip_differs']=='yes' for r in C),'with unequal dips;',sum(1 for r in C if r['gaia_dr4']),'in Gaia DR4; F129 AB',min(float(r['f129_ab']) for r in C),'to',max(float(r['f129_ab']) for r in C))
print('id | best period 0.6 to 12 h | half range % | F value of unequal dips, first and second half of the data | time of that signal (degrees), both halves')
for r in C:
    t,y=np.array(L[r['id']]).T;t=(t-t.min())*24;F=np.arange(1/12,1/.6,1/576);f=F[np.argmin([fit(t,y,1/f,(1,))[0] for f in F])];G=np.linspace(f-1/400,f+1/400,101);f=G[np.argmin([fit(t,y,1/g,(1,))[0] for g in G])]
    P=float(r['orbit_if_pair_h']);o=[]
    for m in (t<np.median(t),t>=np.median(t)):
        a=fit(t[m],y[m],P,(2,4))[0];b,c=fit(t[m],y[m],P,(1,2,3,4));o.append((round((a-b)/4/(b/(m.sum()-10)),1),round(np.degrees(np.arctan2(c[2],c[1])))))
    c=fit(t,y,1/f,(1,))[1];print(r['id'],'|',round(1/f,4),'|',round(100*np.hypot(c[1],c[2]),2),'|',o[0][0],o[1][0],'|',o[0][1],o[1][1])
