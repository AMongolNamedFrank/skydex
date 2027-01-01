"""Test-particle gas around Ceres -> sky maps of column for Q = 1e27 /s leaving the ground (first launches only, for the hopping case: fresh supply).
Frame: x = east on sky, y = north, z = toward JWST. km, s."""
import numpy as np
from scipy.signal import fftconvolve
GM=62.6284; RC=470.; OM=2*np.pi/(9.07417*3600); KMAS=2.01656*725.27; TAU=4.5e5; KB=1.380649e-23; MW=2.9915e-26; VESC=np.sqrt(2*GM/RC)
d=np.radians; u=lambda pa,lat:np.array([np.cos(lat)*np.sin(pa),np.cos(lat)*np.cos(pa),np.sin(lat)])
# (east, north, toward observer) is a LEFT-handed frame, so cross products about the pole need a minus sign
lcross=lambda a,b:-np.cross(a,b)
POLE=u(d(22.924),d(-5.892)); SUN=np.array([np.sin(d(21.285))*np.sin(d(108.13)),np.sin(d(21.285))*np.cos(d(108.13)),np.cos(d(21.285))]); OBS=np.array([0,0,1.])
SUBLON=303.77; PRIME0=OBS-POLE*(OBS@POLE); PRIME0/=np.linalg.norm(PRIME0); EAST0=lcross(POLE,PRIME0)   # meridian facing JWST; east lon increases along rotation
def site(lon,lat): a=d(np.asarray(lon)-SUBLON); la=d(np.asarray(lat)); return np.cos(la)[...,None]*(np.cos(a)[...,None]*PRIME0+np.sin(a)[...,None]*EAST0)+np.sin(la)[...,None]*POLE
def lonlat(n): return (np.degrees(np.arctan2(n@EAST0,n@PRIME0))+SUBLON)%360,np.degrees(np.arcsin(np.clip(n@POLE,-1,1)))
def rot(x,a):  # rotate about pole by angle a (broadcast)
    a=np.asarray(a)[...,None]; return x*np.cos(a)+lcross(POLE,x)*np.sin(a)+POLE*(x@POLE)[...,None]*(1-np.cos(a))
def launch(n,T,rng,beam=1.):   # flux-weighted Maxwell, cosine law (beam=1); beam>1 = narrower jet cos^beam
    m=len(n); s=np.sqrt(2*KB*T/MW)/1e3; v=s*np.sqrt(rng.gamma(2.,1.,m)); c=rng.random(m)**(1/(1+beam)); ph=rng.random(m)*2*np.pi
    a=np.cross(n,np.array([.3,.5,.81])); a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(n,a); st=np.sqrt(1-c*c)
    return v[:,None]*(c[:,None]*n+st[:,None]*(np.cos(ph)[:,None]*a+np.sin(ph)[:,None]*b))+OM*lcross(POLE,n*RC)
def acc(x): return -GM*x/((x*x).sum(-1)**1.5)[...,None]
def step(x,v,h):   # leapfrog
    v=v+.5*h*acc(x); x=x+h*v; return x,v+.5*h*acc(x)
E=np.arange(-4,4.0001,.05); CEN=.5*(E[1:]+E[:-1])
def effof(eff,r,age):
    RB,TB,e=eff; return e[np.clip(np.digitize(r,RB)-1,0,len(RB)-2),np.clip(np.digitize(age,TB)-1,0,len(TB)-2)]
def steps(h,hours):
    t=0.
    while t<hours*3600: q=h if t<8*3600 else max(h,120.) if t<14*3600 else max(h,300.); t+=q; yield t,q     # short steps near Ceres, long ones for old gas far away
def draw(kind,n,rng,T):   # launch directions, weighted; returns n-vectors and weights
    z=rng.normal(size=(n,3)); z/=np.linalg.norm(z,axis=1)[:,None]; c=z@SUN
    if kind=="day": w=np.clip(c,0,None)
    elif kind=="ice": w=np.where(c>.02,np.exp(-6100/T*(np.clip(c,.02,1)**-.25-1)),0)     # bare ice following the Sun instantly
    elif kind=="noon": w=1.*(c>np.cos(d(20)))      # one 20-degree patch kept under the Sun: the most one-sided case
    elif kind=="poles": w=1.*(abs(z@POLE)>np.sin(d(60)))      # both polar caps, steady
    elif kind=="far": w=np.clip(-z[:,2],0,None)               # side turned away from the observer: the case that hides best from Herschel
    elif kind=="globe": w=np.ones(n)
    k=rng.random(n)<w/w.max(); return z[k]
def run(kind,T,hop=False,n=60000,hours=60.,h=60.,seed=1,keep=False,beam=1.,eff=None,snap=None):
    rng=np.random.default_rng(seed); n0=draw(kind,n,rng,T); x=n0*RC*1.0001; v=launch(n0,T,rng,beam); m=len(x); alive=np.ones(m,bool); M=np.zeros((len(CEN),)*2); falls=0; nesc=0; inner=[]; tot=0.; age=np.zeros(m); bound=[]; ME=np.zeros_like(M)
    for t,hh in steps(h,hours):
        x,v=step(x,v,hh); age+=hh; r=np.sqrt((x*x).sum(1)); hit=alive&(r<RC)
        if hit.any():
            falls+=hit.sum()
            if hop:
                nn=x[hit]/r[hit,None]; c=nn@SUN; day=c>.05
                # night side: sticks, leaves at dawn from the same latitude
                if (~day).any():
                    q=nn[~day]; la=q@POLE; ss=SUN@POLE; cl=np.sqrt(1-la**2)*np.sqrt(1-ss**2); H=np.arccos(np.clip((.05-la*ss)/np.maximum(cl,1e-6),-1,1))
                    s0=SUN-POLE*ss; s0/=np.linalg.norm(s0); w0=lcross(POLE,s0); q=la[:,None]*POLE+np.sqrt(1-la**2)[:,None]*(np.cos(-H)[:,None]*s0+np.sin(-H)[:,None]*w0); nn[~day]=q
                x[hit]=nn*RC*1.0001; v[hit]=launch(nn,T,rng); age[hit]=0
            else: alive[hit]=False
        r=np.sqrt((x*x).sum(1)); w=alive*np.exp(-t/TAU)*hh/h; vis=(w>0)&~((x[:,2]<0)&(np.hypot(x[:,0],x[:,1])<RC)); 
        if snap is not None and not (snap[0]<=t<=snap[1]): continue
        M+=np.histogram2d(x[vis,1]/KMAS,x[vis,0]/KMAS,(E,E),weights=w[vis])[0]; 
        if eff is not None: ME+=np.histogram2d(x[vis,1]/KMAS,x[vis,0]/KMAS,(E,E),weights=w[vis]*effof(eff,r[vis],age[vis]))[0]
        tot+=w.sum(); en=.5*(v*v).sum(1)-GM/r; bound.append((t,(alive&(en<0)).sum()/m))
        if keep: inner.append((x[:400].copy(),r[:400].copy(),alive[:400].copy()))
    esc=(alive&(.5*(v*v).sum(1)-GM/r>0)).sum()/m; area=(.05*KMAS*1e3)**2
    return dict(NE=ME*h/m*1e27/area/1e17,N=M*h/m*1e27/area/1e17,esc=esc,falls=falls/m,tot=tot*h/m*1e27,bound=np.array(bound),h=h,m=m)   # column in 1e17 m-2 for 1e27 fresh molecules/s
_p=np.load("psf.npz")["p"]; X,Y=np.meshgrid(CEN,CEN); RR=np.hypot(X,Y)
def psf():
    s,w,a,b=_p; q=np.arange(-79,80)*.05; XX,YY=np.meshgrid(q,q); rr=np.hypot(XX,YY); g=np.exp(-.5*(rr/s)**2) if s>.03 else 1.*(rr<.03); mo=(1+(rr/a)**2)**-b; P=(1-w)*g/g.sum()+w*mo/mo.sum(); return P
PSF=psf()
def blur(N,disc=True): return fftconvolve(N if disc else N*(RR>.322),PSF,mode="same")
