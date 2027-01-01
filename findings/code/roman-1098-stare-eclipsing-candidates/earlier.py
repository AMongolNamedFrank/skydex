"""Time the dips seen in the images of 4 and 5 December (program 1097) and join them with the dips of 18 to 20 December."""
import csv,os
import numpy as np
H=os.path.dirname(os.path.abspath(__file__));R=lambda n:list(csv.DictReader(open(H+'/'+n)))
def dip(k,f):
    a=np.array([(float(r['mjd_utc_mid']),float(r['flux_njy'])) for r in R('images_4_5_december.csv') if r['id']==k and r['filter']==f and (f!='F184' or float(r['mjd_utc_mid'])>61379.5)]);t,y=a.T;y=y/np.median(y);best=(9,)
    for c in np.arange(t.min(),t.max(),.0004):
        for w in np.arange(.006,.045,.001):
            A=np.c_[np.ones_like(t),1/(1+np.exp((abs(t-c)-w)/(.25*w)))];q=np.linalg.lstsq(A,y,rcond=None)[0];r=((y-A@q)**2).sum()
            if r<best[0]:best=(r,c,-q[1]/q[0])
    print(k,f,'dip at MJD %.4f, depth %.3f, scatter %.4f'%(best[1],best[2],(best[0]/len(t))**.5));return best[1]
for k,f,P0 in (('F2-16-909','F184',7.0875),('F2-14-373','F184',None)):
    m=dip(k,f);e=np.array([m]+[float(r['mid_mjd_utc']) for r in R('dips.csv') if r['id']==k])
    if not P0:print('   days to the later dip',np.round(e[1:]-m,3));continue
    o={}
    for P in np.arange(P0*.985,P0*1.015,.0001):
        n=np.round((e-e[0])*24/P);A=np.c_[np.ones(len(e)),n];q=np.linalg.lstsq(A,e*24,rcond=None)[0];o[round(q[1],4)]=(((e*24-A@q)**2).mean()**.5*60)
    print('   period (hours): scatter of the dip times (minutes)',sorted(((round(v,2),float(k2)) for k2,v in o.items()))[:3])
