#!/usr/bin/env python3
"""Round 007: exact algebra certificates and independent floating-point diagnostics.
Numerical comparisons are not the proofs. No interval-certified spectral trace claims.
"""
from fractions import Fraction as F
import json, math, random
from pathlib import Path
import numpy as np

rng = random.Random(20261212)
rng_np = np.random.default_rng(20261212)
# Exact rational checks on the sum-of-nonnegative-terms harmonic tangent proof.
for _ in range(2500):
    b, c = F(rng.randrange(0,100),100), F(rng.randrange(0,100),100)
    M = max(b*b,c*c) + F(rng.randrange(1,101),100)
    A = F(7,3)*M + F(rng.randrange(0,100),100)
    S = 3*b**3+6*b*b*c+4*b*c*c+2*c**3
    Q = A*S-(5*b**5+10*b**4*c+8*b**3*c**2+6*b**2*c**3+4*b*c**4+2*c**5)
    terms = [(3*A-7*M)*S,15*b**3*(M-b*b),6*b**3*(M-b*c),24*b*b*c*(M-b*b),18*b*b*c*(M-b*c),6*b*c*c*(M-b*b),18*b*c*c*(M-b*c),4*b*c*c*(M-c*c),8*c**3*(M-b*c),6*c**3*(M-c*c)]
    assert all(t>=0 for t in terms) and 3*Q==sum(terms)
    assert 2*(A-c*c)*(c**5-b**5)-5*b**3*(A-b*b)*(c*c-b*b)==(c-b)**2*Q>=0
# Exact rational scale and stress identities, with no numerical roots.
for i in range(1001):
    x=F(i,1000)
    assert 108-3125*x**3*(1-x)**2==(5*x-3)**2*(12+40*x+100*x*x-125*x**3)>=12*(5*x-3)**2
    assert F(1,27)-x*(1-x)**2/4==(3*x-1)**2*(4-3*x)/108 >= (3*x-1)**2/108
M=F(23,12); G=F(7,2)
assert G*G-F(10,3)*M==F(211,36)
assert (G*G-F(10,3)*M)**2-F(28,3)*M*M==F(85,1296)>0
assert F(17,25)**5>F(1,8)
# Finite matrix version of the partial Fourier lower form comparison.
min_form_eig=math.inf
for _ in range(300):
    nx=int(rng_np.integers(3,10)); ny=int(rng_np.integers(2,7))
    grid=np.arange(nx); modes=np.arange(nx)-nx//2
    Fmat=np.exp(2j*np.pi*np.outer(grid,modes)/nx)/np.sqrt(nx)
    g=float(rng_np.uniform(2.55,5)); k=float(rng_np.uniform(-1,1))
    A=(g-1)**2
    U=rng_np.uniform(0,1,(nx,ny))
    W=A-1/np.mean(1/(A-U),axis=0)
    Z=rng_np.normal(size=(ny,ny))+1j*rng_np.normal(size=(ny,ny)); Hy=(Z.conj().T@Z)/ny
    Hx=(Fmat*((k+g*modes)**2))@Fmat.conj().T
    H=np.kron(Hx,np.eye(ny))+np.kron(np.eye(nx),Hy)-np.diag(U.ravel())
    P=np.ones((nx,nx))/nx
    Heff=np.kron(P,Hy+k*k*np.eye(ny)-np.diag(W))
    eig=float(np.linalg.eigvalsh(H-Heff).min())
    min_form_eig=min(min_form_eig,eig)
    assert eig >= -1e-10
    assert np.maximum(-np.linalg.eigvalsh(H),0).sum()<=np.maximum(-np.linalg.eigvalsh(Heff),0).sum()+1e-10
max_harmonic_excess=-math.inf
for _ in range(2000):
    u=rng_np.uniform(0,1,int(rng_np.integers(2,32))); w=rng_np.random(len(u));w/=w.sum()
    A=float(rng_np.uniform(7/3,8))
    W=A-1/np.sum(w/(A-u)); power=(np.sum(w*u**2.5))**.4
    max_harmonic_excess=max(max_harmonic_excess,W-power)
    assert W<=power+1e-12
n=96; phi=2*np.pi*np.arange(n)/n
x,y,z=np.meshgrid(phi,phi,phi,indexing='ij',sparse=True)
mean=1+(np.cos(y)+np.cos(z))/3
ampl=np.cos(y+z)/4
u=mean+np.cos(x)*ampl
A=(3.5-math.sqrt(23/12))**2
W=A-np.sqrt((A-mean)**2-ampl**2)
ratio=float(np.mean(W**2.5)/np.mean(u**2.5))
assert ratio<1
max_factor_discrepancy=0.
for _ in range(1000):
    X=rng_np.normal(size=(3,3)); K=X.T@X+np.eye(3)*.1
    kt=float(np.trace(K)); V=kt+float(rng_np.uniform(.1,10)); P=V*float(rng_np.uniform(1,2))
    T=V-kt; opt_A=(P/5)*np.linalg.inv(K)
    direct=float(np.sqrt(np.linalg.det(opt_A))*(P-np.trace(opt_A@K)))
    theoretical=2*P**2.5/(5**2.5*np.sqrt(np.linalg.det(K)))
    xx=kt/V; D=(kt/3)**1.5/np.sqrt(np.linalg.det(K)); H=P/V
    f=(2/5)*(3/5)**1.5/(xx**1.5*(1-xx))
    err=abs(theoretical/T-D*H**2.5*f)/max(1,theoretical/T)
    max_factor_discrepancy=max(max_factor_discrepancy,err)
    assert np.isclose(direct,theoretical,rtol=1e-10) and err<1e-10 and f>=1-1e-12
    Y=rng_np.normal(size=(3,3)); Ar=Y.T@Y+np.eye(3)*.1
    candidate=np.sqrt(np.linalg.det(Ar))*(P-np.trace(Ar@K))
    assert candidate<=theoretical+1e-9
rows=[]
for s in (1.,.5,.1,.01,.001,.0001,1e-6):
    val=1. if s==1 else math.atan(math.sqrt(1-s*s)/s)/(s*math.sqrt(1-s*s))
    factor=s**(4/3)*val
    if s<=.5: assert factor<=3*s**(1/3)
    rows.append({'sigma':s,'dimensionless_angular_ratio':factor})
result={'exact_harmonic_identities':2500,'exact_scale_and_stress_cases_each':1001,
        'exact_example_frequency_margin':'85/1296','matrix_form_diagnostics':300,
        'minimum_form_difference_eigenvalue':min_form_eig,'weighted_mean_diagnostics':2000,
        'maximum_harmonic_minus_power_mean':max_harmonic_excess,
        'example_effective_moment_ratio_float':ratio,'example_quadrature_nodes_per_axis':n,
        'affine_diagnostics':1000,'max_relative_affine_factor_error':max_factor_discrepancy,
        'slice_angular_factor':rows}
print(json.dumps(result,indent=2))
Path(__file__).with_name('diagnostics.json').write_text(json.dumps(result,indent=2)+'\n')
