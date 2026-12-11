#!/usr/bin/env python3
"""Finite reduced-action and Gaussian-threshold audit for round 004.

This verifies a specified global fixed-flux completion and its leading local
radion potential. It is not a full off-shell quantum-gravity calculation.
"""
from pathlib import Path
import hashlib
import json
import mpmath as mp
import sympy as s

HERE = Path(__file__).resolve().parent
mp.mp.dps = 80
checks = []


def zero(name, expr):
    value = s.factor(expr)
    assert value == 0, (name, value)
    checks.append(name)


L, eta, Z, C, rho, kappa = s.symbols('L eta Z C rho kappa', positive=True)
K, D, d = s.symbols('K D d', real=True)
Lref = s.symbols('Lref', positive=True)
N = Z-K*eta**2
T = N+eta*L*(K+D)
W = -C*(d+(N/T)**2)/L**4
u = D*eta-K*(eta-L)**2/(2*L)+Z/(2*L)+W
U = rho*L+u
UE = (Lref/L)**2*U
rho_stat = s.diff(u,L)-2*u/L
Rnorm_direct = (U/L).subs(rho,rho_stat)*L**2/Z
Hnorm_direct = s.diff(UE,L,2).subs(Lref,L).subs(rho,rho_stat)*L**3/Z
n, tau, x, e = s.symbols('n tau x e', positive=True)
sub = {L:1,eta:1,Z:1,K:1-n,D:tau-1,C:e}
Q = 5*d+7*x**2-2*x**3
P = 20*d+42*x**2-28*x**3+6*x**4
r = -tau+e*Q
zero('metric_radius_curvature_without_old_eta_equation',
     Rnorm_direct.subs(sub,simultaneous=True).subs(n,x*tau)-r)
zero('fixed_eta_radion_Hessian_without_old_eta_equation',
     Hnorm_direct.subs(sub,simultaneous=True).subs(n,x*tau)-(x*tau-e*P-2*r))
critical = x**2*(8*x**2-35*x+42)/(5*(x-4))
zero('open_window_condition', x*Q-P-5*(x-4)*(d-critical))
zero('critical_multiplicity_x5', critical.subs(x,5)-335)
zero('positive_polynomial_for_x_le4',
     8*x**2-35*x+42-(8*(x-s.Rational(35,16))**2+s.Rational(119,32)))
zero('Q_positive_above_critical',
     Q.subs(d,critical)-2*x**2*(3*x-7)*(x-1)/(x-4))

# Explicit algebraic branch. D denotes V-Lambda_Q; rho is rho_f+B-Lambda_1.
test = {L:1,Lref:1,eta:2,Z:4700*C,K:-4700*C,D:-4700*C,rho:5956*C,d:1001}
R0 = 920*kappa*C
theta0 = 360*C/R0**2
zero('explicit_metric_stationarity', (L*R0/(4*kappa)-U).subs(test))
zero('explicit_radius_stationarity', (R0/(2*kappa)-s.diff(U,L)).subs(test))
zero('explicit_eta_stationarity_with_topological_term',
     s.diff(U,eta).subs(test)-theta0*R0**2/6)
zero('explicit_positive_radion_Hessian', s.diff(UE,L,2).subs(test)-1720*C)
zero('explicit_positive_time_coefficient',T.subs(test)-4700*C)
zero('explicit_normal_coefficient',N.subs(test)-23500*C)

# Check all three geometric equations and the complete homogeneous bordered
# Hessian. The Fourier multipliers enforce the constraints, not new scalars.
v, Ll, h, A = s.symbols('v Ll h A',positive=True)
PhiQ,Phi1,PhiG=s.symbols('PhiQ Phi1 PhiG',positive=True)
constraints=s.Matrix([h*v-PhiQ,Ll*v-Phi1,A*h-PhiG])
coords=s.Matrix([v,Ll,h])
J=constraints.jacobian(coords)
zero('constraint_jacobian',J.det()-A*h*v)
solution={h:PhiG/A,v:A*PhiQ/PhiG,Ll:Phi1*PhiG/(A*PhiQ)}
for i,expr in enumerate(constraints):
    zero('geometric_constraint_solution_'+str(i),expr.subs(solution,simultaneous=True))
h11,h12,h13,h22,h23,h33=s.symbols('h11 h12 h13 h22 h23 h33')
H=s.Matrix([[h11,h12,h13],[h12,h22,h23],[h13,h23,h33]])
border=H.row_join(J.T).col_join(J.row_join(s.zeros(3)))
zero('bordered_Hessian_nondegenerate_constraint_saddle',border.det()+J.det()**2)
zero('S4_curvature_flux_identity',
     (384*s.pi**2/v).subs(solution).subs(A,64*s.pi**2)-6*PhiG/PhiQ)

# Vacuum shifts factor exactly after imposing the two volume constraints.
deltaV,deltaB=s.symbols('deltaV deltaB')
zero('fixed_flux_vacuum_weight_factor',
     (deltaV*h*v+deltaB*Ll*v).subs(solution,simultaneous=True)
     -(deltaV*PhiQ+deltaB*Phi1))

# Massive Gaussian finite determinant and independent derivative kernels.
z=s.symbols('z',positive=True)
f=s.exp(-z)*(1+z+z*z/3)
qm=s.exp(-z)*(5+5*z+2*z*z+z**3/3)
pm=s.exp(-z)*(20+20*z+9*z*z+s.Rational(7,3)*z**3+z**4/3)
zero('massive_pressure_kernel',5*f-z*s.diff(f,z)-qm)
zero('massive_Hessian_kernel',20*f-8*z*s.diff(f,z)+z*z*s.diff(f,z,2)-pm)
zero('massive_bulk_DR_coefficient',
     -s.gamma(-s.Rational(5,2))/(2*(4*s.pi)**s.Rational(5,2))-1/(120*s.pi**2))


Cn=3*mp.zeta(5)/(4*mp.pi**2)
dn=mp.mpf(1001)
en=mp.mpf(1)/4700
Zn=4700*Cn
Kn=-Zn
etan=mp.mpf(2)
nn=mp.mpf(5)
rtarget=mp.mpf(23)/470
rhof=5956*Cn
Vn=-Zn


def cfun(zv):
    if zv==0:return mp.zeta(5)
    ev=mp.exp(-zv)
    return mp.polylog(5,ev)+zv*mp.polylog(4,ev)+zv*zv*mp.polylog(3,ev)/3


def massive_kernels(zv):
    if zv==0:return mp.mpf(1),mp.mpf(5),mp.mpf(20)
    ev=mp.exp(-zv)
    c=cfun(zv)/mp.zeta(5)
    q=(5*mp.polylog(5,ev)+5*zv*mp.polylog(4,ev)+2*zv*zv*mp.polylog(3,ev)+zv**3*mp.polylog(2,ev)/3)/mp.zeta(5)
    p=(20*mp.polylog(5,ev)+20*zv*mp.polylog(4,ev)+9*zv*zv*mp.polylog(3,ev)+mp.mpf(7)*zv**3*mp.polylog(2,ev)/3+zv**4*mp.polylog(1,ev)/3)/mp.zeta(5)
    return c,q,p


thresholds=[]
for mass in map(mp.mpf,['0','1','5','10','30']):
    cc,qq,pp=massive_kernels(mass)
    def curvature(xx):return -nn/xx+en*(5*dn+7*xx**2-2*xx**3+qq)
    xx=mp.findroot(lambda a:curvature(a)-rtarget,(mp.mpf('4.95'),mp.mpf('5.05')))
    tt=nn/xx
    mb=nn-en*(20*dn+42*xx**2-28*xx**3+6*xx**4+pp)-2*rtarget
    DD=Zn*(tt-3)/2
    Wn=-Cn*(dn+xx**2+cc)
    rhoeff=Zn*rtarget-2*DD-Zn-Wn
    bulk=mass**5/(120*mp.pi**2)
    LQ=Vn-DD
    L1=rhof+bulk-rhoeff
    Eeta=tt-1+2*en*nn*(nn-2)*(nn-tt)/tt**3
    assert xx>1 and tt>0 and mb>0 and abs(curvature(xx)-rtarget)<mp.mpf('1e-70')
    thresholds.append({'M_L':mass,'x':xx,'tau':tt,'mass_bracket':mb,
      'finite_winding_scalar':-Cn*cc,'bulk_DR_shift':bulk,'Lambda_Q':LQ,
      'Lambda_1':L1,'rho_effective':rhoeff,'eta_equation_theta_GB':Zn*Eeta/etan,
      'curvature_fixed_by_flux':rtarget})
checks.append('five_massive_threshold_points_keep_flux_geometry_and_positive_radion_mass')

# Open interval, not a single cancellation point.
lo=mp.mpf(1)/(5*dn+7*25-2*125)
hi=mp.mpf(7)/((20*dn+42*25-28*125+6*625)+2*(5*dn+7*25-2*125))
assert lo<en<hi
checks.append('strict_open_positive_stable_interval')
xminimum=mp.findroot(lambda xx:mp.diff(lambda a:a*a*(8*a*a-35*a+42)/(5*(a-4)),xx),(mp.mpf('4.8'),mp.mpf('5.1')))
dminimum=xminimum*xminimum*(8*xminimum*xminimum-35*xminimum+42)/(5*(xminimum-4))

# An intentionally large species number exhibits a parametric controlled limit.
# It is a cost of the construction, not a phenomenologically established sector.
Nv=333333333333332
dlarge=mp.mpf(5+3*Nv)
elarge=1/(mp.mpf('4.7')*dlarge)
Zlarge=Cn/elarge
klarge=mp.mpf('1e-40')
cut=mp.mpf(100)
cy=mp.sqrt(5)
rlarge=-1+elarge*(5*dlarge-75)
mlarge=5-elarge*(20*dlarge+1300)-2*rlarge
M5=klarge**(-mp.mpf(1)/3)
species_scale=(1/(klarge*dlarge))**(mp.mpf(1)/3)
scalar_expansion=cut**mp.mpf('2.5')/mp.sqrt(Zlarge)
grav_species=klarge*dlarge*cut**3
assert rlarge>0 and mlarge>0 and scalar_expansion<mp.mpf('.01')
assert grav_species<mp.mpf('1e-15') and cut<species_scale
checks.append('parametric_large_species_control_including_species_cutoff')
large={'Nv':Nv,'d':dlarge,'Z_L3':Zlarge,'kappa5_squared_over_L3':klarge,
       'cutoff_L':cut,'M5_L':M5,'species_scale_L':species_scale,
       'scalar_gradient_expansion_at_cutoff':scalar_expansion,
       'gravity_species_loop_parameter_at_cutoff':grav_species,
       'cutoff_L_over_cy':cut/cy,'dimensionless_curvature_r':rlarge,
       'mass_bracket':mlarge,'R4_L2':4*klarge*Zlarge*rlarge,
       'radion_mass2_L2':2*klarge*Zlarge*mlarge/3}

# The geometric flux ratio may prescribe a much smaller positive r. This is
# an input, not a prediction. The compensator changes x; no spectral masses
# or microscopic coefficients are retuned to enforce this global constraint.
rselected=mp.mpf('1e-60')
xselected=mp.findroot(lambda xx:-5/xx+elarge*(5*dlarge+7*xx**2-2*xx**3)-rselected,
                     (mp.mpf('4.69'),mp.mpf('4.71')))
assert abs(-5/xselected+elarge*(5*dlarge+7*xselected**2-2*xselected**3)-rselected)<mp.mpf('1e-75')
tausel=5/xselected
msel=5-elarge*(20*dlarge+42*xselected**2-28*xselected**3+6*xselected**4)-2*rselected
assert msel>mp.mpf('.7') and tausel>0
large['prescribed_tiny_curvature_branch']={
 'r_input':rselected,'x_solved':xselected,'tau_solved':tausel,'mass_bracket':msel,
 'R4_L2':4*klarge*Zlarge*rselected,'radion_mass2_L2':2*klarge*Zlarge*msel/3,
 'vacuum_energy_U_L4':Zlarge*rselected,
 'curvature_is_predicted':False,
 'meaning':'The tiny number is fixed by chosen global flux data; it is not generated dynamically.'}
controlled_thresholds=[]
for mass in map(mp.mpf,['1','5','10','30']):
    cc,qq,pp=massive_kernels(mass)
    xx=mp.findroot(lambda a:-5/a+elarge*(5*dlarge+7*a*a-2*a**3+qq)-rselected,
                  (mp.mpf('4.69'),mp.mpf('4.71')))
    assert abs(-5/xx+elarge*(5*dlarge+7*xx**2-2*xx**3+qq)-rselected)<mp.mpf('1e-75')
    mb=5-elarge*(20*dlarge+42*xx**2-28*xx**3+6*xx**4+pp)-2*rselected
    assert mb>mp.mpf('.7') and abs(xx-xselected)<mp.mpf('1e-13')
    controlled_thresholds.append({'M_L':mass,'x_shift':xx-xselected,
      'mass_bracket':mb,'bulk_vacuum_shift_over_selected_U':
      mass**5/(120*mp.pi**2*Zlarge*rselected),
      'finite_winding_over_selected_U':Cn*cc/(Zlarge*rselected)})
checks.append('prescribed_tiny_flux_curvature_has_open_stable_large_species_branch')
checks.append('four_controlled_massive_thresholds_at_fixed_tiny_flux_curvature')


def clean(v):
    if isinstance(v,dict):return {k:clean(val) for k,val in v.items()}
    if isinstance(v,list):return [clean(val) for val in v]
    if isinstance(v,mp.mpf):return mp.nstr(v,50)
    return v


result={'status':'Explicit finite reduced-action completion and controlled leading branch, not a full solution of PC-109.',
 'check_count':len(checks),'checks':checks,'sympy_version':s.__version__,'mpmath_version':mp.__version__,
 'fixed_sector_ward_identity':'Z[V+dV,B+dB]=exp[-dV Phi_Q-dB Phi_1] Z[V,B] in the constrained Euclidean ensemble; normalized fixed-sector observables are unchanged.',
 'scope_of_protection':'Additive constants in the two specified measures. Physical changes of masses, couplings, curvature operators, flux-sector weights and boundary data are not removed by this identity.',
 'open_window':{'x':5,'d':1001,'e_lower':lo,'e_example':en,'e_upper':hi,
                'global_minimum_dcritical':dminimum,'x_at_minimum':xminimum},
 'reference_branch':{'Z':Zn,'K':Kn,'D':Vn,'eta':2,'L':1,'rho_f':rhof,
                     'r':rtarget,'mass_bracket':mp.mpf(86)/235,
                     'eta_equation_theta_GB':60*Cn},
 'massive_free_scalar_tests':thresholds,'large_species_control':large,
 'controlled_massive_threshold_tests':controlled_thresholds,
 'full_solution':False,'novelty_established':False,
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(HERE/'global_completion_results.json').write_text(json.dumps(clean(result),indent=2)+'\n')
print(f'PASS: {len(checks)} reduced-action / threshold checks')
print('Open e interval:',mp.nstr(lo,20),mp.nstr(hi,20))
print('Reference e:',mp.nstr(en,20))
print('Minimum ordinary-polarization threshold:',mp.nstr(dminimum,20))
print('Massive Gaussian thresholds checked:',len(thresholds))
print('Wrote global_completion_results.json')
