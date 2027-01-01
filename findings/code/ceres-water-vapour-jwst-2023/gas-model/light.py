"""Scattered-light checks: is the light itself one-sided, and does the gas map follow it?"""
import numpy as np; from asym import *
import sys
c=R["cont"]; print("continuum asymmetry (weighted by gas weights), MJy/sr")
W=de[:,0]/r**2
for lab,cc in (("sunward-anti",108.1),("north-south",22.9)):
    for a,b in ((.5,.8),(.8,1.6)):
        s=(r>a)&(r<b); h=np.cos(np.radians(pa-cc))>0; A,B=np.average(c[s&h],weights=W[s&h]),np.average(c[s&~h],weights=W[s&~h]); print(lab,a,b,"%.0f %.0f asym %+.3f"%(A,B,(A-B)/(A+B)))
# azimuthal light residual (light / its radial median) against gas residual, cell by cell; false shifts give the noise
lr=np.zeros(r.size)
for q in np.arange(.4,1.8,.1):
    s=(r>=q)&(r<q+.1)
    for n in set(R["n"]): t=s&(R["n"]==n); lr[t]=(c[t]-np.median(c[t]))
s=k0
def slope(x):
    X=x[s,None]; w=de[s]; g=nu[s]-K0/r[s,None]*cr[s]; g0=nu[s][:,0]-K0/r[s]*de[s][:,0]; num=(g*X).sum(0); num[0]=(g0*x[s]).sum(); return num/(w*X**2).sum(0)
q=slope(lr); print("gas residual per 1 MJy/sr of light residual: %.2e +- %.2e (false shifts); z %.1f"%(q[0],q[1:].std(),q[0]/q[1:].std()))
q=slope(c-np.average(c[s],weights=W[s])); print("gas residual vs light level: z %.1f"%(q[0]/q[1:].std()))
# instrument axes
for lab,x in (("across slices",R["ac"]),("along slices",R["al"])):
    print(lab,"direction PA %.0f"%(np.degrees(np.arctan2((x*R["dx"]).sum(),(x*R["dy"]).sum()))%360)); line(lab,x>0,x<0)
# dipole fit: K(1 + a cos(pa-108)+ b cos(pa-23)) jointly
def dip(a,b): 
    X=np.stack([1/r,np.cos(np.radians(pa-108.1))/r,np.cos(np.radians(pa-22.9))/r],1)[k0]; out=[]
    for j in range(nu.shape[1]):
        y=nu[k0,j]-(K0/r[k0]*cr[k0,j] if j else 0); M=(X*de[k0,j][:,None]).T@X; out.append(np.linalg.solve(M,X.T@y))
    return np.array(out)
q=dip(0,0); print("dipole: a_sun %+.3f +- %.3f  a_north %+.3f +- %.3f"%(q[0,1]/q[0,0],q[1:,1].std()/q[0,0],q[0,2]/q[0,0],q[1:,2].std()/q[0,0]))
print("direction of dipole PA %.0f"%((108.1-np.degrees(np.arctan2(q[0,2],q[0,1])))%360))
print("field coverage by sector: cells with .5<r<1.6, mean r, per pointing")
for n in (1,2,3):
    if n in set(R["n"]): print(n,[int((k0&(R["n"]==n)&(np.cos(np.radians(pa-108.1-45*j))>.9239)).sum()) for j in range(8)], "max r by sector",[round(float(r[(R["n"]==n)&(np.cos(np.radians(pa-108.1-45*j))>.9239)].max()),1) for j in range(8)])
