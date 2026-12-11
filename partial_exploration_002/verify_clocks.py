#!/usr/bin/env python3
"""Finite diagnostics of the two-clock law, not formal proofs of matrix statements."""
import numpy as np
from scipy.optimize import minimize
import json
from pathlib import Path


def main():
    rng=np.random.default_rng(20261211)
    rows=[]; checks=0
    for N in (1,2,3,4,8,12,16,24,32,64,128,256):
        f=np.sqrt(2/(N+1))*np.sin(np.pi*np.arange(1,N+1)/(N+1))
        assert abs(f@f-1)<1e-12
        for W in (1,2,3,4,8,16,32,64):
            if W>2*N:continue
            r=np.array([f[:N-h]@f[h:] if h<N else 0 for h in range(W+1)])
            assert abs(r[0]-1)<1e-12
            L=(N+W-1)//W
            lower=(1-np.cos(np.pi/(L+1)))/2
            upper=min(1,W*W*(1-np.cos(np.pi/(N+1)))/2)
            assert np.all(1-r<=np.arange(W+1)**2*(1-np.cos(np.pi/(N+1)))+1e-12)
            D=1-r[np.abs(np.arange(W+1)[:,None]-np.arange(W+1)[None,:])]
            C=1-D
            assert np.linalg.eigvalsh(C)[0]>=-1e-10
            def fun(p):return p@C@p
            result=minimize(fun,np.full(W+1,1/(W+1)),jac=lambda p:2*C@p,
                            constraints=[{'type':'eq','fun':lambda p:p.sum()-1,'jac':lambda p:np.ones_like(p)}],
                            bounds=[(0,1)]*(W+1),method='SLSQP',options={'ftol':1e-13,'maxiter':1000})
            assert result.success, (N,W,result.message)
            p=result.x
            err=1-fun(p)
            # KKT sufficient conditions up to tolerance, independent Rayleigh verification.
            assert np.min(C@p)>=fun(p)-1e-6
            B=np.sqrt(p[:,None]*p[None,:])*D
            val=np.linalg.eigvalsh(B)[-1]
            assert abs(err-val)<2e-6
            assert lower-1e-9<=err<=upper+1e-9
            if W==1:assert abs(err-lower)<1e-12
            # Random pure inputs, including a reference implicitly through their energy weights.
            for _ in range(10):
                q=rng.dirichlet(np.ones(W+1)); M=np.sqrt(q[:,None]*q[None,:])*D
                ev=np.linalg.eigvalsh(M)
                assert np.sum(ev>1e-9)<=1
                assert abs(np.abs(ev).sum()/2-ev[-1])<1e-9
                assert ev[-1]<=err+2e-6
                checks+=1
            rows.append({'N':N,'W':W,'lower':float(lower),'sine_window_error':float(err),'upper':float(upper),
                         'scaled_error':float(err*(N/W)**2),'kkt_residual':float(max(0,fun(p)-np.min(C@p)))})
    Path(__file__).with_name('clock_results.json').write_text(json.dumps(rows,indent=2)+'\n')
    print(f'PASS: {len(rows)} (N,W) cases; {checks} random pure-state trace-distance checks; exact W=1 agreement to numerical tolerance.')
    for row in rows:
        if row['W']==2 and row['N'] in (8,16,32,64,128,256): print(row)

if __name__=='__main__':main()
