#!/usr/bin/env python3
"""Global variation and finite-spectrum checks for the PC-109 continuation.

These are reduced-action identities and explicitly scoped loop diagnostics.
The fixed-metric winding expression is not the full off-shell gravitational
effective action. Formal values above an EFT cutoff are not predictions.
"""
from __future__ import annotations

import json
from pathlib import Path
import mpmath as mp
import sympy as s

HERE = Path(__file__).resolve().parent
mp.mp.dps = 90


def global_identities():
    L, eta, V, rho, k, R = s.symbols('L eta V rho k R', nonzero=True, real=True)
    q = eta/L
    F = s.Function('F')(q,V)
    W = s.Function('W')(L,eta,R)
    U = rho*L+L*F+W
    density = L*R/(2*k)-U
    metric = R/(4*k)-U/L+R*s.diff(W,R)/(2*L)
    # Constant-curvature metric equation for a general f(R) density.
    assert s.simplify(R*s.diff(density,R)-2*density+2*L*metric)==0
    radius = R/(2*k)-s.diff(U,L)
    auxiliary = s.diff(U,eta)
    curvature = R/(4*k)-(s.diff(W,L)+q*s.diff(W,eta)-W/L+R*s.diff(W,R)/(2*L))
    assert s.simplify(curvature-(radius-metric-q*auxiliary))==0
    flux = -F+s.diff(W,L)+q*s.diff(W,eta)-2*W/L+R*s.diff(W,R)/L
    assert s.simplify((rho-flux)-(curvature-metric))==0

    K,p,A=s.symbols('K p A',nonzero=True,real=True)
    q0=1+V/K
    f0=V+V**2/(2*K)
    mono=A*L**(-p)
    Rmono=4*k*(s.diff(mono,L)-mono/L)
    rhomono=-f0+s.diff(mono,L)-2*mono/L
    fixed_flux_identity=s.simplify(Rmono-4*k*(p+1)/(p+2)*(rhomono+f0))
    assert fixed_flux_identity==0
    sensitivity=s.diff(4*k*(p+1)/(p+2)*(rho+f0),V)
    assert s.simplify(sensitivity-4*k*(p+1)/(p+2)*q0)==0

    W0=s.Function('W0')(L)
    G=s.Function('G')(V)
    ward_family=W0+L*G
    assert s.diff(s.diff(ward_family,L)-ward_family/L,V)==0
    return {
        'general_action':'integral sqrt(-g) [ L R/(2 kappa5^2) - rho_f L - L F(eta/L,V) - W(L,eta,R) ]',
        'exact_curvature_identity':'R/(4 kappa5^2)=W_L+(eta/L)W_eta-W/L+R W_R/(2L)',
        'exact_flux_identity':'rho_f=-F+W_L+(eta/L)W_eta-2W/L+R W_R/L',
        'auxiliary_equation':'F_q+W_eta=0',
        'homogeneous_protection':'Terms L F(q,V), including arbitrary differentiable non-derivative corrections, drop out of the explicit curvature identity after the auxiliary equation. Their influence on selected q and global data remains.',
        'flat_leading_loop_shift_criterion':'At fixed L with the flux allowed to follow the background, dR1/dV=0 iff w(L,V)=W0(L)+L G(V), on a connected L,V domain.',
        'fixed_flux_monomial_relation':'For W=A(V)L^(-p), p>=0, R=4 kappa5^2 (p+1)/(p+2) [rho_f+V+V^2/(2K)] wherever a radius solution exists.',
        'fixed_flux_monomial_sensitivity':str(sensitivity),
        'scope':'Constant-product reduced action, including a specified W(R) dependence; omitted curvature invariants and metric-dependent global boundary terms must be treated separately. Fixed f is a defined ensemble, not a claim that every sequestering theory uses it.',
    }


def scalar_winding():
    L,eta,Z,C,k=s.symbols('L eta Z C k',positive=True)
    K,V=s.symbols('K V',real=True,nonzero=True)
    T=Z-K*eta**2+eta*L*(K+V)
    N=Z-K*eta**2
    W=-C*(N/T)**2/L**4
    q0=1+V/K
    on={eta:L*q0}
    a=-K*q0**2/Z
    b=a*L**2
    w=s.factor(W.subs(on))
    assert s.simplify(w+C*(L**-4+2*a*L**-2+a**2))==0
    R1=s.simplify(4*k*(s.diff(W,L)+eta/L*s.diff(W,eta)-W/L).subs(on))
    expected=4*k*C*(5+6*b+b**2)/L**5
    assert s.simplify(R1-expected)==0
    assert s.simplify(R1-4*k*(s.diff(w,L)-w/L))==0
    sensitivity=s.simplify(s.diff(R1,V))
    assert s.simplify(sensitivity+16*k*C*q0*(b+3)/(Z*L**3))==0
    deltaq_over_q=s.factor(s.diff(W,eta).subs(on)/(K*q0))
    assert s.simplify(deltaq_over_q+2*C*(b**2-1)/(Z*L**3))==0
    flux_correction=s.simplify((s.diff(W,L)+eta/L*s.diff(W,eta)-2*W/L).subs(on))
    assert s.simplify(flux_correction-2*C*(b+1)*(b+3)/L**5)==0
    ratio=s.simplify((R1/(4*k))/flux_correction)
    assert s.simplify(ratio-(b+5)/(2*(b+3)))==0
    return {
        'fixed_metric_kinetic_T':str(T),'fixed_metric_kinetic_N':str(N),
        'stable_domain':'T>0 and N>0; on the classical auxiliary solution, T=Z>0 and N=Z-K L^2 q0^2.',
        'finite_massless_scalar_winding':'W=-C (N/T)^2/L^4, C=3 zeta(5)/(4 pi^2), after subtracting the uncompactified local contribution.',
        'classical_auxiliary_solution':'q0=1+V/K, eta=L q0',
        'a_definition':'a=-K q0^2/Z; b=a L^2',
        'on_classical_path':'w=-C [L^-4+2 a L^-2+a^2]',
        'first_order_flat_curvature':'R1=4 kappa5^2 C (b^2+6b+5)/L^5',
        'vacuum_shift_sensitivity':'dR1/dV=-16 kappa5^2 C q0 (b+3)/(Z L^3)',
        'first_order_auxiliary_shift':'delta q/q0=-2 C (b^2-1)/(Z L^3)',
        'curvature_over_flux_correction':'[R1/(4 kappa5^2)]/delta rho_f=(b+5)/(2(b+3)), between 1/2 and 5/6 for b>=0.',
        'scope':'Exact Gaussian fixed-metric determinant on flat R4 times a circle. A controlled gravity-decoupling or short-curvature regime is required before using it as a contribution to a gravitational background. It is not the full coupled off-shell determinant.',
    }


def old_benchmark_diagnostic():
    prior=next((base/'vacuum_energy'/'action_results.json' for base in
                (HERE.parents[1]/'round_002',HERE.parents[1]/'physics_landmarks_002')
                if (base/'vacuum_energy'/'action_results.json').is_file()),None)
    if prior is None: raise FileNotFoundError('Expected round-002 action results alongside round 003')
    old=json.loads(prior.read_text())['old_candidate_background']
    L=mp.mpf(old['L']); W=mp.mpf(old['W'])
    k=mp.mpf(1);K=-mp.mpf(2);V=-mp.mpf(1);q=1+V/K
    Zmax=L*W
    Z=Zmax/2
    C=3*mp.zeta(5)/(4*mp.pi**2)
    b=-K*q*q*L*L/Z
    cy=mp.sqrt(1+b)
    M5=k**(-mp.mpf(1)/3)
    min_winding_momentum=mp.sqrt(1-K*q*q*L*L/Zmax)/L
    formal_W=-C*cy**4/L**4
    formal_deltaq=-2*C*(b*b-1)/(Z*L**3)
    assert min_winding_momentum>M5*mp.mpf('1e20')
    assert abs(formal_deltaq)>mp.mpf('1e100')
    return {
        'normalization':old['units'],
        'parameters':{'K':str(K),'V':str(V),'q0':str(q),'L':mp.nstr(L,35),'W_C':mp.nstr(W,35)},
        'positive_old_curvature_bound_Zmax':mp.nstr(Zmax,35),
        'illustrative_Z_half_bound':mp.nstr(Z,35),
        'cy':mp.nstr(cy,35),
        'first_scalar_KK_over_M5':mp.nstr(2*mp.pi*cy/(L*M5),35),
        'smallest_possible_cy_over_LM5_under_Z_bound':mp.nstr(min_winding_momentum/M5,35),
        'formal_abs_Wscalar_over_WC':mp.nstr(abs(formal_W/W),35),
        'formal_abs_deltaq_over_q':mp.nstr(abs(formal_deltaq),35),
        'valid_EFT_prediction':False,
        'meaning':'For the earlier illustrative K,V,kappa normalization, no positive Z retaining the old positive curvature puts the characteristic scalar winding momentum below M5. If the EFT cutoff is at or below M5, its formal huge loop values are outside control and must not be interpreted as physical predictions. This rejects that benchmark completion, not all parameter choices or all vacuum mechanisms.',
    }


def main():
    out={'problem':'PC-109','round':3,'full_solution':False,'novelty_established':False,
         'sympy_version':s.__version__,'mpmath_version':mp.__version__,
         'general_variation':global_identities(),'fixed_metric_scalar':scalar_winding(),
         'old_benchmark':old_benchmark_diagnostic()}
    HERE.joinpath('global_response_results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
