# Internal review and corrections

This is internal independent-agent review, not external peer review or official Physics Commons acceptance.

## The gauge result

The parent independently noticed the need to distinguish a 1PI mass matrix from a coefficient containing reducible external-leg matching. The first draft emphasized the general common-left determinant identity. The corrected primary proof instead uses the actual original-basis support: a new-vector or new-Goldstone 1PI mass correction has zero Q rows, so `Lu Sigma=0`. There is no linked mixed 1PI graph, and its logarithmic-determinant product is separately zero. The arbitrary-Sigma identity is retained only as an auxiliary check for conventions that actually generate such a common-left coefficient. It is not inserted into a 1PI matrix.

The parent subsequently read the embedding, factorization and kinetic notes and the corrected factorization verifier. They found no remaining issue within the stated monomial and confirmed that the 1PI argument and CP-even-only polarization scope are explicit.

The sibling spectrum/quality agent independently confirmed the new raw Weyl traces `YA′=2,YT=−4`, their corresponding beta coefficients `4/3,−8/3`, and the invariance of all scalar-potential charge/CP′ classes. They also confirmed that at zero Y/new mixing and unchanged mass/potential boundary values, the entire one-loop constant-background determinant is unchanged. No new spectrum run is needed to establish that equality.

The kinetic threshold retains both heavy and light projectors. Its independent numerical quadratures initially disagreed at 60 digits when a single default Gaussian panel did not resolve the lightest mass scale. The Gaussian integration was then split at the actual endpoint scale `m²/P`; the independent quadratures agree to the stated tolerance. No physical coefficient or precision claim was inferred from the unsuccessful single-panel check.

## Independent review of the weak-flavor branch

Read `../strong_cp_irreducible/WEAK_FLAVOR_REDUCTION.md` and the complete verifier. The heavy-mixing bound is correct. Diagonalizing C and bounding each `(ci−lambda_light)^−2` component before summing avoids an invalid noncommuting matrix-square inequality. Interlacing supplies `lambda_light<=a3`, and `sum x x^T<=I` closes the trace bound. The messenger symmetric/antisymmetric reduction gives the displayed rational expression exactly.

For the polar bound, write the singular-value differences as `rho/(1+sqrt(1−rho))` and use `sum rho=p`. Both the operator and Frobenius bounds follow. For the quartet l1 bound, each heavy-column half of the union is at most `3p` by Cauchy–Schwarz and `Tr(VV†)=3`; the union is at most `6p`. Each telescoping light-quartet term is at most `3 sqrt(3)||E||F`, so the four terms give `12 sqrt(3)`. Replacing that coefficient by 21 is safe. The neutral spectator/Higgs formulas and their mass-state rephasing conventions are consistent. The note properly leaves actual physical kernel bounds uncomputed.

## Independent review of the charged-Goldstone potential coefficient

Read Martin `hep-ph/0111209v2`, Eqs. (4.4)–(4.5). With `G+=(G1+iG2)/sqrt2`, the relevant real-scalar Weyl Yukawas can be written

$$
y_{u,d^c,G_1}=y_d/\sqrt2,\quad
y_{d,u^c,G_1}=-y_u/\sqrt2,
$$

$$
y_{u,d^c,G_2}=i y_d/\sqrt2,\quad
y_{d,u^c,G_2}=i y_u/\sqrt2.
$$

The sum with Martin's `1/2 |y|²` factor yields `yu²+yd²`. The mass-insertion sum with `1/4 yy M*M*+c.c.` yields `−2 yu yd mu md`. For `vh=v/sqrt2`, this independently confirms the sibling coefficient

$$
\frac{N_c}{v_h^2}
\big[(x+y)f_{FFS}(x,y,0)-2xy f_{\overline{FF}S}(x,y,0)\big]
=\frac{N_c}{v_h^2}\big[(x+y)J(x,y)+(x-y)^2I(x,y,0)\big],
$$

with the common two-loop factor outside. In the gaugeless, zero-tree-H-portal sector, the neutral up/Higgs terms are independent of the eta phases and the pure-down/singlet terms are CP′ even. A mixed up/down CP′-odd force enters the charged FFS sector. Gauge FFV contributions are outside that scoped statement.

The exact moments connecting Q1 and Q2 vanish through powers zero to three of the full real down mass-square matrix: the shortest nonzero matrix path has length four through F1, D and F2. This independently supports the reported GIM subtraction.

The subsequent `audit_phase_force.py` supplies a genuinely separate numerical implementation. It imports the parent's physical-GeV mass construction, not the sibling phase-force model or loop kernel. It evaluates Martin's sunset through the complementary dilogarithm `Li2(1−lo/hi)`, uses finite complex phase points `(alpha,beta)=(.17,−.23)` and their opposites, and evaluates the FFS and mass-insertion pieces separately. It reproduces

$$
A=-0.00141431376106773286982515787602202989140556138\ {\rm GeV}^4.
$$

The direct phase difference agrees with the sine coefficient to `1.08e−83 GeV^4`. A finite factor-four change in `mu²` yields

$$
\frac{dA}{d\log\mu^2}
=-0.000262690571841476332333041909166729253670772257\ {\rm GeV}^4.
$$

Differences from the sibling's independently printed values are `2.67e−48` and `3.57e−49 GeV^4`. The audit result is saved in `phase_force_audit_results.json`. This confirms the specified gaugeless potential subcalculation; no gauge completion or theta prediction follows from it.
