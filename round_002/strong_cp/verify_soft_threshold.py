#!/usr/bin/env python3
"""Finite gluino-threshold diagnostics for aligned left-right squark mixing.

Scope: zero external quark momentum; one-loop gluino/squark self-energy; a
real positive gluino mass. The actual squark LR block is defined as -a D,
so the standard finite B0 convention -F gives the displayed positive
resolvent self-energy. The principal formula is first order in that
left-right squark block, but exact in the LL/RR splittings. A separate full
4x4 squark diagonalization tests the omitted higher LR insertions. Taking
arg det of the one-loop-corrected matrix is not a two-loop calculation.
"""

from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as sp
from numpy.polynomial.legendre import leggauss


mp.mp.dps = 75


def scalar_coefficients(eps):
    # Positive-moment representation on 0<t<1.
    a0 = mp.atanh(eps) / (2 * eps)
    a1 = (mp.atanh(eps) - eps) / (2 * eps**2)
    a2 = -a0 - mp.log1p(-eps**2) / (2 * eps**2)
    return a0, a1, a2


def exact_phase(eps, hierarchy, coupling):
    a0, a1, a2 = scalar_coefficients(eps)
    A, b, c = 1 + coupling * a0, -coupling * a1, coupling * a2
    real = A**2 + c**2 - 2 * b**2
    imag = (1 / hierarchy - hierarchy) * (A * c - b**2)
    assert real > 0
    return mp.atan2(imag, real)


def pauli_threshold():
    A, b, c, d1, d2 = sp.symbols("A b c d1 d2", real=True)
    X = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    Y = sp.Matrix([[0, 1], [1, 0]])
    D = sp.diag(d1, d2)
    matrix = A * D + b * (X * D + D * Y) + c * X * D * Y
    expected = d1 * d2 * (A**2 + c**2 - 2 * b**2) + sp.I * (d1**2 - d2**2) * (A * c - b**2)
    assert sp.expand(matrix.det() - expected) == 0
    coupling = 2 * mp.mpf("0.1") / (3 * mp.pi)
    hierarchy = mp.mpf(20)
    rows = []
    for estr in ["0.0001", "0.001", "0.01", "0.1", "0.5"]:
        eps = mp.mpf(estr)
        coeff = scalar_coefficients(eps)
        direct = [mp.quad(lambda t, k=k: (1 - t) * (eps * t)**k / (1 - eps**2 * t**2)**2, [0, 1]) for k in range(3)]
        err = max(abs(a - b) for a, b in zip(coeff, direct))
        assert err < mp.mpf("1e-60")
        variance = coeff[0] * coeff[2] - coeff[1]**2
        assert variance > 0
        phase = exact_phase(eps, hierarchy, coupling)
        naive = coupling * eps**2 * (1 / hierarchy - hierarchy) / 12
        rows.append({
            "epsilon_LL_RR": estr,
            "phase_of_one_loop_corrected_mass_matrix": mp.nstr(phase, 40),
            "leading_one_loop_small_splitting_phase": mp.nstr(naive, 40),
            "positive_moment_variance": mp.nstr(variance, 35),
            "max_closed_formula_quadrature_difference": mp.nstr(err, 8),
        })
    target = mp.mpf("1e-10")
    limit = mp.findroot(lambda x: -exact_phase(x, hierarchy, coupling) - target, (mp.mpf("4e-5"), mp.mpf("6e-5")))
    return {
        "symbolic_determinant": str(expected),
        "coupling_definition": "k=2 alpha_s/(3 pi), alpha_s=0.1",
        "dimensionful_assumptions": "m_gluino=a=m0>0; LL=m0^2(I+eps sigma_y), RR=m0^2(I+eps sigma_x), actual squark LR block=-a D. Self-energy convention Sigma=-k m_gluino [F(S/m_gluino^2)]LR. D has mass dimension one.",
        "quark_mass_ratio": "20", "rows": rows,
        "epsilon_for_phase_magnitude_1e_minus_10": mp.nstr(limit, 40),
        "scope": "Exact determinant of the one-loop/one-LR threshold matrix, not the complete physical theta through two loops",
    }


def full_squark_check():
    # Units m0=m_gluino=a=1, with actual LR=-aD and light quarks.
    eps = mp.mpf("0.01")
    k = 2 * mp.mpf("0.1") / (3 * mp.pi)
    ratio = mp.mpf(20)
    X = mp.matrix([[0, -1j], [1j, 0]])
    Y = mp.matrix([[0, 1], [1, 0]])
    rows = []
    for dstr in ["0.001", "0.0001"]:
        delta = mp.mpf(dstr)
        D = mp.diag([delta, delta * ratio])
        L, R = mp.eye(2) + eps * X, mp.eye(2) + eps * Y
        S = mp.zeros(4)
        for i in range(2):
            for j in range(2):
                S[i, j], S[i + 2, j + 2] = L[i, j], R[i, j]
                S[i, j + 2], S[i + 2, j] = -D[i, j], -D[i, j]
        eig, U = mp.eighe(S)
        assert min(eig) > 0
        # The finite off-diagonal part of the zero-momentum B0 matrix is
        # -F(S), F(x)=x log(x)/(x-1); the omitted divergent identity has no
        # LR block. With LR=-aD, F'(1)=1/2 yields Sigma=+k*aD/2.
        F = mp.diag([v * mp.log(v) / (v - 1) if v != 1 else mp.mpf(1) for v in eig])
        fS = U * F * U.H
        sigma = mp.matrix([[-k * fS[i, j + 2] for j in range(2)] for i in range(2)])
        phase = mp.arg(mp.det(D + sigma))
        truncated = exact_phase(eps, ratio, k)
        relative = abs(phase / truncated - 1)
        assert relative < mp.mpf("0.001")
        rows.append({
            "lightest_quark_over_m0": dstr,
            "largest_quark_over_m0": mp.nstr(delta * ratio, 8),
            "minimum_squark_mass_squared_over_m0_squared": mp.nstr(min(eig), 25),
            "full_squark_one_loop_mass_phase": mp.nstr(phase, 40),
            "one_LR_formula_phase": mp.nstr(truncated, 40),
            "relative_difference": mp.nstr(relative, 15),
        })
    assert mp.mpf(rows[1]["relative_difference"]) < mp.mpf(rows[0]["relative_difference"]) / 50
    return {
        "rows": rows,
        "scope": "Full 4x4 Hermitian squark mixing at one loop; separate gluino mass, Higgs, and other diagrams are not included. The gluino mass phase from these light quarks is parametrically suppressed as quark masses/m0 vanish.",
    }


def bounded_soft_expansion():
    rng = np.random.default_rng(20261213)
    D = np.diag([1., 4., 20.])
    Di = np.diag([1., .25, .05])
    k = 2 * .1 / (3 * np.pi)
    el, er = .02, .03
    nodes, weights = leggauss(100)
    nodes, weights = (nodes + 1) / 2, weights / 2
    worst_ratio = 0.
    max_frobenius_ratio = 0.
    for _ in range(60):
        G = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        X = G + G.conj().T
        X /= np.linalg.norm(X, 2)
        G = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        Y = G + G.conj().T
        Y /= np.linalg.norm(Y, 2)
        sigma = np.zeros((3, 3), dtype=complex)
        for t, w in zip(nodes, weights):
            sigma += w * (1 - t) * np.linalg.solve(np.eye(3) + el * t * X, D) @ np.linalg.inv(np.eye(3) + er * t * Y)
        theta_linear_loop = k * np.trace(Di @ sigma).imag
        invariant = np.trace(Di @ X @ D @ Y).imag
        leading = k * el * er * invariant / 12
        # The proof bounds all p,q>=1, p+q>=3 terms of the two convergent
        # resolvent series. The p=0 or q=0 terms have real trace exactly.
        bound = k * 3 * 20 * el * er * (el + er - el * er) / (20 * (1 - el) * (1 - er))
        assert abs(theta_linear_loop - leading) <= bound + 1e-14
        worst_ratio = max(worst_ratio, abs(theta_linear_loop - leading) / bound)
        xo = X - np.diag(np.diag(X))
        yo = Y - np.diag(np.diag(Y))
        sharp = (20 - 1 / 20) * np.linalg.norm(xo, "fro") * np.linalg.norm(yo, "fro") / 2
        assert abs(invariant) <= sharp + 1e-12
        max_frobenius_ratio = max(max_frobenius_ratio, abs(invariant) / sharp)
    # Analytic sharpness example concentrated in the extreme-mass pair.
    X = np.zeros((3, 3), dtype=complex)
    Y = np.zeros((3, 3), dtype=complex)
    X[0, 2], X[2, 0] = 1j, -1j
    Y[0, 2] = Y[2, 0] = 1
    T = np.trace(Di @ X @ D @ Y).imag
    assert abs(T - (20 - 1 / 20)) < 1e-13
    return {
        "random_checks": 60,
        "maximum_observed_remainder_over_bound": worst_ratio,
        "maximum_random_invariant_over_sharp_Frobenius_bound": max_frobenius_ratio,
        "sharp_extreme_pair_invariant": T,
        "linear_theta_formula": "k epsL epsR Im tr(D^-1 X D Y)/12 + R",
        "remainder_bound": "|R| <= k n cond(D) epsL epsR (epsL+epsR-epsL epsR) / [20(1-epsL)(1-epsR)]",
        "invariant_bound": "|Im tr(D^-1 X D Y)| <= (cond(D)-1/cond(D)) ||Xoff||F ||Yoff||F /2; sharp",
        "scope": "The remainder is exact in soft splittings for the coefficient linear in the loop coupling. It does not bound unknown two-loop diagrams.",
    }


def main():
    result = {
        "problem": "PC-000002", "full_solution": False,
        "mpmath_version": mp.__version__, "decimal_precision": mp.mp.dps,
        "closed_Pauli_threshold": pauli_threshold(),
        "full_squark_mixing": full_squark_check(),
        "controlled_soft_expansion": bounded_soft_expansion(),
    }
    Path(__file__).with_name("soft_threshold_results.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
