"""Like cells.py, but one template per starting rotational level (lowest 12), so any population mix can be fitted exactly."""
from gasfit import *; import rot, warnings
C="cache"; band="h2o"; act,l1,l2,step=BAND[band]; geo=GEO["o001"]; NL=12
Ds=[load(C,"o001",band,n) for n in (1,2,3)]; g,Tm=template_D(Ds,l1,l2,step,.25,0.)[:2]; dT=np.gradient(Tm,g); V0=-50.
F=np.r_[np.arange(-3000,-299,120.),np.arange(300,3001,120.)]; VV=np.r_[V0,V0+F]; rows=[]
for D in Ds:
    vb=D["info"]["vhel"]/1e3; G=np.arange(l1-.1,l2+.1,step/12); S=np.array([rot.spec(np.eye(len(rot.LV))[i],G,step,geo,vb) for i in range(NL)]); T20=rot.spec(rot.boltz(20.),G,step,geo,vb); 
    k=D["good"]&(D["r"]>=.3)&(D["r"]<2.6)&(D["lam"]>l1)&(D["lam"]<l2)
    for i in traces(D,k):
        if len(i)<400: continue
        L=D["lam"][i]; f=D["f"][i].astype(float); m=np.interp(L,g,Tm); B=np.hstack([spl(L,L.min(),L.max()+1e-6,.03)*m[:,None],(np.interp(L,g,dT)*1e-4)[:,None],np.ones((L.size,1))])
        ok=np.ones(L.size,bool); e=D["e"][i]; o=np.argsort(L); es=np.empty(L.size)
        for a in np.array_split(o,max(1,len(o)//100)): es[a]=np.median(e[a])
        X=np.c_[B,np.interp(L/(1+V0/c),G,T20)]
        for _ in range(4):
            p=np.linalg.lstsq(X[ok]/es[ok,None],f[ok]/es[ok],rcond=None)[0]; z=(f-X@p)/es; sc=max(1e-3,1.4826*np.median(abs(z[ok]))); ok=abs(z)<4.5*sc
        W=1/(es[ok]*sc); Q,_=np.linalg.qr(B[ok]*W[:,None]); y=f[ok]*W; y=y-Q@(Q.T@y); nl=np.empty((len(VV),NL)); cr=np.empty((len(VV),NL,NL)); U0=None
        for j,v in enumerate(VV):
            x=L[ok]/(1+v/c); q=(x-G[0])/(G[1]-G[0]); q0=q.astype(int); fr=q-q0; U=(S[:,q0]*(1-fr)+S[:,q0+1]*fr).T*W[:,None]; U=U-Q@(Q.T@U); nl[j]=U.T@y
            if j==0: U0=U
            cr[j]=U.T@U0                       # leak of the real gas into false shift j
        rows.append((D["n"],np.average(D["dx"][i][ok],weights=W**2),np.average(D["dy"][i][ok],weights=W**2),nl.astype("f4"),cr.astype("f4")))
Z=list(zip(*rows)); np.savez("cache/cells_lv.npz",**{k:np.array(v) for k,v in zip(("n","dx","dy","nl","cr"),Z)},V=VV); print("cells",len(rows),"levels",rot.LV[:NL])
