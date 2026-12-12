#!/usr/bin/env python3
"""Finite-matrix stress tests, not proofs."""
import numpy as np
import json
from pathlib import Path
rng=np.random.default_rng(20261212)
ngood=nbad=smallvar=single_near=0
maxgood=maxbad=0.
for case in range(3000):
    n=int(rng.integers(3,34)); e=rng.uniform(-2,5,n)
    eps=float(10**rng.uniform(-3.5,-1.25))
    if case%4==0:
        e[0]=rng.choice([-1,1])*eps*rng.uniform(1.05,2.0)
        e[1:]=np.sign(e[1:])*np.maximum(abs(e[1:]),10*eps)
    elif case%4==1:
        e[0]=rng.uniform(-2,2)*eps; e[1]=rng.uniform(-8,8)*eps
    elif case%4==2:
        e[0]=rng.choice([-1,1])*eps*rng.uniform(.01,1)
        e[1:]=np.sign(e[1:])*np.maximum(abs(e[1:]),10*eps)
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); B=(z+z.conj().T)/2
    np.fill_diagonal(B,0); B/=np.max(np.abs(np.linalg.eigvalsh(B)))
    if case%5==0: B*=1e-2
    v=float(np.max(np.sum(abs(B)**2,axis=1)))
    N=int(np.count_nonzero(e<=1)); theta=min(1.,np.sort(abs(e))[1]); delta=min(abs(e))
    neg=e<0; pos=e>0
    q=float(np.sum(abs(B[np.ix_(neg,pos)])**2/(e[pos][None,:]-e[neg][:,None])))
    T0=float(-e[neg].sum()); ev=np.linalg.eigvalsh(np.diag(e)+eps*B); T=float(-ev[ev<0].sum())
    err=abs((T-T0)-eps**2*q)
    good=delta>eps and theta>=8*eps
    bound=2*N*v*(eps**3/theta**2 if good else eps**2/theta)
    tol=4e-12*max(1.,abs(T0),abs(T))
    assert err<=bound+tol,(case,err,bound,delta,theta,eps,N,v)
    if v<1e-3:smallvar+=1
    if good:
        ngood+=1;single_near+=int(delta<theta/2)
        if bound>1e-10:maxgood=max(maxgood,err/bound)
    else:
        nbad+=1
        if bound>1e-10:maxbad=max(maxbad,err/bound)
assert np.allclose(np.linalg.eigvalsh([[.25,.5],[.5,.25]]),[-.25,.75])
res={'cases':ngood+nbad,'good_region_cases':ngood,'bad_region_cases':nbad,
     'good_isolated_central_mode':single_near,'small_variance_cases':smallvar,
     'max_error_over_good_bound_excluding_tiny_bounds':maxgood,
     'max_error_over_bad_bound_excluding_tiny_bounds':maxbad,
     'same_sign_crossing_eigenvalues':[-.25,.75]}
print(json.dumps(res,indent=2))
Path(__file__).with_name('fiber_diagnostics.json').write_text(json.dumps(res,indent=2)+'\n')
