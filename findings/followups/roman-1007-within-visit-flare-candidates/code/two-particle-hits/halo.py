"""Compare core and halo of a source with 30 Gaia stars in the same Roman image.
Usage: python3 halo.py IMAGE_cal.asdf RA DEC   (needs numpy, scipy, roman_datamodels; queries IRSA for Gaia DR3)"""
import roman_datamodels as rdm,numpy as np,sys,warnings,json,csv,io,urllib.request,urllib.parse;warnings.filterwarnings('ignore')
from roman_datamodels.dqflags import pixel as DQ
from scipy.ndimage import label
n=sys.argv[1];ra,de=float(sys.argv[2]),float(sys.argv[3]);m=rdm.open(n);d=np.array(m.data,float);q=np.array(m.dq);w=m.meta.wcs;H=d.shape[0]
sat=(q&int(DQ.SATURATED))>0;jmp=(q&int(DQ.JUMP_DET))>0
def meas(x,y,R=6):
    xi,yi=int(round(x)),int(round(y))
    s=slice(yi-R,yi+R+1),slice(xi-R,xi+R+1);lab,_=label(sat[s],np.ones((3,3)))
    if lab.max()==0:return None
    yy,xx=np.nonzero(lab);j=np.argmin((yy-R)**2+(xx-R)**2);l=lab[yy[j],xx[j]]
    big,_=label(sat[yi-25:yi+26,xi-25:xi+26],np.ones((3,3)));l=big[yy[j]-R+25,xx[j]-R+25];ys,xs=np.nonzero(big==l);cy,cx=ys.mean()-25+yi,xs.mean()-25+xi
    if not(30<cx<H-30 and 30<cy<H-30):return None
    Y,X=np.mgrid[int(cy)-25:int(cy)+26,int(cx)-25:int(cx)+26];r=np.hypot(X-cx,Y-cy);c=d[Y,X]
    sky=np.nanmedian(c[(r>15)]);c=c-sky;pk=np.nanpercentile(c[r<2.5],80)
    f=lambda a,b:np.nanmedian(c[(r>=a)&(r<b)])/pk
    return dict(npix=len(ys),cx=cx,cy=cy,peak=pk,r5=f(5,6.5),r7=f(6.5,9),jump=int(jmp[Y,X][r<9].sum()))
x,y=map(float,w.invert(ra,de,with_bounding_box=False));e=meas(x,y);out=[e]
c=w(H/2,H/2);ADQL=f"select ra,dec,phot_g_mean_mag from gaia_dr3_source where CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{float(c[0])},{float(c[1])},0.055))=1 and phot_g_mean_mag<19.5"
t=urllib.request.urlopen('https://irsa.ipac.caltech.edu/TAP/sync?'+urllib.parse.urlencode(dict(query=ADQL,format='csv')),timeout=55).read().decode()
C=[]
for r in csv.DictReader(io.StringIO(t)):
    a,b=w.invert(float(r['ra']),float(r['dec']),with_bounding_box=False);a,b=float(a),float(b)
    if 40<a<H-40 and 40<b<H-40:
        z=meas(a,b,3)
        if z:z['g']=float(r['phot_g_mean_mag']);C.append(z)
C.sort(key=lambda z:abs(np.log(z['npix']/e['npix'])));S=C[:30];print(n,'event',{a:round(float(b),5) for a,b in e.items()});print(' stars',len(C),'used',len(S),'npix',min(z['npix'] for z in S),max(z['npix'] for z in S),'r5 med/min',np.median([z['r5'] for z in S]).round(5),min(z['r5'] for z in S).round(5),'r7',np.median([z['r7'] for z in S]).round(5),min(z['r7'] for z in S).round(5),'jump',np.median([z['jump'] for z in S]),[z['jump'] for z in S][:12],'g',round(S[0]['g'],2))
