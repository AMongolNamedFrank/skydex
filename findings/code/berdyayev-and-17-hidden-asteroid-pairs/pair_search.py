"""Search one asteroid light curve for a hidden pair. numpy + scipy only."""
import numpy as np
from scipy.optimize import nnls
NB=100; NT=40; WG=np.array([.03,.045,.06,.08,.10,.125,.155,.19,.22]); NPH=100
CEN=(np.arange(NB)+.5)/NB
def mad(x): return 1.4826*np.median(np.abs(x-np.median(x)))+1e-9
def load(path):
    d=np.genfromtxt(path); d=d[np.isfinite(d[:,4])&(d[:,9]==0)]
    r=d[:,4]-5*np.log10(d[:,10]*d[:,11]); t=(d[:,1]-d[0,1]-0.0057755*(d[:,10]-d[0,10]))*24
    return dict(t=t,m=r,e=d[:,5],x=d[:,2],y=d[:,3],bg=d[:,6],al=d[:,12],t0=d[0,1])
def kernel(alpha):
    a=np.radians(alpha); th=np.arange(NT)/NT; ph=2*np.pi*(CEN[:,None]-th[None,:])
    mu=np.clip(np.cos(ph),0,None); m0=np.clip(np.cos(ph-a),0,None)
    k=mu*m0/(mu+m0+1e-9)+0.1*mu*m0
    c,s=np.cos(2*np.pi*CEN),np.sin(2*np.pi*CEN)
    return np.column_stack([k/k.max(),np.ones(NB),c,-c,s,-s])
_th=2*np.pi*np.arange(NT)/NT
CLO=np.zeros((2,NT+5)); CLO[0,:NT]=np.cos(_th); CLO[1,:NT]=np.sin(_th)   # closed convex surface
def solve(A,F,q,ncol):
    """non-negative fit with the closure condition on the facet columns"""
    h=30*np.sqrt((q**2).sum()/NT); C=np.zeros((2,A.shape[1])); C[:,:NT]=CLO[:,:NT]*h
    c,_=nnls(np.vstack([A*q[:,None],C]),np.r_[F*q,0,0]); r=(A@c-F)*q; return c,float(r@r)
def trap(W,p0):
    """dip of full length W (fraction of turn), sloping sides, at phases p0"""
    x=np.abs((CEN[:,None]-p0[None,:]+.5)%1-.5)
    return np.clip((W/2+.5/NB-x)/(W*.38),0,1)
P0G=np.arange(NPH)/NPH
TR=np.array([trap(w,P0G) for w in WG])          # (nW,NB,NPH)
def prep(o):
    """flux, errors, slow phase trend out"""
    t,m,e=o['t'],o['m'],o['e']; a=o['al']
    f=10**(-.4*(m-np.median(m))); s=np.clip(e*.92,.003,None)*f
    ok=np.abs(m-np.median(m))<2.0
    A=np.column_stack([np.ones(len(t)),(t-t.mean())/np.ptp(t)])
    w=ok/np.hypot(s,mad(f))
    for _ in range(4):
        c=np.linalg.lstsq(A*w[:,None],f*w,rcond=None)[0]; r=f-A@c
        w=ok*(np.abs(r)<3.5*mad(r))/np.hypot(s,mad(r))
    f=f/(A@c)
    return t,f,s,ok
def binned(t,f,s,ok,P,final=False):
    """phase bins with repeat-aware outlier rejection"""
    b=np.floor((t/P)%1*NB).astype(int); 
    bb=np.floor((t/P)%1*(NB//2)).astype(int); order=np.lexsort((f,bb)); 
    med=np.full(NB//2,np.nan)
    st=np.searchsorted(bb[order],np.arange(NB//2+1)); fo=f[order]
    for i in range(NB//2):
        n=st[i+1]-st[i]
        if n>=3: med[i]=.5*(fo[st[i]+(n-1)//2]+fo[st[i]+n//2])
    r=f-med[bb]; g=ok&np.isfinite(r); sc=mad(r[g]); ex=np.sqrt(max(sc**2-np.median(s[g])**2,(.3*np.median(s[g]))**2))
    sig=np.sqrt(s**2+ex**2); g&=np.abs(r)<4*sig
    w=g/sig**2; W=np.bincount(b,w,NB); F=np.bincount(b,w*f,NB)/np.maximum(W,1e-30)
    wv=np.sum(w*(f-F[b])**2)
    return W,F,wv,g,sig
def fitS(K,W,F):
    return solve(K,F,np.sqrt(W),0)
def harm(n):
    c=2*np.pi*CEN; return np.column_stack([np.ones(NB)]+[h(k*c) for k in range(1,n+1) for h in(np.cos,np.sin)])
H2,H4=harm(2),harm(4)
TA=TR.transpose(1,0,2).reshape(NB,-1)            # (NB,nW*NPH)
IA=np.arange(NPH//2)
def dipfit(W,F):
    """two harmonics plus two dips half a turn apart: best over all widths and phases"""
    q=np.sqrt(W); Q=np.linalg.qr(H2*q[:,None])[0]; y=F*q; y=y-Q@(Q.T@y); x0=y@y
    X=-TA*q[:,None]; X=X-Q@(Q.T@X); X=X.reshape(NB,len(WG),NPH)
    by=np.einsum('i,ijk->jk',y,X); nn=np.einsum('ijk,ijk->jk',X,X)+1e-9
    b1,b2=by[:,IA],by[:,IA+NPH//2]; n1,n2=nn[:,IA],nn[:,IA+NPH//2]; c=np.einsum('ijk,ijk->jk',X[:,:,IA],X[:,:,IA+NPH//2])
    det=n1*n2-c*c+1e-12; d1=(b1*n2-b2*c)/det; d2=(b2*n1-b1*c)/det; both=(d1>0)&(d2>0)
    g1=np.where(b1>0,b1**2/n1,0); g2=np.where(b2>0,b2**2/n2,0)
    G=np.where(both,b1*d1+b2*d2,np.maximum(g1,g2)); one=g1>=g2
    e1=np.where(both,d1,np.where(one,np.clip(b1/n1,0,None),0)); e2=np.where(both,d2,np.where(one,0,np.clip(b2/n2,0,None)))
    i=np.unravel_index(G.argmax(),G.shape); return x0-G[i],i,e1[i],e2[i]
def h4fit(W,F):
    q=np.sqrt(W); Q=np.linalg.qr(H4*q[:,None])[0]; y=F*q; y=y-Q@(Q.T@y); return y@y
def bins2(t,f,g,sig,P):
    b=np.floor((t/P)%1*NB).astype(int); w=g/sig**2; W=np.bincount(b,w,NB); F=np.bincount(b,w*f,NB)/np.maximum(W,1e-30)
    return W,F,np.sum(w*(f-F[b])**2)
def search(o,P0,mult=(1.,.5,2.),up=False,wantmodel=False,strict=True):
    t,f,s,ok=prep(o)
    if up: f=2-f
    T=np.ptp(t); Ps=[]
    for mu in mult:
        Pm=P0*mu
        if Pm<8 or T/Pm<2.2: continue
        nf=8
        Ps+=[(1/(1/Pm+k*.06/T),mu) for k in range(-nf,nf+1)]
    if not Ps: return None
    # one outlier mask and one noise level for all periods: from the period with least scatter
    B=[binned(t,f,s,ok,P) for P,_ in Ps]
    sc=[mad((f-b[1][np.floor((t/P)%1*NB).astype(int)])[b[3]]) for b,(P,_) in zip(B,Ps)]
    j0=int(np.argmin(sc)); g0,sig0=B[j0][3],B[j0][4]; res=[]
    for (P,mu),b in zip(Ps,B):
        g=b[3]&g0; W,F,wv=bins2(t,f,g,sig0,P); n=g.sum(); xd,i,d1,d2=dipfit(W,F); x4=h4fit(W,F)
        res.append(((xd+wv)/n,(x4+wv)/n,P,mu,i,d1,d2,n,g))
    alt=min(r[0] for r in res); nul=min(r[1] for r in res)
    near=[r for r in res if r[3]==1. and (r[0]-alt)*r[7]<max(6,.06*(max(nul,alt)-alt)*r[7])]
    e=min(near or res,key=lambda r:r[0]); r1=[r for r in res if r[3]==1.]
    if e[3]!=1. and r1:                          # keep the catalogue period if it shows dips nearly as well
        a1=min(r1,key=lambda r:r[0]); g1=(min(r[1] for r in r1)-a1[0])/a1[0]*a1[7]; ge=(min(r[1] for r in res if r[3]==e[3])-e[0])/e[0]*e[7]
        if g1>.5*ge: e=a1
    chi,_,P,mu,(iw,p),d1,d2,n,g=e
    x4=min(r[1] for r in res if r[3]==mu); D2=(x4-chi)/chi*n
    W,F,wv=bins2(t,f,g,sig0,P); q=np.sqrt(W); W_=WG[iw]; ph0=P0G[p]
    A=np.column_stack([H2,-TR[iw][:,p],-TR[iw][:,p+NPH//2]]); co=np.linalg.lstsq(A[:,:5]*q[:,None],(F+d1*TR[iw][:,p]+d2*TR[iw][:,p+NPH//2])*q,rcond=None)[0]
    base=H2@co; mod=base-d1*TR[iw][:,p]-d2*TR[iw][:,p+NPH//2]
    D=0.
    if strict:                                   # any convex body against convex body plus dips
        K=kernel(np.median(o['al'])); _,xS=fitS(K,W,F); xE=1e99
        for iw2,w2 in enumerate(WG):
            for dp in(-3,-1,0,1,3):
                pp=(p+dp)%(NPH//2); xE=min(xE,solve(np.column_stack([K,-TR[iw2][:,pp],-TR[iw2][:,pp+NPH//2]]),F,q,0)[1])
        D=(xS-xE)/(xE+wv)*n
    phs=(t/P)%1; bi=lambda y: np.interp(phs,np.r_[CEN[-1]-1,CEN,CEN[0]+1],np.r_[y[-1],y,y[0]])
    mb=bi(base); model=bi(mod); b0=np.interp(ph0,CEN,base); b1=np.interp((ph0+.5)%1,CEN,base)
    dep=[];cb=[]
    for k,dd in((0,d1),(1,d2)):
        if dd<.35*max(d1,d2) or dd<=0: continue
        z=(t/P-ph0-.5*k); cyc=np.round(z); x=np.abs(z-cyc); prof=np.clip((W_/2+.5/NB-x)/(W_*.38),0,1)
        gg=ok&(prof>.3); off=ok&(x<W_*1.3)&(prof<=0)       # own surroundings of each event
        for c in np.unique(cyc[gg]):
            u=gg&(cyc==c); v=off&(cyc==c)
            if u.sum()<2: continue
            loc=np.median((f-mb)[v]) if v.sum()>=3 else 0.
            y=(mb+loc-f)[u]/prof[u]; dv=np.median(y) if u.sum()>2 else y.mean(); dep.append(dv/dd); cb.append(u.sum())
    dep=np.array(dep); cb=np.array(cb); nev=len(dep)
    tev=dep.mean()/(dep.std(ddof=1)/np.sqrt(nev)+.03) if nev>2 else 0
    ctr=np.clip(dep,0,None)*cb; J=ctr.max()/ctr.sum() if nev and ctr.sum()>0 else 1
    dA,dB=d1/b0,d2/b1; s2=np.clip(max(dA,dB),.01,.5); q_=min(np.sqrt(s2/(1-s2)),1)
    We=max(W_-.5/NB-.4/P-np.median(o['al'])/360*.5,.01)
    rho=3*np.pi/(6.674e-11*(P*3600)**2)*(1+q_)**3/(1+q_**3)/np.sin(np.pi*We)**3/1000
    out=dict(P=P,mu=mu,D2=D2,D=D,W=W_,ph0=ph0,dA=dA,dB=dB,nev=nev,tev=tev,J=J,fmed=float(np.mean(dep>.4)) if nev else 0,rho=rho,n=int(n),rms=float(mad((f-model)[g])),amp=float(np.ptp(base)),gof=chi)
    if wantmodel: out.update(t=t,f=f,model=model,base=mb,g=g,binF=F,binM=mod,binB=base,dep=dep)
    out.update(_t=t,_r=(f-model),_g=g,_mod=model)
    return out
def pixfit(o,r,g):
    x,y=o['x'],o['y']; c=2*np.pi
    A=np.column_stack([np.ones(len(x)),np.sin(c*x),np.cos(c*x),np.sin(c*y),np.cos(c*y),np.clip(o['bg']-np.median(o['bg']),-3*mad(o['bg']),3*mad(o['bg']))/mad(o['bg'])/3])
    ok=g&(np.abs(r)<4*mad(r[g])); co=np.linalg.lstsq(A[ok],r[ok],rcond=None)[0]; return r-A@co,ok
def spec(t,r,fr):
    E=np.exp(-2j*np.pi*np.outer(fr,t)); return E@r*2/len(t)
def fast(o,res,nscr=0,rng=None,lo=1/7.5,hi=1/1.05):
    t,r,g=res['_t'],res['_r'],res['_g']; r,ok=pixfit(o,r,g); t,r=t[ok],r[ok]; r=r-r.mean(); T=np.ptp(t)
    fr=np.arange(lo,hi,.15/T); msk=np.ones(len(fr),bool)
    for k in range(1,13): msk&=np.abs(fr-k/res['P'])>1.2/T
    w=max(int(.0625*2/(fr[1]-fr[0])),5)
    def stat(r):
        z=spec(t,r,fr); p=np.abs(z)**2
        md=np.array([np.median(p[max(0,i-w):i+w]) for i in range(0,len(fr),w//4+1)]); md=np.interp(np.arange(len(fr)),np.arange(0,len(fr),w//4+1),md)
        R=np.where(msk,p/md*np.log(2),0); i=R.argmax(); return R[i],fr[i],np.abs(z[i])
    R,f0,A=stat(r); h=t<np.median(t); z1=spec(t[h],r[h],np.array([f0]))[0]; z2=spec(t[~h],r[~h],np.array([f0]))[0]
    dph=abs(np.angle(z1/z2)); mn=min(abs(z1),abs(z2))/max(abs(z1),abs(z2))
    # slow leftovers: second low frequency (tumbling warning)
    fs=np.arange(1/150,1/7.5,.15/T); ps=np.abs(spec(t,r,fs))**2; m2=np.ones(len(fs),bool)
    for k in range(1,13): m2&=np.abs(fs-k/res['P'])>1.2/T
    ps=np.where(m2,ps,0); js=ps.argmax(); 
    out=dict(R=R,Pspin=2/f0,A=A,dph=dph,hr=mn,As=np.sqrt(ps[js]),Ps=1/fs[js],nz=float(r.std()))
    if nscr:
        blk=np.floor(t/3).astype(int); gr=[np.where(blk==b)[0] for b in np.unique(blk)]
        out['Rscr']=[float(stat(r[np.concatenate([gr[i] for i in rng.permutation(len(gr))])])[0]) for _ in range(nscr)]
    return out
