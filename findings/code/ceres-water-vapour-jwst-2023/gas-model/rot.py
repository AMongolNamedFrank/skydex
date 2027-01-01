"""Rotational levels of water vapour leaving Ceres: start at ground temperature, decay by radiation, heated by Ceres's own infrared glow (no collisions).
Gives eff(r, age) = signal in the 20 K template per molecule, and mean level populations."""
import numpy as np, sys; import fluor; from sim import *
JM=6; lev={}; tr=[]
for L in open("hitran/h2o_rot.par"):
    if len(L)<150: continue
    vu,vl,qu,ql=(" ".join(L[a:b].split()) for a,b in ((67,82),(82,97),(97,112),(112,127)))
    if vu!="0 0 0" or vl!="0 0 0": continue
    qu=" ".join(qu.split()[:3]); ql=" ".join(ql.split()[:3])
    if int(qu.split()[0])>JM or int(ql.split()[0])>JM: continue
    nu=float(L[3:15]);A=float(L[25:35]);El=float(L[45:55]);gu=float(L[146:153]);gl=float(L[153:160]); lev[ql]=(El,gl); lev[qu]=(El+nu,gu); tr.append((qu,ql,nu,A,gu/gl))
LV=sorted(lev,key=lambda q:lev[q][0]); IX={q:i for i,q in enumerate(LV)}; EN=np.array([lev[q][0] for q in LV]); GG=np.array([lev[q][1] for q in LV]); ORT=np.array([(int(q.split()[1])+int(q.split()[2]))%2 for q in LV])
def boltz(T): p=GG*np.exp(-1.438777*EN/T); return np.where(ORT==1,.75*p/p[ORT==1].sum(),.25*p/p[ORT==0].sum())
TRAP=1.   # below 1: the 557 GHz line is slowed (photons trapped in thick gas)
def mats(TIR,em=.95):   # dp/dt=(M0+W*M1)p
    n=len(LV); M0=np.zeros((n,n));M1=np.zeros((n,n))
    for qu,ql,nu,A,g in tr:
        u,l=IX[qu],IX[ql]; occ=em/(np.exp(1.438777*nu/TIR)-1)
        if qu=='1 1 0' and ql=='1 0 1': A=A*TRAP
        M0[l,u]+=A; M0[u,u]-=A; M1[l,u]+=A*occ; M1[u,u]-=A*occ; M1[u,l]+=A*occ*g; M1[l,l]-=A*occ*g
    return M0,M1
W_=lambda r:.5*(1-np.sqrt(np.clip(1-(RC/r)**2,0,1)))
def coef():
    """c_l: amplitude a pure-level-l gas gives in the 20 K template, averaged over sky cells 0.5-1.6 arcsec; plus spectra S_l on a grid"""
    from gasfit import load as ld,template_D,traces,spl,GEO,BAND,c,h
    C="cache"; act,l1,l2,step=BAND["h2o"]; geo=GEO["o001"]; G=np.arange(l1-.1,l2+.1,step/12)
    S=np.array([spec(one,G,step,geo,0.) for one in np.eye(len(LV))]); return G,S
def spec(pop,G,step,geo,v,fw=2.2,N=1e17):
    """brightness MJy/sr for column N with lower-level populations pop"""
    c=2.99792458e5;h=6.62607e-34; Ls=fluor.lines.__defaults__[0].setdefault("h2o",fluor.load("h2o")); dil=np.pi*fluor.RSUN_AU**2/(4*np.pi); pump={};
    if not hasattr(spec,"tot"):
        spec.tot={}
        for x in Ls: spec.tot[x[3]]=spec.tot.get(x[3],0)+x[2-1]
    for nu,A,E_,us,l,gu,gl,vu,vl in Ls:
        if vl=="0 0 0":
            q=l.split("|")[1]
            if q in IX and pop[IX[q]]>0: pump[us]=pump.get(us,0)+pop[IX[q]]*gu/gl*A*dil/(np.exp(fluor.hc_k*nu/fluor.TB["h2o"])-1)
    w=[];g=[]
    for x in Ls:
        if x[3] in pump: w.append(1e4/x[0]); g.append(pump[x[3]]*x[1]/spec.tot[x[3]])
    w,g=np.array(w),np.array(g); I=np.zeros(G.size)
    if not len(w): return I
    k=g>g.max()*2e-3; s=fw*step/2.3548
    for w0,g0 in zip(w[k]*(1+(geo["dd"]+v)/c),g[k]/geo["r"]**2):
        a,b=np.searchsorted(G,[w0-5*s,w0+5*s]); I[a:b]+=g0*(h*c*1e3/(w0*1e-6))*np.exp(-.5*((G[a:b]-w0)/s)**2)/(s*2.5066)*w0**2
    return I*N/(4*np.pi)*1e-6/(c*1e3)*1e20
def track(T,TIR,n=2500,hours=10.,seed=3):
    """mean populations on a grid of (r, age)"""
    rng=np.random.default_rng(seed); n0=draw("globe",n,rng,T); x=n0*RC*1.0001; v=launch(n0,T,rng); M0,M1=mats(TIR); p=np.tile(boltz(T),(n,1)); I=np.eye(len(LV)); al=np.ones(n,bool); t=0
    RB=RC*np.r_[1,1.15,1.35,1.6,2,2.5,3.2,4,5,7,10,15,25,60]; TB_=np.r_[0,60,150,300,600,1000,2000,4000,8000,16000,40000]; acc_=np.zeros((len(RB)-1,len(TB_)-1,len(LV))); cnt=np.zeros(acc_.shape[:2]); h=5.
    while t<hours*3600:
        h=5. if t<100 else 20. if t<1000 else 80.; x,v=step(x,v,h); t+=h; r=np.sqrt((x*x).sum(1)); al&=r>RC
        if t>3000 and not al.any(): break
        x,v,p,r,al=x[al],v[al],p[al],r[al],al[al]; w=W_(r)
        A=I-h*(M0+w[:,None,None]*M1); p=np.linalg.solve(A,p[...,None])[...,0]
        i=np.digitize(r,RB)-1; j=min(np.digitize(t,TB_)-1,len(TB_)-2); ok=i<len(RB)-1; np.add.at(acc_,(i[ok],j),p[ok]*h); np.add.at(cnt,(i[ok],j),h)
    return RB,TB_,acc_/np.maximum(cnt,1e-9)[...,None],cnt
if __name__=="__main__":
    import time
    t0=time.time(); print(len(LV),"levels; sum A of lowest excited:",[(q,round(EN[IX[q]]*1.4388,1),"%.1e"%sum(x[3] for x in tr if x[0]==q)) for q in LV[:7]])
    for T in (200.,):
        for TIR in (200.,):
            RB,TB_,P,cnt=track(T,TIR); np.savez("rot_%d_%d.npz"%(T,TIR),RB=RB,TB=TB_,P=P,cnt=cnt); print("ground",T,"infrared",TIR,"time %.0fs"%(time.time()-t0))
            tot=(P*cnt[...,None]).sum(1)/cnt.sum(1)[:,None]
            for i in range(len(RB)-1): print("r %5.0f-%5.0f km: pops"%(RB[i],RB[i+1])," ".join("%s %.2f"%(q.replace(" ",""),tot[i,IX[q]]) for q in LV[:7]),"| like T=%.0f K (1_10/1_01), %.0f K (1_11/0_00)"%tuple(-d/np.log(max(a,1e-9)) for d,a in ((26.7,tot[i,IX["1 1 0"]]/tot[i,IX["1 0 1"]]),(53.4,tot[i,IX["1 1 1"]]/3/tot[i,IX["0 0 0"]]))))
