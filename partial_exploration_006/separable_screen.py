"""Floating-point Bloch quadrature for full-support additive cosine potentials.
Not interval-certified. The analytic result does not depend on these tests.
"""
import numpy as np
from scipy.linalg import eigvalsh_tridiagonal
from pathlib import Path
import json
from math import pi
A=(.2,.25,.3); M=1.
def energies(a,h,Q,K,cut):
    n=np.arange(-K,K+1); off=np.full(2*K,-a/2.)
    vals=[]
    for q in (np.arange(Q)+.5)/Q-.5:
        d=h*h*(n+q)**2
        vals.extend(eigvalsh_tridiagonal(d,off,select='v',select_range=(-a-1e-8,cut)))
    return np.sort(vals)
def trace(h,Q,K):
    e=[energies(a,h,Q,K,M+sum(A)-a) for a in A]
    e0,e1,e2=e; prefix=np.r_[0.,np.cumsum(e2)]
    total=0.
    for chunk in np.array_split(e0,max(1,len(e0)//64)):
        lim=M-chunk[:,None]-e1[None,:]
        i=np.searchsorted(e2,lim)
        total+=np.sum(i*lim-prefix[i])
    return float(total*h**3/(2*pi*Q)**3)
def exact_phase(N=128):
    x=np.arange(N)*2*pi/N
    c=[a*np.cos(x) for a in A]; s=[(a*np.sin(x))**2 for a in A]
    U=M+c[0][:,None,None]+c[1][None,:,None]+c[2][None,None,:]
    S=s[0][:,None,None]+s[1][None,:,None]+s[2][None,None,:]
    return float(np.mean(U**2.5)/(15*pi*pi)),float(np.mean(S/np.sqrt(U))/(96*pi*pi))
if __name__=='__main__':
    sc,C=exact_phase(); results=[]
    for N in [1,2,4,8,16,32]:
        h=1/N;K=int(np.ceil(2.2/h))+10
        t1=trace(h,16,K);t2=trace(h,32,K+4);t3=trace(h,64,K+4) if N<=16 else None
        t=t3 if t3 is not None else t2
        row={'N':N,'h':h,'K':K+4,'coarse_trace':t1,'medium_trace':t2,'fine_trace':t3,'ratio':t/sc,'deficit_over_h2':(sc-t)/h**2,'relative_to_predicted_coefficient':(sc-t)/(h*h*C)}
        results.append(row); print(row,flush=True)
    out={'amplitudes':A,'potential_min':M-sum(A),'potential_max':M+sum(A),'semiclassical_trace':sc,'predicted_deficit_coefficient':C,'rows':results}
    Path(__file__).with_name('separable_diagnostics.json').write_text(json.dumps(out,indent=2)+'\n')
