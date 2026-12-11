#!/usr/bin/env python3
"""Bounded scalar-completion checks for the round-002 multiplier deformation.

This verifies linear identities and a local canonical-scalar repair.  It does
not establish a nonlinear or quantum completion of the cosmological mechanism.
"""
from __future__ import annotations

import json
from pathlib import Path
import sympy as s

HERE=Path(__file__).resolve().parent


def linear_einstein_checks():
    # Fourier convention partial_a -> i p_a; eta=diag(-,+,+,+,+).
    eta=s.diag(-1,1,1,1,1)
    p=s.Matrix(s.symbols('p0:5'))
    pu=eta*p
    h=s.zeros(5,5)
    for a in range(5):
        for b in range(a,5):
            h[a,b]=h[b,a]=s.Symbol(f'h{a}{b}')
    p2=(p.T*pu)[0]
    trace=sum(eta[a,a]*h[a,a] for a in range(5))
    ricci_scalar=s.expand(-(pu.T*h*pu)[0]+p2*trace)
    G=s.zeros(5,5)
    for a in range(5):
        for b in range(5):
            rab=(-p[a]*sum(pu[c]*h[c,b] for c in range(5))
                 -p[b]*sum(pu[c]*h[c,a] for c in range(5))
                 +p2*h[a,b]+p[a]*p[b]*trace)/2
            G[a,b]=s.expand(rab-eta[a,b]*ricci_scalar/2)
    for b in range(5):
        assert s.expand(sum(pu[a]*G[a,b] for a in range(5)))==0

    # Zero-mode identities hold for arbitrary h_mu_nu, h_mu5 and h55.
    zero={p[4]:0}
    p42=sum(eta[a,a]*p[a]**2 for a in range(4))
    h4=sum(eta[a,a]*h[a,a] for a in range(4))
    R4=s.expand(-sum(pu[a]*h[a,b]*pu[b] for a in range(4) for b in range(4))+p42*h4)
    assert s.expand(G[4,4].subs(zero)+R4/2)==0
    for a in range(4):
        maxwell=(p42*h[a,4]-p[a]*sum(pu[c]*h[c,4] for c in range(4)))/2
        assert s.expand(G[a,4].subs(zero)-maxwell)==0
        for b in range(4):
            R4ab=(-p[a]*sum(pu[c]*h[c,b] for c in range(4))
                  -p[b]*sum(pu[c]*h[c,a] for c in range(4))
                  +p42*h[a,b]+p[a]*p[b]*h4)/2
            G4ab=R4ab-eta[a,b]*R4/2
            extra=(-eta[a,b]*p42+p[a]*p[b])*h[4,4]/2
            assert s.expand(G[a,b].subs(zero)-G4ab-extra)==0
    trace_tan=s.expand(sum(eta[a,a]*G[a,a].subs(zero) for a in range(4)))
    assert s.expand(trace_tan+R4+s.Rational(3,2)*p42*h[4,4])==0

    k,Q0=s.symbols('k Q0',positive=True)
    K=s.symbols('K',nonzero=True,real=True)
    mass2=-s.Rational(2,3)*k*K*Q0**2
    return {'verified':'All 25 Fourier-space Einstein components and all five Bianchi identities',
            'zero_mode_normal':'G55=-R4/2',
            'zero_mode_tangential':'Gmu_nu=G4mu_nu+(eta_mu_nu Box-d_mu d_nu)h55/2',
            'zero_mode_mixed':'Gmu5=-partial_nu F^nu_mu/2',
            'tangential_trace':'-R4+(3/2) Box h55=0',
            'normal_source':'G55=k K Q0^2 h55/2',
            'radion_mass_squared':str(mass2),
            'nonzero_KK_constraint':'In the fixed-einbein local perturbation sector, Bianchi plus the normal source gives partial_y h55=0 in unitary gauge; global eta(y)/flux variations excluded',
            'limitation':'The original F(Q)-only zero-mode khoron has no quadratic operator; this is not a nonlinear degree-of-freedom audit.'}


def canonical_repair_checks():
    L,L0,eta,V,K,Z,k=s.symbols('L L0 eta V K Z k',nonzero=True,real=True)
    X=s.symbols('X',positive=True)
    Q0=1+V/K
    F=-V*eta*X+K*(eta*X-1)**2/2-Z*X**2/2
    background={eta:L*Q0,X:1/L}
    Fx=s.simplify(s.diff(F,X).subs(background))
    Fxx=s.simplify(s.diff(F,X,2).subs(background))
    assert s.simplify(Fx+Z/L)==0
    assert s.simplify(Fxx-(K*L**2*Q0**2-Z))==0
    # Perturbations in local orthonormal normal coordinate: X0=1/L.
    # Tangential coefficient is F_X/(2 X0), normal is F_XX/2.
    tangential=s.simplify(Fx*L/2)
    normal=s.simplify(Fxx/2)
    assert tangential==-Z/2
    cy2=s.simplify(-2*normal/Z)
    assert s.simplify(cy2-(1-K*L**2*Q0**2/Z))==0

    # KK metric: ds5^2=gJ+L^2(dy+A)^2. In Einstein frame gE=(L/L0)gJ,
    # the zero-mode scalar term is -Z L0 (A-dpi)^2/2 plus -Z L0^2/(2L^3).
    # Exact Weyl transform: Jordan -L^3/(8k) F_J^2 sqrt(gJ); powers cancel,
    # so Einstein coefficient is also L^3/(8k), independent of L0.
    F2coeff=L**3/(8*k)
    vector_kinetic_Z=4*F2coeff # Lagrangian -Z_A F^2/4.
    # At L=L0 the Proca density is -Z L0 B^2/2.
    mA2=s.simplify(Z*L0/vector_kinetic_Z.subs(L,L0))
    assert s.simplify(mA2-2*k*Z/L0**2)==0
    WZ=Z/(2*L)
    deltaR=s.simplify(4*k*(s.diff(WZ,L)-WZ/L))
    assert deltaR==-4*k*Z/L**2
    assert s.simplify(deltaR.subs(L,L0)+2*mA2)==0
    rho_f_at_old_stationary=s.simplify(-V-V**2/(2*K)+s.diff(WZ,L)-2*WZ/L)
    assert s.simplify(rho_f_at_old_stationary+V+V**2/(2*K)+3*Z/(2*L**2))==0

    # Check the canonical term's Weyl transformation explicitly.
    B2=s.symbols('B2',real=True)
    X2=1/L**2+(L/L0)*B2
    Z_density_E=s.simplify(-Z*L*(L0/L)**2*X2/2)
    assert s.simplify(Z_density_E+Z*L0**2/(2*L**3)+Z*L0*B2/2)==0

    # Leading fixed-radius quartic cancels against the local radius response.
    # Count u=(L-L0)/L0 and B2 both as one formal small order.
    u,eps=s.symbols('u epsilon',real=True)
    q=s.symbols('q',positive=True)
    t=1+eps*u
    QE=q/t*s.sqrt(1+L0**2*t**3*eps*B2)
    soft_density=K*L0/(2*t)*(QE-q)**2
    leading=s.expand(s.series(soft_density,eps,0,3).removeO()).coeff(eps,2)
    square=K*L0*q**2*(-u+L0**2*B2/2)**2/2
    assert s.simplify(leading-square)==0
    response=s.solve(s.diff(square,u),u)[0]
    assert s.simplify(response-L0**2*B2/2)==0
    assert s.simplify(square.subs(u,response))==0

    return {'new_term':'-Z gamma^{ab}partial_a Y partial_b Y/2, Z>0; physical compact scalar, leaf-reparameterization symmetry broken',
            'background_X':'1/L','background_Q':str(Q0),
            'F_X_at_background':str(Fx),'F_XX_at_background':str(Fxx),
            'quadratic_tangential_coefficient':str(tangential),
            'quadratic_normal_coefficient':str(normal),'normal_sound_speed_squared':str(cy2),
            'principal_part_condition':'Z>0 and K<0 give positive time kinetic and positive squared normal speed on this homogeneous background',
            'Einstein_frame_Z_density':str(Z_density_E),
            'Maxwell_coefficient_in_minus_ZA_F2_over_4':str(vector_kinetic_Z),
            'graviphoton_mass_squared_at_reference_radius':str(mA2),
            'Jordan_winding_energy':str(WZ),'curvature_shift':str(deltaR),
            'curvature_mass_relation':'Delta R4=-2 mA^2 at L=L0',
            'positive_curvature_at_old_stationary_radius':'Z < L0 W_C(L0), equivalently mA^2 < 6 H_C^2, H_C^2=k W_C/(3 L0)',
            'additional_background_domain':'Q0=1+V/K>0 and rho_f=-V-V^2/(2K)-3Z/(2L0^2)>=0; positive curvature alone is insufficient',
            'leading_soft_density_with_radius_response':str(s.factor(square)),
            'local_radius_response':str(response),'leading_contact_plus_exchange_residual':'0',
            'cutoff_status':'No physical longitudinal-scattering cutoff claimed; the naive fixed-radius quartic estimate is invalidated by the displayed exchange cancellation.',
            'remaining_gaps':['New bulk scalar changes the winding spectrum','Global radius/flux data and vacuum-scale selection','General-matter threshold response','Full nonlinear stability and quantum effective action']}


def main():
    out={'problem':'PC-109','round':2,'status':'Bounded classical completion test; no full solution and no confirmed novelty',
         'sympy_version':s.__version__,'linear_gravity':linear_einstein_checks(),
         'canonical_compact_scalar_repair':canonical_repair_checks()}
    HERE.joinpath('softened_scalar_results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
