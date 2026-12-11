#!/usr/bin/env python3
"""Check scoped UV and matching claims; this is not a Physics Commons verifier.

No assertion in this file establishes a full solution of strong CP.  The
Nelson--Barr matching formula is at leading order in light/heavy masses, but
nonperturbative in B/M.  Full block determinants below are exact.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import sympy as sp


def benchmark():
    m = sp.Matrix([[1, 1, 0], [0, 2, 1], [1, 0, 3]])
    mu = sp.diag(1, 4, 9)
    B = sp.Matrix([[1, sp.I, 0]])
    M = sp.Integer(1)
    full = m.row_join(sp.zeros(3, 1)).col_join(B.row_join(sp.Matrix([[M]])))
    H = sp.simplify(m * (sp.eye(3) - B.H * B / (M**2 + (B * B.H)[0])) * m.T)
    P = sp.re(H)
    lam2 = sp.simplify(1 - H.det() / P.det())
    comm = mu * mu.T * H - H * mu * mu.T
    weak = sp.simplify(sp.im(comm.det()))
    assert full.det() == 7
    assert (mu.det() * full.det()) == 252
    assert lam2 == sp.Rational(1, 4)
    assert weak == -sp.Rational(1040000, 3)
    assert sp.simplify((B * B.H)[0] / M**2 - 2 * sp.sqrt(lam2) / (1 - sp.sqrt(lam2))) == 0
    a, b = sp.Matrix([[1, 0, 0]]), sp.Matrix([[0, 1, 0]])
    assert (a * b.T)[0] == 0
    assert (a * m.T * m * b.T)[0] == 1
    # Give the benchmark a valid light/heavy hierarchy. Matrices m and mu
    # above are coefficients; the physical light blocks are epsilon*m, etc.
    eps = 1e-3
    full_numeric = np.array(full.tolist(), dtype=complex)
    full_numeric[:3, :3] *= eps
    masses2, left = np.linalg.eigh(full_numeric @ full_numeric.conj().T)
    vlight = left[:3, :3]
    jfull = float((vlight[0, 0] * vlight[1, 1] * vlight[0, 1].conjugate() * vlight[1, 0].conjugate()).imag)
    assert abs(jfull) > 1e-4
    approx_light = np.linalg.eigvalsh(np.array(H.tolist(), dtype=complex)) * eps**2
    relative_mass_error = float(np.max(np.abs(masses2[:3] / approx_light - 1)))
    assert relative_mass_error < 2e-5
    return {
        "scope": "m and Mu are light-mass coefficient matrices; physical light blocks equal epsilon times these matrices. Not a measured flavor fit.",
        "epsilon_light_heavy": eps,
        "m": str(m), "M_u": str(mu), "B": str(B), "heavy_bare_M": "1",
        "full_down_determinant": "7*epsilon^3",
        "total_colored_determinant": "252*epsilon^6",
        "H_d_divided_by_epsilon_squared": str(H),
        "Im_det_commutator_divided_by_epsilon_to_12": str(weak), "lambda_squared": str(lam2),
        "full_4_by_4_light_CKM_quartet_Im": jfull,
        "maximum_relative_light_squared_mass_matching_error": relative_mass_error,
        "norm_B_squared_over_M_squared": "2",
        "sharp_lower_bound": "2",
        "orthogonal_scalar_vectors_dot": "0",
        "Yukawa_induced_inner_product_source_unscaled": "1",
    }


def abelian_charge_checks():
    # A coupling Dbar_L d_R S has charge -D+d+s, while the S* coupling
    # has -D+d-s.  Both are possible only when 2s=0 in the charge group.
    counts = []
    for n in range(2, 33):
        both = 0
        for heavy in range(n):
            for down in range(n):
                for scalar in range(n):
                    allowed_s = (-heavy + down + scalar) % n == 0
                    allowed_sc = (-heavy + down - scalar) % n == 0
                    if allowed_s and allowed_sc:
                        both += 1
                        assert (2 * scalar) % n == 0
        counts.append({"N": n, "charge_assignments_with_both_couplings": both})

    # The nontrivial attempted escape: generation-dependent Z4 charges
    # allow both kinds of coupling, but only to separate flavor blocks.
    # They do not generate a CKM phase at this renormalizable tree level.
    phi = 0.731
    sigma = np.array([-1, 1, 1])
    B = np.array([1., 2., 3.]) * np.exp(1j * sigma * phi)
    yd = np.array([[1., 0, 0], [0, 2, 1], [0, 1, 3]])
    yu = np.array([[2., 0, 0], [0, 4, 1], [0, 1, 5]])
    hd = yd @ (np.eye(3) - np.outer(B.conj(), B) / (1 + np.vdot(B, B).real)) @ yd.T
    hu = yu @ yu.T
    U = np.diag(np.exp(-1j * sigma * phi))
    rephased = U.conj().T @ hd @ U
    assert np.max(np.abs(rephased.imag)) < 1e-13
    assert np.max(np.abs(U.conj().T @ hu @ U - hu)) < 1e-13
    cp = np.linalg.det(hu @ hd - hd @ hu).imag
    assert abs(cp) < 1e-8
    return {
        "finite_group_checks": counts,
        "Z4_texture_escape": {
            "Q_and_d_charges": [1, 3, 3], "D_charge": 0, "S_charge": 1,
            "max_imaginary_rephased_Hd": float(np.max(np.abs(rephased.imag))),
            "Im_det_commutator_numeric": float(cp),
            "scope": "Supports the written all-Abelian tree-level rephasing proof; not a theorem about loops or non-Abelian symmetries",
        },
    }


def sharp_geometry_checks():
    rng = np.random.default_rng(20261212)
    ntests = 250
    max_reconstruction_error = 0.
    max_bound_saturation_error = 0.
    minimum_random_bound_gap = float("inf")
    minimum_random_area_gap = float("inf")
    for _ in range(ntests):
        G = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        H = G @ G.conj().T + np.eye(3)
        P, Q = H.real, H.imag
        eig, O = np.linalg.eigh(P)
        R = (O * np.sqrt(eig)) @ O.T
        Ri = (O * (1 / np.sqrt(eig))) @ O.T
        K = Ri @ Q @ Ri
        lam = float(np.sqrt(max(0., -.5 * np.trace(K @ K))))
        assert 0 < lam < 1
        assert abs(lam**2 - (1 - np.linalg.det(H).real / np.linalg.det(P))) < 1e-13

        # A basis for the plane of the real antisymmetric K.
        U, _, _ = np.linalg.svd(K)
        e = U[:, 0]
        f = -K @ e / lam
        assert np.max(np.abs(K - lam * (np.outer(e, f) - np.outer(f, e)))) < 1e-13
        z = np.sqrt(lam) * R @ (e + 1j * f)
        A = (H + np.outer(z, z.conj())).real
        assert np.max(np.abs((H + np.outer(z, z.conj())).imag)) < 1e-13
        m = np.linalg.cholesky(A)
        w = np.linalg.solve(m, z)
        norm_w = float(np.vdot(w, w).real)
        assert norm_w < 1
        B = w.conj() / np.sqrt(1 - norm_w)
        recon = m @ (np.eye(3) - np.outer(B.conj(), B) / (1 + np.vdot(B, B).real)) @ m.T
        err = float(np.max(np.abs(recon - H)))
        max_reconstruction_error = max(max_reconstruction_error, err)
        rho2 = float(np.vdot(B, B).real)
        max_bound_saturation_error = max(max_bound_saturation_error, abs(rho2 - 2 * lam / (1 - lam)))
        assert err < 2e-12
        assert abs(rho2 - 2 * lam / (1 - lam)) < 2e-11

        # Independent arbitrary realization, not constructed to saturate.
        br = rng.normal(size=3)
        bi = rng.normal(size=3)
        rho2 = br @ br + bi @ bi
        area2 = (br @ br) * (bi @ bi) - (br @ bi)**2
        lam = np.sqrt(max(0., area2) / (1 + rho2 + area2))
        bound_gap = rho2 - 2 * lam / (1 - lam)
        area_gap = np.linalg.norm(br) * np.linalg.norm(bi) - lam / (1 - lam)
        assert bound_gap > -2e-12 and area_gap > -2e-12
        minimum_random_bound_gap = min(minimum_random_bound_gap, float(bound_gap))
        minimum_random_area_gap = min(minimum_random_area_gap, float(area_gap))
    return {
        "random_targets": ntests,
        "maximum_reconstruction_entry_error": max_reconstruction_error,
        "maximum_sharp_bound_saturation_error": max_bound_saturation_error,
        "minimum_random_mixing_bound_gap": minimum_random_bound_gap,
        "minimum_random_product_bound_gap": minimum_random_area_gap,
        "formula": "lambda^2=1-det(H)/det(Re H); ||B||^2/M^2 >= 2 lambda/(1-lambda)",
        "product_formula": "||Re B|| ||Im B|| / M^2 >= lambda/(1-lambda)",
        "scope": "fixed ultraviolet CP basis; not invariant under arbitrary complex rephasing of a phenomenological CKM input",
    }


def supersymmetric_uv_matching():
    N, Nb, S1, S2, DD, L, y, k = sp.symbols("N Nb S1 S2 DD Lambda y k")
    W = L * N * Nb + y * Nb * S1 * S2 + k * N * DD
    sol = sp.solve([sp.diff(W, N), sp.diff(W, Nb)], [N, Nb])
    matched = sp.simplify(W.subs(sol))
    assert matched == -y * k * S1 * S2 * DD / L
    # Z2 and Z4^R charges: W carries R charge 2.
    z2 = {"S1": 1, "S2": 1, "D": 1, "Db": 1, "N": 0, "Nb": 0}
    r4 = {"S1": 0, "S2": 0, "D": 1, "Db": 1, "N": 0, "Nb": 2}
    monomials = [["N", "Nb"], ["Nb", "S1", "S2"], ["N", "D", "Db"]]
    for mon in monomials:
        assert sum(z2[x] for x in mon) % 2 == 0
        assert sum(r4[x] for x in mon) % 4 == 2
    return {
        "mediator_superpotential": str(W), "solutions": {str(q): str(v) for q, v in sol.items()},
        "matched_superpotential": str(matched),
        "symmetry_checks": "All three mediator couplings respect CP with real coefficients, Z2, and the specified Z4^R",
        "vevs": "S1=i f1, S2=f2, N=-i y f1 f2/Lambda, Nb=0",
        "exact_colored_determinant_phase": "arg(M - i y k f1 f2/Lambda) = -atan(y k f1 f2/(M Lambda)) for positive M",
        "robust_quality_bound": "sup_{|c|<=C}|theta| >= atan[C M lambda/(gmax^2 Lambda (1-lambda))] when both real Yukawa-vector norms <=gmax",
        "bound_scope": "A sharp adversarial coefficient bound for this allowed operator and this field/symmetry class; not an unavoidable lower bound for every UV completion",
    }


def scalar_leading_log():
    # Apply, rather than claim to rederive, the leading-log EFT coefficient
    # in Alves--Nishi 2506.03257 eq. (152). All quantities here are dimensionless
    # after measuring the scalar vevs and Hessian in a common scale f.
    hessian = sp.Matrix([[2, sp.Rational(3, 10)], [sp.Rational(3, 10), 3]])
    s1, s2, f = sp.symbols("s1 s2 f", real=True, positive=True)
    scalar_potential = ((s1**2 - f**2)**2 / 4
                        + sp.Rational(3, 8) * (s2**2 - f**2)**2
                        + sp.Rational(3, 40) * (s1**2 - f**2) * (s2**2 - f**2))
    derived_hessian = sp.hessian(scalar_potential, (s1, s2)).subs({s1: f, s2: f}) / f**2
    assert derived_hessian == hessian
    assert hessian.det() > 0 and hessian[0, 0] > 0
    portal = sp.diag(sp.Rational(1, 10), sp.Rational(1, 5))
    u = sp.Matrix([1, 1])
    t = hessian.inv() * portal * u
    chi = sp.factor(t[0] * u[1] - t[1] * u[0])
    assert chi == -sp.Rational(13, 591)
    # Nonorthogonal, generic scalar Yukawa example a=(1,0,0), b=(1,1,0).
    # theta_LL = +(a.b) chi log(Lambda_cp/M_VLQ)/(8 pi^2), up to a global
    # convention for theta. This is not a calculation of all finite terms.
    logratio = np.log(100.)
    coeff = float(chi) * logratio / (8 * np.pi**2)
    # A consistent separated-scale example: a=g(1,0,0), b=g(1,1,0),
    # u=(f,f), bare M=g f. Then |B|^2=3g^2 f^2 and the physical VLQ
    # mass is 2g f; g=.005 gives f/M_VLQ=100 exactly.
    g = .005
    physical_ratio = 1 / (2 * g)
    assert physical_ratio == 100
    return {
        "source": "https://arxiv.org/html/2506.03257v2, eq. (152)",
        "CP_and_Z2_invariant_scalar_potential_realizing_the_Hessian": str(scalar_potential),
        "chi_exact": str(chi), "theta_leading_log_per_a_dot_b_at_scale_ratio_100": coeff,
        "consistent_separated_scale_example": {
            "g": g, "a": "g*(1,0,0)", "b": "g*(1,1,0)",
            "vevs": "u1=u2=f", "bare_heavy_mass": "M=g*f",
            "physical_VLQ_mass_at_zero_EW_vev": "2*g*f",
            "f_over_physical_VLQ_mass": physical_ratio,
            "theta_leading_log": coeff * g**2,
        },
        "orthogonal_case": "a.b=0 removes this term, but SM right-handed wave-function running changes a.b by 2 a(Yd^T Yd)b^T log(mu/Lambda)/(16 pi^2)",
        "status": "Leading-log diagnostic, not a full one-loop numerical matching or complete two-loop result",
    }


def main():
    result = {
        "problem": "PC-000002", "full_solution": False, "novelty_established": False,
        "versions": {"numpy": np.__version__, "sympy": sp.__version__},
        "benchmark": benchmark(),
        "abelian_symmetry": abelian_charge_checks(),
        "sharp_matching_geometry": sharp_geometry_checks(),
        "supersymmetric_mediator": supersymmetric_uv_matching(),
        "scalar_threshold": scalar_leading_log(),
    }
    Path(__file__).with_name("uv_results.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
