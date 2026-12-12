#!/usr/bin/env python3
"""Exact canonical-mixture identities and a conditional radius branch.

The positive fixed-background scalar ensemble is completely specified. The
radius calculation uses a stated leading free-winding gravitational ansatz,
not an uncomputed full off-shell gravitational determinant. A separate script
tests the volume constraint that would be needed for exact bulk-shift immunity.
"""
from pathlib import Path
import hashlib
import json
import mpmath as mp
import sympy as s

HERE=Path(__file__).resolve().parent
mp.mp.dps=70
mp.iv.dps=55
checks=[]


def zero(name, expr):
    value=s.simplify(expr)
    assert value==0,(name,value)
    checks.append(name)


# Canonical oscillator measure: d phi = sqrt(N) d pi for each real mode.
n,n1,n2,k,a1,a2,J=s.symbols('n n1 n2 k a1 a2 J',positive=True)
zero('specified_canonical_measure_cancels_oscillator_normalization',
     n**(J/2)*(2*s.pi/n)**(J/2)-(2*s.pi)**(J/2))
z=a1*s.exp(-n1*k/2)+a2*s.exp(-n2*k/2)
p1=a1*s.exp(-n1*k/2)/z
p2=1-p1
G=-s.log(z)
nb=p1*n1+p2*n2
vn=p1*p2*(n2-n1)**2
zero('exact_mixture_source',s.diff(G,k)-nb/2)
zero('exact_mixture_negative_variance_Hessian',s.diff(G,k,2)+vn/4)
zero('exact_mean_source_response',s.diff(nb,k)+vn/2)
zero('posterior_odds_from_winding_action',p2/p1-(a2/a1)*s.exp(-(n2-n1)*k/2))

# A completely explicit continuous prior: uniform on [nlow,nlow+width].
nlow,width=s.symbols('nlow width',positive=True)
Gu=nlow*k/2+s.log(width*k/2)-s.log(1-s.exp(-width*k/2))
Nu=nlow+2/k-width/(s.exp(width*k/2)-1)
Vu=4/k**2-width**2*s.exp(width*k/2)/(s.exp(width*k/2)-1)**2
zero('continuous_uniform_prior_exact_source',s.diff(Gu,k)-Nu/2)
zero('continuous_uniform_prior_exact_variance',s.diff(Gu,k,2)+Vu/4)
zero('continuous_uniform_prior_variance_positivity_form',
     (Vu-4/k**2*(1-(width*k/4/s.sinh(width*k/4))**2)).rewrite(s.exp))
zero('continuous_uniform_zero_source_limit',s.limit(Nu,k,0)-nlow-width/2)
zero('continuous_uniform_zero_variance_limit',s.limit(Vu,k,0)-width**2/12)

# A two-variable independent check of the general Hessian/covariance formula.
x,y=s.symbols('x y',real=True)
kk=x*x+x*y+2*y*y+1
common=x**4+y**2
full=common+G.subs(k,kk)
for i,xi in enumerate([x,y]):
    for j,xj in enumerate([x,y]):
        expected=(s.diff(common,xi,xj)+nb.subs(k,kk)*s.diff(kk,xi,xj)/2
                  -vn.subs(k,kk)*s.diff(kk,xi)*s.diff(kk,xj)/4)
        zero(f'full_two_variable_mixture_Hessian_{i}{j}',s.diff(full,xi,xj)-expected)

# Concrete reflection Gram matrix for the connected Gaussian chain from the
# previous audit. Its full RP follows from conditioning and positive mixing;
# this moment test is an independent low-degree certificate, not the proof.
u,u2=s.symbols('u u2',positive=True)
Gram=s.Matrix([[1,0,3*u/4],[0,u/4,0],[3*u/4,0,11*u2/16]])
zero('reflection_Gram_determinant',Gram.det()-u*(11*u2-9*u*u)/64)
uval=s.Rational(1,2)*(1+s.Rational(1,2))
u2val=s.Rational(1,2)*(1+s.Rational(1,4))
concrete=Gram.subs({u:uval,u2:u2val})
assert all(concrete[:i,:i].det()>0 for i in [1,2,3])
checks.append('two_canonical_sectors_have_positive_reflection_Gram')
zero('unconstrained_norm_variance',
     (J*(J+2)*u2-(J*u)**2)-(2*J*u2+J**2*(u2-u*u)))

# Independent homogeneous variations, keeping the source function off shell.
v,L,kap,PV=s.symbols('v L kap PhiV',positive=True)
B,Sig=s.symbols('B Sigma',real=True)
R=s.sqrt(384*s.pi**2/v)
Gamma=s.Function('Gamma')(v,L)
gfun=s.Function('G')
q=s.symbols('q',positive=True)
g1=lambda arg:s.Subs(s.diff(gfun(q),q),q,arg)
g2=lambda arg:s.Subs(s.diff(gfun(q),q,2),q,arg)
I=-v*L*R/(2*kap)+(B-Sig)*v*L+Sig*PV+Gamma+gfun(v/L)
zero('volume_multiplier_variation',s.diff(I,Sig)-(PV-v*L))
zero('radius_variation_includes_mixture_source',s.diff(I,L)/v-
     (-R/(2*kap)+B-Sig+s.diff(Gamma,L)/v-g1(v/L)/L**2))
zero('metric_variation_includes_mixture_source',s.diff(I,v)/L-
     (-R/(4*kap)+B-Sig+s.diff(Gamma,v)/L+g1(v/L)/L**2))
zero('off_shell_curvature_identity',s.diff(I,L)/v-s.diff(I,v)/L-
     (-R/(4*kap)-2*g1(v/L)/L**2+s.diff(Gamma,L)/v-s.diff(Gamma,v)/L))
zero('bulk_shift_is_constant_at_fixed_volume',s.diff(I.subs(v,PV/L),B)-PV)

W=s.Function('W')(L)
Rf=s.sqrt(384*s.pi**2*L/PV)
kf=PV/L**2
nf=2*g1(kf)
rr=Rf*L**2/(4*kap)
Ired=-PV*Rf/(2*kap)+PV*W/L+gfun(kf)+B*PV
F=-nf+L**2*s.diff(W,L)-L*W-rr
Bloc=nf+L**3*s.diff(W,L,2)-2*rr
zero('reduced_first_derivative',s.diff(Ired,L)-PV*F/L**3)
zero('reduced_Hessian_negative_variance_identity',
     L*s.diff(F,L)-F-Bloc-rr/2-4*PV*g2(kf)/L**2)

# In a product background, the first variation of the unit-winding norm is
# (v/2L)(trace h4-h55), averaged over spacetime. Its covariance correction is
# therefore rank one and absent for perturbations with both averages zero.
h4,h55=s.symbols('h4 h55',real=True)
t=s.symbols('t')
Kpert=(v/L)*s.sqrt(1+t*h4)/s.sqrt(1+t*h55)
zero('homogeneous_winding_norm_first_variation',
     s.diff(Kpert,t).subs(t,0)-v*(h4-h55)/(2*L))


C=3*mp.zeta(5)/(4*mp.pi**2)


def kernels(zv):
    if zv==0:return mp.mpf(1),mp.mpf(5),mp.mpf(20)
    ee=mp.exp(-zv)
    p={j:mp.polylog(j,ee) for j in range(1,6)}
    zz=mp.zeta(5)
    return ((p[5]+zv*p[4]+zv*zv*p[3]/3)/zz,
      (5*p[5]+5*zv*p[4]+2*zv*zv*p[3]+zv**3*p[2]/3)/zz,
      (20*p[5]+20*zv*p[4]+9*zv*zv*p[3]
       +mp.mpf(7)*zv**3*p[2]/3+zv**4*p[1]/3)/zz)


# Direct four-momentum integrals independently verify the massive determinant
# and its first two radius derivatives at L=1 and M=2.
mass=mp.mpf(2)
def om(p):return mp.sqrt(p*p+mass*mass)
bw=mp.quad(lambda p:p**3*mp.log1p(-mp.exp(-om(p))),[0,1,5,mp.inf])/(8*mp.pi**2)
bd=mp.quad(lambda p:p**3*om(p)*mp.exp(-om(p))/(1-mp.exp(-om(p))),
           [0,1,5,mp.inf])/(8*mp.pi**2)
bdd=-mp.quad(lambda p:p**3*om(p)**2*mp.exp(-om(p))/(1-mp.exp(-om(p)))**2,
            [0,1,5,mp.inf])/(8*mp.pi**2)
cm,qm,pm=kernels(mass)
assert abs(bw+C*cm)<mp.mpf('1e-60')
checks.append('massive_free_determinant_matches_direct_momentum_integral')
assert abs(bd-bw-C*qm)<mp.mpf('1e-60')
checks.append('massive_pressure_matches_direct_momentum_integral')
assert abs(bdd+C*pm)<mp.mpf('1e-60')
checks.append('massive_Hessian_matches_direct_momentum_integral')

N0=mp.mpf('2.5')*C
kap0=mp.mpf('1e-12')
Q0=30-8*qm
P0=120-8*pm
r0=C*Q0-N0
R0=4*kap0*r0
PV0=384*mp.pi**2/R0**2
Blocal0=N0-C*P0-2*r0
canonical_H=Blocal0+r0/2
assert r0>0 and Blocal0>0 and canonical_H>0
checks.append('canonical_reference_has_positive_curvature_and_two_Hessians')


# An outward-rounded interval certificate for an OPEN box at unchanged PhiV.
# No scan is substituted for this bound. Pm-Qm has the positive kernel D below,
# and each summand is decreasing in z because its derivative is
# -exp(-t)*(t+t^2+2t^3/3+t^4/3).
tt=s.symbols('t',positive=True)
dpoly=15+15*tt+7*tt**2+2*tt**3+tt**4/3
zero('kernel_for_uniform_radius_derivative_is_monotone',
     s.diff(s.exp(-tt)*dpoly,tt)+s.exp(-tt)*(tt+tt**2+2*tt**3/3+tt**4/3))

iv=mp.iv
def ilow(x):return mp.mpf(x._mpi_[0])
def ihigh(x):return mp.mpf(x._mpi_[1])
zeta_partial=sum((iv.mpf(1)/j**5 for j in range(1,2001)),iv.mpf(0))
zeta_tail_upper=ihigh(iv.mpf(1)/(4*2000**4))
zeta_iv=zeta_partial+iv.mpf([0,zeta_tail_upper])
pi_iv=iv.pi
N0_iv=iv.mpf('7.5')*zeta_iv/(4*pi_iv**2)

def sq_partial(zz):
    return sum((iv.exp(-w*zz)*(5+5*w*zz+2*w*w*zz**2+w**3*zz**3/3)/w**5
                for w in range(1,31)),iv.mpf(0))

z2=iv.mpf(2)
qtail=(iv.exp(-62)/(1-iv.exp(-2))
       *(iv.mpf(5)/31**5+iv.mpf(10)/31**4+iv.mpf(8)/31**3+iv.mpf(8)/(3*31**2)))
sq2=sq_partial(z2)+iv.mpf([0,ihigh(qtail)])
r_iv=3/(4*pi_iv**2)*(iv.mpf('27.5')*zeta_iv-8*sq2)
PV_iv=384*pi_iv**2/(4*iv.mpf('1e-12')*r_iv)**2
assert N0_iv>iv.mpf('.19') and N0_iv<iv.mpf('.2')
assert PV_iv>iv.mpf('3e29') and PV_iv<iv.mpf('4e29')
loL=iv.mpf('.99');hiL=iv.mpf('1.01')
zhi=2*hiL
Dpartial=sum((iv.exp(-w*zhi)*(15+15*w*zhi+7*w*w*zhi**2
                   +2*w**3*zhi**3+w**4*zhi**4/3)/w**5
                   for w in range(1,31)),iv.mpf(0))
derivative_lower_iv=(3/(4*pi_iv**2)*(8*Dpartial-90*zeta_iv)/hiL**4
                    -iv.mpf('2.5')*iv.mpf(ihigh(r_iv))*hiL**iv.mpf('1.5'))
derivative_lower=ilow(derivative_lower_iv)
assert derivative_lower>mp.mpf('.65')
checks.append('interval_certificate_canonical_derivative_above_point65_on_radius_band')

# N1 in N0+[-.001,.001]; N2/N1 in [1.05,1.20]; prior odds in [1/2,2].
# The lower posterior suppression uses only the physical classical winding
# action and remains valid without the finite-J determinant normalization.
nmin=ilow(N0_iv)-mp.mpf('.001')
nmax=ihigh(N0_iv)+mp.mpf('.001')
delta_min=mp.mpf('.05')*nmin
delta_max=mp.mpf('.20')*nmax
posterior_exponent_lower=delta_min*ilow(PV_iv)/(2*mp.mpf('1.01')**2)
assert posterior_exponent_lower>mp.mpf('1e26')
posterior_log_upper=mp.log(2)-posterior_exponent_lower
var_force_log_upper=(mp.log(ihigh(PV_iv)*delta_max**2/mp.mpf('.99')**3)
                     +posterior_log_upper)
assert var_force_log_upper < -100*mp.log(10)
force_log_upper=mp.log(delta_max)+posterior_log_upper
assert force_log_upper < -100*mp.log(10)
checks.append('open_box_mixture_force_and_variance_derivative_below_1e_minus100')
endpoint_margin=mp.mpf('.01')*derivative_lower-mp.mpf('.001')-mp.mpf('1e-100')
assert endpoint_margin>0
checks.append('opposite_endpoint_signs_and_unique_stationary_point_for_entire_open_box')
local_bracket_lower=(mp.mpf('.99')*(derivative_lower-mp.mpf('1e-100'))
                     -ihigh(r_iv)*mp.mpf('1.01')**mp.mpf('2.5')/2)
assert local_bracket_lower>mp.mpf('.6')
checks.append('local_and_fixed_volume_Hessians_positive_throughout_open_box')
assert force_log_upper-mp.log(derivative_lower) < -mp.mpf('1e25')
checks.append('baseline_mixture_radius_shift_bounded_by_exp_minus_1e25')

# General continuous prior with positive C1 density on [N1,N2] and an upper
# bound M on d(log rho)/dN. If a=K/2-M>0, normalized posterior tail <=exp(-a*x),
# mean displacement <=1/a, and Var(N)<=2/a^2. The proof is in the note; the
# uniform prior above has exact formulas and the sharper Var<=4/K^2.
log_slope_bound=mp.mpf(100)
kmin=ilow(PV_iv)/mp.mpf('1.01')**2
rate_min=kmin/2-log_slope_bound
continuous_force_bound=1/rate_min
continuous_derivative_bound=(ihigh(PV_iv)/mp.mpf('.99')**3)*2/rate_min**2
assert rate_min>0 and continuous_force_bound<mp.mpf('1e-28')
assert continuous_derivative_bound<mp.mpf('1e-27')
checks.append('continuous_density_source_and_variance_bounds_in_same_open_box')
continuous_endpoint_margin=(mp.mpf('.01')*derivative_lower-mp.mpf('.001')
                           -continuous_force_bound)
continuous_local_lower=(mp.mpf('.99')*(derivative_lower-continuous_derivative_bound)
                       -ihigh(r_iv)*mp.mpf('1.01')**mp.mpf('2.5')/2)
assert continuous_endpoint_margin>0 and continuous_local_lower>mp.mpf('.6')
checks.append('continuous_density_open_box_unique_stationarity_and_positive_Hessians')
continuous_baseline_displacement=continuous_force_bound/(derivative_lower-continuous_derivative_bound)
assert continuous_baseline_displacement<mp.mpf('1e-28')
checks.append('continuous_baseline_shift_is_positive_and_below_1e_minus28')

uniform_integral_checks=[]
for kval in map(mp.mpf,['.1','1','10','100']):
    nl=mp.mpf('.2');dw=mp.mpf('.04')
    den=mp.quad(lambda u:mp.exp(-kval*u/2),[0,dw])
    eu=mp.quad(lambda u:u*mp.exp(-kval*u/2),[0,dw])/den
    eu2=mp.quad(lambda u:u*u*mp.exp(-kval*u/2),[0,dw])/den
    mm=nl+2/kval-dw/mp.expm1(dw*kval/2)
    vv=4/kval**2-dw**2*mp.exp(dw*kval/2)/mp.expm1(dw*kval/2)**2
    assert abs(nl+eu-mm)<mp.mpf('1e-60')
    assert abs(eu2-eu*eu-vv)<mp.mpf('1e-58')
    assert 0<eu<2/kval and 0<vv<4/kval**2
    uniform_integral_checks.append({'K':kval,'mean_N':mm,'variance_N':vv})
checks.append('continuous_uniform_source_moments_match_direct_density_integrals')


def qp(l,mh=None):
    ca,qa,pa=kernels(2*l)
    qq,pp=30-8*qa,120-8*pa
    ww=-C*(6-8*ca)/l**4
    if mh is not None:
        cb,qb,pb=kernels(mh*l)
        qq+=qb;pp+=pb;ww-=C*cb/l**4
    return qq,pp,ww


def fcan(l,nlow=N0,mh=None):
    qq=qp(l,mh)[0]
    return -nlow+C*qq/l**3-r0*l**mp.mpf('2.5')


def canonical_point(nlow=N0,mh=None,guess=1):
    ll=mp.findroot(lambda x:fcan(x,nlow,mh),guess)
    qq,pp,ww=qp(ll,mh)
    r=r0*ll**mp.mpf('2.5')
    bloc=nlow-C*pp/ll**3-2*r
    fp=mp.diff(lambda x:fcan(x,nlow,mh),ll)
    assert abs(fcan(ll,nlow,mh))<mp.mpf('1e-60')
    assert abs(ll*fp-bloc-r/2)<mp.mpf('1e-60')
    assert bloc>0 and fp>0
    # This is the canonical limiting root, with the finite mixture correction
    # separately bounded. Do not label its rounded number an exact mixed root.
    logp=-(mp.mpf('.1')*nlow)*PV0/(2*ll**2)
    return {'N1':nlow,'extra_scalar_mass_L0':mh,
            'canonical_reference_L':ll,'R_over_R0':mp.sqrt(ll),
            'local_radion_bracket':bloc,'fixed_volume_Hessian_over_PhiV':fp/ll**3,
            'equal_prior_posterior_log_bound':logp,
            'scope':'canonical limiting root; mixture correction is nonzero and exponentially bounded'}


coupling_points=[canonical_point(N0+d) for d in map(mp.mpf,['-.001','0','.001'])]
thresholds=[canonical_point(mh=mp.mpf(0),guess=.6),
            canonical_point(mh=mp.mpf(1),guess=.61),
            canonical_point(mh=mp.mpf(5),guess=.9)]
checks.append('canonical_limiting_roots_and_threshold_responses_reproduced')
assert all(abs(r['canonical_reference_L']-1)>mp.mpf('.01') for r in thresholds)
checks.append('finite_massive_thresholds_not_removed_by_constant_shift_identity')


def convert(o):
    if isinstance(o,dict):return {k:convert(v) for k,v in o.items()}
    if isinstance(o,(list,tuple)):return [convert(v) for v in o]
    if isinstance(o,mp.mpf):return mp.nstr(o,45)
    return o


result={
 'round':'007','status':'exact positive scalar mixture; conditional gravitational branch, no full solution',
 'checks_passed':len(checks),'checks':checks,
 'canonical_measure':'Each real oscillator uses dphi_s=sqrt(N_s/Nref) dpi; normalized compact zero mode treated separately.',
 'exact_identities':{'source':'G_prime=mean_N/2','Hessian':'G_second=-Var_N/4',
   'fixed_volume_radius':'L F_prime=B_local+r/2-(PhiV/L^2) Var_N at a stationary point'},
 'reflection_Gram_example':str(concrete),
 'massive_direct_integral_checks':{'W_error':bw+C*cm,'pressure_error':bd-bw-C*qm,'Hessian_error':bdd+C*pm},
 'reference':{'N0':N0,'Q0':Q0,'P0':P0,'r0':r0,'R0':R0,'PhiV':PV0,
              'local_bracket':Blocal0,'canonical_fixed_volume_Hessian':canonical_H,
              'kappa_squared':kap0,'cutoff_L0':100,
              'gravity_loop_power_counting_14_kappa2_cutoff3':14*kap0*100**3},
 'open_box_certificate':{
   'L_interval':['0.99','1.01'],'N1_interval':'N0+[-0.001,+0.001]',
   'N2_over_N1_interval':['1.05','1.20'],'prior_odds_interval':['0.5','2'],
   'unchanged_PhiV':True,'unchanged_kappa2':True,'fixed_pair_mass_L0':2,
   'outward_rounded_canonical_derivative_lower':derivative_lower,
   'posterior_exponent_lower':posterior_exponent_lower,
   'mixture_variance_derivative_log_bound':var_force_log_upper,
   'endpoint_sign_margin_lower':endpoint_margin,
   'local_radion_bracket_lower':local_bracket_lower,
   'baseline_mixture_shift_bound':'0 < L_mixture-1 < exp(-1e25)'},
 'coupling_response':coupling_points,'finite_spectrum_thresholds':thresholds,
 'continuous_prior':{
   'exact_specialization':'Uniform density on [N1,N2], canonical oscillator measure.',
   'general_theorem_assumptions':'Positive C1 density on [N1,N2], support endpoint N1>0, d(log rho)/dN <= M.',
   'log_slope_bound_M':log_slope_bound,
   'minimum_classical_norm_K':kmin,
   'posterior_tail_rate_lower':rate_min,
   'mean_source_displacement_upper':continuous_force_bound,
   'radius_derivative_correction_upper':continuous_derivative_bound,
   'local_radion_bracket_lower':continuous_local_lower,
   'baseline_radius_displacement_upper':continuous_baseline_displacement,
   'scaling':'O(1/PhiV), distinct from exponential suppression for a separated discrete sector.',
   'independent_uniform_density_integrals':uniform_integral_checks},
 'scope_limits':[
   'Fixed-background RP is proved by positive mixing of canonical RP measures, not by positive covariance alone.',
   'The scalar mixture has no hard norm constraint.',
   'The exact bulk-shift identity still depends on a fixed-volume or pointwise volume-form ensemble.',
   'A separate theorem audits the possible reflection-positivity cost of fixed volume.',
   'The leading five-graviton winding count is not a full off-shell gravitational determinant.',
   'The small curvature and prior couplings remain supplied data; no observed-value selection is claimed.',
   'Local EFT power counting does not establish a full gravitational contour, all-loop completion, or ultraviolet theory.'],
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
}
(HERE/'positive_mixture_results.json').write_text(json.dumps(convert(result),indent=2)+'\n')
print(f'PASS {len(checks)} exact, integral and interval checks')
print('Positive canonical mixture: G_second=-Var(N)/4.')
print('Certified radius derivative lower bound: '+mp.nstr(derivative_lower,18))
print('Certified open-box local mass bracket lower bound: '+mp.nstr(local_bracket_lower,18))
print('The scalar positivity repair does not by itself establish the volume/gravity completion.')
