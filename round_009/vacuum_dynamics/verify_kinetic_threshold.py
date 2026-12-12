#!/usr/bin/env python3
"""Finite cubic-torus two-derivative scalar determinant coefficient.
Static infinite-volume potential and local kinetic renormalization are matched
separately. This verifies the finite topology term, not a full real-time in-in
stress tensor or all derivative orders.
"""
from pathlib import Path
from collections import Counter
import json, math
import sympy as sp
import mpmath as mp
import numpy as np
import scipy.special as sf
import scipy.integrate as si
mp.mp.dps=50
checks=[]
def check(name,passed,detail=None):
    row={'name':name,'passed':bool(passed)}
    if detail is not None:row['detail']=detail
    checks.append(row)
    if not passed:raise AssertionError(name)
def ss(x):return mp.nstr(x,42)

x,s,c=sp.symbols('x s c',positive=True,real=True)
J=lambda power:sp.integrate(x**power*(2*sp.besselk(1,x)/x+2*sp.besselk(0,x)+x*sp.besselk(1,x)/6),(x,0,sp.oo))
J8=J(8);J14=J(14)
check('kinetic_Bessel_moment_8',sp.simplify(J8-sp.Rational(83475,4)*sp.pi)==0)
# General exact coefficient, with s>0 for integrability.
Jgeneral=2**(3*s-1)*(3*s*s+16*s+9)*sp.gamma((3*s+3)/2)*sp.gamma((3*s+1)/2)
JfromMellin=2**(3*s+1)*sp.gamma((3*s+3)/2)*sp.gamma((3*s+1)/2)+2**(3*s+2)*sp.gamma((3*s+3)/2)**2+2**(3*s+2)*sp.gamma((3*s+5)/2)*sp.gamma((3*s+3)/2)/6
check('general_moment_from_three_Mellin_integrals',sp.simplify(sp.expand_func(JfromMellin-Jgeneral))==0)
check('general_moment_gaussian_regression',sp.simplify(Jgeneral.subs(s,2)-J8)==0)
check('general_moment_remainder_regression',sp.simplify(Jgeneral.subs(s,4)-J14)==0)
Astatic=3*c/(4*sp.pi**2)*2**(3*s-1)*sp.gamma((3*s+3)/2)*sp.gamma((3*s-1)/2)
Akin=c/(48*sp.pi**2)*Jgeneral
ratio=(3*s-1)*(3*s*s+16*s+9)/72
check('exact_static_to_kinetic_ratio',sp.simplify(sp.expand_func(Akin/Astatic)-ratio)==0)
check('Gaussian_ratio_265_over_72',sp.simplify(ratio.subs(s,2)-sp.Rational(265,72))==0)
# A coefficient expectation is not the quadratic form of an ordered kinetic
# operator. For psi_2=N v^2 exp(-b v^2/2), |psi_2'|^2~4N^2 v^2.
bb=sp.symbols('b',positive=True,real=True)
N2sq=8*bb**sp.Rational(5,2)/(3*sp.sqrt(sp.pi))
ordered_leading=sp.simplify((Akin.subs({s:2,c:4*N2sq})))
check('quadratic_packet_ordered_kinetic_form_coefficient',sp.simplify(ordered_leading-9275*bb**sp.Rational(5,2)/(2*sp.pi**sp.Rational(3,2)))==0)
static_repaired=sp.simplify(Astatic.subs({s:4,c:N2sq}))
check('quadratic_packet_static_coefficient',sp.simplify(static_repaired-127702575*bb**sp.Rational(5,2)/sp.pi**sp.Rational(3,2))==0)
# Small-y winding Riemann integral implies DeltaC ~1/(16 m v).
radial=4*sp.pi*J(2)
check('small_volume_Riemann_coefficient',sp.simplify(radial-9*sp.pi**2)==0)


def shell_counts(R):
    return Counter(i*i+j*j+k*k for i in range(-R,R+1) for j in range(-R,R+1) for k in range(-R,R+1) if i or j or k)
R=20;counts=shell_counts(R)
nsq=np.array(sorted(counts),float);r=np.sqrt(nsq);mult=np.array([counts[int(k)] for k in nsq],float)

def Kfinite(v,m):
    a=float(v)**(1/3);z=m*a*r
    return m*m/(144*math.pi**2)*float(np.sum(mult*(2*sf.kv(1,z)/z+2*sf.kv(0,z)+z*sf.kv(1,z)/6)))

# Independent heat-kernel calculation of the same finite cube.
Rsmall=3;ma=mp.mpf('3');aa=mp.mpf('1.25')
def int_log(z):
    t=mp.exp(z)
    th=1+2*sum(mp.exp(-aa*aa*j*j/(4*t)) for j in range(1,Rsmall+1))
    return mp.exp(-ma*ma*t)*(th**3-1)/(288*mp.pi**2)*(1/t+2*ma*ma+ma**4*t/3)
heat=mp.quad(int_log,[-12,-5,-2,0,2,5])
small=shell_counts(Rsmall)
bess=sum(mp.mpf(co)*(2*ma/(aa*mp.sqrt(n))*mp.besselk(1,ma*aa*mp.sqrt(n))+2*ma*ma*mp.besselk(0,ma*aa*mp.sqrt(n))+ma**3*aa*mp.sqrt(n)*mp.besselk(1,ma*aa*mp.sqrt(n))/6) for n,co in sorted(small.items()))/(144*mp.pi**2)
check('independent_kinetic_heat_kernel',abs(heat-bess)<mp.mpf('1e-42'))

# Explicit positive lattice tail. Shell j has <=26j^2 terms. K_nu(zj) is
# bounded by exp(-zj)*sqrt(pi/(2zj))*exp(nu^2/(2zj)). Polynomials are bounded
# by j^3 and summed exactly with a geometric tail.
def tail(v,m,R=20):
    a=mp.root(v,3);z=m*a;J=R+1;q=mp.exp(-z)
    # j^(1/2),j^(3/2),j^(5/2) <= j^3 / J^(5/2), J^(3/2), J^(1/2).
    # For |n| between j and sqrt(3)j, x K1(x) decreases, so its shell maximum
    # is z*j*K1(z*j). The other two terms also decrease.
    geom=q**J*(J**3/(1-q)+3*J**2*q/(1-q)**2+3*J*q*(1+q)/(1-q)**3+q*(1+4*q+q*q)/(1-q)**4)
    pref=26*m*m/(144*mp.pi**2)*mp.sqrt(mp.pi/(2*z))*geom
    return pref*(2*mp.exp(1/(2*z*J))/(z*J**mp.mpf('2.5'))+2/J**mp.mpf('1.5')+z*mp.exp(1/(2*z*J))/(6*mp.sqrt(J)))
fixed=[]
for vol in (1.,2.,4.,8.):
    val=Kfinite(vol,3.);bound=tail(mp.mpf(str(vol)),mp.mpf('3'))
    check('positive_finite_kinetic_'+str(vol),val>0.)
    check('kinetic_lattice_tail_small_'+str(vol),bound<mp.mpf('1e-25'))
    fixed.append({'volume':vol,'mass':3.,'finite_kinetic_coefficient':val,'lattice_tail_upper':ss(bound)})
check('kinetic_decreases_with_volume',all(fixed[i+1]['finite_kinetic_coefficient']<fixed[i]['finite_kinetic_coefficient'] for i in range(len(fixed)-1)))

Z9=sum(mp.mpf(co)/mp.mpf(n)**mp.mpf('4.5') for n,co in sorted(counts.items()))
Z15=sum(mp.mpf(co)/mp.mpf(n)**mp.mpf('7.5') for n,co in sorted(counts.items()))
tail9=mp.mpf(26)/(6*R**6);tail15=mp.mpf(26)/(12*R**12)
b=mp.mpf('.7');prob=4*b**mp.mpf('1.5')/mp.sqrt(mp.pi)
moment8=mp.mpf(83475)*mp.pi/4
moment14=mp.mpf(str(sp.simplify(J14/sp.pi)))*mp.pi
fac=prob/(48*mp.pi**2)
Dlo=fac*moment8*Z9;Dhi=fac*moment8*(Z9+tail9)
Ehi=fac*b*moment14*(Z15+tail15)
staticlo=945*b**mp.mpf('1.5')/(2*mp.pi**mp.mpf('1.5'))*Z9
check('numerical_leading_ratio',abs(Dlo/staticlo-mp.mpf(265)/72)<mp.mpf('1e-45'))


def avg_scaled(m):
    def ff(y):
        if y==0:return 0.
        z=y*r
        kernel=np.sum(mult*(2*sf.kv(1,z)/z+2*sf.kv(0,z)+z*sf.kv(1,z)/6))
        return y**8*np.exp(-float(b)*y**6/m**6)*kernel
    cuts=[0.,.1,.4,1.,2.,4.,8.,16.,32.]
    val=0.;err=0.
    for lo,hi in zip(cuts[:-1],cuts[1:]):
        vv,ee=si.quad(ff,lo,hi,epsabs=1e-8,epsrel=5e-12,limit=100);val+=vv;err+=ee
    vv,ee=si.quad(ff,32.,np.inf,epsabs=1e-9,epsrel=1e-11);val+=vv;err+=ee
    return float(fac)*val,float(fac)*err
rows=[]
for mass in (20.,40.,80.):
    val,err=avg_scaled(mass)
    lower=Dlo-Ehi/mp.mpf(str(mass))**6
    check('mean_kinetic_exact_enclosure_'+str(mass),float(lower)<val<float(Dhi))
    check('mean_kinetic_quadrature_estimate_'+str(mass),err<1e-5)
    rows.append({'mass':mass,'m7_times_mean_finite_kinetic':val,'mean_finite_kinetic_finite_cube':val/mass**7,'analytic_scaled_lower':ss(lower),'analytic_scaled_upper':ss(Dhi),'quadrature_error_estimate_scaled':err,'missing_lattice_upper_scaled':ss(fac*moment8*tail9)})
check('mean_kinetic_asymptotic_approach',rows[-1]['m7_times_mean_finite_kinetic']>rows[0]['m7_times_mean_finite_kinetic'])

out={'status':'passed','check_count':len(checks),'checks':checks,'finite_coefficients':fixed,
 'independent_proper_time_check':{'cube':Rsmall,'m':ss(ma),'a':ss(aa),'heat_kernel':ss(heat),'bessel':ss(bess),'difference':ss(heat-bess)},
 'Gaussian_state':{'b':ss(b),'leading_m_minus7_lower':ss(Dlo),'leading_m_minus7_upper':ss(Dhi),'exact_static_ratio':'265/72','direct_scaled_integrals':rows},
 'quantum_form_diagnostic':{'definition':'Positive form int DeltaC(v) |psi_prime(v)|^2 dv; a diagnostic for p_v DeltaC p_v, not an asserted fully derived quantum effective Hamiltonian.','linear_packet':'Diverges logarithmically because |psi_prime(0)|^2>0 and DeltaC~1/(16mv).','quadratic_packet_asymptotic':'[9275 b^(5/2)/(2 pi^(3/2))] Z_9 m^(-7)','quadratic_packet_static_asymptotic':'-<U>~[127702575 b^(5/2)/pi^(3/2)] Z_15 m^(-11)','consequence':'The m^(-2) ratio of coefficient averages cannot be transferred to quantum kinetic forms.'},
 'formulas':{'DeltaC':'1/(144*pi^2) sum_{n!=0}[2m/r K1(mr)+2m^2 K0(mr)+(m^3 r/6)K1(mr)], r=v^(1/3)|n|','mode_C':'v*(d_v log(v omega))^2/(16 omega)','general_density_asymptotic':'For fixed p(v)~c v^s, s>0: <DeltaC> ~ [c 2^(3s-1)(3s^2+16s+9)/(48pi^2)] Gamma((3s+3)/2)Gamma((3s+1)/2) Z_(3s+3) m^(-1-3s).','ratio_to_static_for_s_gt_1_over_3':'<DeltaC>/(-<U>) ~ (3s-1)(3s^2+16s+9)/(72m^2)','small_volume':'DeltaC ~1/(16 m v) for fixed m>0 and v->0'},
 'scope':'First local two-derivative term of the adiabatic vacuum phase on prescribed isotropic histories, after matching the infinite-volume local kinetic term. Boundary phases/initial-state transients and nonlocal particle-production effects are separate. State averages concern coefficient functions; they are not full quantum velocity/operator averages.',
 'numerics':'Analytic positive kernel/tail and moment proofs are exact. Decimal quadratures have reported estimates, not directed-rounding interval certification.',
 'not_claimed':['All derivative orders controlled near v=0','Full in-in stress tensor','Full continuum quantum gravitational state selection','Observed cosmological constant derived']}
Path(__file__).with_name('kinetic_threshold_results.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(out,indent=2,sort_keys=True))
