#!/usr/bin/env python3
"""Reproduce PC-109 exploratory checks; these are not a Physics Commons checker.

No numerical check here certifies a complete cosmological-constant solution.
Dependencies: numpy, scipy, sympy, mpmath (versions recorded in results).
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import numpy as np
import scipy
import sympy as sp
from scipy.optimize import linprog


OUT = Path(__file__).with_name("results.json")
mp.mp.dps = 65


def dec(x):
    return mp.nstr(x, 45)


def C(x, theta):
    """Flat-space finite winding potential, without -3/(4 pi^2 L^4)."""
    z = mp.exp(-x + 1j * theta)
    return mp.re(mp.polylog(5, z) + x * mp.polylog(4, z) + x * x / 3 * mp.polylog(3, z))


def Cprime(x, theta):
    z = mp.exp(-x + 1j * theta)
    return -x / 3 * mp.re(mp.polylog(3, z) + x * mp.polylog(2, z))


def S(x, theta):
    """Gravitating combination U-L U', with the same prefactor removed."""
    return 5 * C(x, theta) - x * Cprime(x, theta)


def spectral_checks():
    rng = np.random.default_rng(20261211)
    n = 10000
    largest_jensen_violation = 0.0
    largest_variance_residual = 0.0
    min_margin = float("inf")
    for _ in range(n):
        masses2 = np.exp(rng.uniform(-15, 15, 11))
        w = rng.dirichlet(np.ones(11))
        a = float(np.exp(rng.uniform(-8, 8)))
        ratio = float(np.exp(rng.uniform(0.01, 12)))
        u = a / (a + masses2)
        fa = float(w @ u)
        fb = float(w @ (ratio * a / (ratio * a + masses2)))
        rhs = ratio * fa / (1 + (ratio - 1) * fa)
        margin = rhs - fb
        min_margin = min(min_margin, margin)
        largest_jensen_violation = max(largest_jensen_violation, -margin)
        xfp = float(w @ (u * (1 - u)))
        var = float(w @ ((u - fa) ** 2))
        largest_variance_residual = max(largest_variance_residual, abs(xfp - (fa * (1-fa) - var)))
    # Independent discretized optimization over all weights on a fixed mass grid.
    a, b, eps = 1.0, 100.0, 0.01
    t = np.unique(np.r_[np.logspace(-8, 10, 5000), a * (1-eps)/eps])
    f_a, f_b = a / (a+t), b / (b+t)
    lp = linprog(-f_b, A_ub=f_a[None, :], b_ub=[eps], A_eq=np.ones((1, len(t))), b_eq=[1], bounds=(0, None), method="highs")
    assert lp.success, lp.message
    exact = b/a*eps/(1+(b/a-1)*eps)
    assert largest_jensen_violation < 2e-14
    assert largest_variance_residual < 2e-14
    assert abs(-lp.fun-exact) < 1e-8
    examples = []
    for epsilon, delta in [(mp.mpf('1e-6'), mp.mpf('.01')), (mp.mpf('1e-55'), mp.mpf('.01'))]:
        r = (1-epsilon)*(1-delta)/(epsilon*delta)
        examples.append({"epsilon": dec(epsilon), "delta": dec(delta), "required_squared_momentum_ratio": dec(r), "required_momentum_ratio": dec(mp.sqrt(r)), "status": "illustrative inputs, not an observational cosmology bound"})
    return {"random_mixtures": n, "max_jensen_violation": largest_jensen_violation, "minimum_jensen_margin": min_margin, "max_variance_identity_residual": largest_variance_residual, "linear_program": {"a": a, "b": b, "epsilon": eps, "max_F_b": float(-lp.fun), "sharp_analytic_bound": exact}, "examples": examples}


def twist_checks():
    theta = mp.findroot(lambda th: C(mp.mpf(0), th), (mp.mpf('1.5'), mp.mpf('1.6')))
    li3 = mp.re(mp.polylog(3, mp.exp(1j*theta)))
    second_potential = -li3/6
    second_source = -li3/2
    rows=[]
    for xstr in ['0', '.0001', '.01', '.1', '1', '10']:
        x=mp.mpf(xstr)
        rows.append({"x_mL": xstr, "C": dec(C(x,theta)), "S": dec(S(x,theta)), "S_div_x_squared": dec(S(x,theta)/x**2) if x else None})
    assert abs(C(mp.mpf(0),theta)) < mp.mpf('1e-60')
    assert second_source > 0
    assert abs(S(mp.mpf('1e-4'),theta)/mp.mpf('1e-8') - second_source) < mp.mpf('1e-8')
    split=[]
    for xstr in ['.001','.01','.1','1']:
        x=mp.mpf(xstr)
        ratio=(S(mp.mpf(0),mp.mpf(0))-S(x,mp.mpf(0)))/S(mp.mpf(0),mp.mpf(0))
        split.append({"mass_split_mL":xstr,"fraction_of_uncancelled_massless_source":dec(ratio)})
    # Exact rational upper bounds for zeta(3), zeta(5), via the integral test.
    upper3=sum(Fraction(1,n**3) for n in range(1,21))+Fraction(1,2*20**2)
    upper5=sum(Fraction(1,n**5) for n in range(1,11))+Fraction(1,4*10**4)
    assert upper3 < Fraction(1203,1000)
    assert upper5 < Fraction(1037,1000)
    # If Re Li5(e^(i theta))=0, |cos theta|<0.037. Hence Re Li3
    # <= 0.037 + 0.037^2/4 + 1.203 - 1.25 < 0.
    li3_upper=Fraction(37,1000)+Fraction(37,1000)**2/4+Fraction(1203,1000)-Fraction(5,4)
    assert li3_upper == -Fraction(38631,4000000)
    return {"theta_root_radians":dec(theta),"twist_alpha":dec(theta/(2*mp.pi)),"Re_Li3_at_root":dec(li3),"potential_small_mass_coefficient":dec(second_potential),"source_small_mass_coefficient":dec(second_source),"mass_threshold_rows":rows,"paired_periodic_mass_splitting":split,"exact_rational_certificate":{"zeta3_upper":str(upper3),"zeta5_upper":str(upper5),"Li3_upper_at_any_massless_zero":str(li3_upper)}}


def clock_checks():
    rows=[]
    for n in [2,3,7,16]:
        for xstr in ['0','.1','1']:
            x=mp.mpf(xstr)
            lhs=sum(C(x,2*mp.pi*j/n) for j in range(n))
            rhs=C(n*x,0)/n**4
            residual=abs(lhs-rhs)
            assert residual < mp.mpf('1e-60')
            rows.append({"N":n,"x":xstr,"sum_twists":dec(lhs),"unfolded_circle":dec(rhs),"abs_residual":dec(residual)})
    return rows


def symbolic_checks():
    x=sp.symbols('x', real=True)
    g=sp.exp(-x)*(1+x+x**2/3)
    s=sp.simplify(5*g-x*sp.diff(g,x))
    assert sp.simplify(s-sp.exp(-x)*(5+5*x+2*x**2+x**3/3))==0
    # Reconstruct the equations in arXiv:2604.08659 rather than treating
    # the eliminated Q^2 variable as free of its real-domain restriction.
    q2,k,v,a,R=sp.symbols('q2 k v a R', real=True)
    metric_trace=sp.Eq(R,2*q2+4*k*v)
    constraint=R/2+(sp.Rational(1,2)-a)*q2-k*v
    q2_sol=sp.solve(constraint.subs(R,metric_trace.rhs),q2)[0]
    assert sp.simplify(q2_sol.subs(a,1)+2*k*v)==0
    return {"winding_source_polynomial":str(s),"small_x_potential_kernel":str(sp.series(g,x,0,6)),"lapse_Q_squared":str(q2_sol),"a_1_Q_squared":str(q2_sol.subs(a,1)),"Q_domain_observation":"For real flux and positive kappa^2, pure vacuum cancellation requires V <= 0. The August follow-up explicitly acknowledges this; it is not a new criticism."}


def speculative_scale():
    M4=mp.mpf('2.435e18')
    rho=mp.mpf('1e-47')
    E=(rho*M4**2)**(mp.mpf(1)/6)
    return {"status":"dimensional candidate only: coefficient assumed one, not calculated", "M4_reduced_GeV":dec(M4),"rho_GeV4":dec(rho),"one_over_L_GeV":dec(E),"M5_GeV_using_M4_squared_equals_M5_cubed_L":dec((M4**2*E)**(mp.mpf(1)/3)),"balanced_free_dof":{"graviton_bosonic":5,"vector_bosonic":3,"two_Dirac_fermions":8},"missing":["nonlinear constraint and ghost analysis","symmetry protection of spectrum and speeds","two-loop coefficient and sign including all sectors","radion stabilization","observational cosmology","UV completion or controlled gravitational EFT matching"]}


def radion_test():
    # Conditional standard-radion completion at fixed M5, Einstein frame:
    # V_E/(B*L_ref^2*m^6)=a*x^-9-C(x,0)*x^-6, x=m L,
    # a=A*m^3/B. U_J=A/L^7-B*C(mL,0)/L^4 and V_E=(L_ref/L)^2 U_J.
    # A>0 is a putative two-loop gravitational coefficient, B>0 is a
    # one-real-scalar one-loop coefficient. This is not the complete
    # projectable-lapse theory and is only a falsification test of this repair.
    def cpp(x):
        z=mp.exp(-x)
        return mp.re((-mp.polylog(3,z)-x*mp.polylog(2,z)+x*x*mp.polylog(1,z))/3)
    def H(x):
        return x**3*(6*C(x,0)-x*Cprime(x,0))/9
    def Hp(x):
        return x*x*(18*C(x,0)+2*x*Cprime(x,0)-x*x*cpp(x))/9
    xzero=mp.findroot(lambda x:3*C(x,0)+x*Cprime(x,0),(mp.mpf(4),mp.mpf(6)))
    xpeak=mp.findroot(Hp,(mp.mpf(5),mp.mpf(8)))
    acrit=H(xzero)
    amax=H(xpeak)
    # Local minimum at x=1, deep within the branch (a is still not an
    # extremely small gravitational EFT amplitude); calculate its sign.
    x=mp.mpf(1)
    astar=H(x)
    val=astar/x**9-C(x,0)/x**6
    assert val<0 and Hp(x)>0
    # An explicitly positive minimum requires an order-one amplitude.
    xm=(xzero+xpeak)/2
    a_positive=H(xm)
    v_positive=a_positive/xm**9-C(xm,0)/xm**6
    assert v_positive>0 and Hp(xm)>0
    return {"scope":"standard dynamical-radion completion only, not a proof about all projectable-lapse completions", "Einstein_frame_potential":"B*L_ref^2*m^6*(a/x^9-C(x,0)/x^6), a=A*m^3/B, x=m*L", "zero_energy_stationary_x":dec(xzero),"a_at_zero_energy_stationary_point":dec(acrit),"peak_stationarity_function_x":dec(xpeak),"maximum_a_for_two_stationary_points":dec(amax),"positive_minimum_example":{"x":dec(xm),"a":dec(a_positive),"reduced_V":dec(v_positive)},"x_1_stable_minimum":{"a":dec(astar),"reduced_V":dec(val)},"interpretation":"Controlled gravitational a~(m/M5)^3 is parametrically small. Its small-x minimum is negative. The positive-minimum example needs an unsuppressed relative amplitude, or suppression of the one-loop coefficient by another mechanism. This one-threshold repair does not give a controlled positive vacuum."}


def two_threshold_radion_test():
    # Constructive continuation after the one-threshold obstruction.
    # A positive 2-loop power term and two computable one-loop massive towers.
    # No claim is made that the assumed gravitational coefficient/sign or the
    # extra lapse/constraint fields yield this complete effective action.
    a=mp.mpf('1e-40')
    def g(x,r):
        return 2*C(r*x,0)-C(x,0)
    def gp(x,r):
        return 2*r*Cprime(r*x,0)-Cprime(x,0)
    def reduced(x,r):
        return a/x**9+g(x,r)/x**6
    def zero_energy(x,r):
        return 1+x**3/a*g(x,r)
    def stationarity(x,r):
        return -9+x**3/a*(-6*g(x,r)+x*gp(x,r))
    xzero,rzero=mp.findroot((zero_energy,stationarity),(mp.mpf(110),mp.mpf('1.0065')),maxsteps=35)
    xsaddle,rsaddle=mp.findroot((stationarity,lambda x,r:mp.diff(lambda z:stationarity(z,r),x)),(mp.mpf(113),mp.mpf('1.0063')),maxsteps=35)
    r=rzero-mp.mpf('1e-5')
    xmin=mp.findroot(lambda x:stationarity(x,r),(xzero-mp.mpf('.1'),xzero+mp.mpf('.1')),maxsteps=35)
    value=reduced(xmin,r)
    second=mp.diff(lambda x:reduced(x,r),xmin,2)
    assert value>0 and second>0
    assert abs(stationarity(xmin,r))<mp.mpf('1e-50')
    # Nearby explicit perturbations test persistence, not uniqueness of branch.
    nearby=[]
    for dr in ['-1e-6','1e-6']:
        rr=r+mp.mpf(dr)
        xx=mp.findroot(lambda x:stationarity(x,rr),(xmin-mp.mpf('.1'),xmin+mp.mpf('.1')))
        vv=reduced(xx,rr)
        ss=mp.diff(lambda x:reduced(x,rr),xx,2)
        assert vv>0 and ss>0
        nearby.append({'delta_r':dr,'x':dec(xx),'reduced_V':dec(vv),'second_derivative':dec(ss)})
    return {'status':'constructive positive minimum of a conditional one-modulus EFT potential, not a complete PC-109 model','a':dec(a),'Jordan_frame_potential':'A/L^7+B/L^4*[2 C(r m L,0)-C(m L,0)]','Einstein_frame_normalization':'V_E/(B*L_ref^2*m^6)=a/x^9+[2 C(r*x,0)-C(x,0)]/x^6; a=A*m^3/B','positive_minimum':{'r':dec(r),'x_mL':dec(xmin),'reduced_V':dec(value),'second_derivative':dec(second),'fraction_of_positive_power_term':dec(value/(a/xmin**9))},'zero_energy_stationary_endpoint':{'r':dec(rzero),'x':dec(xzero)},'saddle_endpoint':{'r':dec(rsaddle),'x':dec(xsaddle)},'nearby_positive_minima':nearby,'remaining_failure_modes':['gravitational 2-loop coefficient and its sign are assumed, not calculated','full nonlinear projectable-lapse/constraint spectrum is not established','mass protection, all-sector loop corrections and heavy-threshold matching unproved','no cosmological evolution or observational fit','the displayed small a is a theoretical input, not a measured value'],'novelty':'competing exponential potentials and loop-suppressed vacuum energy have prior art; combination with the 2026 lapse proposal requires a separate novelty review'}


def main():
    result={"problem":"PC-109", "claim":"Exploratory mathematical checks only; no full solution and no confirmed novelty", "versions":{"numpy":np.__version__,"scipy":scipy.__version__,"sympy":sp.__version__}, "spectral_filter":spectral_checks(), "twist_threshold":twist_checks(), "clock_identity":clock_checks(), "symbolic":symbolic_checks(), "positive_candidate":speculative_scale(), "radion_repair":radion_test(), 'two_threshold_radion':two_threshold_radion_test()}
    result['versions']['mpmath']=mp.__version__
    OUT.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
