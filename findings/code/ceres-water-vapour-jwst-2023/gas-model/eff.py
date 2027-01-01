"""Signal in the 20 K template per molecule, as a function of distance and time since leaving the ground."""
import numpy as np, rot
def cl():
    R=np.load("cache/cells_lv.npz"); r=np.hypot(R["dx"],R["dy"]); s=(r>.5)&(r<1.6); G=R["cr"][s,0].astype(float).sum(0); NL=len(G); t=rot.boltz(20.)[:NL]; return (G@t)/(t@G@t)
def table(T,TIR):
    f="rot_%d_%d.npz"%(T,TIR)
    try: d=dict(np.load(f))
    except FileNotFoundError: RB,TB,P,cnt=rot.track(T,TIR,n=1500); np.savez(f,RB=RB,TB=TB,P=P,cnt=cnt); d=dict(np.load(f))
    c=cl(); e=d["P"][:,:,:len(c)]@c; e[d["cnt"]==0]=np.nan
    for i in range(e.shape[0]):   # fill empty boxes from the nearest filled age
        g=np.where(np.isfinite(e[i]))[0]
        e[i]=e[i][g[np.abs(np.arange(e.shape[1])[:,None]-g).argmin(1)]] if len(g) else e[i-1]
    return d["RB"],d["TB"],e
if __name__=="__main__":
    print("c_l",cl().round(2)); RB,TB,e=table(200,200); print("rows distance (km), columns age (s)",TB.astype(int)); 
    for a,q in zip(RB,e): print("%6.0f"%a,q.round(2))
