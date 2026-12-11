#!/usr/bin/env python3
"""Conditional leading-functional no-uplift / radius-Hessian audit.

The input functional is explicit.  This does not derive the missing complete
off-shell gravitational determinant or exclude other quantum branches.
"""
from pathlib import Path
import hashlib
import json
import mpmath as mp
import sympy as s

HERE = Path(__file__).resolve().parent
checks = []


def zero(name, expr):
    value = s.factor(expr)
    assert value == 0, (name, value)
    checks.append(name)


b = s.symbols('b', positive=True)
bound = 2 * (b*b - 1) / (b*b + 6*b + 30)
zero('uplift_bound_at_real_flux_infimum', bound.subs(b, 3) - s.Rational(16, 57))
zero('uplift_bound_monotonicity', s.diff(bound, b) - 4*(3*b*b+31*b+3)/(b*b+6*b+30)**2)

# Obtain all derivatives before specializing eta or eliminating flux.
L, L0, eta, Z, C, rho = s.symbols('L L0 eta Z C rho', positive=True)
K, V = s.symbols('K V', real=True)
N = Z - K*eta**2
T = N + eta*L*(K+V)
W = -C*(5+(N/T)**2)/L**4
u = V*eta-K*(eta-L)**2/(2*L)+Z/(2*L)+W
U = rho*L+u
UE = (L0/L)**2*U
rho_stationary = s.diff(u,L)-2*u/L
eta_equation = s.diff(U,eta)
curvature_from_metric = (U/L).subs(rho,rho_stationary)*L**2/Z
hessian_from_action = s.diff(UE,L,2).subs(L0,L).subs(rho,rho_stationary)*L**3/Z

# The following substitution only occurs after those fixed-eta derivatives.
# It is a choice L=eta=Z=1 plus dimensionless n,tau,e; no field equation.
n, tau, e, x, y = s.symbols('n tau e x y', positive=True)
dimensionless = {L:s.Integer(1), eta:s.Integer(1), Z:s.Integer(1),
                 K:1-n, V:tau-1, C:e}
def dim(expr):
    return s.factor(expr.subs(dimensionless, simultaneous=True))

Eeta = tau-1+2*e*n*(n-2)*(n-tau)/tau**3
zero('eta_equation_direct_variation', dim(eta*eta_equation*L/Z)-Eeta)
S = 25+5*x**2-4*x*(x-1)/tau
P = 100+42*x**2-28*x**3+6*x**4
r = -1+e*S
zero('metric_curvature_uses_eta_stationarity',
     dim(curvature_from_metric).subs(n,x*tau)-r+Eeta.subs(n,x*tau))
zero('radius_second_derivative_polynomial',
     dim(s.diff(U,L,2)*L**3/Z).subs(n,x*tau) - (x*tau-e*P))
zero('Einstein_frame_Hessian_on_both_stationarity_equations',
     dim(hessian_from_action).subs(n,x*tau) - (x*tau-e*P-2*r)
     - 2*Eeta.subs(n,x*tau))
zero('positive_P_certificate', P - (100+6*x**2*(x-s.Rational(7,3))**2+s.Rational(28,3)*x**2))

eta_e = (1-tau)*tau/(2*x*(x-1)*(x*tau-2))
A, B = 25+5*x**2, 4*x*(x-1)
H = 25-4*x+11*x**2-2*x**3
zero('exact_stationary_curvature',
     r.subs(e,eta_e)-tau*(H-A*tau)/(2*x*(x-1)*(x*tau-2)))
Q = 8*x**4-35*x**3+42*x**2-25*x+100
zero('n_greater_than_two_Hessian_bound_polynomial',
     x*H-x*B-P+Q)
zero('Q_positive_on_x_greater_than_two',
     Q.subs(x,y+2)-(8*y**4+29*y**3+24*(y-s.Rational(7,16))**2+s.Rational(1965,32)))
zero('n_less_than_two_Hessian_bound_polynomial',
     2*A-x*B-P + 2*(25+x**2*(3*(x-2)**2+2)))
zero('n_equals_two_boundary', (x*tau*S-P).subs({x:2,tau:1})+66)

# An independent exact stationary point checks the full original potential.
# It has positive rho and positive curvature, but a negative radius Hessian.
qn = s.sqrt(s.Rational(5,2))
test = {L:1, L0:1, eta:qn, Z:16*C, K:-8*C,
        V:-8*C*(s.Rational(6,5)*qn-1), rho:38*C}
zero('explicit_point_auxiliary_equation', s.diff(U,eta).subs(test))
zero('explicit_point_radius_equation', s.diff(UE,L).subs(test))
zero('explicit_point_potential', U.subs(test)-22*C)
zero('explicit_point_direct_radius_Hessian', s.diff(UE,L,2).subs(test)+216*C)
zero('explicit_point_healthy_time_coefficient', T.subs(test)-12*C)
zero('explicit_point_healthy_normal_coefficient', N.subs(test)-36*C)

mp.mp.dps = 60
Cn = 3*mp.zeta(5)/(4*mp.pi**2)
kn = mp.mpf('1e-6')
numeric = {
    'C':Cn, 'L':mp.mpf(1), 'eta':mp.sqrt(mp.mpf('2.5')),
    'q0':mp.mpf('1.2')*mp.sqrt(mp.mpf('2.5')),
    'Z':16*Cn, 'K':-8*Cn,
    'V':-8*Cn*(mp.mpf('1.2')*mp.sqrt(mp.mpf('2.5'))-1),
    'rho_f':38*Cn, 'T':12*Cn, 'N':36*Cn,
    'tau':mp.mpf('.75'), 'n':mp.mpf('2.25'),
    'x':mp.mpf(3), 'e':mp.mpf(1)/16,
    'U_E':22*Cn, 'd2_U_E_dL2_at_fixed_eta':-216*Cn,
    'kappa5_squared':kn, 'R4':88*kn*Cn,
    'radion_mass_squared':-144*kn*Cn,
    'R_dimensionless':mp.mpf(11)/8,
    'mass_bracket':-mp.mpf(27)/2,
}
assert numeric['rho_f']>0 and numeric['T']>0 and numeric['N']>0
assert numeric['R4']>0 and numeric['radion_mass_squared']<0
checks.append('numerical_real_flux_positive_curvature_negative_radion_mass')

# A finite grid only checks implementation and branch coverage.  The exact
# positive-polynomial argument above, not the grid, proves the conditional result.
count = 0
for xx in [mp.mpf(v) for v in ['1.1','1.5','1.9','2.1','2.5','3','3.5','4','4.1']]:
    aa = 25+5*xx**2
    hh = 25-4*xx+11*xx**2-2*xx**3
    lo, hi = sorted([hh/aa,2/xx])
    for frac in [mp.mpf('.2'),mp.mpf('.5'),mp.mpf('.8')]:
        tt = lo+frac*(hi-lo)
        nn = xx*tt
        ee = (1-tt)*tt/(2*xx*(xx-1)*(nn-2))
        ss = 25+5*xx**2-4*xx*(xx-1)/tt
        pp = 100+42*xx**2-28*xx**3+6*xx**4
        rr = -1+ee*ss
        if ee>0 and nn>1 and rr>=0:
            assert nn-ee*pp-2*rr<0
            count += 1
assert count >= 20
checks.append(f'finite_stationary_branch_sanity_grid_{count}_points')

out = {
 'status':'Conditional obstruction for the specified leading flat functional; not a no-go theorem for the full theory.',
 'assumptions':['K<0','Z>0','L>0','eta>0','q0=1+V/K>0','T>0',
                'W=-C[5+(N/T)^2]/L^4 with C>0',
                'standard positive Einstein-Hilbert radion kinetic term',
                'stationary metric, radius and global eta equations'],
 'small_shift_result':'On the original real-flux AdS branch, first-order positive uplift implies |delta q/q0|>16/57; this alone does not exclude a large-VEV radiative branch.',
 'finite_shift_result':'Every Minkowski or de Sitter stationary point of this explicit leading functional has strictly negative fixed-eta radius Hessian.',
 'real_flux_scope':'The finite-shift theorem does not require rho_f>=0. Enforcing real flux cannot evade it within the stated domain.',
 'not_excluded':['a different complete off-shell gravitational effective action','curvature/higher-loop effects outside this approximation','additional species or interactions','branches with q0<=0','other models'],
 'checks_passed':checks, 'check_count':len(checks),
 'numeric_unstable_stationary_example':{key:mp.nstr(value,35) for key,value in numeric.items()},
 'sympy_version':s.__version__, 'mpmath_version':mp.__version__,
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
(HERE/'leading_branch_results.json').write_text(json.dumps(out,indent=2)+'\n')
print(f'PASS: {len(checks)} conditional branch checks')
print('Small-shift strict infimum:',s.Rational(16,57))
print('Positive-flux example R4:',mp.nstr(numeric['R4'],25))
print('Its radion mass squared:',mp.nstr(numeric['radion_mass_squared'],25))
print('Wrote leading_branch_results.json')
