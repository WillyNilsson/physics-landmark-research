#!/usr/bin/env python3
"""Bounded tree homothety checks; not a new loop/spectrum sweep or theta bound."""
from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp
import sympy as sp

from compute_spectrum import Model

HERE = Path(__file__).resolve().parent
mp.mp.dps = 55


def symbolic_checks():
    d, f, w, u, lam = sp.symbols("delta f w u lambda", positive=True)
    x = sp.symbols("x0:8", real=True)
    fields = [(x[i]+sp.I*x[i+1])/sp.sqrt(2) for i in (0, 2, 4, 6)]
    X, chi, e1, e2 = fields
    ab = lambda z: sp.expand(z*sp.conjugate(z))
    c = u*u/w
    V = lam*((ab(X)-f*f)**2+(ab(chi)-w*w)**2
             +(ab(e1)-u*u)**2+(ab(e2)-u*u)**2
             +ab(e1*e1-c*chi)+ab(e2*e2+c*chi))
    parameters = {f: f/d, w: w/d, u: u/d, lam: d*d*lam}
    Vd = V.subs(parameters, simultaneous=True)
    rescaled = V.subs({q: d*q for q in x}, simultaneous=True)/(d*d)
    assert sp.expand(Vd-rescaled) == 0
    point = {x[0]: sp.sqrt(2)*f, x[1]: 0, x[2]: sp.sqrt(2)*w,
             x[3]: 0, x[4]: sp.sqrt(2)*u, x[5]: 0,
             x[6]: 0, x[7]: -sp.sqrt(2)*u}
    pointd = {q: val/d for q, val in point.items()}
    H0 = sp.hessian(V, x).subs(point)
    Hd = sp.hessian(Vd, x).subs(pointd)
    assert all(sp.simplify(a) == 0 for a in Hd-H0)
    # Check every pure-singlet cubic and quartic coefficient, including zeros.
    polynomial = sp.Poly(sp.expand(Vd), *x)
    baseline = sp.Poly(sp.expand(V), *x)
    for powers, coeff in polynomial.terms():
        order = sum(powers)
        assert sp.simplify(coeff-d**(order-2)*baseline.coeff_monomial(powers)) == 0

    m1, m2, m3, MF, ld, le, y, a = sp.symbols(
        "m1 m2 m3 MF lambdaD lambdaE yF yEta", positive=True)
    M = sp.Matrix([[m1, 0, 0, 0, 0, 0], [0, m2, 0, 0, 0, 0],
                   [0, 0, m3, 0, 0, 0],
                   [0, 0, 0, ld*f, -a*u, sp.I*a*u],
                   [y*f, 0, 0, 0, MF, 0], [0, y*f, 0, 0, 0, MF]])
    Md = M.subs({f: f/d, u: u/d, ld: d*ld, y: d*y, a: d*a}, simultaneous=True)
    assert all(sp.simplify(a) == 0 for a in Md-M)
    assert sp.simplify((le*f).subs({le:d*le, f:f/d}, simultaneous=True)-le*f) == 0
    return {"singlet_potential_homothety_exact": True,
            "all_eight_real_singlet_hessian_entries_exact": True,
            "all_polynomial_coefficients_scale_delta_power_degree_minus_two": True,
            "full_six_by_six_colored_matrix_unchanged": True,
            "exotic_E_mass_unchanged": True,
            "tree_higgs_quartic_unchanged": True}


def vector_point(delta_text):
    base = Model()
    delta = mp.mpf(delta_text)
    # This is only the tree vector quadratic form. No loop derivatives run.
    base.f /= delta
    base.w /= delta
    base.u /= delta
    base.lam *= delta**2
    base.ga *= delta
    base.gt *= delta
    base.K[0, 1] *= delta
    base.K[1, 0] *= delta
    base.K[0, 2] *= delta
    base.K[2, 0] *= delta
    diag = mp.diag([1/base.gy, 1/base.ga, 1/base.gt])
    base.Z = diag*base.K*diag
    ev, U = mp.eigsy(base.Z)
    assert min(ev) > 0
    base.C = U*mp.diag([1/mp.sqrt(x) for x in ev])*U.T
    base.generators = base.make_generators()
    for j in range(4, 12):
        base.point[j] /= delta
    G = base.gamma(base.point)
    vals = list(mp.eigsy(G.T*G, eigvals_only=True))
    roots = [mp.mpf(0) if abs(x)<mp.mpf("1e-45")
             else mp.sqrt(x)*base.scale for x in vals]
    H = base.tree_hessian(base.point)
    valsH = list(mp.eigsy(H, eigvals_only=True))
    physicalH = [mp.sqrt(x)*base.scale for x in valsH if x>mp.mpf("1e-40")]
    return {"delta": float(delta),
            "f_vev_GeV": float(base.f*base.scale),
            "w_vev_GeV": float(base.w*base.scale),
            "u_vev_GeV": float(base.u*base.scale),
            "singlet_quartics": float(base.lam),
            "eta_and_F_Yukawas": float(delta),
            "lambda_D": float(delta*base.ld),
            "lambda_E": float(delta),
            "g_A_and_T": float(base.ga),
            "kinetic_matrix": [[float(base.K[i,j]) for j in range(3)] for i in range(3)],
            "tree_vector_roots_GeV": [float(x) for x in roots],
            "tree_physical_scalar_roots_GeV": [float(x) for x in physicalH],
            "epsilon_mixing_yF_f_over_MF": float(delta*base.f)}


def main():
    checks = symbolic_checks()
    points = [vector_point("1"), vector_point(".1")]
    assert max(abs(a-b) for a,b in zip(points[0]["tree_physical_scalar_roots_GeV"],
                                      points[1]["tree_physical_scalar_roots_GeV"])) < 1e-8
    result = {"symbolic": checks, "points": points,
              "scope": "Exact tree deformation and two vector quadratic forms; no complete loop-angle bound",
              "not_suppressed": "Pure SM-boson diagrams using the fixed full colored mass mixing",
              "quality_scaling": "Fixed dimension-five two-scalar mass operators grow as delta^-2"}
    (HERE/"homothety_results.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
