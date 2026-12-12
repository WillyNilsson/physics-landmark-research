#!/usr/bin/env python3
"""Floating-point diagnostics, not the proof. Random circulant Hermitian potential matrices."""
import numpy as np
rng=np.random.default_rng(20261212)
maxratio=0.; cases=0; multiband=0
for n in range(2,34):
    F=np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n)/np.sqrt(n)
    for _ in range(40):
        vals=rng.uniform(0,1,n); U=(F*vals)@F.conj().T
        m=vals.mean(); p2=rng.uniform(0,2,n); a=p2-m
        low=np.flatnonzero(p2<=1); high=np.flatnonzero(p2>1)
        H=np.diag(p2)-U
        eig,G=np.linalg.eigh(H); T=-eig[eig<0].sum()
        base=np.maximum(-a,0).sum(); bound=0.
        for ii,i in enumerate(low):
            for j in low[ii+1:]:bound+=abs(U[i,j])**2/(abs(a[i])+abs(a[j]))
            for j in high:bound+=abs(U[i,j])**2/(abs(a[i])+p2[j]-1)
        assert T>=base-1e-10 and T<=base+bound+1e-10,(n,T,base,bound)
        if bound>1e-10:maxratio=max(maxratio,(T-base)/bound)
        cases+=1;multiband+=len(low)>=3
print(f'PASS: {cases} complex Hermitian matrices, including {multiband} cases with at least three low modes. Largest correction/bound {maxratio:.8f}.')
