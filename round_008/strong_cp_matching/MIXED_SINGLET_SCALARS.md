# Mixed charged-Higgs and new-singlet mass-phase cancellation

**12 December 2026. Project direction: Willy Nilsson. Research, calculation and internal review: ChatGPT.**

The mixed charged-Higgs/new-singlet part of the zero-momentum two-loop quark mass phase vanishes for the aligned renormalizable benchmark in the fully gaugeless subtheory. The fermion masses retain every electroweak-vev insertion. This strengthens the earlier leading unbroken-EW restriction for this specified scalar class.

The crossed M topology has no allowed fermion-charge path, the nested V topology has an exact polynomial/Frechet cancellation, and the one-loop determinant cross term vanishes by a support identity. We first observed the nested cancellation numerically, then a separate research agent derived and symbolically checked its exact explanation. The analytic result is in [MIXED_NESTED_ZERO.md](../strong_cp_quantum_vacuum/MIXED_NESTED_ZERO.md), with an independent all-mode coefficient check in this directory.

## Theory and scalar basis

All electroweak and both new U(1) gauge couplings are set to zero for this calculation. The eight real singlet fields consequently contain two physical massless global Goldstones and six massive modes. They are diagonalized using the tree scalar Hessian without a gauge-fixing contribution. Their massive roots at the reference point are approximately

\[
(14142.14,31349.25,31732.03,44319.72,44334.54,141511.34)\ {\rm GeV}.
\]

The tree Higgs/singlet portals are zero. The potential separates X from the six chi/eta real coordinates, so a scalar basis containing X_R, X_I and chi/eta combinations is valid. Rotations within a degenerate scalar-mass space change neither the summed amplitude nor the proof. In particular, both massless global Goldstones are retained.

The new neutral Yukawa matrices are obtained by differentiating the actual down mass matrix with respect to the canonically normalized real scalar fields, applying the fixed round007 vectorial rephasing, and rotating both fermion chiralities into the exact mass basis. Their original-Q rows vanish. Each neutral eigenmode has a real or purely imaginary coupling in the common down-sector CP-prime basis.

## Crossed M terms

The crossed fermion line orders the two scalar species as charged, neutral, charged, neutral. A charged Higgs changes an up fermion into a down fermion or conversely. In this ordering one of the neutral vertices necessarily lies on an up segment. A new singlet has no up Yukawa coupling, so the crossed mixed graph vanishes. The numerical coefficient construction retains every Weyl contraction and finds these M coefficients exactly zero.

This charge-path argument concerns this mixed scalar topology. It does not assert that every new-vector or portal topology has the same path restriction.

## Nested V terms and their independent coefficient check

In the notation of the separate proof, let

\[
J=C M^{-1} C M^T,\qquad H=MM^T,
\]

with the real five-state active down matrix. For X_R and X_I, J is the D-row projector times a quadratic polynomial in H. For every chi/eta combination, \(C M^{-1}C=0\). The charged CP direction E has support only on the first two ordinary down families, while H has no direct link from either of those states to D. These facts imply

\[
\operatorname{Tr}\{J Df_H[E]\}=0,
\qquad
\operatorname{Tr}\{HJ Df_H[E]\}=0
\]

for every required real divided-difference kernel. The source self-energy functions are all in this class. The proof uses exact arbitrary-parameter matrix identities and does not rely on a hierarchy expansion or a sampled loop function.

Our additional verifier compares the actual, nonzero symmetric Weyl coefficient arrays to the Frechet contraction formulas for **every** singlet mass class and every up mass. It uses the same convention as the proof:

\[
E_{ab}=\operatorname{Im}(V_{ia}^*V_{ib}).
\]

The three maps are

\[
\begin{aligned}
V_1&:\quad +\frac{2\mu_i^2}{v^2}\operatorname{Tr}\{J Df_H[E]\},\\
V_2&:\quad -\frac2{v^2}\operatorname{Tr}\{(H+\mu_i^2I)J Df_H[E]\},\\
V_4&:\quad +\frac{2\mu_i^2}{v^2}\operatorname{Tr}\{HJ Df_H[E]\}.
\end{aligned}
\]

Using the opposite convention \(\operatorname{Im}(V_{ia}V_{ib}^*)\) reverses all three signs. Each line uses its own real function f. The check compares nonzero components, rather than only comparing two vanishing final sums.

The reverse nesting, with the charged scalar outside and a singlet inside, reduces the external up sum to the real projector \(Z=V^\dagger V\); its CP coefficients are directly real. The verifier checks this separately.

## Determinant product and remaining scalar topologies

The new-scalar one-loop down correction has zero original-Q rows, giving \(ZL_s=0\) for \(L_s=\delta M_s M^{-1}\). The charged correction obeys \(L_{\rm ch}=ZL_{\rm ch}Z\), and the singlet correction has no up block. Therefore \(\operatorname{Tr}(L_{\rm ch}L_s)=0\). The implementation retains the actual one-loop B functions while checking this matrix-support identity. It does not assume that \(L_s\) is Hermitian.

There is no mixed charged-Higgs/singlet tree cubic at the zero-portal boundary. The neutral new-scalar subsector and its one-loop scalar two-point insertions preserve the common down-sector CP-prime symmetry; a new singlet has no up vertex. These observations prevent an omitted mixed CP source in the scalar-insertion/cubic classes at the declared point. General portal or quality deformations change the premises and are not covered by the zero.

## Numerical evidence and reproduction

The unreduced mass-kernel sum, including its one-loop determinant cross term, was evaluated independently of the exact-zero proof. Its residual moves toward zero with precision:

| Working decimal digits | Mixed phase residual |
| --- | ---: |
| 65 | \(-2.73\times10^{-74}\) |
| 85 | \(-1.74\times10^{-94}\) |
| 110 | \(+1.25\times10^{-119}\) |

The nested coefficients themselves are nonzero, including entries of order \(10^{-12}\). Thus the vanishing result reflects a cancellation of their loop-function contraction. Renormalization-scale changes preserve the cancellation, and scaling every new vertex by delta scales all mixed coefficients by delta squared. The exact proof also survives that coherent deformation because the relevant mass matrices remain fixed.

Run `python verify_singlet_mass_phase.py` for the actual integral sums, precision checks and scaling check. It writes `singlet_mass_phase_results.json`. Run `python verify_mixed_kernel_map.py` for the independent nonzero-component mapping and one-loop support checks; it writes `mixed_kernel_map_results.json`. The separate exact certificate is reproduced with `../strong_cp_quantum_vacuum/verify_nested_resolvent_zero.py`.

## Physical boundary

Restoring the new gauge couplings changes the eaten-Goldstone spectrum and its mixing with the X phase. Those changes require the corresponding vector/Goldstone/ghost graph set; the global-Goldstone result is not substituted into it. Finite-gauge weak corrections, direct gluonic matching and quality-induced changes to the potential or vertices remain outside this result. The exact zero establishes the stated mixed scalar mass-sector cancellation, not a complete strong-CP solution.
