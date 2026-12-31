"""Depth of a published transit clock in QLP light, dip by dip, with 2,000 shifted clocks as a control.

Used sectors:   python3 qlp_depths.py 229616260 63.393 1718.1284 7.2 15,17,20,22,24,26,40,47,50,52,54,57,85
Unused sectors: python3 qlp_depths.py 229616260 63.393 1718.1284 7.2 59,73,75,80,82
Arguments: TIC, period (d), mid-transit (BTJD), length (h), sectors. Downloads from MAST into ./qlp.
"""
import numpy as np,pandas as pd,requests,os,json,sys
from astropy.io import fits
TIC=sys.argv[1].zfill(16); q=f'{TIC[:4]}/{TIC[4:8]}/{TIC[8:12]}/{TIC[12:]}'; P,T,D,SPAN=float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4])/24,1.0; SEC=[int(x) for x in sys.argv[5].split(',')]
os.makedirs('qlp',exist_ok=True); data={}
for s in SEC:
    f=f'qlp/{int(TIC)}_{s}.fits'
    if not os.path.exists(f):
        for v in(1,2):
            r=requests.get(f'https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HLSP/qlp/s{s:04d}/{q}/hlsp_qlp_tess_ffi_s{s:04d}-{TIC}_tess_v{v:02d}_llc.fits',timeout=60)
            if r.ok and r.content[:6]==b'SIMPLE': open(f,'wb').write(r.content); break
        else: print(s,'no file',r.status_code); continue
    with fits.open(f) as h:
        d=h[1].data; names=d.columns.names; t=d['TIME'].astype(float); ok=np.isfinite(t)&(d['QUALITY']==0)
        cols=[c for c in names if c in('SAP_FLUX','SYS_RM_FLUX','DET_FLUX','KSPSAP_FLUX')]
        data[s]={c:(t[ok],d[c].astype(float)[ok]) for c in cols}
        print(s,cols,'span',round(np.nanmin(t),2),round(np.nanmax(t),2),'good',ok.sum(),'/',len(t))
def binned(t,y):
    m=np.isfinite(y); t,y=t[m],y[m]/np.nanmedian(y[m]); b=np.floor(t*48); return pd.Series(t).groupby(b).mean().values,pd.Series(y).groupby(b).median().values
def dep(t,y,c):
    u=t-c; m=np.abs(u)<SPAN; g=np.clip((D/2-np.abs(u))/(.12*D),0,1)
    if (m&(u<-D/2)).sum()<10 or (m&(u>D/2)).sum()<10 or (np.abs(u)<D/2).sum()<.7*D*48: return np.nan
    return np.linalg.lstsq(np.c_[np.vander(u[m],3),-g[m]],y[m],rcond=None)[0][-1]*1e6
def run(col):
    B={s:binned(*d[col]) for s,d in data.items() if col in d}; G={}
    for s,(t,y) in B.items():                      # depth at every hour of the sector
        k=np.arange(t[0],t[-1],1/24); G[s]=(k,np.array([dep(t,y,a) for a in k]))
    def joint(P_,T_,show=False,parity=None):
        n=w=0; L=[]
        for s,(t,y) in B.items():
            for c in range(int(np.ceil((t[0]-T_)/P_)),int(np.floor((t[-1]-T_)/P_))+1):
                if parity is not None and c%2!=parity: continue
                x=dep(t,y,T_+c*P_)
                k,g=G[s]; away=np.abs(((k-T+P/2)%P)-P/2)>.6; e=1.4826*np.nanmedian(np.abs(g[away]-np.nanmedian(g[away])))
                L.append((s,round(T_+c*P_,2),None if np.isnan(x) else round(float(x)),round(float(e))))
                if np.isfinite(x): n+=x/e**2; w+=1/e**2
        return (n/w if w else np.nan,w**-.5 if w else np.nan,L)
    d,e,L=joint(P,T); print('\n',col); [print('   S%d t=%.2f depth %s +- %d'%x) for x in L]
    rng=np.random.default_rng(5); z=[]
    for o in rng.uniform(.6,P-.6,2000): a,b,l=joint_fast(G,P,T+o); z.append(a/b if b else np.nan)
    z=np.array(z); z=z[np.isfinite(z)]
    print('   JOINT %.0f +- %.0f ppm = %.1f sigma, usable %d; shifted clocks as good: %d of %d (scatter of their z %.2f)'%(d,e,d/e,sum(x[2] is not None for x in L),(z>=d/e).sum(),len(z),z.std()))
    h=joint(P,T+P/2); print('   half-way between dips: %.0f +- %.0f'%h[:2]); print('   even/odd: %.0f+-%.0f / %.0f+-%.0f'%(*joint(P,T,parity=0)[:2],*joint(P,T,parity=1)[:2]))
    off=np.arange(-.4,.41,1/48); v=[joint(P,T+o)[0]/joint(P,T+o)[1] for o in off]; print('   best offset %.1f h'%(24*off[np.nanargmax(v)]),'z there %.1f'%np.nanmax(v))
def joint_fast(G,P_,T_):
    n=w=0
    for s,(k,g) in G.items():
        e=1.4826*np.nanmedian(np.abs(g-np.nanmedian(g)))
        for c in range(int(np.ceil((k[0]-T_)/P_)),int(np.floor((k[-1]-T_)/P_))+1):
            x=g[min(len(k)-1,int(round((T_+c*P_-k[0])*24)))]
            if np.isfinite(x): n+=x/e**2; w+=1/e**2
    return (n/w,w**-.5,0) if w else (np.nan,0,0)
for c in sorted({c for d in data.values() for c in d},key=lambda c:c!='SAP_FLUX'): run(c)
