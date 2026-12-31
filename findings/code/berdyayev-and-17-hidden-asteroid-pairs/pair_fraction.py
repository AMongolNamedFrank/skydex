"""Pair fraction among asteroids that look slow in TESS. Counts by magnitude over completeness of the clean cut (run 2, independent fakes)."""
import numpy as np; rng=np.random.default_rng(1)
N=np.array([245,394,1189,752]); F1=np.array([[124,584],[183,862],[369,2345],[161,1417]]); F2=np.array([[39,60],[41,95],[71,315],[26,176]])
def post(k,F,n=200000):
    C=sum(N[i]*rng.beta(F[i,0]+1,F[i,1]-F[i,0]+1,n) for i in range(4)); r=rng.gamma(k+.5,1,n)/C; return r
for nm,k,F in (("near-equal",7,F1),("fast primary",10,F2)):
    r=post(k,F); print(nm,k,'effective number searched %.0f'%sum(N*F[:,0]/F[:,1]),'fraction %.1f%%'%(100*k/sum(N*F[:,0]/F[:,1])),'95%% range %.1f-%.1f, 68%% %.1f-%.1f'%tuple(100*np.percentile(r,[2.5,97.5,16,84])))
t=post(7,F1)+post(10,F2); print('both %.1f%%'%(100*np.median(t)),'95%% %.1f-%.1f, 68%% %.1f-%.1f'%tuple(100*np.percentile(t,[2.5,97.5,16,84])))
t=(post(7,F1)*rng.uniform(.7,1.4,200000)+post(10,F2)*rng.uniform(.6,1.6,200000)); print('with a guessed 30-60%% model error: 95%% %.1f-%.1f'%tuple(100*np.percentile(t,[2.5,97.5])))
