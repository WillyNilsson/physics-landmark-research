#!/usr/bin/env python3
"""PC-109, round 002: symbolic action and background checks.

This is not an official Physics Commons verifier or a proof-assistant proof.
It does not assert that the hypothetical softened theory is fully ghost free.
"""
from __future__ import annotations

import json
from pathlib import Path
import mpmath as mp
import sympy as s

HERE=Path(__file__).resolve().parent
OLD=next((base/'vacuum_energy' for base in
          (HERE.parents[1]/'round_001',
           HERE.parents[1]/'physics_landmarks_20261211')
          if (base/'vacuum_energy'/'results.json').is_file()),None)
if OLD is None:
    raise FileNotFoundError('Expected round_001/vacuum_energy/results.json or the original scratch round-001 data.')


def symbolic_checks():
    L,k,V,W,W1,R,f2=s.symbols('L k V W W1 R f2',nonzero=True)
    U=L*V+W
    Up=V+W1
    # Product-background metric and lapse equations, f real and k=kappa_5^2>0.
    equations=[R/4-f2/2-k*U/L,R/2-f2/2-k*Up]
    sol=s.solve(equations,[R,f2],dict=True)[0]
    assert s.simplify(sol[R]-4*k*(W1-W/L))==0
    assert s.simplify(sol[f2]-2*k*(-V+W1-2*W/L))==0
    station={W1:2*W/L}
    assert s.simplify(sol[R].subs(station)-4*k*W/L)==0
    assert s.simplify(sol[f2].subs(station)+2*k*V)==0
    rho=s.simplify(L/k*sol[R]/4)
    assert s.simplify(rho-(L*W1-W))==0

    # Finite-potential softening: P(Xi)=Xi^2/(2K).
    Xi,K,Delta,q,eta,rho_f=s.symbols('Xi K Delta q eta rho_f',nonzero=True)
    P=Xi**2/(2*K)
    deltaP=s.expand(P.subs(Xi,Xi+Delta)-P)
    assert s.diff(deltaP,Xi)==Delta/K
    aux=Xi*(q-1)-P
    Xi_elim=s.solve(s.diff(aux,Xi),Xi)[0]
    aux_elim=s.simplify(aux.subs(Xi,Xi_elim))
    assert s.simplify(aux_elim-K*(q-1)**2/2)==0
    # Unit coordinate circumference; eta is the global proper-distance density.
    Usoft=rho_f*L+eta*V-K*(eta-L)**2/(2*L)
    eta_sol=s.solve(s.diff(Usoft,eta),eta)[0]
    assert s.simplify(eta_sol-L*(1+V/K))==0
    rhof_flat=-V-V**2/(2*K)
    # Derivatives must be taken at fixed eta BEFORE imposing its global equation.
    Usoft_L=s.diff(Usoft,L)
    Usoft_LL=s.diff(Usoft_L,L)
    on={eta:eta_sol,rho_f:rhof_flat}
    assert s.simplify(Usoft.subs(on))==0
    assert s.simplify(Usoft_L.subs(on))==0
    stiffness=s.simplify(Usoft_LL.subs(on))
    assert s.simplify(stiffness+K*(1+V/K)**2/L)==0
    # Canonical 4D circle radion: dL/dphi=sqrt(2/3)*L/M4, M4^2=L/k.
    canonical_mass2=s.simplify(s.Rational(2,3)*L*k*stiffness)
    assert s.simplify(canonical_mass2+s.Rational(2,3)*k*K*(1+V/K)**2)==0

    # Homogeneous cancellation survives this deformation, although the original
    # arbitrary-matter shift law does not.  Hold eta fixed in each derivative.
    Usoft_W=Usoft+W
    eta_constraint=s.diff(Usoft_W,eta)
    Us=s.simplify(Usoft_W.subs(eta,eta_sol))
    Usp=s.simplify((s.diff(Usoft,L)+W1).subs(eta,eta_sol))
    soft_equations=[R/4-k*Us/L,R/2-k*Usp]
    soft_sol=s.solve(soft_equations,[R,rho_f],dict=True)[0]
    assert s.simplify(soft_sol[R]-4*k*(W1-W/L))==0
    assert s.simplify(soft_sol[rho_f]-(-V-V**2/(2*K)+W1-2*W/L))==0

    # Khoron principal part on a fixed flat product background.  epsilon counts
    # perturbations, py=partial_y pi, p4sq=eta^{mu nu}partial_mu pi partial_nu pi.
    # X=sqrt((1+epsilon*py)^2+epsilon^2*p4sq), in N0=1 coordinates.
    eps,py,p4sq=s.symbols('epsilon py p4sq',real=True)
    Q0=1+V/K
    Q=s.series(Q0*s.sqrt((1+eps*py)**2+eps**2*p4sq),eps,0,3).removeO()
    scalar_density=-V*Q+K*(Q-1)**2/2
    quad=s.simplify(s.expand(s.series(scalar_density,eps,0,3).removeO()).coeff(eps,2))
    assert s.simplify(quad-K*Q0**2*py**2/2)==0
    assert s.diff(quad,p4sq)==0

    # Stress of a general local leaf theory after Xi=V+chi.  Its dynamical
    # tangential stress is multiplied by Q.  For the quadratic deformation,
    # only a chi^2/(2K) remainder appears beyond the homogeneous vacuum term.
    chi=s.symbols('chi',real=True)
    qchi=1+(V+chi)/K
    Pchi=(V+chi)**2/(2*K)
    tangential_vac=s.expand(-V*qchi+(V+chi)*(qchi-1)-Pchi)
    normal_vac=s.expand(-(V+chi)-Pchi)
    assert s.simplify(tangential_vac-(-V-V**2/(2*K)+chi**2/(2*K)))==0
    assert s.simplify(normal_vac-(-V-V**2/(2*K)-Q0*chi-chi**2/(2*K)))==0

    # Show that a nonlinear P fails the standard shift law for nonconstant Xi.
    example_delta=deltaP.subs({K:-2,Delta:s.Rational(1,10)})
    contrast=s.simplify(example_delta.subs(Xi,-1)-example_delta.subs(Xi,s.Rational(-1,2)))
    assert contrast==s.Rational(1,40)

    # Optional top-form counterterm repair, with a new spacetime constant Lambda.
    Lam,Lm,chi=s.symbols('Lam Lm chi',real=True)
    Pc=s.Function('P')
    dens=q*Lm+Xi*(q-1)+Lam-Pc(Xi-Lam)
    shifted=dens.subs({Lm:Lm-Delta,Xi:Xi+Delta,Lam:Lam+Delta},simultaneous=True)
    assert s.simplify(shifted-dens)==0
    dens_chi=s.expand(dens.subs(Xi,chi+Lam))
    expected=q*(Lm+Lam)+chi*(q-1)-Pc(chi)
    assert s.simplify(dens_chi-expected)==0

    # The formal counterterm shift does not select the residual d=V-Lambda.
    d=s.symbols('d',real=True)
    cancellation_eq=s.Eq(rho_f+d+d**2/(2*K),0)
    residual_roots=s.solve(cancellation_eq,d)

    return {
      'product_equations': [str(e) for e in equations],
      'product_solution': {str(a):str(b) for a,b in sol.items()},
      'physical_effective_density':str(rho),
      'stationary_W_background':{'R4':str(s.simplify(sol[R].subs(station))),'f_squared':str(s.simplify(sol[f2].subs(station)))},
      'quadratic_softening':{'P':str(P),'shift_difference':str(deltaP),'field_dependent_shift_derivative':str(s.diff(deltaP,Xi)), 'auxiliary_elimination':str(aux_elim),'Jordan_potential':str(Usoft),'eta_on_homogeneous_background':str(eta_sol),'flat_flux_density':str(rhof_flat),'Jordan_second_derivative_at_fixed_eta':str(stiffness),'conditional_canonical_radion_mass_squared':str(canonical_mass2),'two_point_shift_contrast_exact':str(contrast),'with_finite_W_background':{str(a):str(b) for a,b in soft_sol.items()},'fixed_metric_khoron_quadratic_density':str(quad),'khoron_quadratic_tangential_coefficient':'0','tangential_vacuum_stress_coefficient':str(tangential_vac),'normal_vacuum_stress_coefficient':str(normal_vac),'dynamical_matter_stress_multiplier':str(qchi)},
      'counterterm_repair':{'density':str(dens),'in_chi_variables':str(dens_chi),'shift_residual':'0','unselected_residual_parameter':'d=V-Lambda','flat_background_relation':str(cancellation_eq),'possible_residual_roots':[str(t) for t in residual_roots]},
      'scope':'Background and restricted-action identities only. Original exact projectability lacks the ordinary local radion. Softened-mode mass is conditional on the usual positive circle-radion kinetic term; all constraint/khoron modes are not audited.'
    }


def numeric_background():
    mp.mp.dps=120
    old=json.loads((OLD/'results.json').read_text())
    # Reuse only the specified mathematical potential and parameter, not old code.
    a=mp.mpf(old['two_threshold_radion']['a'])
    r=mp.mpf(old['two_threshold_radion']['positive_minimum']['r'])
    def C(x):
        z=mp.exp(-x)
        return mp.polylog(5,z)+x*mp.polylog(4,z)+x*x*mp.polylog(3,z)/3
    def g(x): return 2*C(r*x)-C(x)
    def red(x): return a/x**9+g(x)/x**6
    x=mp.findroot(lambda x:mp.diff(red,x),(mp.mpf('109.69'),mp.mpf('109.70')))
    def W(L): return a/L**7+g(L)/L**4
    w=W(x);wp=mp.diff(W,x)
    k=mp.mpf(1);v=mp.mpf(-1)
    R=4*k*(wp-w/x)
    flux2=2*k*(-v+wp-2*w/x)
    U=v*x+w;up=v+wp
    metric_res=R/4-flux2/2-k*U/x
    lapse_res=R/2-flux2/2-k*up
    assert R>0 and flux2>0
    assert abs(metric_res)<mp.mpf('1e-110')
    assert abs(lapse_res)<mp.mpf('1e-110')
    assert abs(wp-2*w/x)<mp.mpf('1e-110')
    # A homogeneous softened background with the same small positive curvature.
    # These are arbitrary dimensionless algebra-check parameters, not EFT data.
    K=mp.mpf('-2');q0=1+v/K;eta=x*q0
    rhof_soft=-v-v*v/(2*K)+wp-2*w/x
    Usoft=rhof_soft*x+eta*v-K*(eta-x)**2/(2*x)+w
    Usoft_prime=rhof_soft+K*eta*eta/(2*x*x)-K/2+wp
    soft_metric=R/4-k*Usoft/x
    soft_lapse=R/2-k*Usoft_prime
    assert abs(soft_metric)<mp.mpf('1e-110')
    assert abs(soft_lapse)<mp.mpf('1e-110')
    assert q0>0 and rhof_soft>0
    stiffening=-mp.mpf(2)/3*k*K*q0*q0
    assert abs(stiffening-3)<mp.mpf('1e-110')
    f=lambda y:mp.nstr(y,65)
    return {'units':'dimensionless illustrative normalization m=B=kappa_5^2=1; not a cosmological prediction','V_bulk':f(v),'a':f(a),'r':f(r),'L':f(x),'W':f(w),'W_prime':f(wp),'R4':f(R),'curvature_times_L_squared':f(R*x*x),'flux_squared':f(flux2),'metric_equation_residual':f(metric_res),'lapse_equation_residual':f(lapse_res),'meaning':'The round-001 stationary point satisfies the constant-product background equations with real flux when V_bulk=-1. This does not create an admissible local radius perturbation in the exactly projectable theory.','softened_background':{'K':f(K),'Q0':f(q0),'eta':f(eta),'flux_density':f(rhof_soft),'metric_residual':f(soft_metric),'lapse_residual':f(soft_lapse),'conditional_added_radion_mass_squared':f(stiffening),'caveat':'Arbitrary dimensionless parameters used to test algebra. The full khoron/metric spectrum, EFT cutoff and quantum action are not established.'}}


def main():
    out={'problem':'PC-109','round':2,'claim':'Restricted action-compatibility results; no full solution and no confirmed novelty','versions':{'sympy':s.__version__,'mpmath':mp.__version__},'symbolic':symbolic_checks(),'old_candidate_background':numeric_background()}
    HERE.joinpath('action_results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__=='__main__': main()
