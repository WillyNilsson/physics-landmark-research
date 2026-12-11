#!/usr/bin/env python3
"""Finite flavor-reflection certificate and deliberately delayed CP benchmarks.

This verifies algebra, not a complete radiative strong-CP calculation.
Run with Python 3, numpy, scipy, sympy. Writes flavor_results.json beside itself.
"""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.linalg import cholesky

OUT = Path(__file__).resolve().parent


def matching(m, hu, avec, bvec, mass=sp.Integer(1)):
    b = (avec + sp.I * bvec).T
    hd = m * (sp.eye(3) - sp.conjugate(b.T) * b / (mass**2 + (b * sp.conjugate(b.T))[0])) * m.T
    aa, cc = m.T * m, m.T * hu * m
    words = [sp.eye(3), aa, cc, aa**2, cc**2, aa*cc + cc*aa]
    cross = [sp.simplify((avec.T * word * bvec)[0]) for word in words]
    invariant = sp.simplify(sp.im((hu*hd-hd*hu).det()))
    return aa, cc, hd, cross, invariant


def jet_derivative(poly):
    """For a'=Aa, b'=Ab, A'=3A²-3C, C'=0, with real columns.

    Each tuple denotes the noncommutative word between a^T and b.
    Universal terms and all new-field terms are intentionally omitted.
    """
    out = defaultdict(int)
    for word, coefficient in poly.items():
        out[("A",) + word] += coefficient
        out[word + ("A",)] += coefficient
        for i, letter in enumerate(word):
            if letter == "A":
                out[word[:i] + ("A", "A") + word[i+1:]] += 3*coefficient
                out[word[:i] + ("C",) + word[i+1:]] -= 3*coefficient
    return {word: coefficient for word, coefficient in out.items() if coefficient}


def eval_jet(poly, aa, cc, avec, bvec):
    result = sp.Integer(0)
    for word, coefficient in poly.items():
        matrix = sp.eye(3)
        for letter in word:
            matrix = matrix * {"A": aa, "C": cc}[letter]
        result += coefficient * (avec.T * matrix * bvec)[0]
    return sp.simplify(result)


def main():
    avec, bvec = sp.Matrix([1, 0, 0]), sp.Matrix([0, 1, 0])
    examples = {
        "A_delayed": (sp.Matrix([[1, 0, 1], [0, 2, 1], [0, 0, 3]]), sp.diag(1, 16, 81)),
        "C_delayed": (sp.diag(1, 2, 3), sp.Matrix([[2, 0, 1], [0, 3, 1], [1, 1, 4]])),
    }
    result = {"status": "scoped exact algebra; full strong-CP problem not solved", "examples": {}}
    for name, (m, hu) in examples.items():
        aa, cc, hd, cross, invariant = matching(m, hu, avec, bvec)
        assert invariant != 0
        result["examples"][name] = {
            "A": str(aa), "C": str(cc), "Hd": str(hd),
            "contractions_I_A_C_A2_C2_ACplusCA": list(map(str, cross)),
            "Im_det_commutator": str(invariant),
        }
    assert result["examples"]["A_delayed"]["Im_det_commutator"] == "-936000"
    assert result["examples"]["C_delayed"]["Im_det_commutator"] == "-628/9"
    assert result["examples"]["C_delayed"]["contractions_I_A_C_A2_C2_ACplusCA"] == ["0", "0", "0", "0", "18", "0"]

    # Exact symbolic form of the graph-cut argument in the proof.
    x, y, a13, a23, c13, c23 = sp.symbols("x y a13 a23 c13 c23", real=True)
    polynomial = sp.expand((x*a13+y*c13)*(x*a23+y*c23))
    assert sp.Poly(polynomial, x, y).coeff_monomial(x*x) == a13*a23
    assert sp.Poly(polynomial, x, y).coeff_monomial(y*y) == c13*c23
    assert sp.Poly(polynomial, x, y).coeff_monomial(x*y) == a13*c23+c13*a23

    # General weak-CP formula for the maximally delayed texture.
    p, q, r, s, t, alpha, beta, gamma, k = sp.symbols("p q r s t alpha beta gamma k", real=True)
    hu = sp.Matrix([[p, 0, r], [0, q, s], [r, s, t]])
    hd = sp.Matrix([[alpha, -sp.I*k, 0], [sp.I*k, beta, 0], [0, 0, gamma]])
    formula = 2*k*r*s*(p-q)*((alpha-gamma)*(beta-gamma)-k*k)
    assert sp.simplify(sp.im(sp.expand((hu*hd-hd*hu).det())) - formula) == 0
    result["delayed_texture_weak_CP_formula"] = str(formula)

    # One-loop SM-Yukawa-only leading-log subsystem: exact noncommutative jets.
    jets = [{(): 1}]
    for _ in range(4):
        jets.append(jet_derivative(jets[-1]))
    expected_fourth = {
        ("A", "A", "A", "A"): 880,
        ("A", "A", "C"): -384,
        ("A", "C", "A"): -312,
        ("C", "A", "A"): -384,
        ("C", "C"): 216,
    }
    assert jets[4] == expected_fourth
    m, hu = examples["C_delayed"]
    aa, cc, _, _, _ = matching(m, hu, avec, bvec)
    values = [eval_jet(poly, aa, cc, avec, bvec) for poly in jets]
    assert values == [0, 0, 0, 0, 3888]
    result["SM_Yukawa_only_overlap_jets_order0_to4"] = list(map(str, values))
    result["SM_Yukawa_only_overlap_coefficient_t4"] = str(values[4] / sp.factorial(4))
    result["SM_Yukawa_only_fourth_jet_words"] = {"".join(w): c for w, c in jets[4].items()}

    # Independent numerical conjugations of exact block-protected examples.
    rng = np.random.default_rng(20261211)
    worst = {"cross": 0.0, "orthogonality": 0.0, "Hu_CP": 0.0, "Hd_CP": 0.0}
    for _ in range(64):
        orth, _ = np.linalg.qr(rng.normal(size=(3, 3)))
        dblock = rng.normal(size=(2, 2)); cblock = rng.normal(size=(2, 2))
        a0, c0 = np.zeros((3, 3)), np.zeros((3, 3))
        a0[0, 0] = 1+rng.random(); c0[0, 0] = 1+rng.random()
        a0[1:, 1:] = dblock.T@dblock+np.eye(2)
        c0[1:, 1:] = cblock.T@cblock+np.eye(2)
        a, c = orth@a0@orth.T, orth@c0@orth.T
        av = orth[:, 0]; bv = orth@np.array([0., .6, .8])
        reflection = orth@np.diag([1., -1., -1.])@orth.T
        mnum = cholesky(a, lower=False)
        invm = np.linalg.inv(mnum)
        hunum = invm.T@c@invm
        bnum = av+1j*bv
        hdnum = mnum@(np.eye(3)-np.outer(bnum.conj(), bnum)/(1+np.vdot(bnum,bnum).real))@mnum.T
        lifted = mnum@reflection@invm
        six = [np.eye(3), a, c, a@a, c@c, a@c+c@a]
        worst["cross"] = max(worst["cross"], max(abs(av@w@bv) for w in six))
        worst["orthogonality"] = max(worst["orthogonality"], np.linalg.norm(lifted@lifted.T-np.eye(3)))
        worst["Hu_CP"] = max(worst["Hu_CP"], np.linalg.norm(lifted@hunum@lifted.T-hunum))
        worst["Hd_CP"] = max(worst["Hd_CP"], np.linalg.norm(lifted@hdnum@lifted.T-hdnum.conj()))
    assert max(worst.values()) < 2e-12
    result["random_reflection_checks"] = {"cases": 64, "max_absolute_errors": worst}
    (OUT/"flavor_results.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
