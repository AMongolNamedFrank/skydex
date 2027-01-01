"""Orbits of twelve unnamed Rubin objects: REBOUND, Sun and eight planets from JPL DE440. Light time, no other forces.

Needs numpy, scipy, pyerfa, rebound, jplephem; downloads 32 MB once; about 1 minute on 4 cores.
"original 1/a" is taken 250 au from the Sun on the way in, around the center of mass of the solar system.
"""
import csv,os,re,sys,urllib.request
import numpy as np,erfa,rebound
from jplephem.spk import SPK
from scipy.optimize import least_squares
from concurrent.futures import ProcessPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__));TMP=os.environ.get('TMPDIR','/tmp');EPH=TMP+'/de440s.bsp';OBS=TMP+'/obscodes.html'
for f,u in((EPH,'https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp'),(OBS,'https://minorplanetcenter.net/iau/lists/ObsCodes.html')):
    if not os.path.exists(f):urllib.request.urlretrieve(u,f)
KP=K=None;AU=149597870.7;C=173.1446326846693;G=.01720209895**2
MR=[1,1/6023600.,1/408523.71,1/328900.56,1/3098703.59,1/1047.348644,1/3497.9018,1/22902.98,1/19412.26]
def bary(b,t):
    global K,KP
    if KP!=os.getpid():K=SPK.open(EPH);KP=os.getpid()
    p,v=K[0,b].compute_and_differentiate(t);return p/AU,v/AU
def earth(t):return bary(3,t)[0]+K[3,399].compute(t)/AU
oc={l[:3]:tuple(map(float,(l[4:13],l[13:21],l[21:30]))) for l in open(OBS,encoding='latin-1') if re.match(r'^[0-9A-Z]\d\d\s+\d',l) and l[21:30].strip()}
def parse(ls):
    T=[];U=[];O=[]
    for l in ls:
        a,b=erfa.cal2jd(int(l[15:19]),int(l[20:22]),1);utc=a+b+float(l[23:32])-1;tt=utc+69.184/86400
        ra=np.radians(15*(int(l[32:34])+int(l[35:37])/60+float(l[38:44])/3600));de=np.radians(int(l[45:47])+int(l[48:50])/60+float(l[51:56])/3600)*(-1 if l[44]=='-' else 1)
        L,c,s=oc[l[77:80]];th=erfa.gmst06(2400000.5,utc-2400000.5,2400000.5,tt-2400000.5)+np.radians(L);R=6378.137/AU
        T.append(tt);U.append([np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)]);O.append(earth(tt)+erfa.pnm06a(2400000.5,tt-2400000.5).T@np.array([R*c*np.cos(th),R*c*np.sin(th),R*s]))
    o=np.argsort(T);return np.array(T)[o],np.array(U)[o],np.array(O)[o]
def sim(t0):
    s=rebound.Simulation();s.G=G
    for m,b in zip(MR,[10,1,2,3,4,5,6,7,8]):
        p,v=bary(b,t0);s.add(m=m,x=p[0],y=p[1],z=p[2],vx=v[0],vy=v[1],vz=v[2])
    s.N_active=9;s.t=t0;s.integrator='ias15';return s
S0={}
def states(p,t0,ts):
    out=np.empty((len(ts),3));o=np.argsort(ts)
    for g in(o[ts[o]<t0][::-1],o[ts[o]>=t0]):
        s=S0[t0].copy();s.add(m=0,x=p[0],y=p[1],z=p[2],vx=p[3],vy=p[4],vz=p[5])
        for i in g:s.integrate(ts[i]);q=s.particles[9];out[i]=q.x,q.y,q.z
    return out
def resid(p,t0,T,U,O,full=False):
    lt=np.linalg.norm(p[:3]-O,axis=1)/C
    for _ in range(2):
        d=states(p,t0,T-lt)-O;rh=np.linalg.norm(d,axis=1);lt=rh/C
    u=d/rh[:,None];E=np.cross([0,0,1.],U);E/=np.linalg.norm(E,axis=1)[:,None];N=np.cross(U,E);r=np.r_[((u-U)*E).sum(1),((u-U)*N).sum(1)]*206264.806
    return r
def elements(p,t0):
    sp,sv=bary(10,t0);o=rebound.Simulation();o.G=G;o.add(m=1)
    ob=23.43929111*np.pi/180;R=np.array([[1,0,0],[0,np.cos(ob),np.sin(ob)],[0,-np.sin(ob),np.cos(ob)]]);x=R@(p[:3]-sp);v=R@(p[3:]-sv);o.add(m=0,x=x[0],y=x[1],z=x[2],vx=v[0],vy=v[1],vz=v[2]);e=o.particles[1].orbit(primary=o.particles[0])
    q=e.a*(1-e.e);al=1/e.a;r=np.linalg.norm(x);rd=x@v/r
    # time of perihelion from the eccentric (hyperbolic) anomaly; also good close to e = 1
    w=(1-al*r)/e.e;F=np.arccosh(max(w,1)) if al<0 else np.arccos(min(w,1));F*=np.sign(rd);M=e.e*np.sinh(F)-F if al<0 else F-e.e*np.sin(F);n=np.sqrt(G*abs(al)**3)
    return q,e.e,np.degrees(e.inc),t0-M/n
def orig(p,t0):
    s=S0[t0].copy();s.add(m=0,x=p[0],y=p[1],z=p[2],vx=p[3],vy=p[4],vz=p[5]);t=t0
    while True:
        t-=365.25*5;s.integrate(t);q=s.particles[9];r=np.sqrt(q.x**2+q.y**2+q.z**2)
        if r>250:break
        if t<t0-365.25*1500:return np.nan
    c=s.particles;mt=sum(MR);x=np.array([q.x,q.y,q.z]);v=np.array([q.vx,q.vy,q.vz]);cm=sum(np.array([c[i].x,c[i].y,c[i].z])*MR[i] for i in range(9))/mt;cv=sum(np.array([c[i].vx,c[i].vy,c[i].vz])*MR[i] for i in range(9))/mt
    return 2/np.linalg.norm(x-cm)-((v-cv)@(v-cv))/(G*mt)
def fit(name,ls):
    T,U,O=parse(ls);t0=round(T.mean());S0[t0]=sim(t0);i=np.argmin(abs(T-t0))
    c=np.linalg.lstsq(np.c_[np.ones(len(T)),T-t0,(T-t0)**2],U+0,rcond=None)[0]
    # parallax-aware start: scan distance, velocity from parabolic guess on first/last
    # start: attributable at the middle night, distance scan with parabolic speed, then widen the arc
    def sub(w):return abs(T-t0)<=w
    gaps=sorted(abs(T-t0));best=None;w0=max(20,gaps[min(7,len(gaps)-1)]+1);W=[w0]+[w for w in(45,90,180,500) if w>w0]
    m=sub(w0);cands=[]
    for rho in np.geomspace(3,18,16):
        X=O[m]+rho*U[m];A=np.c_[np.ones(m.sum()),T[m]-t0];c0=np.linalg.lstsq(A,X,rcond=None)[0];p0=np.r_[c0[0],c0[1]]
        r0=resid(p0,t0,T[m],U[m],O[m]);cands.append((r0@r0,p0))
    cands.sort(key=lambda z:z[0])
    for c_,p0 in cands[:4]:
        try:f=least_squares(resid,p0,args=(t0,T[m],U[m],O[m]),x_scale=[1,1,1,.01,.01,.01],jac='3-point',diff_step=1e-6,max_nfev=25)
        except Exception:continue
        if best is None or f.cost<best.cost:best=f
    for w in W[1:]+[1e9]:
        m=sub(w);best=least_squares(resid,best.x,args=(t0,T[m],U[m],O[m]),x_scale=[1,1,1,.01,.01,.01],jac='3-point',diff_step=1e-7,max_nfev=25)
    p=best.x;h=np.r_[[1e-5]*3,[1e-7]*3];J=np.array([(resid(p+np.eye(6)[k]*h[k],t0,T,U,O)-resid(p-np.eye(6)[k]*h[k],t0,T,U,O))/2/h[k] for k in range(6)]).T;r=best.fun
    s2=r@r/(len(r)-6);cov=np.linalg.inv(J.T@J)*s2;f0=np.r_[elements(p,t0),orig(p,t0)]
    D=np.array([(np.r_[elements(p+np.eye(6)[k]*h[k],t0),orig(p+np.eye(6)[k]*h[k],t0)]-np.r_[elements(p-np.eye(6)[k]*h[k],t0),orig(p-np.eye(6)[k]*h[k],t0)])/2/h[k] for k in range(6)]).T
    er=np.sqrt(np.diag(D@cov@D.T));y,mo,dd=erfa.jd2cal(f0[3],0)[:3]
    return dict(name=name,n=len(T),arc=float(T[-1]-T[0]),rms=float(np.sqrt(r@r/len(T))),q=f0[0],e=f0[1],i=f0[2],tp=f"{y}-{mo:02d}-{dd:02d}",inva=f0[4],eq=er[0],ee=er[1],ei=er[2],etp=er[3],einva=er[4],p=p.tolist(),t0=float(t0))
def read(f):
    D={}
    for l in open(os.path.join(HERE,f)):
        l=l.rstrip('\n')
        if len(l)>=80:D.setdefault(l[5:12].strip(),[]).append(l)
    return D
def miss(name,a):
    """RA and Dec misses in arcsec of two sightings from the saved orbit of an object, without using them"""
    T,U,O=parse(a);r=name;S0[r['t0']]=sim(r['t0']);return resid(np.array(r['p']),r['t0'],T,U,O).reshape(2,-1)
if __name__=='__main__':
    D=read('sightings.txt')
    with ProcessPoolExecutor() as ex:R=list(ex.map(fit,D,D.values()))
    with open(os.path.join(HERE,'orbits.csv'),'w') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow('label,sightings,arc_days,rms_arcsec,q_au,q_err,e,e_err,incl_deg,perihelion_date,perihelion_err_days,original_inv_a_1e6_per_au,original_inv_a_err'.split(','))
        for r in R:w.writerow([r['name'],r['n'],round(r['arc']),f"{r['rms']:.2f}",f"{r['q']:.3f}",f"{r['eq']:.3f}",f"{r['e']:.4f}",f"{r['ee']:.4f}",f"{r['i']:.2f}",r['tp'],f"{r['etp']:.1f}",f"{r['inva']*1e6:.0f}",f"{r['einva']*1e6:.0f}"])
    print(open(os.path.join(HERE,'orbits.csv')).read())
    two=read('filed_as_2025_od795.txt')['_PO018c'];july3=[l for l in two if l[15:25]=='2025 07 03']
    print('3 July sightings minus RL025qN orbit, arcsec (RA; Dec):',miss(next(r for r in R if r['name']=='RL025qN'),july3).round(1).tolist())
