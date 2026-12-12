#!/usr/bin/env python3
"""Finite massive-scalar torus threshold and volume-time response checks.

The static Casimir density is exact for a free scalar on R x T^3. Its use as
U(v) in the homogeneous Hamiltonian is the specified zero-derivative adiabatic
truncation. No full time-dependent determinant or full gravity claim is made.
"""
from pathlib import Path
from collections import Counter
import json
import math
import numpy as np
import scipy.special as sf
import scipy.linalg as la
import scipy.integrate as si
import mpmath as mp

mp.mp.dps=45
checks=[]
def check(name,passed,detail=None):
    row={"name":name,"passed":bool(passed)}
    if detail is not None: row['detail']=detail
    checks.append(row)
    if not passed: raise AssertionError(name)
def s(x): return mp.nstr(x,34)

def shells(R):
    return Counter(i*i+j*j+k*k for i in range(-R,R+1)
                   for j in range(-R,R+1) for k in range(-R,R+1)
                   if i or j or k)
R=14
counts=shells(R)
nsq=np.array(sorted(counts),float)
mult=np.array([counts[int(k)] for k in nsq],float)
r=np.sqrt(nsq)

def casimir(v,m=3.):
    aa=np.asarray(v,dtype=float)**(1/3)
    zz=np.expand_dims(aa,-1)*m*r
    val=-m*m/(4*math.pi**2)*aa**(-2)*np.sum(mult*sf.kv(2,zz)/nsq,axis=-1)
    return val

def casimir_prime(v,m=3.):
    aa=np.asarray(v,dtype=float)**(1/3)
    zz=np.expand_dims(aa,-1)*m*r
    val=m*m/(12*math.pi**2)*aa**(-5)*np.sum(mult*(4*sf.kv(2,zz)+zz*sf.kv(1,zz))/nsq,axis=-1)
    return val

def tail_bounds(v,m=3,R=14):
    aa=mp.root(v,3); zz=m*aa; J=R+1; qq=mp.exp(-zz)
    fac=mp.sqrt(mp.pi/(2*zz))*qq**J
    k2sum=26*mp.exp(2/(zz*J))*fac/(mp.sqrt(J)*(1-qq))
    jk1sum=26*mp.exp(1/(2*zz*J))*fac*(mp.sqrt(J)/(1-qq)+qq/(2*mp.sqrt(J)*(1-qq)**2))
    t0=m*m/(4*mp.pi**2*aa**2)*k2sum
    t1=m*m/(12*mp.pi**2*aa**5)*(4*k2sum+zz*jk1sum)
    return t0,t1

# Proper-time evaluation uses a product of one-dimensional Gaussian sums, not
# Bessel functions or the norm-shell aggregator. It is an independent finite-cube
# check of both the normalization and the Poisson-resummed expression.
smallR=3; aa=mp.mpf('1.25'); mass=mp.mpf('3')
def heat_integrand(logs):
    t=mp.exp(logs)
    one=1+2*sum(mp.exp(-aa*aa*j*j/(4*t)) for j in range(1,smallR+1))
    return mp.exp(-2*logs-mass*mass*t)*(one**3-1)/(32*mp.pi**2)
proper=-mp.quad(heat_integrand,[-12,-5,-2,0,2,5])
small_counts=shells(smallR)
bessel=-mass*mass/(4*mp.pi**2*aa*aa)*sum(c*mp.besselk(2,mass*aa*mp.sqrt(n))/n for n,c in sorted(small_counts.items()))
check('independent_heat_kernel_vs_bessel',abs(proper-bessel)<mp.mpf('1e-37'),{'difference':s(proper-bessel)})

# Integral representation checks the analytic Bessel upper bound used for the tail.
for nu in (1,2):
    for z in (mp.mpf('3'),mp.mpf('9'),mp.mpf('45')):
        upper=mp.exp(-z)*mp.sqrt(mp.pi/(2*z))*mp.exp(mp.mpf(nu*nu)/(2*z))
        check('bessel_tail_bound_'+str(nu)+'_'+str(z),mp.besselk(nu,z)<upper)
# The shell-count identity is exact and bounds all excluded lattice points.
for j in range(1,20):
    check('cube_shell_count_'+str(j),(2*j+1)**3-(2*j-1)**3==24*j*j+2)

threshold_rows=[]
for vv in (1.,1.5,2.,4.,8.):
    u=float(casimir(vv)); up=float(casimir_prime(vv))
    step=vv*1e-4
    fd=(-float(casimir(vv+2*step))+8*float(casimir(vv+step))-8*float(casimir(vv-step))+float(casimir(vv-2*step)))/(12*step)
    t0,t1=tail_bounds(mp.mpf(str(vv)))
    check('threshold_negative_and_increasing_'+str(vv),u<0 and up>0)
    check('derivative_independent_difference_'+str(vv),abs(up-fd)<2e-10*up)
    check('full_lattice_tail_small_'+str(vv),t0<mp.mpf('1e-19') and t1<mp.mpf('1e-18'))
    threshold_rows.append({'volume':vv,'density':u,'density_derivative':up,'density_tail_bound':s(t0),'derivative_tail_bound':s(t1)})
check('single_compact_axis_massless_normalization',abs(2*mp.zeta(4)/(2*mp.pi**2)-mp.pi**2/90)<mp.mpf('1e-42'))

# Positive-time unitary test on a deliberately finite interval; this is a
# numerical illustration separate from the exact half-line theorem.
alpha=.75; Bshift=17.; dt=.35; low=1.; high=4.; N=140
spacing=(high-low)/(N+1)
vgrid=low+spacing*np.arange(1,N+1)
H0=alpha/spacing**2*(np.diag(-2*np.ones(N))+np.diag(np.ones(N-1),1)+np.diag(np.ones(N-1),-1))
U=casimir(vgrid)
F=vgrid/(1+vgrid)
psi=np.sin(math.pi*(vgrid-low)/(high-low))*np.exp(.8j*vgrid)
psi=psi/la.norm(psi)
def evolve(H,psi,t):
    vals,vecs=la.eigh(H)
    return vecs@(np.exp(-1j*vals*t)*(vecs.conj().T@psi))
y0=evolve(H0,psi,dt)
yB=evolve(H0+Bshift*np.eye(N),psi,dt)
yC=evolve(H0+np.diag(U),psi,dt)
phase_res=float(la.norm(yB-np.exp(-1j*Bshift*dt)*y0))
norm_errors=[abs(float(np.vdot(y,y).real)-1) for y in (y0,yB,yC)]
trace_dist=float(math.sqrt(max(0.,1-abs(np.vdot(y0,yC))**2)))
F0=float(np.vdot(y0,F*y0).real); FC=float(np.vdot(yC,F*yC).real)
check('finite_unitary_norm',max(norm_errors)<2e-12)
check('finite_constant_threshold_is_phase',phase_res<2e-11)
check('finite_nonconstant_threshold_changes_state',trace_dist>1e-5)
check('finite_nonconstant_threshold_changes_observable',abs(FC-F0)>1e-7)

# A smooth compactly supported common initial state makes the continuum
# acceleration identity rigorous on the common differential core. The finite
# grid commutator is independently evaluated without any differentiation of U.
l=1.2; u=2.4
bump=lambda x: ((x-l)*(u-x))**5 if l<x<u else 0.
norm_int=si.quad(lambda x:bump(x)**2,l,u,epsabs=1e-14,epsrel=1e-12)[0]
response=si.quad(lambda x:2*alpha*bump(x)**2*float(casimir_prime(x))/(1+x)**2,l,u,epsabs=1e-15,epsrel=1e-10)[0]/norm_int
check('strict_positive_continuum_threshold_response',response>0.)
convergence=[]
for points in (100,200,400):
    hh=(high-low)/(points+1); xx=low+hh*np.arange(1,points+1)
    pp=np.array([bump(x) for x in xx]); pp=pp/la.norm(pp)
    uu=casimir(xx); ff=xx/(1+xx)
    discrete=2*alpha/hh**2*np.sum(pp[:-1]*pp[1:]*np.diff(uu)*np.diff(ff))
    convergence.append({'points':points,'exact_discrete_commutator':float(discrete),'continuum_error':float(abs(discrete-response))})
check('response_converges_to_continuum',convergence[-1]['continuum_error']<convergence[0]['continuum_error']/12)
check('response_finest_relative_error',convergence[-1]['continuum_error']/response<.002)

out={
 'status':'passed','check_count':len(checks),'checks':checks,
 'scope':'Exact static massive free-scalar Casimir density on R x cubic T^3; its homogeneous volume-time dynamics is the declared zero-derivative adiabatic truncation. Full time-dependent determinant, shape modes and inhomogeneous gravity are not included.',
 'lattice_cutoff_cube':R,'lattice_points':int(sum(counts.values())),
 'proper_time_independent_check':{'cube':smallR,'a':s(aa),'m':s(mass),'proper_time':s(proper),'bessel':s(bessel),'difference':s(proper-bessel)},
 'thresholds':threshold_rows,
 'finite_unitary_illustration':{'grid_points':N,'volume_interval':[low,high],'alpha':alpha,'T':dt,'B_shift':Bshift,'phase_residual':phase_res,'max_norm_error':max(norm_errors),'state_trace_distance':trace_dist,'observable_F':'v/(1+v)','expectation_without_threshold':F0,'expectation_with_threshold':FC,'expectation_change':FC-F0},
 'instantaneous_threshold_response':{'initial_packet':'normalized ((v-1.2)*(2.4-v))^5 on (1.2,2.4), zero elsewhere','F':'v/(1+v)','second_derivative_difference':response,'grid_convergence':convergence},
 'exact_response_theorem':'A scalar B shifts H by B*I and changes only the global phase at fixed initial state and domain. A nonconstant U(v) cannot give the same Heisenberg evolution for every observable and state. For smooth compact-support initial states, Delta d2<F>/dT2 = 2*alpha*<Fprime*Uprime>.',
 'novelty':'Casimir torus determinants and unimodular time are established. The exact combined threshold-response test is a scoped project construction; no historical novelty or full landmark claim.'
}
Path(__file__).with_name('casimir_threshold_results.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(out,indent=2,sort_keys=True))
