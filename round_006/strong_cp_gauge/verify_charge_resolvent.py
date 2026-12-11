#!/usr/bin/env python3
"""Exact charge-sensitive CP invariants. This does not compute a loop amplitude.

Checks a symbolic Schur inverse, its CP-odd trace, low polynomial moments,
weak-basis covariance, and arbitrary-mass numerical cases. Decimal flavor
inputs are the displayed round-005 benchmark, not a new running/refit.
"""
from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
mp.mp.dps = 65


def exact_zero(expr):
    n = sp.together(expr).as_numer_denom()[0]
    assert sp.expand(n) == 0


def symbolic_checks():
    m1, m2, md, f, u, mf, z = sp.symbols(
        "m1 m2 MD f u MF z", positive=True, real=True)
    q, d, t, h = sp.symbols("q d t Hu12", real=True)
    M = sp.Matrix([[m1, 0, 0, 0, 0], [0, m2, 0, 0, 0],
                   [0, 0, md, -u, sp.I*u], [f, 0, 0, mf, 0],
                   [0, f, 0, 0, mf]])
    Minv = sp.Matrix([[1/m1, 0, 0, 0, 0], [0, 1/m2, 0, 0, 0],
                      [-u*f/(md*mf*m1), sp.I*u*f/(md*mf*m2),
                       1/md, u/(md*mf), -sp.I*u/(md*mf)],
                      [-f/(mf*m1), 0, 0, 1/mf, 0],
                      [0, -f/(mf*m2), 0, 0, 1/mf]])
    assert sp.simplify(M*Minv) == sp.eye(5)
    H = M*M.H
    U = sp.zeros(5)
    U[0, 1] = U[1, 0] = h
    K = sp.simplify(M*sp.diag(q, q, d, t, t)*Minv)
    base = f*f*u*u*h*(m2/m1-m1/m2)
    for n, expected in [(0, 0), (1, 0), (2, (d-t)*base)]:
        exact_zero(sp.im(sp.trace(U*(H**n)*K))-expected)

    # Two successive Schur complements avoid a huge generic symbolic inverse.
    p1, p2 = z+m1*m1, z+m2*m2
    b = z+mf*mf+f*f
    b1, b2 = b-m1*m1*f*f/p1, b-m2*m2*f*f/p2
    schur = z+md*md+2*u*u-u*u*mf*mf*(1/b1+1/b2)
    Ainv = sp.diag(1/b1, 1/b2)
    v = sp.Matrix([-u*mf, -sp.I*u*mf])
    Rff = Ainv + Ainv*v*v.H*Ainv/schur
    Rfd = -Ainv*v/schur
    C = sp.diag(-m1*f/p1, -m2*f/p2)
    R = sp.zeros(5)
    R[:2, :2] = sp.diag(1/p1, 1/p2)+C*Rff*C
    R[:2, 2:3] = C*Rfd
    R[:2, 3:5] = C*Rff
    R[2:3, :2] = (C*Rfd).H
    R[2, 2] = 1/schur
    R[2:3, 3:5] = Rfd.H
    R[3:5, :2] = Rff*C
    R[3:5, 2:3] = Rfd
    R[3:5, 3:5] = Rff
    inverse_residual = (z*sp.eye(5)+H)*R-sp.eye(5)
    for x in inverse_residual:
        exact_zero(x)

    D1, D2 = p1*b1, p2*b2
    determinant = (z+md*md+2*u*u)*D1*D2-u*u*mf*mf*(p1*D2+p2*D1)
    # Schur determinant identity is checked before invoking positivity of z+H.
    exact_zero(determinant-p1*p2*b1*b2*schur)
    numerator = base*z*((d-t)*(z+f*f)+(d-q)*mf*mf)
    invariant = sp.im(sp.trace(U*R*K))
    exact_zero(invariant*determinant-numerator)

    # Left charge commutes with U, so its Hermitian-kernel trace is real.
    ql, dl, fl = sp.symbols("qL dL fL", real=True)
    QL = sp.diag(ql, ql, dl, fl, fl)
    exact_zero(sp.im(sp.trace(U*R*QL)))
    exact_zero(sp.im(sp.trace(U*R*(QL-K)))+invariant)

    # Vanishing for every z>0 is a polynomial identity, not a fitted zero.
    coefficients = sp.Poly((d-t)*(z+f*f)+(d-q)*mf*mf, z).all_coeffs()
    solutions = sp.solve(coefficients, [d, q], dict=True)
    assert solutions == [{d: t, q: t}]
    # A-T kills H^2 but not H^3; exact moment independently computed.
    i3_difference = sp.im(sp.trace(U*(H**3)*K.subs({q: 1, d: 0, t: 0})))
    exact_zero(i3_difference-base*mf*mf)

    return {
        "symbolic_inverse_verified": True,
        "full_resolvent_identity_verified": True,
        "low_moments": {"I0": "0", "I1": "0", "I2": "(d-t)*Ibase"},
        "Ibase": "f^2*u^2*Hu12*(m2/m1-m1/m2)",
        "resolvent_numerator": "Ibase*z*((d-t)*(z+f^2)+(d-q)*MF^2)",
        "denominator": "det(z*I5+M*Mdagger)>0 for z>0",
        "all_momenta_zero_iff_universal_charge": True,
        "A_minus_T_third_moment": "MF^2*Ibase",
        "goldstone_charge_difference_invariant": "-I(z)",
        "scope": "CP-odd weak-basis invariant; no loop or physical-angle coefficient computed",
    }


def numerical_checks():
    rng = np.random.default_rng(20261211)
    worst_inverse = worst_trace = worst_basis = 0.0
    cases = 24
    for _ in range(cases):
        m1, m2, md, f, u, mf, z = np.exp(rng.uniform(-1, 1, 7))
        q, d, t, h = rng.normal(size=4)
        M = np.array([[m1, 0, 0, 0, 0], [0, m2, 0, 0, 0],
                      [0, 0, md, -u, 1j*u], [f, 0, 0, mf, 0],
                      [0, f, 0, 0, mf]], complex)
        H = M@M.conj().T
        U = np.zeros((5, 5), complex)
        U[:2, :2] = [[rng.normal(), h], [h, rng.normal()]]
        QR = np.diag([q, q, d, t, t])
        R = np.linalg.inv(z*np.eye(5)+H)
        inv = np.linalg.inv(M)
        observed = np.trace(U@R@M@QR@inv).imag
        base = f*f*u*u*h*(m2/m1-m1/m2)
        expected = base*z*((d-t)*(z+f*f)+(d-q)*mf*mf)/np.linalg.det(z*np.eye(5)+H).real
        worst_trace = max(worst_trace, abs(observed-expected))
        worst_inverse = max(worst_inverse, np.max(abs((z*np.eye(5)+H)@R-np.eye(5))))
        L, _ = np.linalg.qr(rng.normal(size=(5, 5))+1j*rng.normal(size=(5, 5)))
        RR, _ = np.linalg.qr(rng.normal(size=(5, 5))+1j*rng.normal(size=(5, 5)))
        Mt = L@M@RR.conj().T
        Ut = L@U@L.conj().T
        Qt = RR@QR@RR.conj().T
        transformed = np.trace(Ut@np.linalg.inv(z*np.eye(5)+Mt@Mt.conj().T)
                               @Mt@Qt@np.linalg.inv(Mt)).imag
        worst_basis = max(worst_basis, abs(transformed-observed))
        # Conjugating every flavor spurion changes the CP-odd sign.
        cp = np.trace(U.conj()@R.conj()@M.conj()@QR.conj()@inv.conj()).imag
        assert abs(cp+observed) < 1e-12
    assert max(worst_trace, worst_inverse, worst_basis) < 3e-12
    # Report verified bounds rather than platform-specific BLAS roundoff.
    return {"seed": 20261211, "cases": cases,
            "max_inverse_residual_below": 3e-12,
            "max_trace_error_below": 3e-12,
            "max_independent_left_right_basis_error_below": 3e-12,
            "complex_conjugation_CP_odd_check": True}


def benchmark(mf_text, epsilon_text):
    mf, eps = mp.mpf(mf_text), mp.mpf(epsilon_text)
    mhat, ratio = mp.mpf("374.5152576900933"), mp.mpf("5.619865660388614")
    y = [mp.mpf(x) for x in ["0.00007462090719559042", "0.0003490076133471961", "0.01321"]]
    uy = [mp.mpf(x) for x in ["0.00000584", "0.00295", "0.8242"]]
    O = mp.matrix([[mp.mpf(x) for x in row] for row in [
        ["0.9949214278820424", "-0.10065309676120304", "0.0005535824578989174"],
        ["0.10058286340456901", "0.9939894882430653", "-0.04322019032381793"],
        ["0.0037999908546732693", "0.04305637437905258", "0.9990654176253102"]]])
    # Same literal real symmetric Yukawa matrix convention as round005.
    Yu = O*mp.diag(uy)*O.T
    Hu = Yu*Yu.T
    hu12 = Hu[0, 1]
    u0 = ratio*mhat*mp.sqrt(1+eps*eps)/eps
    assert 2*u0*u0 < mf*mf
    u = u0/mp.sqrt(1-2*u0*u0/(mf*mf))
    f = eps*mf
    md = mhat*mp.sqrt(1+2*u*u/(mf*mf))
    m1, m2 = [mp.mpf(246)/mp.sqrt(2)*yy*mp.sqrt(1+eps*eps) for yy in y[:2]]
    base = f*f*u*u*hu12*(m2/m1-m1/m2)
    # Dimensionless resolvent uses H/MF², so z below is dimensionless.
    mm1, mm2, dd, ff, uu = [a/mf for a in [m1, m2, md, f, u]]
    ihat = base/mf**4

    def denominator(z):
        p1, p2 = z+mm1*mm1, z+mm2*mm2
        D1 = (z+1)*p1+ff*ff*z
        D2 = (z+1)*p2+ff*ff*z
        return (z+dd*dd+2*uu*uu)*D1*D2-uu*uu*(p1*D2+p2*D1)

    probes = {}
    for label, (q, d, t) in {"A": (1, 1, 0), "T": (0, 1, 0),
                             "A_minus_T": (1, 0, 0), "universal": (1, 1, 1)}.items():
        values = []
        for z in [mp.mpf("0.0001"), mp.mpf("0.01"), mp.mpf(1), mp.mpf(100)]:
            det = denominator(z)
            assert det > 0
            value = ihat*z*((d-t)*(z+ff*ff)+(d-q))/det
            values.append({"z": float(z), "invariant": mp.nstr(value, 30)})
        probes[label] = values
    return {"MF_GeV": float(mf), "epsilon": float(eps), "u_GeV": mp.nstr(u, 30),
            "MD_GeV": mp.nstr(md, 30), "Hu12_literal_Yu": mp.nstr(hu12, 30),
            "I2_A_over_MF4": mp.nstr(ihat, 30),
            "resolvent_probes": probes,
            "not_a_theta_prediction": True,
            "flavor_inputs": "Displayed prior benchmark, no RG running/refit"}


def main():
    result = {"symbolic": symbolic_checks(), "numerical": numerical_checks(),
              "benchmarks": [benchmark("1e5", ".1"), benchmark("1e6", ".1"),
                             benchmark("1e6", ".05")],
              "claim_scope": "Exact algebraic obstruction to universal Hermitian-kernel protection; gauge matching remains uncomputed"}
    (HERE/"charge_resolvent_results.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
