#!/usr/bin/env python3
"""Finite diagnostics for coherent-channel compression; not continuum proof."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import numpy as np

rng=np.random.default_rng(20261212)
# Exact overlap counts in one and three dimensions.
count=0
for N in range(1,51):
    J=set(range(N))
    for d in range(-N-2,N+3):
        assert len(J & {j+d for j in J})==max(0,N-abs(d))
        count+=1
cube_count=0
for n in range(1,6):
    J=set(product(range(n),repeat=3))
    for d in product(range(-n,n+1),repeat=3):
        expected=int(np.prod([max(0,n-abs(t)) for t in d]))
        assert sum(tuple(j[i]+d[i] for i in range(3)) in J for j in J)==expected
        cube_count+=1
for _ in range(2000):
    x,y,u,v=[F(int(t),13) for t in rng.integers(-20,21,4)]
    assert x*x+y*y+2*(x*v-y*u)==(x+v)**2+(y-u)**2-u*u-v*v
# Numerical tests of the exact complex moment identity (not a test of the
# continuum Fermi-ball inequality using discrete measures).
min_residual=float('inf'); max_identity_error=0.; min_cov_minus_def=float('inf')
for _ in range(1200):
    r=int(rng.integers(2,7)); n=int(rng.integers(5,14))
    p=rng.normal(size=(n,3)); w=rng.uniform(.1,2,n); w/=w.sum()
    fs=[]
    for i in range(n):
        X=rng.normal(size=(r,r))+1j*rng.normal(size=(r,r))
        H=X.conj().T@X; fs.append(H/(np.linalg.eigvalsh(H).max()*1.1))
    fs=np.array(fs); M0=np.einsum('n,nij->ij',w,fs)
    Mi=np.einsum('n,na,nij->aij',w,p,fs)
    a=rng.normal(size=r)+1j*rng.normal(size=r); a/=np.linalg.norm(a)
    b=rng.normal(size=(3,r))+1j*rng.normal(size=(3,r))
    g=np.einsum('i,nij,j->n',a.conj(),fs,a).real
    rho=w@g; mu=np.einsum('n,n,na->a',w,g,p)/rho
    dp=p-mu; C=np.einsum('n,n,na,nb->ab',w,g,dp,dp)
    d=np.einsum('aij,j->ai',Mi-mu[:,None,None]*M0,a)
    D=np.einsum('ai,ij,bj->ab',d.conj(),np.linalg.inv(M0),d).real
    der=b[None,:,:]-1j*p[:,:,None]*a[None,None,:]
    k=np.einsum('n,nai,nij,nbj->ab',w,der.conj(),fs,der).real
    z=b-1j*mu[:,None]*a
    z_shift=z-1j*np.linalg.solve(M0,d.T).T
    Z=np.einsum('ai,ij,bj->ab',z_shift.conj(),M0,z_shift).real
    grad=2*np.einsum('i,ij,aj->a',a.conj(),M0,b).real
    j=rho*mu-np.einsum('i,ij,aj->a',a.conj(),M0,b).imag
    Q=np.outer(grad,grad)/(4*rho); Jcur=np.outer(j,j)/rho
    err=np.max(abs(k-(C-D+Z))); max_identity_error=max(max_identity_error,float(err))
    mine=np.linalg.eigvalsh(k-Q-Jcur+D-C).min(); min_residual=min(min_residual,float(mine))
    mine2=np.linalg.eigvalsh(C-D).min(); min_cov_minus_def=min(min_cov_minus_def,float(mine2))
    assert err<1e-10 and mine>=-1e-10 and mine2>=-1e-10
# Shifted Bloch compression reconstruction.
max_fejer_error=0.; max_kinetic_error=0.; min_contraction_margin=1.; max_density_error=0.
for _ in range(240):
    I=list(range(-3,4)); n=len(I); N=int(rng.integers(1,13)); J=list(range(N))
    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); G=X.conj().T@X
    G/=np.linalg.eigvalsh(G).max()*1.05
    out=np.zeros_like(G); lookup={h:i for i,h in enumerate(I)}
    for shift in range(min(I)-max(J),max(I)-min(J)+1):
        ids=[lookup.get(shift+j,-1) for j in J]
        block=np.zeros((N,N),complex)
        for a,i in enumerate(ids):
            for b,j in enumerate(ids):
                if i>=0 and j>=0: block[a,b]=G[i,j]
        ev=np.linalg.eigvalsh(block); min_contraction_margin=min(min_contraction_margin,float(ev[0]),float(1-ev[-1]))
        assert ev[0]>=-1e-12 and ev[-1]<=1+1e-12
        for a,i in enumerate(ids):
            for b,j in enumerate(ids):
                if i>=0 and j>=0: out[i,j]+=block[a,b]/N
    h=np.array(I); target=G*np.maximum(0,1-abs(h[:,None]-h[None,:])/N)
    err=np.max(abs(out-target)); max_fejer_error=max(max_fejer_error,float(err))
    assert err<1e-12 and np.allclose(out.diagonal(),G.diagonal(),atol=1e-12)
    p=h+float(rng.uniform(-.5,.5)); mom=p[:,None]*np.array([[1.,.4,-.3]])
    K=np.einsum('i,ia,ib->ab',G.diagonal().real,mom,mom)
    Kout=np.einsum('i,ia,ib->ab',out.diagonal().real,mom,mom)
    max_kinetic_error=max(max_kinetic_error,float(np.max(abs(K-Kout))))
    assert np.allclose(K,Kout,atol=1e-11)
    theta=rng.uniform(0,2*np.pi,20); ph=np.exp(-1j*theta[:,None]*h)
    density=lambda A:np.einsum('ni,ij,nj->n',ph.conj(),A,ph)
    max_density_error=max(max_density_error,float(np.max(abs(density(out)-density(target)))))
for _ in range(500):
    p=[F(int(t),31) for t in rng.integers(-50,51,3)]
    v=[F(1)]+p
    for j in range(3):
        b=[F(0)]*4; b[j+1]=F(1); b[0]=-p[j]
        assert sum(x*y for x,y in zip(b,v))==0
res={'exact_1d_overlap_cases':count,'exact_3d_overlap_cases':cube_count,
     'exact_square_cases':2000,'exact_local_cancellation_vectors':500,
     'complex_moment_cases':1200,'max_local_identity_error':max_identity_error,
     'min_gradient_current_residual_eigenvalue':min_residual,
     'min_covariance_minus_defect_eigenvalue':min_cov_minus_def,
     'fejer_reconstruction_cases':240,'max_fejer_error':max_fejer_error,
     'max_kinetic_tensor_error':max_kinetic_error,'min_block_contraction_margin':min_contraction_margin,
     'max_density_reconstruction_error':max_density_error}
print(json.dumps(res,indent=2));Path(__file__).with_name('diagnostics.json').write_text(json.dumps(res,indent=2)+'\n')
