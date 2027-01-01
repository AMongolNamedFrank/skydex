"""Cold-gas fluorescence spectrum from HITRAN: pump from ground vibrational state at rotational T, emit by Einstein A branching.
Returns vacuum wavelengths (um) and g-factors (photons/s/molecule at 1 au), optically thin. Solar lines ignored."""
import numpy as np, os
H=os.path.dirname(os.path.abspath(__file__))+"/hitran/"
hc_k=1.438777; RSUN_AU=0.00465047
TB={"h2o":5950.,"co2":5600.,"co":5550.,"h2o_nu2":5250.}   # solar brightness temperature near the band, approximate
GROUND={"h2o":"0 0 0","h2o_nu2":"0 0 0","co2":"0 0 0 01","co":"0"}
def load(mol):
    r=[]
    for L in open(H+mol+".par"):
        if len(L)<150: continue
        nu=float(L[3:15]); A=float(L[25:35]); E=float(L[45:55]); vu,vl,qu,ql=(" ".join(L[a:b].split()) for a,b in ((67,82),(82,97),(97,112),(112,127)))
        gu=float(L[146:153]); gl=float(L[153:160])
        if mol.startswith("h2o"): qu=" ".join(qu.split()[:3]); ql=" ".join(ql.split()[:3])   # drop quadrupole marker, same level
        if mol=="co2": # J'' and branch only in lower field
            br=ql[0]; J=int("".join(c for c in ql[1:] if c.isdigit())); Ju=J+{"P":-1,"Q":0,"R":1}[br]; qu=str(Ju); ql=str(J)
            vu="".join(vu.split()); vl="".join(vl.split())
        if mol=="co":
            br=ql.split()[0][0]; J=int("".join(c for c in ql if c.isdigit())); qu=str(J+{"P":-1,"R":1}[br]); ql=str(J)
        r.append((nu,A,E,vu+"|"+qu,vl+"|"+ql,gu,gl,vu,vl))
    return r
def lines(mol,T,cache={}):
    if mol not in cache: cache[mol]=load(mol)
    L=cache[mol]; G="".join(GROUND[mol].split()) if mol=="co2" else GROUND[mol]
    lev={}
    for nu,A,E,u,l,gu,gl,vu,vl in L:
        if vl==G: lev[l]=(E,gl)
    # water: ortho and para held at 3:1, each thermal inside itself
    def grp(l):
        if mol.startswith("h2o"):
            J,Ka,Kc=map(int,l.split("|")[1].split()[:3]); return (Ka+Kc)%2
        return 0
    Z={}; 
    for l,(E,g) in lev.items(): Z[grp(l)]=Z.get(grp(l),0)+g*np.exp(-hc_k*E/T)
    frac={0:0.25,1:0.75} if mol.startswith("h2o") else {0:1.}
    pop={l:frac[grp(l)]*g*np.exp(-hc_k*E/T)/Z[grp(l)] for l,(E,g) in lev.items()}
    dil=np.pi*RSUN_AU**2/(4*np.pi)
    pump={}; tot={}
    for nu,A,E,u,l,gu,gl,vu,vl in L:
        tot[u]=tot.get(u,0)+A
        if l in pop and vl==G: pump[u]=pump.get(u,0)+pop[l]*gu/gl*A*dil/(np.exp(hc_k*nu/TB[mol])-1)
    nu=np.array([x[0] for x in L]); g=np.array([pump.get(x[3],0)*x[1]/tot[x[3]] for x in L])
    k=g>g.max()*1e-5
    return 1e4/nu[k],g[k],[(L[i][3],L[i][4]) for i in np.where(k)[0]]
if __name__=="__main__":
    for m in GROUND:
        for T in (20,50,100,200):
            w,g,q=lines(m,T); o=np.argsort(-g)[:6]
            print(m,T,"total g %.2e"%g.sum(),[(round(w[i],4),round(g[i]/g.sum(),3)) for i in o])
