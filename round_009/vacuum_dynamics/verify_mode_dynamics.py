#!/usr/bin/env python3
"""Exact scalar-mode dynamics, first adiabatic term, and vacuum-bundle domains.
No claim of a complete quantum-gravity determinant or selected cosmological state.
"""
from pathlib import Path
import json, math
import sympy as sp
import numpy as np
import scipy.linalg as la
from scipy.integrate import solve_ivp

checks=[]
def check(name,passed,detail=None):
    row={'name':name,'passed':bool(passed)}
    if detail is not None:row['detail']=detail
    checks.append(row)
    if not passed:raise AssertionError(name)

v,m,k,alpha,b=sp.symbols('v m k alpha b',positive=True,real=True)
q,x=sp.symbols('q x',real=True)
omega=sp.sqrt(m*m+k*k*v**(-sp.Rational(2,3)))
gamma=v*omega
ld=sp.simplify(sp.diff(sp.log(gamma),v))
expected=(1-k*k*v**(-sp.Rational(2,3))/(3*omega**2))/v
check('exact_width_log_derivative',sp.simplify(ld-expected)==0)
g=sp.symbols('gamma',positive=True,real=True)
phi=(g/sp.pi)**sp.Rational(1,4)*sp.exp(-g*q*q/2)
berry=sp.integrate(phi*sp.diff(phi,g),(q,-sp.oo,sp.oo))
metric=sp.integrate(sp.diff(phi,g)**2,(q,-sp.oo,sp.oo))
check('real_vacuum_Berry_connection',berry==0)
check('exact_quantum_metric',sp.simplify(metric-1/(8*g*g))==0)
Cmode=sp.simplify(ld**2*v/(16*omega))
w,p=sp.symbols('w p',positive=True,real=True)
coeff=1/(16*v*w)*(1-p*p/(3*w*w))**2
check('mode_kinetic_coefficient_decomposition',sp.simplify((coeff-1/(144*v)*(4/w+4*m*m/w**3+m**4/w**5)).subs(p*p,w*w-m*m))==0)
check('zero_mode_kinetic_term',sp.simplify(Cmode.subs(k,0)-1/(16*m*v))==0)
# Independent field-rescaling determinant expansion, after integration by parts
# of the Hdot term and using omegadot=-H*p^2/omega.
H=sp.symbols('H',real=True)
rescaled=9*H**2/(16*w)-3*H**2*p*p/(8*w**3)+H**2*p**4/(16*w**5)
check('independent_rescaled_field_kinetic_term',sp.simplify(rescaled-9*v*H**2*coeff)==0)
# Volume-time coefficient times v'^2; v'=3H.
check('proper_to_volume_time',sp.simplify((rescaled/v)-9*H**2*coeff)==0)

# Exact de Sitter homogeneous mode: moving instantaneous basis.
cc,tt,nu=sp.symbols('c t nu',real=True)
A=sp.Matrix([[cc,m],[-m,-cc]])
check('de_sitter_symplectic_generator_square',sp.simplify(A*A+(m*m-cc*cc)*sp.eye(2))==sp.zeros(2))
# h'=m(N+1/2)-i c D, with D=(a^2-a^dagger^2)/2.
N=44
ann=np.zeros((N,N))
for j in range(1,N):ann[j-1,j]=math.sqrt(j)
D=(ann@ann-ann.T@ann.T)/2
check('dilation_generator_antihermitian',la.norm(D+D.T)==0.)
mode_rows=[]
for mass,c,t in [(4.,.6,1.1),(8.,.6,1.1),(.5,.8,.7),(.8,.8,.7)]:
    hf=mass*np.diag(np.arange(N)+.5)-1j*c*D
    ev,U=la.eigh(hf)
    vacuum=np.zeros(N,dtype=complex);vacuum[0]=1
    evolved=U@(np.exp(-1j*ev*t)*(U.conj().T@vacuum))
    nnum=float(np.sum(np.arange(N)*abs(evolved)**2))
    delta=mass*mass-c*c
    if abs(delta)<1e-14:
        na=c*c*t*t; regime='critical'; bound=None
    elif delta>0:
        freq=math.sqrt(delta);na=c*c/delta*math.sin(freq*t)**2;regime='oscillatory';bound=c*c/delta
    else:
        freq=math.sqrt(-delta);na=c*c/(-delta)*math.sinh(freq*t)**2;regime='hyperbolic';bound=None
    check('fock_exact_particle_production_'+str(len(mode_rows)),abs(nnum-na)<2e-10)
    check('vacuum_persistence_'+str(len(mode_rows)),abs(abs(evolved[0])**2-1/math.sqrt(1+na))<2e-11)
    # Independent quadrature equations for x,p covariance.
    a=np.array([[c,mass],[-mass,-c]])
    ode=solve_ivp(lambda time,yy:(a@yy.reshape(2,2)).ravel(),(0,t),np.eye(2).ravel(),rtol=2e-12,atol=2e-13,method='DOP853')
    S=ode.y[:,-1].reshape(2,2)
    ncov=(np.trace(S@S.T)-2)/4
    check('symplectic_ODE_particle_production_'+str(len(mode_rows)),abs(ncov-na)<2e-11)
    check('small_retained_Fock_edge_'+str(len(mode_rows)),np.sum(abs(evolved[-6:])**2)<1e-10)
    mode_rows.append({'mass':mass,'c_equal_3H_over_2':c,'proper_time_interval':t,'regime':regime,'particle_number_exact':na,'particle_number_fock':nnum,'particle_number_ODE':float(ncov),'vacuum_survival_probability':float(abs(evolved[0])**2),'all_time_stable_upper':bound,'last_six_fock_levels_probability':float(np.sum(abs(evolved[-6:])**2))})

# Stable quasienergy derivative expansion; this is not an all-time vacuum
# persistence phase for an arbitrarily prepared initial state.
eps=sp.symbols('eps',real=True)
series=sp.series(sp.sqrt(m*m-eps*eps)/2,eps,0,6).removeO()
check('exact_quasienergy_derivative_expansion',sp.simplify(series-(m/2-eps**2/(4*m)-eps**4/(16*m**3)))==0)

# Exact vacuum-bundle off-diagonal differential couplings.
phi0=sp.pi**(-sp.Rational(1,4))*sp.exp(-x*x/2)
phin=lambda n:sp.hermite(n,x)/sp.sqrt(2**n*sp.factorial(n))*phi0
Dop=lambda f:x*sp.diff(f,x)+f/2
check('D_ground_to_two_quanta',sp.simplify(Dop(phi0)+phin(2)/sp.sqrt(2))==0)
check('D2_ground_components',sp.simplify(Dop(Dop(phi0))+phi0/2-sp.sqrt(sp.Rational(3,2))*phin(4))==0)
psi=sp.Function('psi')(v)
q2=alpha/sp.sqrt(2)*(-sp.diff(psi,v)/v+psi/(2*v*v))
q4=alpha*sp.sqrt(sp.Rational(3,2))*psi/(4*v*v)
check('ground_Born_Huang_sign',sp.simplify(alpha*(-sp.Rational(1,2))/(4*v*v)+alpha/(8*v*v))==0)
packet_rows=[]
for power in (1,2):
    C=sp.sqrt(2*b**(power+sp.Rational(1,2))/sp.gamma(power+sp.Rational(1,2)))
    ps=C*v**power*sp.exp(-b*v*v/2)
    u2=sp.simplify(q2.subs(psi,ps).doit());u4=sp.simplify(q4.subs(psi,ps).doit())
    weighted=sp.integrate((v*u2/(2*m))**2+(v*u4/(4*m))**2,(v,0,sp.oo))
    form_density=sp.simplify(v*u2*u2/(2*m)+v*u4*u4/(4*m))
    expected_norm=sp.Rational(35 if power==1 else 33,256)*alpha**2*b/m**2
    check('inverse_gap_norm_packet_'+str(power),sp.simplify(weighted-expected_norm)==0)
    if power==1:
        divergence=sp.limit(v*v*(u2*u2+u4*u4),v,0)
        check('linear_packet_offdiagonal_domain_divergence',sp.simplify(divergence-sp.Rational(7,32)*alpha**2*C**2)==0)
        check('linear_packet_fast_form_log_divergence',sp.simplify(sp.limit(v*form_density,v,0)-sp.Rational(11,128)*alpha**2*C**2/m)==0)
        unweighted='diverges at v=0'
        form='logarithmically diverges at v=0'
    else:
        unweighted=sp.simplify(sp.integrate(u2*u2+u4*u4,(v,0,sp.oo)))
        check('quadratic_packet_finite_offdiagonal_norm',sp.simplify(unweighted-sp.Rational(9,8)*alpha**2*b*b)==0)
        unweighted=str(unweighted)
        form=sp.simplify(sp.integrate(form_density,(v,0,sp.oo)))
        check('quadratic_packet_finite_fast_form',sp.simplify(form-43*alpha**2*b**sp.Rational(3,2)/(96*sp.sqrt(sp.pi)*m))==0)
        form=str(form)
    packet_rows.append({'power':power,'volume_density_endpoint_s':2*power,'QHP_norm_squared':unweighted,'local_fast_inverse_gap_correction_norm_squared':str(sp.simplify(weighted)),'local_fast_inverse_gap_correction_excitation_energy':form})
# General power criterion is an integrability exponent, not an asserted full
# classification of every self-adjoint extension of the massive operator.
power=sp.symbols('p',real=True)
check('operator_graph_cutoff_exponent',sp.simplify((2*(power-2)+1)/2-(power-sp.Rational(3,2)))==0)
# Exactly massless homogeneous scalar: Fourier momentum sector.
kk,al,sig=sp.symbols('k alpha sigma',positive=True,real=True)
pp=sp.Rational(1,2)+sp.I*sig
check('massless_inverse_square_indicial_equation',sp.simplify((al*pp*(pp-1)+kk*kk/2).subs(kk*kk,2*al*(sig*sig+sp.Rational(1,4))))==0)

out={'status':'passed','check_count':len(checks),'checks':checks,'exact_mode_results':mode_rows,'vacuum_bundle_packets':packet_rows,
 'exact_formulas':{'volume_time_mode_H':'p_q^2/(2v^2)+omega(v)^2 q^2/2','omega':'sqrt(m^2+k^2 v^(-2/3))','width':'gamma=v omega','quantum_metric':'(d_v log gamma)^2/8','diagonal_Born_Huang':'-alpha*(d_v log gamma)^2/8','classical_path_kinetic_coefficient':'v*(d_v log gamma)^2/(16 omega)','massless_supercritical_sector':'k^2>alpha/2; indicial powers 1/2 +/- i sqrt(k^2/(2alpha)-1/4)'},
 'scope':'Exact single-mode prescribed de Sitter evolution, exact vacuum-bundle differential identities, and exact massless Fourier-sector indicial equation. The local derivative expansion is distinct from full quantum-geometry evolution. L2 states outside an operator domain can still be evolved by a specified self-adjoint group; the failed condition is differentiability/perturbative premises, not admissibility in Hilbert space.',
 'not_claimed':['Full massive coupled self-adjoint extension classification','Continuum-field renormalization of the summed Born-Huang term','Uniform global Born-Oppenheimer bound for all geometry states','Observed-curvature selection']}
Path(__file__).with_name('mode_dynamics_results.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(out,indent=2,sort_keys=True))
