#!/usr/bin/env python3
"""Quantum-volume averaging turns fixed-geometry exponential decoupling into
an algebraic, still vanishing threshold for the specified Dirichlet packet.
Analytic coefficient/remainder proof is in CASIMIR_RESPONSE.md.
"""
from collections import Counter
from pathlib import Path
import json, math
import mpmath as mp
import numpy as np
import scipy.special as sf
import scipy.integrate as si
import sympy as sp
mp.mp.dps=55
checks=[]
def check(name,passed,detail=None):
    row={'name':name,'passed':bool(passed)}
    if detail is not None:row['detail']=detail
    checks.append(row)
    if not passed:raise AssertionError(name)
def s(x):return mp.nstr(x,44)

y=sp.symbols('y',positive=True)
I6=sp.integrate(y**6*sp.besselk(2,y),(y,0,sp.oo))
I12=sp.integrate(y**12*sp.besselk(2,y),(y,0,sp.oo))
check('exact_bessel_moment_6',sp.simplify(I6-sp.Rational(315,2)*sp.pi)==0)
check('exact_bessel_moment_12',sp.simplify(I12-sp.Rational(127702575,2)*sp.pi)==0)
check('exact_moment_ratio',sp.simplify(I12/I6-405405)==0)
R=20
counts=Counter(i*i+j*j+k*k for i in range(-R,R+1)
               for j in range(-R,R+1) for k in range(-R,R+1)
               if i or j or k)
Z9=sum(mp.mpf(c)/mp.mpf(q)**mp.mpf('4.5') for q,c in sorted(counts.items()))
Z15=sum(mp.mpf(c)/mp.mpf(q)**mp.mpf('7.5') for q,c in sorted(counts.items()))
Z9tail=mp.mpf(26)/(6*R**6);Z15tail=mp.mpf(26)/(12*R**12)
check('zeta_tail_resolution',Z9tail<mp.mpf('7e-8') and Z15tail<mp.mpf('6e-16'))
b=mp.mpf('.7')
fac=945*b**mp.mpf('1.5')/(2*mp.pi**mp.mpf('1.5'))
lead_low=fac*Z9; lead_high=fac*(Z9+Z9tail)
next_high=fac*405405*b*(Z15+Z15tail)
# The finite cube integrated directly below is independent of the gamma moments.
qs=np.array(sorted(counts),float);rs=np.sqrt(qs)
cs=np.array([counts[int(q)] for q in qs],float)

def scaled_integral(m):
    def ff(t):
        if t==0:return 0.
        ss=np.sum(cs*sf.kv(2,t*rs)/qs)
        return t**6*np.exp(-float(b)*t**6/m**6)*ss
    cuts=[0.,.1,.4,1.,2.,4.,8.,16.,32.]
    val=0.;err=0.
    for lo,hi in zip(cuts[:-1],cuts[1:]):
        vv,ee=si.quad(ff,lo,hi,epsabs=1e-10,epsrel=3e-12,limit=100)
        val+=vv;err+=ee
    vv,ee=si.quad(ff,32.,np.inf,epsabs=1e-12,epsrel=1e-11,limit=100)
    val+=vv;err+=ee
    C2=4*float(b)**1.5/math.sqrt(math.pi)
    pref=3*C2/(4*math.pi**2)
    return pref*val,pref*err

rows=[]
for m in (20.,40.,80.):
    scaled,quaderr=scaled_integral(m)
    lower=lead_low-next_high/mp.mpf(str(m))**6
    upper=lead_high
    # The full missing-lattice correction to the scaled quantity is nonnegative
    # and bounded by fac*Z9tail. Numerical quadrature error here is an estimate,
    # not a directed-rounding certificate. Assertions use wide margins.
    check('scaled_direct_integral_in_analytic_enclosure_'+str(m),float(lower)<scaled<float(upper))
    check('quadrature_estimate_small_'+str(m),quaderr<2e-6)
    rows.append({'mass':m,'m5_times_negative_mean_density':scaled,'mean_density_finite_cube':-scaled/m**5,'quadrature_error_estimate_scaled':quaderr,'missing_lattice_upper_scaled':s(fac*Z9tail),'analytic_scaled_lower':s(lower),'analytic_scaled_upper':s(upper)})
check('approach_to_m_minus5_limit',rows[-1]['m5_times_negative_mean_density']>rows[0]['m5_times_negative_mean_density'])
check('large_mass_limit_resolved',abs(rows[-1]['m5_times_negative_mean_density']-float(lead_low))/float(lead_low)<2e-6)
# General density-tail theorem coefficient. The analytic proof handles the
# domination and large-volume split; these are exact coefficient regressions.
ss=sp.symbols('s',positive=True)
cc,bb=sp.symbols('c b',positive=True)
general=3*cc*2**(3*ss-1)/(4*sp.pi**2)*sp.gamma((3*ss+3)/2)*sp.gamma((3*ss-1)/2)
check('general_coefficient_gaussian_regression',sp.simplify(general.subs({ss:2,cc:4*bb**sp.Rational(3,2)/sp.sqrt(sp.pi)})-945*bb**sp.Rational(3,2)/(2*sp.pi**sp.Rational(3,2)))==0)
for exponent in (1,3):
    actual=sp.integrate(y**(3*exponent)*sp.besselk(2,y),(y,0,sp.oo))
    expected=2**(3*exponent-1)*sp.gamma(sp.Rational(3*exponent+3,2))*sp.gamma(sp.Rational(3*exponent-1,2))
    check('general_moment_regression_'+str(exponent),sp.simplify(actual-expected)==0)
# General endpoint exponent: v=y^3/m^3, dv=3y^2/m^3 dy,
# probability ~|c|^2 v^(2p), static density ~m^4 F(y).
p=sp.symbols('p',real=True)
check('general_boundary_exponent',sp.simplify(4-3-6*p-(1-6*p))==0)

out={
 'status':'passed','check_count':len(checks),'checks':checks,
 'scope':'Expectation of the exact static free-scalar cubic-torus Casimir density in a specified Dirichlet geometry packet. This quantifies threshold decoupling within the zero-derivative volume-time model; it does not calculate the full dynamical determinant.',
 'packet':'psi_b(v)=2*b^(3/4)/pi^(1/4) * v * exp(-b*v^2/2)',
 'b':s(b),'cube_cutoff':R,
 'zeta9_partial':s(Z9),'zeta9_tail_upper':s(Z9tail),'zeta15_partial':s(Z15),'zeta15_tail_upper':s(Z15tail),
 'exact_result':{
  'asymptotic':'-<U_m> ~ C_b / m^5',
  'C_b':'945*b^(3/2)/(2*pi^(3/2))*sum_{n in Z^3 except 0}|n|^-9',
  'C_b_lower':s(lead_low),'C_b_upper':s(lead_high),
  'global_upper':'-<U_m> <= C_b/m^5',
  'lower':'-<U_m> >= C_b/m^5 - [945*b^(3/2)/(2*pi^(3/2))*405405*b*sum |n|^-15]/m^11',
  'general_density_theorem':'For fixed normalized p(v)~c*v^s near zero, c>0,s>1/3: -<U_m> ~ [3*c*2^(3*s-1)/(4*pi^2)] Gamma((3*s+3)/2) Gamma((3*s-1)/2) Z_(3*s+3) m^(1-3*s). If s<=1/3 with the same positive endpoint coefficient, <|U_m|> diverges.',
  'Dirichlet_packet_decouples':True,
  'uniform_exponential_decoupling_over_quantum_volumes':False
 },
 'direct_integrals':rows,
 'numerics':'Bessel quadrature uses float64 SciPy; reported quadrature errors are estimates. Gamma identities and remainder inequalities are exact analytical derivations. Positive Epstein tails have explicit analytic bounds; decimal evaluations are not interval arithmetic.'
}
Path(__file__).with_name('quantum_decoupling_results.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(out,indent=2,sort_keys=True))
