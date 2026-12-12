#!/usr/bin/env python3
"""Exact scalar checks and non-certified floating point diagnostics."""
from fractions import Fraction as F
import json, random
from pathlib import Path
import numpy as np

rng = random.Random(20261212)
rg = np.random.default_rng(20261212)
for _ in range(2500):
    b, c = [F(rng.randrange(201), 100) for j in range(2)]
    lhs = 2*c**5-2*b**5-5*b**3*(c*c-b*b)-3*b*(c*c-b*b)**2
    assert lhs == c*c*(c-b)**2*(2*c+b) >= 0
    x, y = [F(rng.randrange(1,201),100) for j in range(2)]
    a, d = [F(rng.randrange(-200,201),100) for j in range(2)]
    assert a*a/x+d*d/y-(a+d)**2/(x+y) == (y*a-x*d)**2/(x*y*(x+y)) >= 0
D = (F(8)-F(3,2))**2-2
margin = (F(3,10)-1/D)/8-F(1,32)
ratio5 = (1-margin/2)**5
assert D==F(161,4) and margin==F(81,25760)
assert ratio5<F(9961,10000)**2
assert 1-F(1,6)-F(1,2)-F(1,12)-F(1,32)==F(7,32)
assert 1+F(1,6)+F(1,2)+F(1,12)+F(1,32)<2
# Weighted scalar variance comparison, including rare large and small values.
max_var_ratio=0.
for _ in range(2000):
    n=int(rg.integers(2,30)); w=rg.random(n); w/=w.sum()
    u=rg.random(n)**float(rg.uniform(.1,10)); m=w@u; q=w@(u*u)
    B=(w@(u**2.5))**.4; v=q-m*m
    assert 3*v <= 5*(B-m)+1e-12
    if B-m>1e-12: max_var_ratio=max(max_var_ratio,3*v/(5*(B-m)))
# Infinite Fourier multiplication compressed to finite selected modes. W^2
# is computed from its actual convolution, NOT a cyclic/aliased product.
min_form_eig=float('inf'); max_trace_excess=-float('inf'); multi=0
for _ in range(160):
    N=int(rg.integers(2,51)); ny=int(rg.integers(2,5)); k=float(rg.uniform(-.5,.5)/N)
    h1,h2=8*N,20*N+1
    avail=[i for i in range(-2*N,2*N+1) if abs(k+i/N)<1.5]
    low=set(map(int,rg.choice(avail,size=min(len(avail),5),replace=False)))
    ids=sorted(low|{i+h for i in low for h in (h1,-h1,h2,-h2)})
    p=k+np.array(ids)/N; P=np.diag(np.abs(p)<1.5)
    assert int(P.sum())==len(low); multi+=int(P.sum()>2)
    m=rg.uniform(.85,1.15,ny); a=rg.uniform(.15,.55,ny); b=rg.uniform(-.12,.12,ny)
    delta=1/32; assert np.all(m-a-abs(b)>0) and np.all(m+a+abs(b)+delta<2)
    v=(a*a+b*b)/2
    Z=rg.normal(size=(ny,ny))+1j*rg.normal(size=(ny,ny)); Hy=Z.conj().T@Z/ny
    H=np.kron(np.diag(p*p),np.eye(ny))+np.kron(np.eye(len(ids)),Hy-np.diag(m+delta))
    diff=np.subtract.outer(ids,ids)
    H-=np.kron((abs(diff)==h1).astype(float),np.diag(a/2))
    H-=np.kron((abs(diff)==h2).astype(float),np.diag(b/2))
    Heff=np.kron(P@np.diag(p*p),np.eye(ny))+np.kron(P,Hy-np.diag(m+delta+v/float(D)))
    mine=float(np.linalg.eigvalsh(H-Heff).min()); min_form_eig=min(min_form_eig,mine)
    excess=float(np.maximum(-np.linalg.eigvalsh(H),0).sum()-np.maximum(-np.linalg.eigvalsh(Heff),0).sum())
    max_trace_excess=max(max_trace_excess,excess)
    assert mine>=-1e-9 and excess<=1e-9
# Pointwise transformed covariance and determinant scaling. Random nonsingular
# Jacobians, Fermi ellipsoid covariance, and arbitrary drift/gradient vectors.
min_covariance_ratio=float('inf'); max_det_relerr=0.; min_fisher_eig=float('inf')
for _ in range(1000):
    X=rg.normal(size=(3,3)); C=X.T@X+np.eye(3)*.1
    Y=rg.normal(size=(3,3)); L=Y.T@Y+np.eye(3)*.2
    J=np.linalg.det(L); A=np.linalg.inv(L); rho0=float(rg.uniform(.2,3)); rho=rho0/J
    core=rho*A.T@C@A
    expected=rho0**3*np.linalg.det(C)/J**5
    err=abs(np.linalg.det(core)/expected-1); max_det_relerr=max(max_det_relerr,err)
    z,g=rg.normal(size=(2,3)); plus=core+rho*np.outer(z,z)+np.outer(g,g)/(4*rho)
    ratio=float(np.linalg.det(plus)/np.linalg.det(core)); min_covariance_ratio=min(min_covariance_ratio,ratio)
    assert err<1e-9 and ratio>=1-1e-9
    r=rg.uniform(.1,3,5); w=rg.random(5); w/=w.sum(); grad=rg.normal(size=(5,3))
    mean_r=w@r; mean_grad=w@grad
    Fmat=np.einsum('i,ij,ik->jk',w/r,grad,grad)-np.outer(mean_grad,mean_grad)/mean_r
    eig=float(np.linalg.eigvalsh(Fmat).min()); min_fisher_eig=min(min_fisher_eig,eig); assert eig>=-1e-10
res={'exact_power_and_fisher_cases_each':2500,'weighted_variance_cases':2000,
     'max_weighted_variance_ratio':max_var_ratio,'exact_D':str(D),'exact_margin':str(margin),
     'certified_ratio_upper':0.9961,'analytic_ratio_bound_float':float(ratio5)**.5,
     'matrix_form_cases':160,'matrix_cases_with_more_than_two_low_modes':multi,
     'minimum_form_difference_eigenvalue':min_form_eig,'max_trace_excess':max_trace_excess,
     'covariance_and_fisher_cases_each':1000,'minimum_covariance_determinant_ratio':min_covariance_ratio,
     'maximum_covariance_scaling_relative_error':max_det_relerr,'minimum_fisher_difference_eigenvalue':min_fisher_eig}
print(json.dumps(res,indent=2)); Path(__file__).with_name('diagnostics.json').write_text(json.dumps(res,indent=2)+'\n')
