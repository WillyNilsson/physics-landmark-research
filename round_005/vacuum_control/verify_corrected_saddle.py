#!/usr/bin/env python3
"""Round-005 fixed-flux correction and bounded scalar-control audit.

This verifies the stated reduced one-loop functional, not a full gravitational
effective action. It deliberately tests the source derivative that invalidates
the proposed few-species quantum-control shortcut.
"""
from pathlib import Path
import hashlib
import json
import mpmath as mp
import sympy as s

HERE = Path(__file__).resolve().parent
mp.mp.dps = 75
checks = []


def zero(name, expr):
    value = s.simplify(expr)
    assert value == 0, (name, value)
    checks.append(name)


# One consistent Euclidean functional, before any multiplier is eliminated.
v, L, eta, Z, C, kap = s.symbols('v L eta Z C kap', positive=True)
K, D, Sig, Th, rho0, V = s.symbols('K D Sig Th rho0 V', real=True)
PQ, P1, PG, Pe = s.symbols('PhiQ Phi1 PhiG Phieta', real=True)
E = 64*s.pi**2
R = s.sqrt(384*s.pi**2/v)
Wfun = s.Function('W')(L,D,eta,R,Sig,Th)
U = (rho0-Sig)*L+D*eta-K*(eta-L)**2/(2*L)+Z/(2*L)+Wfun
I = -v*L*R/(2*kap)+v*U-E*Th*eta+(V-D)*PQ+Sig*P1+Th*PG+eta*Pe
WR = s.Subs(s.Derivative(s.Function('W')(L,D,eta,s.Symbol('r'),Sig,Th),s.Symbol('r')),s.Symbol('r'),R)
zero('global_D_variation_contains_W_D',s.diff(I,D)-(v*(eta+s.diff(Wfun,D))-PQ))
zero('global_Sigma_variation_contains_W_Sigma',s.diff(I,Sig)-(v*(-L+s.diff(Wfun,Sig))+P1))
zero('global_Theta_variation_contains_W_Theta',s.diff(I,Th)-(v*s.diff(Wfun,Th)-E*eta+PG))
zero('global_eta_variation',s.diff(I,eta)-(v*s.diff(U,eta)-E*Th+Pe))
zero('radius_variation_at_fixed_four_volume',s.diff(I,L)-v*(s.diff(U,L)-R/(2*kap)))
zero('metric_variation_includes_curvature_derivative',s.diff(I,v)-(U-R*WR/2-L*R/(4*kap)))

N = Z-K*eta**2
T = N+eta*L*(K+D)
d = s.symbols('d',real=True)
W1 = -C*(d+(N/T)**2)/L**4
zero('flat_one_loop_source_derivative',s.diff(W1,D)-2*C*eta*N**2/(L**3*T**3))
zero('flat_one_loop_multiplier_Hessian',s.diff(W1,D,2)+6*C*eta**2*N**2/(L**2*T**4))
zero('canonical_point_source_derivative',s.diff(W1,D).subs(D,-K)-2*C*eta/(N*L**3))

# The general quartic figure-eight is enough to get the complete scalar
# two-loop D derivative at A=-eta(K+D)=0. The cubic sunset is O(A^2).
x = s.symbols('x',positive=True)
Tc = s.symbols('Tc',positive=True)
ac = C*x**2/L**5
bc = -4*C*x/L**5
W2fig = (x-1)*L**3/Tc*(3*ac**2-2*ac*bc)
zero('quartic_figure_eight_value',W2fig-C**2*(x-1)*x**3*(3*x+8)/(Tc*L**7))
W2orig = W2fig.subs({x:N/T,Tc:T},simultaneous=True)
zero('complete_two_loop_source_at_canonical_point',
     s.diff(W2orig,D).subs(D,-K)+11*C**2*eta/(N**2*L**6))
zero('two_loop_vacuum_value_at_canonical_point',W2orig.subs(D,-K))

# Wick contractions of X/X0. Negative b here is a finite winding contraction
# after zero-winding subtraction, not a probability covariance.
q, pp, eps = s.symbols('q pp eps')
expanded=s.series(s.sqrt((1+eps*q)**2+eps**2*pp),eps,0,7).removeO().expand()
zero('square_root_quartic_coefficient',expanded.coeff(eps,4)-(q*q*pp/2-pp*pp/8))
zero('square_root_sixth_coefficient',expanded.coeff(eps,6)-(q**4*pp/2-3*q*q*pp*pp/4+pp**3/16))
loop_coefficients=[]
for order in range(1,7):
    coefficient=0
    for transverse_pairs in range(1,order+1):
        normal_pairs=order-transverse_pairs
        coefficient += (s.binomial(s.Rational(1,2),transverse_pairs)
          *s.binomial(1-2*transverse_pairs,2*normal_pairs)
          *2**transverse_pairs*s.rf(2,transverse_pairs)
          *s.factorial2(2*normal_pairs-1)*(-4)**normal_pairs)
    loop_coefficients.append(int(s.simplify(coefficient)))
assert loop_coefficients==[2,-11,180,-4875,183750,-8859375]
checks.append('six_composite_source_Wick_coefficients')

# Full zero-mode reduction determines contact and radius-exchange vertices.
t, B2, AA, NN, M4 = s.symbols('t B2 AA NN M4', positive=True)
matter=-NN/(2*L*t**3)-NN*L*B2/2+AA/t**2*s.sqrt(1+L**2*t**3*B2)
T0=NN-AA*L
zero('zero_mode_quadratic_normalization',s.diff(matter,B2).subs(B2,0)+L*(NN-AA*L*t)/2)
zero('zero_mode_quartic_contact',s.diff(matter,B2,2).subs({B2:0,t:1})/2+AA*L**4/8)
zero('radius_Goldstone_cubic_vertex',s.diff(matter,B2,t).subs({B2:0,t:1})-AA*L**2/2)
ss, zcos = s.symbols('s zcos',real=True)
amp=-(x-1)*L/(4*Tc)*(ss**2+(-ss*(1-zcos)/2)**2+(-ss*(1+zcos)/2)**2)
a0=s.integrate(amp,(zcos,-1,1))/(32*s.pi)
zero('decoupling_elastic_partial_wave',a0+5*(x-1)*L*ss**2/(192*s.pi*Tc))

# Gaussian paired fermion coefficients: rank -8, effective a1=2R/3.
rr=s.symbols('R',real=True)
zero('paired_Dirac_effective_heat_coefficient',-2*4*(rr/6-rr/4)-2*rr/3)
zero('paired_Dirac_DR_bulk_threshold',-8/(120*s.pi**2)+1/(15*s.pi**2))


Cn=3*mp.zeta(5)/(4*mp.pi**2)


def kernels(zv):
    if zv==0:return mp.mpf(1),mp.mpf(5),mp.mpf(20)
    ev=mp.exp(-zv)
    poly={j:mp.polylog(j,ev) for j in range(1,6)}
    norm=mp.zeta(5)
    return ((poly[5]+zv*poly[4]+zv*zv*poly[3]/3)/norm,
      (5*poly[5]+5*zv*poly[4]+2*zv*zv*poly[3]+zv**3*poly[2]/3)/norm,
      (20*poly[5]+20*zv*poly[4]+9*zv*zv*poly[3]
       +mp.mpf(7)*zv**3*poly[2]/3+zv**4*poly[1]/3)/norm)


n0=mp.mpf(2)
e0=mp.mpf('.8')
eta0=mp.mpf(2)
Z0=Cn/e0
N0=n0*Z0
K0=(Z0-N0)/eta0**2
D0=-K0
M0=mp.mpf(2)
kap0=mp.mpf('1e-12')
Q0=30-8*kernels(M0)[1]
P0=120-8*kernels(M0)[2]
r0=-n0+e0*Q0
R0=4*kap0*Z0*r0
v0=384*mp.pi**2/R0**2
source_u=2*Cn/N0
hflux=1+source_u


def Ubase(l,ee,dd,mh=None):
    nn=Z0-K0*ee**2
    tt=nn+ee*l*(K0+dd)
    xx=nn/tt
    boson_mass=0 if mh is None else kernels(mh*l)[0]
    ww=-Cn*(5+xx**2-8*kernels(M0*l)[0]+boson_mass)/l**4
    return dd*ee-K0*(ee-l)**2/(2*l)+Z0/(2*l)+ww


rho_f=Z0*r0-Ubase(1,eta0,D0)
assert rho_f>0 and Q0>0 and P0<Q0 and r0>0
b0=mp.diff(lambda ee:Ubase(1,ee,D0),eta0)
theta0=b0*v0/(64*mp.pi**2)
PhiQ=v0*eta0*hflux
Phi1=v0
PhiG=64*mp.pi**2*eta0


# Divide I by v0 and scale v=v0*w, b=64pi^2 Theta/v0. The six-dimensional
# Hessian is then numerically well scaled, with all multiplier equations kept.
def normalized_action(w,l,ee,dd,rho,b):
    return (-l*R0*mp.sqrt(w)/(2*kap0)
      +w*(rho*l+Ubase(l,ee,dd))-b*ee
      -dd*eta0*hflux-rho+b*eta0)


point=(mp.mpf(1),mp.mpf(1),eta0,D0,rho_f,b0)
stationarity=[]
for i in range(6):
    orders=tuple(1 if j==i else 0 for j in range(6))
    stationarity.append(mp.diff(normalized_action,point,orders))
assert max(map(abs,stationarity))<mp.mpf('1e-65')
checks.append('all_six_corrected_homogeneous_stationarity_equations')
H=mp.matrix(6)
for i in range(6):
    for j in range(6):
        orders=[0]*6;orders[i]+=1;orders[j]+=1
        H[i,j]=mp.diff(normalized_action,point,tuple(orders))
detH=mp.det(H)
assert abs(detH)>mp.mpf('1e-6')
checks.append('corrected_six_variable_Hessian_is_nondegenerate')


def corrected_geometry(mh):
    def x_from_l(l):return l*(n0*(hflux*l-1)/(2*e0))**(mp.mpf(1)/3)
    def eq(l):
        xx=x_from_l(l)
        qq=25+7*xx**2-2*xx**3-8*kernels(M0*l)[1]
        if mh is not None:qq+=kernels(mh*l)[1]
        return -n0/xx+e0*qq/l**3-r0*l**mp.mpf('2.5')
    l=mp.findroot(eq,(mp.mpf('.7'),mp.mpf('1.01')))
    xx=x_from_l(l)
    rr=r0*l**mp.mpf('2.5')
    pp=100+42*xx**2-28*xx**3+6*xx**4-8*kernels(M0*l)[2]
    if mh is not None:pp+=kernels(mh*l)[2]
    bracket=n0-e0*pp/l**3-2*rr
    dd=(N0/xx-N0)/(eta0*l)-K0
    rho=R0*mp.sqrt(l)/(4*kap0)-Ubase(l,eta0,dd,mh)/l
    b=mp.diff(lambda ee:Ubase(l,ee,dd,mh),eta0)/l
    lambda_q=D0-dd
    bulk=0 if mh is None else mh**5/(120*mp.pi**2)
    sigma=rho_f+bulk-rho
    vratio=1/l
    assert xx>0 and bracket>0 and l>1/hflux
    assert abs(eq(l))<mp.mpf('1e-65')
    assert abs((1+2*e0*xx**3/(n0*l**3))/l-hflux)<mp.mpf('1e-65')
    # Explicitly recheck the altered six-variable functional, at unchanged flux.
    def shifted_action(w,ll,ee,ddd,rhor,bb):
        return (-ll*R0*mp.sqrt(w)/(2*kap0)
          +w*(rhor*ll+Ubase(ll,ee,ddd,mh))-bb*ee
          -ddd*eta0*hflux-rhor+bb*eta0)
    sp=(vratio,l,eta0,dd,rho,b)
    residuals=[]
    for i in range(6):
        orders=tuple(1 if j==i else 0 for j in range(6))
        residuals.append(mp.diff(shifted_action,sp,orders))
    assert max(map(abs,residuals))<mp.mpf('1e-60')
    return {'extra_scalar_M_L0':mh,'L_over_L0':l,'x':xx,'R_over_R0':mp.sqrt(l),
      'radion_mass_bracket':bracket,'Lambda_shift':lambda_q,'Sigma':sigma,
      'Theta_times_64pi2_over_v0':b,'max_normalized_stationarity_residual':max(map(abs,residuals)),
      'unchanged_fluxes':True,'unchanged_geometry':mh is None}


thresholds=[corrected_geometry(m) for m in [None,mp.mpf(0),mp.mpf(1),mp.mpf(5),mp.mpf(10),mp.mpf(30)]]
checks.append('six_corrected_fixed_flux_threshold_saddles')
two=-11*(Cn/N0)**2
three=180*(Cn/N0)**3
bound=mp.mpf(11)/(2*Q0)
assert abs(two)/source_u>bound>1
checks.append('canonical_pair_entire_dS_window_fails_small_two_loop_source_ratio')

# Ordinary-speed proper-time tail bounds on W, pressure Q and Hessian P.
# For Lambda L >= sqrt(6), each displayed Hessian tail integrand is positive.
def tails(cut):
    def summ(alpha):
        return sum(mp.gammainc(alpha,w*w*cut*cut/4,mp.inf)/w**5
          for w in range(1,21))/(mp.gamma(mp.mpf('2.5'))*mp.zeta(5))
    tw=summ(mp.mpf('2.5'))
    tq=2*summ(mp.mpf('3.5'))
    tp=4*summ(mp.mpf('4.5'))-6*summ(mp.mpf('3.5'))
    # Upper bound on remaining positive series, monotonic incomplete gamma.
    w=21
    remainder=(mp.gammainc(mp.mpf('4.5'),w*w*cut*cut/4,mp.inf)
      /(mp.gamma(mp.mpf('2.5'))*mp.zeta(5))*mp.mpf(1)/(4*20**4))
    return {'cutoff_L':cut,'W_tail':tw,'Q_tail':tq,'P_tail':tp,
      'conservative_sum_remainder_bound':remainder*10}


tail_table=[tails(mp.mpf(c)) for c in ['6','7','8','10']]
assert tail_table[2]['W_tail']<mp.mpf('6e-6')
assert tail_table[2]['P_tail']<mp.mpf('.0062')
checks.append('proper_time_tail_bounds_include_radius_derivatives')

replicas=[]
for p in [1,100,1000]:
    nn=N0*p
    delta=mp.mpf('.001')
    xx=1+delta
    tt=nn/xx
    esc=(96*mp.pi*tt/(5*delta))**mp.mpf('.25')
    cut=mp.mpf(8)
    replicas.append({'p':p,'Maxwell_fields':2*(p-1),'Dirac_fields':2*p,
      'canonical_polarizations':14*p,'N_L3':nn,'canonical_source_u':source_u/p,
      'canonical_two_loop_source':two/p**2,'canonical_three_loop_source':three/p**3,
      'nearby_x_for_scattering_diagnostic':xx,'elastic_partial_wave_scale_L':esc,
      'abs_a0_at_EcmL_16':5*delta*16**4/(192*mp.pi*tt),
      'hard_spherical_cutoff_total_gradient_variance_over_background2':
       cut**5/(60*mp.pi**3*nn),
      'certified_all_order_control':False})


def clean(value):
    if isinstance(value,dict):return {k:clean(vv) for k,vv in value.items()}
    if isinstance(value,list):return [clean(vv) for vv in value]
    if isinstance(value,mp.mpf):return mp.nstr(value,50)
    return value


result={'status':'Correction and bounded reduced-action/control results; PC-109 remains open.',
 'check_count':len(checks),'checks':checks,'sympy_version':s.__version__,'mpmath_version':mp.__version__,
 'supersedes':'Round004 classical geometric constraints may not be imposed unchanged on a multiplier-dependent one-loop effective action.',
 'reference':{'L':1,'eta':eta0,'n':n0,'e':e0,'x':1,'M_L':M0,'Z':Z0,'N':N0,'K':K0,'D':D0,
  'kappa5_squared':kap0,'rho_f':rho_f,'R':R0,'four_volume':v0,'Theta':theta0,
  'PhiQ':PhiQ,'Phi1':Phi1,'PhiG':PhiG,'Phi_eta':0,
  'Q_kernel':Q0,'P_kernel':P0,'r':r0,'area_response_u':source_u,
  'normalized_six_variable_Hessian_determinant':detH,
  'max_stationarity_residual':max(map(abs,stationarity))},
 'fixed_flux_thresholds':thresholds,
 'composite_source':{'coefficients_in_C_over_NL3':loop_coefficients,'one_loop':source_u,
  'two_loop':two,'three_loop':three,'two_over_one_absolute':abs(two)/source_u,
  'entire_canonical_dS_window_ratio_lower_bound':bound,
  'scheme':'Flat weak-gravity limit; dimensional regularization with zero-winding local contractions subtracted and the displayed renormalized action. Matching counterterms remain an EFT obligation.'},
 'proper_time_cutoff_diagnostics':tail_table,'replicated_spectrum_diagnostics':replicas,
 'full_solution':False,'full_off_shell_gravity_determinant':False,'few_species_controlled':False,
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(HERE/'corrected_saddle_results.json').write_text(json.dumps(clean(result),indent=2)+'\n')
print('PASS:',len(checks),'corrected-saddle and bounded-control checks')
print('Reference corrected area ratio:',mp.nstr(hflux,15))
print('All six reference equations residual:',mp.nstr(max(map(abs,stationarity)),8))
print('Small-spectrum one/two/three-loop source terms:',*[mp.nstr(t,12) for t in (source_u,two,three)])
print('Canonical dS two-/one-loop ratio lower bound:',mp.nstr(bound,15))
print('Fixed-flux threshold saddles:',len(thresholds))
print('Wrote corrected_saddle_results.json')
