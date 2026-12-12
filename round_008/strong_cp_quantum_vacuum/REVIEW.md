# Internal review and independent reruns

This record distinguishes a mathematical argument, a computation, and independent internal review. It does not claim external acceptance or Lean formalization.

## Quantum-vacuum certificate

The root reviewer and the separate gravitational-prescription agent examined the trace third-derivative argument, chain rule, polar center-error enclosure, matrix-order bounds, counterterm prescription and delta continuation. Both independently identified an exact-input mismatch inherited from the earlier potential implementation: its nominal up singular values differed slightly from the weak-flavor branch's literal rounded real rotation. The new verifier now uses the full exact 3x3 matrix YuYu^T from that literal input. The independent audit applies the same replacement to the older full twelve-real-scalar implementation before comparison.

Root also requested exact fractional critical margins and an exact comparison with the tight tree-quality bound. Both are now supplied. The local quality helper exposes the rational total, accepts it only below 1125219/10^17, and reproduces the older function's decimal result. Its scope now explicitly identifies the renormalizable one-loop plus classical-quality vacuum.

The full-operator audit independently reproduces the new quadratic-block determinant at two nontrivial chart points to below 6.242e-34 in MF^4 units. The independent center derivative calculation agrees with the decimal output to below 2.087e-18. These numerical comparisons supplement the rational certificate; they do not prove the finite-radius theorem by sampling.

## Peer review of the parallel scalar-Yukawa mass-phase calculation

The quantum-vacuum agent read the current `strong_cp_matching/compute_gaugeless_mass_phase.py` and `verify_gaugeless_mass_phase.py`, inspected Martin's complete no-vector chirality-flip formula, equation (4.5), and independently ran the full verifier. All precision, scale, CP conjugation, vectorial rephasing, real-coupling, degenerate-up, unitary-reference and TSIL-fixture checks passed. The recomputed coefficient is

\[
\Delta\theta_{\rm mass,scalar}^{(2)}
=6.2165914358085599530075283888813567\ldots\times10^{-27}.
\]

This is the specified p=0 scalar-Yukawa mass-phase contribution with electroweak and new gauge couplings set to zero and CP-breaking singlet fluctuations excluded. The review does not promote it to complete topological matching or a total physical theta bound.

Three completion points were examined independently:

1. **One-loop determinant product.** Write D for positive diagonal Dirac masses and B_s for a real diagonal one-loop kernel. For a neutral down coupling Y_h=ZD/v, the left mass correction is proportional to -Z(D²B_s)Z/v²; G0 reverses its real sign. For each charged real Higgs component, the up/down blocks are proportional to V(D_d²B_s)V^dagger and V^dagger(D_u²B_s)V. Each is Hermitian. Their sum L is Hermitian, so Im Tr(L²)=0 exactly, rather than only numerically.
2. **Scalar two-point insertions.** The one-loop off-diagonal fermion-bubble scalar coefficients vanish pointwise after their real part is taken. Scalar quartic and double-cubic insertions are diagonal in the four real Higgs components. A real diagonal insertion only replaces B_s by another real diagonal kernel in the preceding outer trace, which remains real. Finite real tadpole/curvature scalar counterterms have this same structure. Martin's section II.4 explicitly states that the diagram functions already include their ultraviolet counterterms; adding them a second time would double count.
3. **Cubic terms.** These are retained explicitly in the current M-type coefficient calculation. The mathematical explanation should accompany their numerical vanishing: the charged terms reduce using VZ=V and ZV^dagger=V^dagger after the external inverse-mass trace, while all-neutral cubic words are real in the benchmark's down basis. The reviewer communicated this proof requirement to the calculation owner. The numerical zero alone is not being treated as an algebraic proof.

The incremental Weyl-to-Dirac sign convention was also checked. The identity involving half the Weyl determinant phase applies to its perturbative variation; the constant sign of an off-diagonal Weyl mass block does not affect that variation.

Primary formula inspected: S. P. Martin, *Fermion self-energies and pole masses at two-loop order in a general renormalizable theory with massless gauge bosons*, https://arxiv.org/html/hep-ph/0509115v2 , sections II.4, III and IV.1, especially equations (3.2), (3.4), and (4.5). The parallel branch owns its complete derivation, implementation and source manifest.

## Exact mixed nested-insertion continuation

After the initial peer review, an endpoint-weight diagnostic showed that each mixed nested V coefficient group annihilated arbitrary divided differences. This led to the exact polynomial identity J=P p(H) and the support identities PE=PHE=EP=0, proved in `MIXED_NESTED_ZERO.md`. The symbolic verifier checks arbitrary mass parameters and an arbitrary neutral contraction matrix K, rather than a numerical example. It also checks the Weyl component factors and signs. The parallel matching agent independently confirmed those mappings in the full physical mass basis. The two notes use opposite definitions of the antisymmetric charged CP tensor; the corresponding displayed signs reverse consistently. Root reviewed the polynomial, functional and mode-coverage arguments.

This additional proof covers the aligned all-gauge-zero mixed nested V class and its one-loop determinant cross term. It does not extend the main quantum-basin certificate to quality insertions inside loops or supply the missing finite-gauge/topological matching.
