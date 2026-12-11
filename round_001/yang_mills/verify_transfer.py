"""Exact finite-correlator obstruction and conditional transfer certificate.

This verifies an elementary spectral model, not Yang--Mills or a lattice limit.
Run with Python 3 and SymPy. Results are saved beside this file.
"""
from pathlib import Path
import json
import math
import sympy as sp

HERE = Path(__file__).resolve().parent
x = sp.symbols("x", real=True)
nodes = [sp.Rational(1, 4), sp.Rational(1, 2), sp.Rational(3, 4)]
base_weights = [sp.Rational(1, 3)] * 3
gapless_weights = [sp.Rational(59, 192), sp.Rational(5, 12), sp.Rational(41, 192)]
density = sp.Rational(1, 4)

moments = []
for k in range(3):
    base = sum(w * z**k for w, z in zip(base_weights, nodes))
    modified = sum(w * z**k for w, z in zip(gapless_weights, nodes))
    modified += sp.integrate(density * x**k, (x, sp.Rational(3, 4), 1))
    assert sp.simplify(base - modified) == 0
    moments.append(str(base))
assert moments == ["1", "1/2", "7/24"]
assert all(w > 0 for w in gapless_weights)

# Interpolation construction: the new probability law nu is uniform on [3/4,1].
# Removing epsilon times its Lagrange moments from the three old atoms leaves
# all moments up to degree two unchanged.
lagrange = []
for j, z in enumerate(nodes):
    poly = sp.prod((x - z2) / (z - z2) for i, z2 in enumerate(nodes) if i != j)
    lagrange.append(sp.expand(poly))
interpolation_moments = [sp.integrate(4 * p, (x, sp.Rational(3, 4), 1)) for p in lagrange]
assert interpolation_moments == [sp.Rational(5, 12), -sp.Rational(4, 3), sp.Rational(23, 12)]
epsilon = sp.Rational(1, 16)
assert [sp.simplify(w - epsilon * m) for w, m in zip(base_weights, interpolation_moments)] == gapless_weights

# Both models give the same one-dimensional compression A and coupling B B*.
a = sp.Rational(1, 2)
b2 = sp.Rational(7, 24) - a*a
assert b2 == sp.Rational(1, 24)

# Exact complement compression in the three-atom model, using an orthonormal
# basis of the subspace orthogonal to the constant vector in L2(mu).
T = sp.diag(*nodes)
u = sp.Matrix([1, 1, 1]) / sp.sqrt(3)
Q1 = sp.Matrix([1, -1, 0]) / sp.sqrt(2)
Q2 = sp.Matrix([1, 1, -2]) / sp.sqrt(6)
Qbasis = Q1.row_join(Q2)
D = sp.simplify(Qbasis.T * T * Qbasis)
d = sp.Rational(1, 2) + sp.sqrt(3) / 12
assert sp.simplify(D.charpoly().as_expr().subs(D.charpoly().gen, d)) == 0
q = sp.simplify((a + d + sp.sqrt((a - d)**2 + 4*b2)) / 2)
assert sp.simplify(q - (sp.Rational(1, 2) + sp.sqrt(3) / 6)) == 0
assert float(q) < 1
threshold_d = sp.simplify(1 - b2 / (1 - a))
assert threshold_d == sp.Rational(11, 12)

# Check several unequal later moments; the first three matching values do not
# imply agreement at larger Euclidean times. All times below are t/tau.
later = []
for s in (3, 10, 100):
    cb = sum(w * z**s for w, z in zip(base_weights, nodes))
    cg = sum(w * z**s for w, z in zip(gapless_weights, nodes))
    cg += density * (1 - nodes[-1]**(s+1)) / (s+1)
    assert cg > cb
    later.append({"t_over_tau": s, "gapped_C": float(cb), "gapless_C": float(cg)})

result = {
    "scope": "Exact spectral-semigroup example; not a 4D Yang--Mills construction",
    "matched_moments_k_0_1_2": moments,
    "base_atoms": [str(z) for z in nodes],
    "base_weights": [str(w) for w in base_weights],
    "gapless_discrete_weights": [str(w) for w in gapless_weights],
    "gapless_continuous_density_on_3_over_4_to_1": str(density),
    "interpolation_integrals": [str(m) for m in interpolation_moments],
    "A": str(a),
    "BBstar": str(b2),
    "base_gap_times_tau": math.log(4/3),
    "modified_gap_times_tau": 0,
    "base_complement_norm": str(d),
    "base_conditional_q_bound": str(q),
    "base_certified_gap_times_tau": -math.log(float(q)),
    "q_below_1_requires_d_strictly_below": str(threshold_d),
    "later_correlations": later,
    "all_assertions_passed": True,
}
(HERE / "transfer_results.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
