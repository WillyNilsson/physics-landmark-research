#!/usr/bin/env python3
"""Conditional all-degree tree-quality certificate under coherent singlet dilation.

Real Wilson coefficients in the explicitly stated monomial basis obey |c|<=1.
Scalar magnitudes and renormalizable parameters are fixed; the two eta phases
are arbitrary. Exact rational outward bounds certify the determinant series.
This does not bound radiative matching or shifts of scalar magnitudes.
"""
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as F
import itertools
import json
import math
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
mp.mp.dps = 85
DEGREE = 4
LAMBDA = F(2400000000000000000)
MF = F(100000)
MHAT = F("374.5152576900933")
RATIO = F("5.619865660388614")
YD = [F(x) for x in ["0.00007462090719559042", "0.0003490076133471961", "0.01321"]]
YU = [F(x) for x in ["0.00000584", "0.00295", "0.8242"]]
O = sp.Matrix([[sp.Rational(x) for x in row] for row in [
    ["0.9949214278820424", "-0.10065309676120304", "0.0005535824578989174"],
    ["0.10058286340456901", "0.9939894882430653", "-0.04322019032381793"],
    ["0.0037999908546732693", "0.04305637437905258", "0.9990654176253102"],
]])
FIELDS = [
    ("X", (1, 0), (0, 0)), ("Xc", (-1, 0), (0, 0)),
    ("chi", (4, 2), (0, 0)), ("chic", (-4, -2), (0, 0)),
    ("eta1", (2, 1), (1, 0)), ("eta1c", (-2, -1), (-1, 0)),
    ("eta2", (2, 1), (0, 1)), ("eta2c", (-2, -1), (0, -1)),
]


def as_mp(x):
    return mp.mpf(x.numerator) / x.denominator


def sqrt_interval(q, digits=45):
    """Integer arithmetic certificate, not a floating-point root tolerance."""
    scale = 10 ** digits
    k = math.isqrt((q.numerator * scale * scale) // q.denominator)
    lo, hi = F(k, scale), F(k + 1, scale)
    assert 0 < lo and lo * lo <= q <= hi * hi
    return lo, hi


def zeros(n, m=None):
    return [[F(0) for _ in range(m or n)] for _ in range(n)]


def matmul(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def positive_scaling_certificate(a):
    """Floating-point solve proposes weights; every acceptance test is rational."""
    af = np.array([[float(x) for x in row] for row in a])
    for exponent in range(-10, -1):
        proposal_r = 10.0 ** exponent
        try:
            proposed = np.linalg.solve(np.eye(len(a)) - af / proposal_r, np.ones(len(a)))
        except np.linalg.LinAlgError:
            continue
        if not np.all(np.isfinite(proposed)) or not np.all(proposed > 0):
            continue
        w = [F(format(x, ".12e")) for x in proposed]
        r = max(sum((a[i][j] * w[j] for j in range(len(a))), F(0)) / w[i]
                for i in range(len(a)))
        if r < 1:
            assert all(sum(a[i][j] * w[j] for j in range(len(a))) <= r * w[i]
                       for i in range(len(a)))
            remainder = len(a) * r * r / (2 * (1 - r))
            return r, remainder, {
                "positive_weights_exact": [str(x) for x in w],
                "weighted_row_bound_exact": str(r),
                "weighted_row_bound": float(r),
                "logdet_order_ge_2_bound": float(remainder),
                "rational_Collatz_inequalities_pass": True,
                "unscaled_infinity_norm_bound": float(max(map(sum, a))),
            }
    raise AssertionError("No positive rational similarity certificate found")


def monomials():
    result = []
    for degree in range(DEGREE + 1):
        for inds in itertools.combinations_with_replacement(range(len(FIELDS)), degree):
            powers = tuple(inds.count(i) for i in range(len(FIELDS)))
            charge = tuple(sum(FIELDS[i][1][k] for i in inds) for k in range(2))
            phase = tuple(sum(FIELDS[i][2][k] for i in inds) for k in range(2))
            for hpower in range((DEGREE - degree) // 2 + 1):
                result.append({"indices": inds, "powers": powers,
                               "charge": charge, "phase": phase, "hpower": hpower,
                               "degree": degree + 2 * hpower,
                               "name": "*".join(FIELDS[i][0] for i in inds)
                                         + (f"*(HdagH)^{hpower}" if hpower else "")})
    return result


MONOMIALS = monomials()


def entry_operators(target, kind):
    min_degree = 1 if kind == "yukawa" else 2
    return [x for x in MONOMIALS if x["charge"] == target and x["degree"] >= min_degree]


def benchmark(epsilon, messenger_mass=MF, delta=F(1)):
    assert 0 < delta <= 1
    f = epsilon * messenger_mass
    vh2 = F(246 * 246, 2)
    vhl, vhu = sqrt_interval(vh2)
    u02 = (RATIO * MHAT) ** 2 * (1 + epsilon ** 2) / epsilon ** 2
    assert 2 * u02 < messenger_mass ** 2
    u2 = u02 / (1 - 2 * u02 / messenger_mass ** 2)
    ul, uu = sqrt_interval(u2)
    dl, du = sqrt_interval(MHAT ** 2 * (1 + 2 * u2 / messenger_mass ** 2))
    m_intervals = [sqrt_interval(vh2 * y * y * (1 + epsilon ** 2 if i < 2 else 1))
                   for i, y in enumerate(YD)]
    weights = [f / (delta * LAMBDA), f / (delta * LAMBDA),
               messenger_mass / (delta * LAMBDA), messenger_mass / (delta * LAMBDA),
               uu / (delta * LAMBDA), uu / (delta * LAMBDA),
               uu / (delta * LAMBDA), uu / (delta * LAMBDA)]
    hh = vh2 / LAMBDA ** 2
    # One extra formal variable of weight v/Lambda covers every (HdagH)^k.
    t = sum(weights) + vhu / LAMBDA
    assert 0 < t < 1
    tail = t ** (DEGREE + 1) / (1 - t)

    def weight(op, kind):
        value = (vhu if kind == "yukawa" else LAMBDA) * hh ** op["hpower"]
        for i in op["indices"]:
            value *= weights[i]
        return value

    # Renormalizable M and its inverse are fixed during the dilation. Only
    # scalar monomial weights above change. Higgs-pair weights stay fixed.
    # Exact inverse pattern, with outward rational bounds for absolute entries.
    inv = zeros(6)
    iphase = [[(0, 0) for _ in range(6)] for _ in range(6)]
    for i, (ml, _) in enumerate(m_intervals):
        inv[i][i] = 1 / ml
    inv[3][3] = 1 / dl
    for a in range(2):
        ml = m_intervals[a][0]
        inv[3][a] = uu * f / (dl * messenger_mass * ml)
        inv[3][4 + a] = uu / (dl * messenger_mass)
        inv[4 + a][a] = f / (messenger_mass * ml)
        inv[4 + a][4 + a] = 1 / messenger_mass
        iphase[3][a] = iphase[3][4 + a] = ((1, 0) if a == 0 else (0, 1))

    rowcharges = [(1, 0)] * 3 + [(2, 1), (0, 0), (0, 0)]
    colcharges = [(1, 0)] * 3 + [(1, 1), (0, 0), (0, 0)]
    entry_bounds = zeros(6)
    first = F(0)
    first_aligned = F(0)
    first_tail = F(0)
    blocks = defaultdict(F)
    counts = {}
    for i in range(6):
        for j in range(6):
            kind = "yukawa" if i < 3 else "mass"
            target = tuple(rowcharges[i][k] - colcharges[j][k] for k in range(2))
            ops = entry_operators(target, kind)
            label = ("QH" if i < 3 else "D" if i == 3 else "F") + ":" + (
                "d" if j < 3 else "D" if j == 3 else "F")
            counts[label] = len(ops)
            remainder = (vhu if kind == "yukawa" else LAMBDA) * tail
            entry_bounds[i][j] = remainder
            first_tail += inv[j][i] * remainder
            for op in ops:
                val = weight(op, kind)
                entry_bounds[i][j] += val
                p = tuple(iphase[j][i][k] + op["phase"][k] for k in range(2))
                if p != (0, 0):
                    first += inv[j][i] * val
                    blocks[label] += inv[j][i] * val
                if p[1] % 2:
                    first_aligned += inv[j][i] * val
    a = matmul(inv, entry_bounds)
    r, nonlinear, down_cert = positive_scaling_certificate(a)
    down_bound = first + first_tail + nonlinear

    # Exact real up matrix: the displayed O is taken literally, not presumed
    # exactly orthogonal after rounding. Its rational inverse removes that issue.
    upinv_dimensionless = O.T.inv() * sp.diag(*[1 / sp.Rational(y.numerator, y.denominator)
                                             for y in YU]) * O.inv()
    upinv = [[F(abs(x)) / vhl for x in row] for row in upinv_dimensionless.tolist()]
    upops = entry_operators((0, 0), "yukawa")
    upentry = sum((weight(op, "yukawa") for op in upops), F(0)) + vhu * tail
    upimag = sum((weight(op, "yukawa") for op in upops if op["phase"] != (0, 0)), F(0))
    upfirst = (upimag + vhu * tail) * sum(map(sum, upinv))
    upa = matmul(upinv, [[upentry] * 3 for _ in range(3)])
    _, upnonlinear, up_cert = positive_scaling_certificate(upa)
    up_bound = upfirst + upnonlinear

    eops = entry_operators((-1, 0), "mass")
    eentry = sum((weight(op, "mass") for op in eops), F(0)) + LAMBDA * tail
    efirst = (sum((weight(op, "mass") for op in eops if op["phase"] != (0, 0)), F(0))
              + LAMBDA * tail) / f
    _, enonlinear, e_cert = positive_scaling_certificate([[eentry / f]])
    e_bound = efirst + enonlinear

    # Convention: theta_eff includes c_O Im(O/Lambda^degree), |c_O|<=1,
    # with one representative from each conjugate pair. No hidden 32*pi² factor.
    direct = F(0)
    direct_count = 0
    for op in MONOMIALS:
        conj_powers = tuple(op["powers"][i ^ 1] for i in range(8))
        if (op["degree"] > 0 and op["charge"] == (0, 0)
                and op["phase"] != (0, 0) and op["powers"] < conj_powers):
            direct += weight(op, "mass") / LAMBDA
            direct_count += 1
    direct += tail
    total = down_bound + up_bound + e_bound + direct
    assert 0 < total < F(1, 1000000)

    leading = 2 * epsilon * u2 / (LAMBDA * dl * delta ** 2)
    # An explicit allowed perturbation saturates the leading cross-messenger
    # term: e_F1,D=+X eta2*/Lambda and e_F2,D=-X eta1*/Lambda.
    um = mp.sqrt(as_mp(u2)); dm = mp.sqrt(as_mp(MHAT ** 2 * (1 + 2 * u2 / messenger_mass ** 2)))
    full = mp.matrix(6)
    for i, y in enumerate(YD):
        full[i, i] = mp.sqrt(as_mp(vh2)) * as_mp(y) * (
            mp.sqrt(1 + as_mp(epsilon) ** 2) if i < 2 else 1)
    full[3, 3] = dm
    full[3, 4], full[3, 5] = -um, mp.j * um
    for i in range(2):
        full[4 + i, i], full[4 + i, 4 + i] = as_mp(f), as_mp(messenger_mass)
    # Check that lowering the messenger scale preserves the intended tree fit.
    effective = mp.matrix(4)
    for i, y in enumerate(YD):
        effective[i, i] = mp.sqrt(as_mp(vh2)) * as_mp(y)
    effective[3, 0] = as_mp(RATIO * MHAT)
    effective[3, 1] = -mp.j * as_mp(RATIO * MHAT)
    effective[3, 3] = as_mp(MHAT)
    eo, ud = mp.eighe(full * full.H)
    e4, ud4 = mp.eighe(effective * effective.H)
    oup = mp.matrix([[as_mp(F(x)) for x in row] for row in O.tolist()])
    yup = oup * mp.diag([as_mp(x) for x in YU]) * oup.T
    _, uu_matrix = mp.eighe(yup * yup.T)
    v6, v4 = uu_matrix.T * ud[:3, :3], uu_matrix.T * ud4[:3, :3]
    mass_error = max(abs(mp.sqrt(eo[i] / e4[i]) - 1) for i in range(3))
    ckm_error = max(abs(abs(v6[i, j]) - abs(v4[i, j])) for i in range(3) for j in range(3))
    jarlskog = mp.im(v6[0, 0] * v6[1, 1] * mp.conj(v6[0, 1]) * mp.conj(v6[1, 0]))
    assert mass_error < mp.mpf("1e-10") and ckm_error < mp.mpf("1e-10")
    base_det = mp.det(full)
    full[4, 3] = mp.j * as_mp(f) * um / as_mp(LAMBDA * delta ** 2)
    full[5, 3] = -as_mp(f) * um / as_mp(LAMBDA * delta ** 2)
    phase = mp.arg(mp.det(full) / base_det)
    expected = mp.atan(2 * as_mp(epsilon) * um ** 2 / (as_mp(LAMBDA * delta ** 2) * dm))
    assert abs(phase - expected) < mp.mpf("1e-75")
    assert abs(phase) <= as_mp(total)

    return {
        "delta": float(delta), "epsilon_mass_ratio": float(epsilon),
        "X_vev_GeV": float(f / delta), "eta_vev_GeV": float(um / as_mp(delta)),
        "M_D_bare_GeV": float(dm), "M_F_GeV": float(messenger_mass),
        "chi_vev_GeV": float(messenger_mass / delta),
        "lambda_D": float(as_mp(delta) * dm / as_mp(f)),
        "lambda_E": float(delta), "G_and_HF_Yukawa_multiplier": float(delta),
        "all_renormalizable_colored_mass_entries_unchanged": True,
        "tree_light_mass_relative_error_vs_4x4": float(mass_error),
        "tree_CKM_modulus_error_vs_4x4": float(ckm_error),
        "full_6x6_Jarlskog": float(jarlskog),
        "full_down_singular_masses_GeV": [float(mp.sqrt(z)) for z in eo],
        "cutoff_GeV": float(LAMBDA), "enumerated_total_scalar_degree": DEGREE,
        "uniform_in_both_eta_phases": True,
        "sum_formal_dimensionless_weights": float(t),
        "degree_ge_5_majorant_dimensionless": float(tail),
        "finite_operator_counts_per_matrix_entry_type": counts,
        "down_first_order_phase_uniform": float(first),
        "down_first_order_aligned": float(first_aligned),
        "down_first_order_tail": float(first_tail),
        "down_first_order_by_block": {k: float(v) for k, v in sorted(blocks.items())},
        "down_determinant_bound": float(down_bound),
        "up_determinant_bound": float(up_bound),
        "exotic_E_determinant_bound": float(e_bound),
        "direct_theta_bound": float(direct),
        "direct_theta_finite_conjugate_pairs": direct_count,
        "total_tree_quality_bound": float(total),
        "certified_tree_quality_below_1e_minus10": bool(total < F(1, 10 ** 10)),
        "explicit_adversarial_phase_exceeds_1e_minus10": bool(abs(phase) > mp.mpf("1e-10")),
        "total_tree_quality_bound_exact": str(total),
        "leading_F_to_D_cross_term_upper": float(leading),
        "explicit_adversarial_F_to_D_phase": float(phase),
        "adversarial_exact_det_vs_arctan_error": float(abs(phase - expected)),
        "down_similarity_certificate": down_cert,
        "up_similarity_certificate": up_cert,
        "E_similarity_certificate": e_cert,
        "root_intervals_certified_by_integer_squares": True,
    }


def main():
    # A reviewable finite catalogue accompanies the all-degree tail proof.
    catalogue = {}
    targets = {
        "QH:d": ((0, 0), "yukawa"), "QH:D": ((0, -1), "yukawa"),
        "QH:F": ((1, 0), "yukawa"), "D:d": ((1, 1), "mass"),
        "D:D": ((1, 0), "mass"), "D:F": ((2, 1), "mass"),
        "F:d": ((-1, 0), "mass"), "F:D": ((-1, -1), "mass"),
        "F:F": ((0, 0), "mass"), "E:E": ((-1, 0), "mass"),
        "QHtilde:u": ((0, 0), "yukawa"),
    }
    for label, (target, kind) in targets.items():
        catalogue[label] = {"required_scalar_charge": target, "kind": kind,
                            "operators": [{"monomial": x["name"].lstrip("*"),
                                           "scalar_degree_including_Higgs_pairs": x["degree"],
                                           "eta_phase_exponents": x["phase"]}
                                          for x in entry_operators(target, kind)]}
    assert {x["name"] for x in entry_operators((-1, -1), "mass") if x["degree"] == 2} == {
        "X*eta1c", "X*eta2c"}
    (HERE / "operator_catalogue.json").write_text(json.dumps(catalogue, indent=2) + "\n")
    deltas = [F(x) for x in ["1", "0.3", "0.1", "0.05", "0.03"]]
    cases = [benchmark(F("0.1"), F("100000"), delta) for delta in deltas]
    assert all(x["certified_tree_quality_below_1e_minus10"] for x in cases[:-1])
    assert cases[-1]["explicit_adversarial_phase_exceeds_1e_minus10"]
    masses = [x["full_down_singular_masses_GeV"] for x in cases]
    assert all(m == masses[0] for m in masses)
    result = {
        "claim": "All-degree derivative-free tree-quality bound under the stated coefficient box and fixed scalar magnitudes",
        "excluded": ["radiative corrections", "higher-dimensional scalar-potential shifts of magnitudes",
                     "nonperturbative condensates", "general EFT convergence without the coefficient assumption",
                     "full strong-CP landmark solution"],
        "basis": "One coefficient per commuting singlet monomial, Higgs-pair power and fermion flavor entry; all real and absolute value at most one",
        "theta_normalization": "L includes gs²/(32pi²) [theta+sum c Im(O/Lambda^dimO)] G Gtilde",
        "exotic_E_renormalizable_coupling": "lambda_E=delta and Xvev=f/delta; unperturbed mass f is fixed",
        "scaling": "All new singlet vevs divided by delta; their Yukawas multiplied by delta; Higgs vev, MF and all fermion mass entries fixed",
        "baseline_source_sha256": "a95e5168e222dfd73790144cfaf667e2f028df138089f95d7a9a4f674b13e416",
        "cases": cases,
    }
    text = json.dumps(result, indent=2) + "\n"
    (HERE / "dilated_quality_results.json").write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
