#!/usr/bin/env python3
"""Finite norm-constraint identities, positivity obstruction and saddle audit.

The exact finite-dimensional statements and the deliberately conditional
short-circle gravitational ansatz are reported separately. Passing this script
does not establish reflection positivity of the constrained theory: it proves
an explicit violation in a connected local lattice example.
"""
from pathlib import Path
import hashlib
import json
import mpmath as mp
import sympy as s

HERE = Path(__file__).resolve().parent
mp.mp.dps = 70
checks = []


def zero(name, expr):
    value = s.simplify(expr)
    assert value == 0, (name, value)
    checks.append(name)


# A connected local three-interior-site chain, with only the outer endpoints
# fixed. Reflection exchanges indices 0 and 2 and fixes the middle site.
A = s.Matrix([[2, -1, 0], [-1, 2, -1], [0, -1, 2]])
Ai = s.Matrix([[3, 2, 1], [2, 4, 2], [1, 2, 3]]) / 4
assert A.det() == 4 and A.inv() == Ai
checks.append('connected_chain_positive_quadratic_form_and_inverse')
Phi = s.symbols('Phi', positive=True)
mean_plus_square = Phi * Ai[2, 2] / 3
cross_squares = Phi**2 * (Ai[0, 0]*Ai[2, 2] + 2*Ai[0, 2]**2) / 15
zero('delta_shell_strict_positive_time_observable_mean', mean_plus_square-Phi/4)
zero('delta_shell_cross_fourth_moment', cross_squares-11*Phi**2/240)
rp_negative = cross_squares-mean_plus_square**2
zero('connected_chain_reflection_norm_is_negative', rp_negative+Phi**2/60)
G_shell = s.Matrix([[1, 0, Phi/4], [0, Phi/12, 0],
                    [Phi/4, 0, 11*Phi**2/240]])
zero('shell_reflection_Gram_determinant', G_shell.det()+Phi**3/720)

# Canonical Gaussian RP can also be proved directly by conditioning on q0.
# This finite Gram check is an independent low-degree numerical/algebraic check.
invN = s.Rational(1)
G_can = s.Matrix([[1, 0, s.Rational(3,4)*invN],
                  [0, s.Rational(1,4)*invN, 0],
                  [s.Rational(3,4)*invN, 0, s.Rational(11,16)*invN**2]])
assert all(G_can[:i, :i].det()>0 for i in [1,2,3])
checks.append('canonical_chain_reflection_Gram_is_positive')
p = s.Rational(2,5)
u = p + (1-p)/4
u2 = p + (1-p)/16
G_mix = s.Matrix([[1,0,s.Rational(3,4)*u], [0,s.Rational(1,4)*u,0],
                  [s.Rational(3,4)*u,0,s.Rational(11,16)*u2]])
assert all(G_mix[:i,:i].det()>0 for i in [1,2,3])
checks.append('positive_two_canonical_measure_mixture_Gram_is_positive')

# Radial two-half example. This variance inequality is not claimed for every
# interacting QFT; its scope is the explicitly specified radial measure.
J, meanK, varK, u, u2 = s.symbols('J meanK varK u u2', positive=True)
radial_norm = J*(varK+meanK**2)/(4*(J+2))-meanK**2/4
zero('radial_reflection_variance_identity',
     radial_norm-(J*varK-2*meanK**2)/(4*(J+2)))
zero('hard_radial_shell_negative_norm',
     radial_norm.subs({meanK:Phi,varK:0})+Phi**2/(2*(J+2)))
mixture_var = 2*J*u2 + J**2*(u2-u**2)
zero('positive_mixture_radial_norm',
     radial_norm.subs({meanK:J*u,varK:mixture_var})-J**2*(u2-u**2)/4)

# Shell normalization and source derivative, for a finite set of J real modes.
E, N, Kcl, PK = s.symbols('E N Kcl PhiK', positive=True)
nu = J/2-1
shell_normalization = s.pi**(J/2)*E**nu/s.gamma(J/2)
laplace_normalization = (s.pi**(J/2)/s.gamma(J/2)
                        *s.gamma(J/2)/(N/2)**(J/2))
zero('shell_inverse_Laplace_normalization',laplace_normalization-(2*s.pi/N)**(J/2))
zero('exact_stress_source_J_minus_two',
     2*s.diff(-nu*s.log(PK-Kcl),Kcl)-(J-2)/(PK-Kcl))
zero('canonical_auxiliary_saddle_J',
     s.diff(N*(Kcl-PK)/2+J*s.log(N)/2,N).subs(N,J/(PK-Kcl)))
zero('shell_fourth_moment_relative_connected_correction',
     J/(J+2)-1+2/(J+2))

# One consistent exact finite-mode effective action, after the norm multiplier
# is integrated but before the volume multiplier is integrated.
v,L,kap,PV,Z = s.symbols('v L kap PhiV Z', positive=True)
B,Sig = s.symbols('B Sigma', real=True)
R=s.sqrt(384*s.pi**2/v)
Gamma=s.Function('Gamma')(v,L)
Evl=PK-v/L
Ns=(J-2)/Evl
I=-v*L*R/(2*kap)+(B-Sig)*v*L+Sig*PV+Z*PK/2+Gamma-nu*s.log(Evl)
zero('exact_volume_multiplier_variation',s.diff(I,Sig)-(PV-v*L))
zero('exact_radius_variation_after_norm_integral',s.diff(I,L)/v-
     (-R/(2*kap)+B-Sig-Ns/(2*L**2)+s.diff(Gamma,L)/v))
zero('exact_four_volume_variation_after_norm_integral',s.diff(I,v)/L-
     (-R/(4*kap)+B-Sig+Ns/(2*L**2)+s.diff(Gamma,v)/L))
zero('exact_curvature_identity_after_norm_integral',
     s.diff(I,L)/v-s.diff(I,v)/L-
     (-R/(4*kap)-Ns/L**2+s.diff(Gamma,L)/v-s.diff(Gamma,v)/L))
zero('bulk_shift_only_constant_after_volume_constraint',
     s.diff(I.subs(v,PV/L),B)-PV)
zero('bare_quadratic_coupling_shift_only_constant',s.diff(I,Z)-PK/2)

# Direct reduced-Hessian identity for the chosen short-circle functional.
W=s.Function('W')(L)
Rfixed=s.sqrt(384*s.pi**2*L/PV)
Ef=PK-PV/L**2
Nf=(J-2)/Ef
Ired=-PV*Rfixed/(2*kap)+PV*W/L-nu*s.log(Ef)
r=Rfixed*L**2/(4*kap)
F=-Nf+L**2*s.diff(W,L)-L*W-r
Bloc=Nf+L**3*s.diff(W,L,2)-2*r
chi=PV/(Ef*L**2)
zero('fixed_flux_reduced_first_derivative',s.diff(Ired,L)-PV*F/L**3)
zero('fixed_flux_reduced_Hessian_identity',
     L*s.diff(F,L)-F-Bloc-r/2-2*Nf*chi)

# Local radion Hessian follows separately from the Einstein-frame potential.
rho,Rc,L0,Nc=s.symbols('rho Rc L0 Nc',real=True)
UJ=rho*L+Nc/(2*L)+W
UE=L0**2*UJ/L**2
local_hessian=s.diff(UE,L,2).subs(L0,L)
# Impose UJ=LR/(4kap), UJ'=R/(2kap) at the point, keeping W'' independent.
W0,Wp,Wpp=s.symbols('W0 Wp Wpp',real=True)
local_hessian=local_hessian.xreplace({s.diff(W,L,2):Wpp,s.diff(W,L):Wp,W:W0})
local_hessian=local_hessian.subs(rho,Rc/(4*kap)-Nc/(2*L**2)-W0/L)
local_hessian=local_hessian.subs(Wp,Rc/(4*kap)+Nc/L**2+W0/L)
zero('local_Einstein_frame_radion_Hessian',
     local_hessian-(Nc/L**3+Wpp-Rc/(2*kap*L)))

# Free determinants: independently differentiate the massive winding kernel.
z=s.symbols('z',positive=True)
w=s.symbols('w',positive=True,integer=True)
c_one=s.exp(-w*z)*(1+w*z+w**2*z**2/3)/w**5
q_one=5*c_one-z*s.diff(c_one,z)
p_one=20*c_one-8*z*s.diff(c_one,z)+z**2*s.diff(c_one,z,2)
zero('massive_pressure_kernel_term',q_one-s.exp(-w*z)*
     (5+5*w*z+2*w**2*z**2+w**3*z**3/3)/w**5)
zero('massive_Hessian_kernel_term',p_one-s.exp(-w*z)*
     (20+20*w*z+9*w**2*z**2+7*w**3*z**3/3+w**4*z**4/3)/w**5)
for ell in range(21):
    dh=s.binomial(ell+4,4)-(s.binomial(ell+2,4) if ell>=2 else 0)
    assert dh==s.Rational((ell+1)*(ell+2)*(2*ell+3),6)
    assert 8*s.binomial(ell+3,3)==s.Rational(4*(ell+1)*(ell+2)*(ell+3),3)
checks.append('S4_scalar_and_squared_Dirac_degeneracy_arithmetic')

Cn=3*mp.zeta(5)/(4*mp.pi**2)


def kernels(zv):
    if zv==0:return mp.mpf(1),mp.mpf(5),mp.mpf(20)
    ev=mp.exp(-zv)
    pp={j:mp.polylog(j,ev) for j in range(1,6)}
    zz=mp.zeta(5)
    return ((pp[5]+zv*pp[4]+zv*zv*pp[3]/3)/zz,
      (5*pp[5]+5*zv*pp[4]+2*zv*zv*pp[3]+zv**3*pp[2]/3)/zz,
      (20*pp[5]+20*zv*pp[4]+9*zv*zv*pp[3]
       +mp.mpf(7)*zv**3*pp[2]/3+zv**4*pp[1]/3)/zz)


# This is a reduced-action diagnostic, not an accepted unitary solution.
N0=2*Cn/mp.mpf('.8')
kap0=mp.mpf('1e-12')
M0=mp.mpf(2)
Q0=30-8*kernels(M0)[1]
P0=120-8*kernels(M0)[2]
r0=Cn*Q0-N0
R0=4*kap0*r0
PV0=384*mp.pi**2/R0**2
cut=mp.mpf(10)
# The integer is an illustrative Weyl mode count, not an enumeration of exact
# S4 x S1 modes. The finite-J algebra is exact for any fixed integer J>2.
J0=int(mp.floor(PV0*cut**5/(60*mp.pi**3)))
E0=mp.mpf(J0-2)/N0
PK0=PV0+E0
eps=PV0/E0
Lmin=mp.sqrt(PV0/PK0)


def n_of_l(ll):return N0/(1+eps*(1-1/ll**2))


def q_p_w(ll,mh=None):
    c,q,p0=kernels(M0*ll)
    ww=-Cn*(6-8*c)/ll**4
    qq=30-8*q
    pp=120-8*p0
    if mh is not None:
        ca,qa,pa=kernels(mh*ll)
        ww-=Cn*ca/ll**4
        qq+=qa
        pp+=pa
    return qq,pp,ww


def reduced_normalized(ll,mh=None):
    ww=q_p_w(ll,mh)[2]
    return (-R0*mp.sqrt(ll)/(2*kap0)+ww/ll
            -N0/(2*eps)*mp.log(1+eps*(1-1/ll**2)))


def stationarity(ll,mh=None):
    qq=q_p_w(ll,mh)[0]
    return -n_of_l(ll)+Cn*qq/ll**3-r0*ll**mp.mpf('2.5')


def point(ll,mh=None):
    qq,pp,ww=q_p_w(ll,mh)
    rr=r0*ll**mp.mpf('2.5')
    nn=n_of_l(ll)
    bl=nn-Cn*pp/ll**3-2*rr
    chi0=eps/(ll**2*(1+eps*(1-1/ll**2)))
    fp=mp.diff(lambda z:stationarity(z,mh),ll)
    direct_first=mp.diff(lambda z:reduced_normalized(z,mh),ll)
    direct_second=mp.diff(lambda z:reduced_normalized(z,mh),ll,2)
    assert abs(stationarity(ll,mh))<mp.mpf('1e-60')
    assert abs(direct_first)<mp.mpf('1e-58')
    assert abs(ll*fp-(bl+rr/2+2*nn*chi0))<mp.mpf('1e-58')
    assert abs(direct_second-fp/ll**3)<mp.mpf('1e-57')
    assert ll>Lmin and nn>0 and bl>0 and fp>0
    return {'extra_scalar_M_L0':mh, 'L_over_L0':ll, 'N_stress':nn,
       'R_over_R0':mp.sqrt(ll), 'local_radion_bracket':bl,
       'normalized_fixed_flux_Hessian':direct_second,
       'constraint_boundary_ratio_Lmin_over_L':Lmin/ll,
       'max_stationarity_residual':max(abs(stationarity(ll,mh)),abs(direct_first)),
       'fixed_fluxes_unchanged':True,
       'interpretation':'conditional reduced-action saddle; RP obstruction not resolved'}


base=point(mp.mpf(1))
thresholds=[]
for mh,bracket in [(mp.mpf(0),('.55','.65')),
                   (mp.mpf(1),('.57','.67')),
                   (mp.mpf(5),('.85','.95'))]:
    ll=mp.findroot(lambda x:stationarity(x,mh),tuple(map(mp.mpf,bracket)))
    thresholds.append(point(ll,mh))
checks.append('baseline_and_three_changed_spectrum_fixed_flux_saddles')
assert all(abs(q['L_over_L0']-1)>mp.mpf('.01') for q in thresholds)
checks.append('finite_massive_thresholds_are_not_cancelled_by_bulk_shift_identity')
assert eps<mp.mpf('.004') and Lmin<mp.mpf('.061') and R0<mp.mpf('2e-13')
checks.append('conditional_saddle_is_far_from_norm_boundary_and_weakly_curved')


def convert(o):
    if isinstance(o,dict):return {k:convert(v) for k,v in o.items()}
    if isinstance(o,(list,tuple)):return [convert(v) for v in o]
    if isinstance(o,mp.mpf):return mp.nstr(o,45)
    return o


result={
 'date':'2026-12-11',
 'status':'exact finite-regulator positivity obstruction; conditional saddle is not a unitary completion',
 'checks_passed':len(checks),'checks':checks,
 'reflection_certificate':{
   'quadratic_form':str(A),'inverse':str(Ai),
   'observable':'F=q_plus^2-Phi/4',
   'negative_norm':'-Phi^2/60','measure':'delta(q^T A q-Phi) d^3q',
   'canonical_Gram':str(G_can),'positive_mixture_Gram':str(G_mix)},
 'conditional_saddle':{
   'C':Cn,'N0':N0,'Q0':Q0,'P0':P0,'R0':R0,'PhiV':PV0,
   'illustrative_Weyl_J':J0,'PhiK':PK0,'epsilon':eps,'Lmin':Lmin,
   'kappa_squared':kap0,'proper_time_cutoff_L0':cut,
   'mA_squared':2*kap0*N0,
   'local_mrad_squared':2*kap0*base['local_radion_bracket']/3,
   'gravity_loop_power_counting_14_kappa2_cutoff3':14*kap0*cut**3,
   'base':base,'thresholds':thresholds},
 'scope_limits':[
   'No general no-go for gravitational or fixed-volume path integrals is claimed.',
   'A finite local action-shell counterexample is exact and already excludes automatic RP.',
   'The reduced gravitational saddle uses matched leading flat winding terms; its complete off-shell gravity determinant is not computed.',
   'The large J estimate is illustrative and not an exact covariant spectral enumeration.',
   'Arbitrary additive B shifts cancel only in the stated fixed-volume ensemble and measure.',
   'No observed-curvature selection, ultraviolet completion, or landmark solution is claimed.'],
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
}
(HERE/'gaussian_constraint_results.json').write_text(json.dumps(convert(result),indent=2)+'\n')
print(f'PASS {len(checks)} exact and numerical checks')
print('Connected local delta-shell reflection norm: -Phi^2/60')
print('Positive canonical mixtures preserve RP but do not implement a sharp action shell.')
print('Conditional baseline: L=1, R='+mp.nstr(R0,18)+', N='+mp.nstr(N0,18))
print('Fixed-flux Hessian='+mp.nstr(base['normalized_fixed_flux_Hessian'],18))
print('The conditional gravitational saddle does not cure the positivity obstruction.')
