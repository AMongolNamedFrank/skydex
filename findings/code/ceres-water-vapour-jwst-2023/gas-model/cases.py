import numpy as np,sys,time; from sim import *
sys.argv=["x","cells_ceres.npz"]; from asym import *
from scipy.interpolate import RegularGridInterpolator as RG
def cells(Nb): return RG((CEN,CEN),Nb,bounds_error=False,fill_value=None)(np.c_[R["dy"],R["dx"]])
BIN=[(.4,.55),(.55,.75),(.75,1.),(1.,1.3),(1.3,1.7),(1.7,2.4)]
B=np.stack([(r>=a)&(r<b) for a,b in BIN])
def amp(s,clean=0): a=((nu[s]-clean/r[s,None]*cr[s])/r[s,None]).sum(0); return a/(de[s]/r[s,None]**2).sum(0)
K_=np.array([amp(s)[0] for s in B]); Kf=np.array([amp(s,K0)[1:] for s in B]); COV=np.cov(Kf); CI=np.linalg.inv(COV)*(Kf.shape[1]/4-len(B)-2)/(Kf.shape[1]/4-1)   # Hartlap with ~23 independent shifts
def fitcase(m,sel=(r>.4)&(r<2.4)):
    """scale (1e27/s) from all cells, radial chi2 in 6 rings, predicted asymmetries"""
    a=(nu[sel]*m[sel,None]).sum(0); b=(de[sel]*m[sel,None]**2).sum(0); q=((nu[sel]-K0/r[sel,None]*cr[sel])*m[sel,None]).sum(0)/b; s=a[0]/b[0]; es=q[1:].std()
    Km=np.array([(de[t,0]*m[t]/r[t]).sum()/(de[t,0]/r[t]**2).sum() for t in B]); s2=(Km@CI@K_)/(Km@CI@Km); dd=K_-s2*Km; chi=dd@CI@dd
    def as_(c): 
        h=np.cos(np.radians(pa-c))>0; f=lambda t:(de[t,0]*m[t]/r[t]).sum()/(de[t,0]/r[t]**2).sum(); A_,B_=f(k0&h),f(k0&~h); return (A_-B_)/(A_+B_)
    return s,es,s2,chi,Km*s2,as_(108.1),as_(22.9)
if __name__=="__main__":
    print("rings",BIN); print("data K",K_.round(2),"+-",np.sqrt(np.diag(COV)).round(2)); m=1/r; o=fitcase(m); print("plain 1/distance: chi2/5 %.1f"%o[3])
    print("case | share escaping | falls per fresh molecule | Q fresh 1e27 (cells), err, (rings) | chi2 of 5 | model K by ring | asym sun, north | total gas 1e30"); out={}
    EF={T:tuple(np.load("eff_%d.npz"%T)[k] for k in("RB","TB","e")) for T in (150.,200.,240.)}
    for kind in ("globe","day","ice","noon"):
        for hop in (False,True):
            for T in (150.,200.,240.):
                if kind in ("ice","noon") and T==240: continue
                t=time.time(); S=run(kind,T,hop,n={'globe':60000,'day':240000,'ice':800000,'noon':1500000}[kind],eff=EF[T]); m=cells(blur(S["NE"])); s,es,s2,chi,Km,a1,a2=fitcase(m); m2=cells(blur(S["N"])); s_nd=fitcase(m2)[0]
                print("%-5s %s T%3d | esc %.2f falls %.2f | Q %.2f +- %.2f (%.2f; if all gas at 20 K: %.2f) | chi2 %.1f | %s | %+.3f %+.3f | %.1f | bound share after 2,6,12,24 h %s n=%d %.0fs"%(kind,"hop " if hop else "stick",T,S["esc"],S["falls"],s,es,s2,s_nd,chi,Km.round(2),a1,a2,S["tot"]*s/1e30,[round(float(S["bound"][np.argmin(abs(S["bound"][:,0]-x*3600)),1]),3) for x in(2,6,12,24)],S["m"],time.time()-t),flush=True); out["%s_%d_%d"%(kind,hop,T)]=S["N"]*s
    np.savez_compressed("maps_cases.npz",**out)
