# Round 004 threshold worklog

2026-12-11, Europe/Stockholm date.

- Re-read the frozen round-003 aligned benchmark, full EFT matching of Alves--Nishi, and the scalar/irreducible distinction in primary Nelson--Barr literature.
- Inspected the new doublet construction. Its accidental-symmetry result concerns the mediator sector and does not cover our scalar thresholds.
- Identified the inverse-down-Yukawa flavor structure in the mixed portal/up correction; evaluated it and found it nonzero in the benchmark.
- Enumerated the six Higgs contractions of the specified open fermion chain; three are one-particle irreducible.
- Derived an exact loop-momentum factorization. Initially its ordinary dimensional integral looked like zero. Retaining the scaleless UV/IR term exposed the correct product-of-one-loop form and the log-determinant cancellation.
- Checked relative Wick-rotation signs, the up-vertex counterterm subtraction, and invariance under restoring an arbitrary heavy-scalar propagator.
- Added exact symbolic, graph, matrix, running, and numerical benchmark checks. The checker passed.
- Recorded remaining electroweak-suppressed, higher-loop, direct-topological, UV-threshold, and complete-RG/refit gaps next to the result.
- Sent the derivation and checker to the parent for independent review. No external publication by this branch.

The source cache is separate and excluded from publication. Earlier rounds are unchanged.

## Unpromoted next lead: a positive Higgs mass in the three graphs

As a diagnostic only, let both Higgs propagators have the same positive mass-squared `h`. Keep external momenta and light-fermion masses zero. Write `P=p²`, `K=k²`, `Q=(p-k)²`, and `C=k·p`. Subtracting the factorized one-loop term from the three Euclidean graph integrands leaves

\[
 \frac{h\,[C(P+Q)-PK]}{P(P+h)K(K+h)Q(Q+h)}
 \frac1{(P+M^2)(P+m_s^2)}.
\]

The numerator can also be written `h (P-Q) p·(p-k)`. The checker verifies this rational identity exactly. It exposes where the massless cancellation fails and gives a concrete starting integrand. It has not been integrated into a physical coefficient, and no estimate of the physical angle is made from it. The SM broken phase has additional fields, vev insertions, gauge/Goldstone relations, higher-dimensional operators and their subtractions, so inserting a positive common Higgs mass is not a substitute for that complete matching. The explicit `h` factor alone is also not a bound on the integral, because soft regions can generate nonanalytic dependence.
