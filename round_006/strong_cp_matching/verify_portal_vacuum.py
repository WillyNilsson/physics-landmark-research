#!/usr/bin/env python3
"""Gaugeless portal/up mass-sector completion at a stationary Higgs vacuum.

The checks cover the stated open-chain flavor monomial, neutral scalar
potential/mixing, counterterm-product algebra and a separate hard-theta
flavor-degree exclusion. They do not prove a total physical-theta bound.
"""
from __future__ import annotations

import itertools
import json
from collections import Counter
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent


def potential_checks():
    h, g0, gp, gm, s1, s2 = sp.symbols('h g0 gp gm s1 s2', real=True)
    v, m2, lam, zeta = sp.symbols('v m2 lam zeta', real=True, nonzero=True)
    b1, b2, b12, gamma1, gamma2, k1, k12, ell = sp.symbols(
        'b1 b2 b12 gamma1 gamma2 k1 k12 ell', real=True)
    rho = gp*gm + ((v+h)**2+g0**2)/2
    # A generic-enough potential tests arbitrary Higgs dependence, mixed
    # neutral masses and nonlinear neutral portals. Linear terms make the
    # chosen singlet background stationary and do not enter the identity.
    V = (m2*rho+lam*rho**2+zeta*rho**3
         +b1*s1**2/2+b2*s2**2/2+b12*s1*s2+ell*s1**3
         +gamma1*s1*(rho-v**2/2)+gamma2*s2*(rho-v**2/2)
         +k1*s1**2*rho/2+k12*s1*s2*rho)
    fields = [h, s1, s2]
    vac = {h:0, g0:0, gp:0, gm:0, s1:0, s2:0}
    Hess = sp.hessian(V, fields).subs(vac)
    cubic = sp.Matrix([sp.diff(V, x, gp, gm).subs(vac) for x in fields])
    goldstone_mass = sp.diff(V, gp, gm).subs(vac)
    eh = sp.Matrix([1, 0, 0])
    assert sp.simplify(v*cubic-(Hess-goldstone_mass*sp.eye(3))*eh) == sp.zeros(3, 1)
    assert sp.simplify(sp.diff(V, h).subs(vac)-v*goldstone_mass) == 0
    assert sp.diff(V, g0, s1).subs(vac) == 0
    assert sp.diff(V, g0, s2).subs(vac) == 0
    assert sp.diff(V, s1).subs(vac) == 0
    assert sp.diff(V, s2).subs(vac) == 0
    # Renormalizable one-portal special case, with our V=lambda rho^2 convention.
    ren = {zeta:0, k1:0, k12:0}
    assert sp.simplify(goldstone_mass.subs(ren)-(m2+lam*v**2)) == 0
    assert sp.simplify(Hess[0, 0].subs(ren)-(m2+3*lam*v**2)) == 0
    assert sp.simplify(cubic[0].subs(ren)-2*lam*v) == 0
    return dict(
        identity='v c = (M2 - g I) e_h',
        tadpole_identity='t_h = v g',
        neutral_G0_singlet_mixing='0',
        generic_goldstone_mass=str(goldstone_mass),
        generic_neutral_hessian=[[str(x) for x in row] for row in Hess.tolist()],
        generic_cubic_vector=[str(x) for x in cubic],
        renormalizable_radial_mass='m2 + 3 lambda v^2',
        renormalizable_charged_mass='m2 + lambda v^2',
        renormalizable_h_Gplus_Gminus_vertex='2 lambda v')


def resolvent_checks():
    p, v, g = sp.symbols('P v g', nonzero=True, real=True)
    r, a, b, x, y, z = sp.symbols('r a b x y z', real=True)
    mass = sp.Matrix([[r, x, y], [x, a, z], [y, z, b]])
    eh = sp.Matrix([1, 0, 0])
    c = (mass-g*sp.eye(3))*eh/v
    prop = (p*sp.eye(3)+mass).inv()
    check = prop*c-(eh-(p+g)*prop*eh)/v
    assert all(sp.cancel(value) == 0 for value in check)
    for j in [1, 2]:
        assert sp.cancel((prop*c)[j]+(p+g)*prop[j, 0]/v) == 0
    # Independent exact nontrivial mixed example; no numerical tolerance.
    mm = sp.Matrix([[5, 1, 2], [1, 11, -1], [2, -1, 17]])
    vv = sp.Integer(7)
    cc = mm*eh/vv
    examples = []
    for pp in [sp.Rational(1, 7), sp.Integer(3), sp.Integer(100)]:
        dd = (pp*sp.eye(3)+mm).inv()
        result = sp.simplify(dd*cc-(eh-pp*dd*eh)/vv)
        assert result == sp.zeros(3, 1)
        examples.append(dict(P=str(pp), D_s1h=str(dd[1, 0]),
                             Dc_s1=str((dd*cc)[1]), exact_residual='0'))
    # The one-portal expansion fixes the sign independently of diagonalizing.
    gam, vv, rr, bb, pp = sp.symbols('gamma v r B P', nonzero=True)
    m2 = sp.Matrix([[rr, vv*gam], [vv*gam, bb]])
    d2 = (pp*sp.eye(2)+m2).inv()
    linear = sp.diff(d2[1, 0], gam).subs(gam, 0)
    assert sp.cancel(linear+vv/((pp+rr)*(pp+bb))) == 0
    return dict(resolvent_identity='D c = [e_h - (P+g) D e_h]/v',
                new_scalar_endpoint_identity='(D c)_j = -(P+g) D_jh/v, j != h',
                exact_mixed_examples=examples,
                one_portal_mixing='D_sh = -v gamma/[(P+r)(P+B)] + O(gamma^3)')


def kernel_checks():
    K, P, C, g, r, beta = sp.symbols('K P C g r beta', real=True)
    Q = K+P-2*C
    JA = (K-C)/(K*(K+g)*Q)
    JB = C/(K*(K+g)*(Q+g))
    JC = 1/(K*(K+g)*(Q+g))
    T = 1/(K*(K+g))
    old_three_plus_product = -JA/(P+r)+JB/P-JC+T/(P+r)
    cubic_pair = -beta*(JB/P-JC)/(P+r)
    completed = sp.cancel((old_three_plus_product+cubic_pair).subs(beta, r-g))
    common = -JA/(P+g)+JB/P-JC+T/(P+g)
    assert sp.cancel(completed-(P+g)*common/(P+r)) == 0
    assert sp.cancel(completed.subs(g, 0)) == 0
    assert sp.cancel((JA-JB+P*JC-T).subs(g, 0)) == 0
    # The stronger mixed-neutral-spectrum expression.
    X = sp.symbols('X')  # X = D_jh/v, not a scalar field.
    spectrum_sum = X*(JA-T)-(P+g)*X*(JB/P-JC)
    assert sp.cancel(spectrum_sum.subs(g, 0)) == 0
    sample = {K:7, P:5, C:2, g:0, r:11, beta:11}
    pieces = {
        'A':-JA/(P+r), 'B':JB/P, 'C':-JC,
        'B_cubic':-beta*JB/(P*(P+r)),
        'C_cubic':beta*JC/(P+r), 'logdet_product':T/(P+r),
    }
    sample_values = {name:sp.cancel(expr.subs(sample)) for name, expr in pieces.items()}
    assert all(value != 0 for value in sample_values.values())
    assert sum(sample_values.values()) == 0
    return dict(
        completed_background_kernel='R_bg(g,r)=(P+g)/(P+r) R_common(g,g)',
        stationary_integrand_residual='0 exactly in any d',
        general_scalar_spectrum_residual='0 exactly in any d',
        exact_nonzero_graph_example={name:str(value) for name, value in sample_values.items()},
        exact_example_sum='0')


def hard_mass_order_checks():
    e, m2, lv2 = sp.symbols('epsilon m2 lambda_v2')
    g11 = sp.gamma(e)*sp.gamma(1-e)**2/sp.gamma(2-2*e)
    g22 = sp.gamma(2+e)*sp.gamma(-e)**2/sp.gamma(-2*e)
    ratio = sp.simplify(sp.expand_func(g22/g11))
    assert sp.simplify(ratio+2*(1+e)*(1-2*e)) == 0
    charged = ratio/2
    radial = 1-e
    assert sp.simplify(charged+radial-2*e**2) == 0
    # g=m2+lambda v2, r=m2+3lambda v2, beta=2lambda v2.
    masses = (m2+lv2)*charged+(m2+3*lv2)*radial
    cubic = -2*lv2*(1-e)
    final = sp.simplify(masses+cubic)
    assert sp.simplify(final-2*e**2*(m2+lv2)) == 0
    assert final.subs(m2, -lv2) == 0
    return dict(charged_mass_coefficient=str(sp.expand(charged)),
                radial_mass_coefficient=str(radial),
                cubic_lambda_v2_coefficient=str(-2*(1-e)),
                completed_hard_inner_coefficient=str(final),
                interpretation='Potential part proportional to the stationary Higgs equation m2+lambda v2; full derivative/EOM operator matching not asserted.')


def topology_checks():
    # Charged external down quark fixes U1 to Gminus. The U2/Y neutral
    # assignment depends on the internal Q-doublet component.
    eps = sp.Matrix([[0, 1], [-1, 0]])
    assignments = []
    for d in [0, 1]:
        allowed = []
        for c in [0, 1]:
            factor = eps[1, 0]*eps[d, c]
            if factor:
                scalar_u2 = 'neutral' if c == 1 else 'Gplus'
                scalar_y = 'neutral' if d == 1 else 'Gplus'
                assert [scalar_u2, scalar_y].count('neutral') == 1
                allowed.append(dict(U1='Gminus', U2=scalar_u2, Y=scalar_y,
                                    SU2_sign=int(factor)))
        assert len(allowed) == 1
        assignments += allowed
    # With quadratic mass/mixing insertions resummed and tadpoles removed,
    # L=2-n_vev/2+sum_v(n_v-2)/2. At most one original Yukawa can be a vev.
    possibilities = []
    for nvev in [0, 1]:
        for nv in range(5):
            for valences in itertools.combinations_with_replacement(range(3, 9), nv):
                if sum(n-2 for n in valences) == nvev:
                    possibilities.append((nvev, valences))
    assert possibilities == [(0, ()), (1, (3,))]
    return dict(doublet_component_assignments=assignments,
                max_original_Yukawa_vevs=1,
                loop_formula='L = 2 - n_vev/2 + sum(n_scalar_vertex-2)/2',
                permitted_scalar_vertex_classes=possibilities,
                classes=['neutral-mixing A plus factorized Q wavefunction placement',
                         'one charged-pair cubic B or C plus factorized one-point placements'],
                tadpole_scope='Stationary tadpole-free scheme, or equivalent full-block one-point treatment; no discarded heavy bridge.')


def direct_hard_flavor_checks():
    # Directed flavor paths are a separate necessary-condition check for
    # an analytic local pure-gluon matching coefficient, not mass-phase proof.
    transitions = {'U':('Q','u'), 'Udag':('u','Q'),
                   'YB':('Q','B'), 'F':('B','d'), 'Yddag':('d','Q')}
    def closed_words(vertices):
        good = []
        for word in sorted(set(itertools.permutations(vertices))):
            start = transitions[word[0]][0]
            state = start
            for vertex in word:
                before, after = transitions[vertex]
                if state != before:
                    break
                state = after
            else:
                if state == start:
                    good.append(word)
        return good
    absent = closed_words(['U','Udag','YB','F'])
    added = closed_words(['U','Udag','YB','F','Yddag'])
    assert absent == [] and added
    charges = Counter()
    for key in ['U','Udag','YB','F']:
        row, col = transitions[key]
        charges[row] += 1
        charges[col] -= 1
    charges = {key:value for key, value in charges.items() if value}
    assert charges == {'Q':1, 'd':-1}
    return dict(no_closed_flavor_path_at_original_monomial=True,
                remaining_light_flavor_charge=charges,
                extra_Yd_dagger_allows_closed_paths=added,
                scope='Same light-field basis above/below threshold; hard Wilson coefficients analytic in light Yukawas; before anomalous light rephasings.',
                exclusions=['extra down Yukawas or Higgs-vev insertions',
                            'other heavy-scalar Yukawa endpoints',
                            'infrared light-mass phases', 'dipole matrices',
                            'a claim that every direct topological correction vanishes'])


def main():
    result = dict(
        claim='Completed gaugeless scalar-potential portal/up mass-sector cancellation at a stationary Higgs vacuum',
        potential=potential_checks(), resolvent=resolvent_checks(),
        integrand=kernel_checks(), hard_mass_order=hard_mass_order_checks(),
        topology=topology_checks(), direct_hard_flavor_scope=direct_hard_flavor_checks(),
        physical_theta='No total-angle bound or general gauge-complete/direct-topological theorem claimed.',
        not_computed=['external-momentum derivative operator coefficients',
                      'internal additional fermion Higgs-vev insertions',
                      'new-vector or electroweak gauge graphs',
                      'extra down-Yukawa and scalar-Yukawa classes',
                      'higher-loop thresholds'])
    text = json.dumps(result, indent=2)+'\n'
    (HERE/'portal_vacuum_results.json').write_text(text)
    print(text, end='')


if __name__ == '__main__':
    main()
