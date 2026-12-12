#!/usr/bin/env python3
"""Finite direct scalar matching on the certified one-loop vacuum enclosure.

Every acceptance gate uses exact rational intervals. Numerical eigensolvers
only propose the reference bases already certified by round009. The scalar
matrix may contain arbitrary noncommuting quality portals. Renormalizable
fermion masses and their diagonalization matrices vary with the vacuum.
Fermionic quality operators inside loops and higher radiative orders are not
part of this certificate.
"""
from __future__ import annotations

from fractions import Fraction as F
import hashlib
import json
import math
from pathlib import Path
import sys

import sympy as sp

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OLD = ROOT / "round_009/strong_cp_quantum_quality"
sys.path.insert(0, str(OLD / "optional_quality_theta"))
import verify_reference_scalar_theta as ref

c, p, q = ref.c, ref.p, ref.q
N = 7
EVEN = [2, 4, 6, 8, 11]
ODD = [5, 7, 9, 10]


def rounded(A, digits=35):
    return [[p.up(x, digits) for x in row] for row in A]


def absolute(A):
    return [[abs(x) for x in row] for row in A]


def interval_absolute(A):
    return [[x.abs() for x in row] for row in A]


def add(*matrices):
    ans = p.zmat(len(matrices[0]), len(matrices[0][0]))
    for matrix in matrices:
        ans = p.add(ans, matrix)
    return rounded(ans)


def odd_part(A):
    ans = p.zmat(12)
    for i in EVEN:
        for j in ODD:
            ans[i][j] = ans[j][i] = A[i][j]
    return ans


def relative_odd_envelope(A, E):
    """Use ||[[0,C],[C^T,0]]|| = ||C||, without a sqrt(2) Frobenius loss."""
    parity = [-1 if i in ODD else 1 for i in range(12)]
    assert all(A[i][j].lo == A[i][j].hi == 0
               for i in range(12) for j in range(12) if parity[i] != parity[j])
    assert all(E[i][j] == 0 for i in range(12) for j in range(12) if parity[i] == parity[j])
    lam, U = p.mp.eigsy(p.mp_matrix(p.midmat(A)))
    root = U * p.mp.diag([1 / p.mp.sqrt(x) for x in lam]) * U.T
    T = [[F(p.mp.nstr(root[i, j], 72)) if parity[i] == parity[j] else F(0)
          for j in range(12)] for i in range(12)]
    B = ref.imm(ref.imm(p.transpose(T), A), T)
    error = p.froI([[B[i][j] - int(i == j) for j in range(12)] for i in range(12)])
    assert error < F(1, 10**10)
    absT = absolute(T)
    transformed = p.mm(p.mm(p.transpose(absT), E), absT)
    upper = p.sqrup(sum(transformed[i][j] ** 2 for i in range(12) if parity[i] == 1 for j in ODD))
    return p.up(upper / (1 - error), 35), dict(
        congruence_identity_error=error, off_diagonal_block_Frobenius_upper=upper,
        parity_projection_of_proposed_inverse_square_root=True,
        exact_block_operator_norm_identity_used=True)


def load_vacuum():
    path = OLD / "quality_in_loop_results.json"
    result = json.loads(path.read_text())
    e = list(map(F, result["exact_rational_certificate"]["coordinate_envelope"]))
    assert len(e) == N and all(0 <= a < b for a, b in zip(e, c.R))
    return e, result, path


def reference_fermions():
    rat = lambda x: sp.Rational(x)
    f = rat(p.f0)
    u, d = sp.sqrt(rat(p.U2)), sp.sqrt(rat(p.MD2))
    m1, m2 = [rat(y) * sp.sqrt(rat(p.H2 * (1 + p.f0 * p.f0))) for y in
              [F("7.462090719559042e-5"), F("3.490076133471961e-4")]]
    M = sp.Matrix([[m1, 0, 0, 0, 0], [0, m2, 0, 0, 0],
                   [0, 0, d, -u, -u], [f, 0, 0, 1, 0], [0, f, 0, 0, 1]])
    interval = lambda A: [[p.eval_expr(sp.simplify(x)) for x in row] for row in A.tolist()]
    L, lo, hi, errL, metaL = ref.spectral_vectors(interval(M * M.T))
    R, _, _, errR, metaR = ref.spectral_vectors(interval(M.T * M))
    v = sp.sqrt(rat(2 * p.H2))
    ch = sp.diag(1, 1, 0, 0, 0) * M / v
    xp, xm = sp.zeros(5), sp.zeros(5)
    xp[2, 2] = xm[2, 2] = d / (sp.sqrt(2) * f)
    xp[3, 0] = xp[4, 1] = 1 / sp.sqrt(2)
    xm[3, 0] = xm[4, 1] = -1 / sp.sqrt(2)
    eta1, eta2 = sp.zeros(5), sp.zeros(5)
    eta1[2, 3], eta2[2, 4] = -1 / sp.sqrt(2), 1 / sp.sqrt(2)
    magnitudes = []
    for C in [ch, xp, xm, eta1, eta1, eta2, eta2]:
        CI = interval(C)
        mid = p.midmat(CI)
        approx = p.mm(p.mm(p.transpose(L), mid), R)
        error = p.errmat(CI) + p.fro(mid) * (errL * (1 + metaR["orthogonality_error"]) + errR)
        magnitudes.append([[abs(x) + error for x in row] for row in approx])
    labs = [[abs(x) + errL for x in row] for row in L]
    rabs = [[abs(x) + errR for x in row] for row in R]
    return lo, hi, labs, rabs, magnitudes, dict(left=metaL, right=metaR)


def positive_fixed_bound(b, K, digits=40):
    """A positive affine enclosure, validated by an exact supersolution gate."""
    n = len(b)
    row = max(sum(x) for x in K)
    assert row < F(1, 2)
    start = max(b) / (1 - row)
    x = [start] * n
    for _ in range(50):
        x = [p.up(b[i] + sum(K[i][j] * x[j] for j in range(n)), digits) for i in range(n)]
    assert all(b[i] + sum(K[i][j] * x[j] for j in range(n)) <= x[i] for i in range(n))
    return x, row


def uniform_fermion_sum(envelope):
    """Relative two-sided diagonal perturbations avoid inverse-light-gap loss.

    M(t) = DL M0 DR, with diagonal positive DL and DR. The paired singular
    vector equations give a positive eight-variable enclosure for each
    column of U0^T U(t), V0^T V(t). This controls the changing vertices.
    """
    eh, ex, ec, ea, eb, ep, eq = envelope
    rlo = [1 - ea, 1 - eq]
    rhi = [p.sqrup((1 + ea) ** 2 + eb ** 2), p.sqrup((1 + eq) ** 2 + ep ** 2)]
    hlo, hhi, xlo, xhi = 1 - eh, 1 + eh, 1 - ex, 1 + ex
    llo = [hlo / (xhi * rhi[0]), hlo / (xhi * rhi[1]), F(1), 1 / rhi[0], 1 / rhi[1]]
    lhi = [hhi / (xlo * rlo[0]), hhi / (xlo * rlo[1]), F(1), 1 / rlo[0], 1 / rlo[1]]
    rdl = [xlo * rlo[0], xlo * rlo[1], xlo, rlo[0], rlo[1]]
    rdu = [xhi * rhi[0], xhi * rhi[1], xhi, rhi[0], rhi[1]]
    assert min(llo + rdl) > 0
    lo, hi, labs, rabs, y0, spectral = reference_fermions()
    lower = [x * min(llo) * min(rdl) for x in lo]
    upper = [x * max(lhi) * max(rdu) for x in hi]
    assert all(upper[i] < lower[i + 1] for i in range(4))

    def diagonal_congruence(U, diag):
        return rounded([[sum(U[k][i] * diag[k] * U[k][j] for k in range(5))
                         for j in range(5)] for i in range(5)], 45)

    ldiff = [max(abs(a - 1), abs(b - 1)) for a, b in zip(llo, lhi)]
    linv = [max(abs(1 - 1 / a), abs(1 - 1 / b)) for a, b in zip(llo, lhi)]
    rdiff = [max(abs(a - 1), abs(b - 1)) for a, b in zip(rdl, rdu)]
    rinv = [max(abs(1 - 1 / a), abs(1 - 1 / b)) for a, b in zip(rdl, rdu)]
    A = diagonal_congruence(labs, linv)   # U0^T (I-DL^-1) U0.
    Z = diagonal_congruence(labs, ldiff)  # U0^T (DL-I) U0.
    B = diagonal_congruence(rabs, rdiff)  # V0^T (DR-I) V0.
    W = diagonal_congruence(rabs, rinv)   # V0^T (I-DR^-1) V0.
    CB, DB = p.eye(5), p.eye(5)
    rows = []
    for j in range(5):
        others = [i for i in range(5) if i != j]
        src, K = [F(0)] * 8, p.zmat(8)
        for row, i in enumerate(others):
            gap = lower[j] ** 2 - hi[i] ** 2 if i < j else lo[i] ** 2 - upper[j] ** 2
            assert gap > 0
            al, be, ga = upper[j] ** 2 / gap, hi[i] * upper[j] / gap, hi[i] ** 2 / gap
            LC = [al * A[i][k] + ga * Z[i][k] for k in range(5)]
            LD = [be * (B[i][k] + W[i][k]) for k in range(5)]
            RC = [be * (A[i][k] + Z[i][k]) for k in range(5)]
            RD = [al * W[i][k] + ga * B[i][k] for k in range(5)]
            src[row], src[row + 4] = LC[j] + LD[j], RC[j] + RD[j]
            for col, k in enumerate(others):
                K[row][col], K[row][col + 4] = LC[k], LD[k]
                K[row + 4][col], K[row + 4][col + 4] = RC[k], RD[k]
        sol, rowbound = positive_fixed_bound(src, K)
        rows.append(rowbound)
        for k, i in enumerate(others):
            CB[i][j], DB[i][j] = sol[k], sol[k + 4]
    shifted = [rounded(p.mm(p.mm(p.transpose(CB), Y), DB), 40) for Y in y0]
    norm = [[p.sqrup(sum(Y[i][j] ** 2 for Y in shifted)) for j in range(5)] for i in range(5)]
    old_total = sum((upper[j] / lower[i] + upper[i] / lower[j]) * norm[i][j] * norm[j][i]
                    for i in range(5) for j in range(5)) + 2
    product_sum = sum(norm[i][j] * norm[j][i] for i in range(5) for j in range(5)) + 1
    total = old_total + 2 * product_sum
    return p.up(total, 35), dict(
        reference_spectrum_lower=lo, reference_spectrum_upper=hi,
        shifted_spectrum_lower=lower, shifted_spectrum_upper=upper,
        radial_eta_lower=rlo, radial_eta_upper=rhi,
        left_overlap_absolute=CB, right_overlap_absolute=DB,
        relative_singular_vector_contraction_rows=rows,
        reference_spectral_certificates=spectral,
        previous_mass_ratio_sum=p.up(old_total, 35), unweighted_vertex_product_sum=p.up(product_sum, 35),
        exotic_contribution_to_improved_sum=4, all_diagonalization_changes_included=True)


def full_effective_quality_envelope(records, meta, delta_min=F(1, 10)):
    """Entrywise bound on S_delta E_delta(t) S_delta over the old box."""
    f, w, u2 = q.F0 / c.DELTA, q.MF / c.DELTA, q.U2 / c.DELTA ** 2
    squares = [2 * q.H2] * 4 + [2 * f * f] * 2 + [2 * w * w] * 2 + [2 * u2] * 4
    ds = [q.sqrt_interval(x)[0] / c.SCALE for x in squares]
    E = p.zmat(12)
    for record in records:
        ns = sum(record["operator"]["powers"])
        for a in range(12):
            for b in range(12):
                rs = int(a >= 4) + int(b >= 4)
                exponent = 2 * rs - ns
                factor = c.DELTA ** (ns-rs) * delta_min ** min(exponent, 0) / (ds[a] * ds[b])
                E[a][b] += factor * sum(abs(coef) * math.prod(c.R[k] ** powers[k] for k in range(N))
                                        for powers, coef in record["hessian_polynomials"][a][b].items())
    tailds = [ds[i] * (c.DELTA if i >= 4 else 1) for i in range(12)]
    for a in range(12):
        for b in range(12):
            E[a][b] += meta["tail_derivative_bounds"][2] / (tailds[a] * tailds[b])
    return rounded(E, 40)


def delta_power_quality_derivatives(records, meta, power, delta_min=F(1, 10)):
    """Uniform envelopes for delta^power E and its first chart derivatives."""
    f, w, u2 = q.F0 / c.DELTA, q.MF / c.DELTA, q.U2 / c.DELTA ** 2
    squares = [2 * q.H2] * 4 + [2 * f * f] * 2 + [2 * w * w] * 2 + [2 * u2] * 4
    ds = [q.sqrt_interval(x)[0] / c.SCALE for x in squares]
    E, Ei = p.zmat(12), [p.zmat(12) for _ in range(N)]
    for record in records:
        ns = sum(record["operator"]["powers"])
        for a in range(12):
            for b in range(12):
                rs = int(a >= 4) + int(b >= 4)
                exponent = power + rs - ns
                factor = c.DELTA ** (ns-rs) * delta_min ** min(exponent, 0) / (ds[a] * ds[b])
                for powers, coef in record["hessian_polynomials"][a][b].items():
                    base = abs(coef) * factor
                    E[a][b] += base * math.prod(c.R[k] ** powers[k] for k in range(N))
                    for i in range(N):
                        if powers[i]:
                            Ei[i][a][b] += base * powers[i] * math.prod(
                                c.R[k] ** (powers[k] - int(k == i)) for k in range(N))
    # The old tail was already uniform. Since delta^power<=1, retaining it
    # unchanged is conservative for every nonnegative power used here.
    assert power >= 0
    tailds = [ds[i] * (c.DELTA if i >= 4 else 1) for i in range(12)]
    for a in range(12):
        for b in range(12):
            E[a][b] += meta["tail_derivative_bounds"][2] / (tailds[a] * tailds[b])
            for i in range(N):
                Ei[i][a][b] += meta["tail_derivative_bounds"][3] / (tailds[a] * tailds[b])
    return rounded(E, 40), [rounded(x, 40) for x in Ei]


def weighted_vacuum_enclosure(sectors, E, Ei, Eij, records, quality_meta,
                             delta_min=F(1, 10), prepared=None):
    """Certify delta^2 times the vacuum shift, retaining coherent scaling.

    The previous uniform derivative matrix K remains valid. Only its source
    is sharpened: delta^2 P_delta has row weights delta^2 for H and delta^4
    for all singlet coordinates. Each finite monomial and norm receives its
    proper weight before maximization over the delta interval.
    """
    assert F(1, 10) <= delta_min <= 1
    if prepared is None:
        base = c.baseline_scalar_bounds(sectors)
        g, h, loop_meta = c.loop_difference_bounds(E, Ei, Eij, base)
        classical, K0, baseline = c.recertify_baseline(sectors)
        _, P1, _, _ = q.build_polynomials(F(1))
        P1 = [[x * c.SCALE**4 for x in row] for row in P1]
        K = rounded([[K0[i][j] + sum(abs(P1[i][a]) * h[a][j] for a in range(N))
                      for j in range(N)] for i in range(N)], 45)
        rows = [sum(K[i][j] * c.R[j] for j in range(N)) / c.R[i] for i in range(N)]
        assert max(rows) < 1
        _, Psmall, polys, _ = q.build_polynomials(c.DELTA)
        source_records = []
        for op, poly in polys:
            if op["degree"] < 5:
                continue
            pg, _ = q.precondition(poly, Psmall)
            source_records.append((op, [abs(pg[i].get(q.ZERO, F(0))) for i in range(N)]))
        prepared = base, loop_meta, classical, P1, K, rows, source_records
    base, loop_meta, classical, P1, K, rows, source_records = prepared
    finite_unweighted, finite_weighted = [F(0)] * N, [F(0)] * N
    for op, sources in source_records:
        ns = sum(op["powers"])
        for i in range(N):
            source = sources[i]
            source_exponent = (2 if i else 0) - ns
            exponent = 2 + source_exponent
            finite_unweighted[i] += source
            finite_weighted[i] += source * c.DELTA ** (-source_exponent) * delta_min ** min(exponent, 0)
    tail = [classical[i] - finite_unweighted[i] for i in range(N)]
    assert min(tail) >= 0
    classical_weighted = [finite_weighted[i] + tail[i] for i in range(N)]

    powers = {power: delta_power_quality_derivatives(records, quality_meta, power, delta_min)
              for power in (1, 2, 4)}
    _, _, fpH, fpS, a1, _, _ = base
    L = loop_meta["trace_Hessian_Lipschitz"]
    loop = F(1, 64) / F(314, 100)**2
    weighted_loop_source = []
    norm_cache = {}
    for power, (ep, eip) in powers.items():
        norm_cache[power] = c.norm(ep), list(map(c.norm, eip))
    for i in range(N):
        power = 2 if i == 0 else 4
        ep, eip = powers[power]
        e0linear, _ = norm_cache[power]
        e0product, e1product = norm_cache[power // 2]
        grad = [loop * (L * (e0linear * a1[a] + e0product * e1product[a])
                        + fpH * c.norm(eip[a], range(4))
                        + fpS * c.norm(eip[a], range(4, 12))) for a in range(N)]
        weighted_loop_source.append(sum(abs(P1[i][a]) * grad[a] for a in range(N)))
    source = [p.up(classical_weighted[i] + weighted_loop_source[i], 35) for i in range(N)]
    self_mapping = [source[i] / c.R[i] + rows[i] for i in range(N)]
    assert max(self_mapping) < 1
    weighted = list(c.R)
    for _ in range(150):
        weighted = [p.up(source[i] + sum(K[i][j] * weighted[j] for j in range(N)), 35)
                    for i in range(N)]
    assert all(source[i] + sum(K[i][j] * weighted[j] for j in range(N)) <= weighted[i]
               for i in range(N))
    return weighted, dict(
        delta_interval=[delta_min, F(1)],
        classical_delta_squared_source=classical_weighted,
        loop_delta_squared_source=weighted_loop_source,
        total_delta_squared_source=source,
        contraction_rows=rows, self_mapping_rows=self_mapping,
        derivative_matrix=K, exact_coordinate_envelope=list(map(str, weighted)),
        exact_contraction_upper=str(p.up(max(rows), 35)),
        exact_self_mapping_upper=str(p.up(max(self_mapping), 35)),
        coordinate_supersolution_checked_exactly=True,
        scaling_identity="delta^2 P_delta = diag(delta^2,delta^4,...,delta^4) P_1"), prepared


def scalar_envelopes(sectors, quality_raw, quality_weighted, envelope, weighted_envelope):
    """Enclose rotated A(t)-A0 and quality on the full twelve-scalar space.

    weighted_envelope[i] >= delta^2 |t_i-t*_i|. The eta-plane rotations
    commute with S_delta. Their linear and quadratic contributions remain
    explicit, rather than assuming the deformed scalar matrix commutes.
    """
    A0, Ai, Aij = c.block_coefficients(sectors)
    a0 = interval_absolute(A0)
    err, weighted_err = p.zmat(12), p.zmat(12)
    for a in range(12):
        for b in range(12):
            err[a][b] = sum(Ai[i][a][b].abs() * envelope[i] for i in range(N))
            err[a][b] += F(1, 2) * sum(Aij[i][j][a][b].abs() * envelope[i] * envelope[j]
                                         for i in range(N) for j in range(N))
            weighted_err[a][b] = sum(Ai[i][a][b].abs() * weighted_envelope[i] for i in range(N))
            weighted_err[a][b] += F(1, 2) * sum(Aij[i][j][a][b].abs() * min(
                weighted_envelope[i] * envelope[j], envelope[i] * weighted_envelope[j])
                for i in range(N) for j in range(N))
    Q, WQ = p.zmat(12), p.zmat(12)
    for start, radial, angular in [(8, 3, 4), (10, 6, 5)]:
        rlower = 1 - envelope[radial]
        angle, wangle = envelope[angular], weighted_envelope[angular]
        off, woff = angle / rlower, wangle / rlower
        diag, wdiag = angle * angle / (2 * rlower ** 2), wangle * angle / (2 * rlower ** 2)
        Q[start][start] = Q[start + 1][start + 1] = diag
        WQ[start][start] = WQ[start + 1][start + 1] = wdiag
        Q[start][start + 1] = Q[start + 1][start] = off
        WQ[start][start + 1] = WQ[start + 1][start] = woff
    Rabs = p.add(p.eye(12), Q)
    rotation = add(p.mm(p.transpose(Q), a0), p.mm(a0, Q), p.mm(p.mm(p.transpose(Q), a0), Q))
    weighted_rotation = add(p.mm(p.transpose(WQ), a0), p.mm(a0, WQ),
                            p.mm(p.mm(p.transpose(WQ), a0), Q))
    moved = add(p.mm(p.mm(p.transpose(Rabs), err), Rabs), rotation)
    weighted_moved = add(p.mm(p.mm(p.transpose(Rabs), weighted_err), Rabs), weighted_rotation)
    rotated_quality = rounded(p.mm(p.mm(p.transpose(Rabs), quality_raw), Rabs), 40)
    rotated_weighted_quality = rounded(p.mm(p.mm(p.transpose(Rabs), quality_weighted), Rabs), 40)
    # Only the singlet block of the baseline can have CP-odd mixing. There
    # S E S = delta^2 E exactly. Its Higgs block remains diagonal.
    odd_moved = odd_part(weighted_moved)
    odd_quality = odd_part(rotated_weighted_quality)
    return A0, add(moved, rotated_quality), add(odd_moved, odd_quality), dict(
        baseline_odd_effective_entry_bound=odd_moved,
        explicit_quality_odd_effective_entry_bound=odd_quality,
        eta_rotation_absolute_difference=Q,
        eta_rotation_weighted_difference=WQ,
        rotated_total_scalar_difference_Frobenius=p.fro(add(moved, rotated_quality)))


def algebraic_identities():
    h, x, r1, r2 = sp.symbols("h x r1 r2", positive=True)
    m1, m2, d, f, u = sp.symbols("m1 m2 d f u", positive=True)
    M0 = sp.Matrix([[m1, 0, 0, 0, 0], [0, m2, 0, 0, 0],
                    [0, 0, d, -u, -u], [f, 0, 0, 1, 0], [0, f, 0, 0, 1]])
    M = sp.Matrix([[m1*h, 0, 0, 0, 0], [0, m2*h, 0, 0, 0],
                   [0, 0, d*x, -u*r1, -u*r2], [f*x, 0, 0, 1, 0], [0, f*x, 0, 0, 1]])
    DL = sp.diag(h/(x*r1), h/(x*r2), 1, 1/r1, 1/r2)
    DR = sp.diag(x*r1, x*r2, x, r1, r2)
    assert sp.simplify(DL*M0*DR-M) == sp.zeros(5)
    a, b = sp.symbols("a b", real=True)
    radius = sp.sqrt(a*a+b*b)
    R = sp.Matrix([[a/radius, -b/radius], [b/radius, a/radius]])
    assert sp.simplify(R.T*R) == sp.eye(2)
    assert sp.simplify(R*sp.Matrix([radius, 0])-sp.Matrix([a, b])) == sp.zeros(2, 1)
    si, sj, C, D, aa, bb, ww, zz = sp.symbols("si sj C D aa bb ww zz")
    left = sj*(sj*C-si*D) + si*(sj*D-si*C)
    assert sp.expand(left-(sj*sj-si*si)*C) == 0
    return dict(two_sided_diagonal_mass_deformation=True, eta_plane_rotation=True,
                paired_singular_vector_elimination=True)


def main():
    p.mp.mp.dps = 90
    envelope, vacuum, vacuum_path = load_vacuum()
    identities = algebraic_identities()
    quality_raw, quality_first, quality_second, quality_meta, records = c.full_quality_hessians(return_operators=True)
    sectors = p.build_sectors()
    yukawa, fermion_meta = uniform_fermion_sum(envelope)
    assert yukawa < F(338505, 1000)
    cases, prepared = {}, None
    ceilings = {"broad_0p1_to_1": F(407, 10**13),
                "restricted_0p5_to_1": F(105, 10**13),
                "endpoint_1": F(673, 10**14)}
    for label, delta_min in [("broad_0p1_to_1", F(1, 10)),
                             ("restricted_0p5_to_1", F(1, 2)),
                             ("endpoint_1", F(1))]:
        quality_weighted = full_effective_quality_envelope(records, quality_meta, delta_min)
        weighted, weighted_meta, prepared = weighted_vacuum_enclosure(
            sectors, quality_raw, quality_first, quality_second, records, quality_meta, delta_min, prepared)
        A0, full, cpodd, scalar_meta = scalar_envelopes(
            sectors, quality_raw, quality_weighted, envelope, weighted)
        rho, rho_meta = ref.relative_envelope(A0, full)
        r_odd, odd_meta = relative_odd_envelope(A0, cpodd)
        r_shift, _ = relative_odd_envelope(A0, scalar_meta["baseline_odd_effective_entry_bound"])
        r_quality, _ = relative_odd_envelope(A0, scalar_meta["explicit_quality_odd_effective_entry_bound"])
        # The condition number of S_delta is at most 1/delta_min. This is
        # sufficient for the weighted noncommuting finite-insertion lemma.
        eta = rho / delta_min
        assert eta < 1
        theta = p.up(r_odd * yukawa / (32 * F(314, 100)**2 * (1-eta)**2), 35)
        assert theta < ceilings[label]
        assert rho < F(139470, 10**9)
        cases[label] = dict(
            delta_interval=[delta_min, F(1)], delta_squared_coordinate_envelope=weighted,
            full_relative_scalar_bound=rho, weighted_similarity_bound=eta,
            effective_CP_odd_relative_scalar_bound=r_odd,
            baseline_shift_CP_odd_relative_bound=r_shift,
            explicit_quality_CP_odd_relative_bound=r_quality,
            finite_direct_scalar_theta_upper=theta,
            certified_upper=ceilings[label],
            exact_rational_certificate=dict(
                full_relative_scalar_bound=str(rho), weighted_similarity_bound=str(eta),
                effective_CP_odd_relative_scalar_bound=str(r_odd),
                finite_direct_scalar_theta_upper=str(theta),
                comparison_upper=str(ceilings[label]),
                all_acceptance_comparisons_exact=True),
            scalar_congruence_full=rho_meta, scalar_congruence_odd=odd_meta,
            scalar_enclosures=scalar_meta, weighted_vacuum_enclosure=weighted_meta)
        print(label, float(theta), "shift", float(r_shift), "explicit", float(r_quality), flush=True)
    result = dict(
        status="Finite one-exchange direct scalar matching over the certified shifted vacuum",
        coordinate_envelope=envelope,
        uniform_Yukawa_mass_ratio_plus_two_sum=yukawa,
        cases=cases,
        exact_rational_certificate=dict(
            uniform_Yukawa_mass_ratio_plus_two_sum=str(yukawa),
            all_acceptance_comparisons_exact=True),
        fermion_enclosures=fermion_meta,
        symbolic_identities=identities,
        scope="All scalar-potential-quality insertions in the one-scalar-exchange full Banno direct kernel at every certified one-loop vacuum satisfying BOTH the original coordinate enclosure and the new delta-squared weighted enclosure. The fixed background R_xi gauge has xi=1. Renormalizable fermion mass, phase-frame and diagonalization changes are included. Scalar-quality coefficient box only; higher-dimensional fermionic vertices inside loops, derivative operators, higher radiative orders and total physical theta excluded.",
        source_sha256={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                       for path in [Path(__file__), Path(ref.__file__), Path(c.__file__), Path(p.__file__),
                                    c.quality_path, vacuum_path,
                                    ROOT / "round_010/strong_cp_kernel/FINITE_WEIGHTED_KERNEL.md"]})
    (HERE / "shifted_scalar_quality_results.json").write_text(json.dumps(p.jsonable(result), indent=2)+"\n")
    # Preserve the useful failed majorant as a reproducible diagnostic. Its
    # source is exactly the same certified vacuum; it discards coherent
    # delta weighting and uses the older kernel constant and full Frobenius
    # odd norm. It is an upper bound, not an actual matching amplitude.
    diagnostic_quality = full_effective_quality_envelope(records, quality_meta, F(1, 10))
    A0, full, cpodd, _ = scalar_envelopes(sectors, quality_raw, diagnostic_quality, envelope, envelope)
    d_rho, _ = ref.relative_envelope(A0, full)
    d_odd, _ = ref.relative_envelope(A0, cpodd)
    d_theta = p.up(d_odd * fermion_meta["previous_mass_ratio_sum"] /
                    (8 * F(314, 100)**2 * (1-10*d_rho)**2), 35)
    diagnostic = dict(
        status="Valid but insufficient exploratory majorant, preserved for comparison",
        exact_upper=str(d_theta), upper=float(d_theta),
        method="Use delta^2|shift|<=the unweighted global enclosure; old kernel bound; full Frobenius odd norm.",
        interpretation="The larger upper bound does not establish a large amplitude. The coherent source enclosure and stronger kernel reduce the certified upper bound.",
        source_sha256={str(Path(__file__).relative_to(ROOT)): hashlib.sha256(Path(__file__).read_bytes()).hexdigest()})
    (HERE / "unweighted_vacuum_diagnostic.json").write_text(json.dumps(diagnostic, indent=2)+"\n")
    print(json.dumps(p.jsonable(dict(uniform_Yukawa_mass_ratio_plus_two_sum=yukawa,
        finite_direct_scalar_theta_bounds={label: case["finite_direct_scalar_theta_upper"]
                                          for label, case in cases.items()})), indent=2))


if __name__ == "__main__":
    main()
