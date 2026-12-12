# Direct topological matching at the first radiative order

**12 December 2026. Willy Nilsson directed this work. ChatGPT (GPT-6 Astra Pro) derived, implemented and internally reviewed it.**

## 1. Statement and counting convention

For the aligned renormalizable model specified in rounds007–008, the first radiative correction to the physical QCD angle vanishes. This includes direct matching to the gluonic topological operator, instead of identifying that matching with a zero-momentum quark mass phase. All fermion masses, heavy-light mixing, finite new-vector masses, physical scalar masses, and eaten Goldstone masses are retained. The statement is at the quality-zero reference texture and potential, with the selected bare-theta/sign branch fixed by ordinary CP.

Here **first radiative order** means one additional exchanged boson on the colored fermion loop. A graph for its direct gluonic matching has **two Feynman loops**, including the anomalous colored loop. After factoring the conventional coefficient alpha_s/(8 pi) from the theta operator, its correction carries one further loop factor. This is different from the two-loop mass-phase diagrams in round008 and the finite-new-gauge note in this round: those belong to the next radiative order and require three-loop direct gluonic matching in this counting convention.

The result is a symmetry and flavor-factor statement, valid for the complete first-order kernels. No numerical upper bound on an uncomputed master integral is used. It is an application of established CP selection principles to this benchmark, without a historical priority claim.

**Relation to the previous work:** round005 `strong_cp_uv_loops/ONE_LOOP_CLOSURE.md` already established the one-radiative-order zero, including direct matching and real kinetic mixing, for the earlier gauging. This note verifies its transfer to the current neutral-SM embedding and supplies an explicit audit of its actual finite gauge/scalar modes. It is an expanded verification of that existing result, not a newly closed higher-order contribution.

The result does not cover the quality-deformed scalar mixing matrix or higher-dimensional fermion vertices. In particular, the certified vacuum in `strong_cp_quantum_quality` does not automatically inherit this exact zero. A radiative insertion of a one-loop displacement of the quality-zero vacuum has the next order in the loop expansion; a classical quality displacement must be treated separately.

## 2. Why the direct calculation has a simple sufficient condition

Use positive Dirac masses and physical real scalar fields s_r. Write their chirality-changing couplings as

\[
\mathcal L_s=-s_r\,\bar\psi_i\bigl(C^r_{ij}P_R+C^{r*}_{ji}P_L\bigr)\psi_j.
\tag{1}
\]

At one scalar exchange, flavor-diagonal gluon vertices leave only two Yukawa endpoints. The CP-odd same-chirality factor is

\[
\operatorname{Im}(C^r_{ij}C^r_{ji}).
\tag{2}
\]

The opposite-chirality products are absolute squares and are real. In particular, the complete direct two-Feynman-loop scalar expression in Banno et al., equation(3.28), is a sum of (2) times real mass factors and full two-loop kernels [1]. Its mass-phase approximation and its additional direct-matching terms have the same factor (2). Therefore

\[
\operatorname{Im}(C^r_{ij}C^r_{ji})=0\quad\hbox{for every }r,i,j
\quad\Longrightarrow\quad
\Delta\bar\theta_{\rm scalar}^{[1]}=0.
\tag{3}
\]

The implication holds without a hierarchy between scalar and fermion masses. The full scalar expression in [1] is used only for this factorization; its loop functions are not replaced with the zero-momentum self-energy functions.

For a real physical vector V_r, let its Hermitian left/right current matrices be L_r,R_r. With only two flavor-changing endpoints, a CP-odd flavor coefficient must be an imaginary part of

\[
(G^r_\chi)_{ij}(G^r_{\chi'})_{ji},\qquad
\chi,\chi'\in\{L,R\}.
\tag{4}
\]

For equal chiralities these are absolute squares. For opposite chiralities they vanish if both current matrices are real. The Dirac numerator, longitudinal propagator and attached gluons do not introduce a new flavor coupling. They can change the real kernels multiplying (4), but cannot turn a zero CP invariant into a nonzero one. This follows directly by reversing the fermion loop and conjugating its couplings, or by applying CP to the two-endpoint subamplitude. It does not import a massless-vector self-energy formula into a massive-vector problem.

## 3. Actual scalar couplings of the aligned model

After the common down-sector rephasing and a real singular-value decomposition, all down masses are positive and all neutral down/exotic couplings have definite CP-prime character. The up masses are diagonalized separately. The physical up input is the literal matrix in the benchmark, not substituted nominal eigenvalues.

On the twelve canonical real scalar coordinates the scalar-potential reflection signs are

\[
(+,-,+,-,+,-,+,-,+,-,-,+).
\tag{5}
\]

The full renormalizable potential is exactly invariant under this reflection. At the aligned stationary point, the tree Hessian and the background-field gauge-fixing contribution commute with (5). Consequently each neutral eigenmode, including each eaten Goldstone, can be chosen to have definite parity. For an even mode C_r is real, while for an odd mode C_r is purely imaginary. Real mixing within either block preserves this property, independently of the eigenvalues and degeneracies. In either case every product in (2) is real.

The two charged real Higgs components couple an up eigenstate i to a down eigenstate a. Up to their common real normalization, their pairs are

\[
\begin{array}{c|cc}
 & C_{ia}&C_{ai}\\\hline
G_1& V_{ia}m_a/v&-V^*_{ia}m_i/v\\
G_2& iV_{ia}m_a/v&iV^*_{ia}m_i/v
\end{array}
\tag{6}
\]

Both products equal \(-|V_{ia}|^2m_i m_a/v^2\). More generally, a real combination hG_1+kG_2 has pair product

\[
-(h^2+k^2)|V_{ia}|^2m_i m_a/v^2\in\mathbb R.
\tag{7}
\]

Thus a complex charged-current matrix and weak CP violation can coexist with the pointwise first-order zero. No sum over up flavors, CKM unitarity approximation, or light-mass expansion establishes this zero.

## 4. Actual vector couplings

The new neutral-SM charge matrices are real diagonal before the real down rotations. Hypercharge and the neutral weak generator have the same property. Physical neutral vectors are real linear combinations of these currents after positive kinetic normalization and real mass diagonalization. Their left and right current matrices remain real in the common down basis; in the up basis the neutral currents are flavor universal within each chirality. The separate anomaly-canceling colored exotic has real charges as well. Hence every opposite-chirality factor in (4) has zero imaginary part.

The charged W has only left-handed couplings. Its two real components have a block proportional to V and its Hermitian conjugate. Thus the same-chirality product is proportional to |V_ia| squared, and there is no opposite-chirality product. Photon and gluon exchanges are flavor diagonal and real. Longitudinal vector terms have these same flavor factors; their Goldstone companions were covered in section3.

Unlike the mixed two-loop mass-phase theorem, this first-order argument also tolerates real hypercharge/new kinetic mixing. That observation is checked with a separate stress configuration; it is not used to enlarge the hypotheses of the mixed higher-order theorem.

## 5. Tadpoles, counterterms and graph coverage

At this radiative order, a closed colored loop with an exchanged boson is the only connected two-endpoint topology. Another possibility has two colored loops connected by one scalar, with the gluons on one of them. The loop without gluons is then a scalar tadpole. A single gluon on each loop gives zero color trace. A vector one-point function vanishes by Lorentz invariance.

The scalar tadpole placement can be understood as the corresponding shift of the renormalizable tree masses. Including the extra colored E state, the full colored determinant is proportional to

\[
\det M_u\,\det m_d\,M_F^2\lambda_D\lambda_E |X|^2.
\tag{8}
\]

It is independent of the complex eta mixing entries and of the phase of X. The opposite Higgs phases in the up and down determinants cancel as well. On the fixed nonzero-mass sign branch, any infinitesimal tadpole displacement has zero determinant angle. Equivalently, an odd scalar has no CP-prime-odd tadpole in this one-loop neutral potential, while an even scalar has a real diagonal mass coupling. Both views include E; omitting it would spoil the X-phase argument.

Bosonic self-interactions at this order enter through the physical tree quadratic matrices or one-point insertions. An additional independent bosonic loop has the next radiative order. Ghosts have no direct colored-fermion endpoint. There are no bare colored scalars in this model.

The same coupling factors multiply local subdivergences, so a CP-preserving subtraction leaves the first-order zero. Hermitian kinetic normalization has a real positive determinant. The finite prescription is fixed at the quality-zero reference and contains no freely adjusted CP-odd theta counterterm. A statement that an arbitrary finite theta counterterm has been chosen to cancel the answer would be a different claim.

These observations exhaust the direct first-radiative-order flavored matching and the associated mass/tadpole convention in the declared renormalizable theory. They do not set flavor-changing weak four-fermion operators to zero. Nor do they prove that those operators cannot feed the strong angle at a later order.

## 6. Reproduction and limits of the certificate

Run from the repository root:

```bash
python round_009/strong_cp_topological/verify_first_radiative_order.py
```

The program has two distinct parts. Exact SymPy identities prove the elementary pair factors, arbitrary real charged-field rotation and full colored-determinant identity. Arbitrary-precision checks independently build the actual twelve-coordinate scalar derivatives, finite gauge-fixing matrix, neutral-vector currents and charged currents. The scalar potential reflection is checked as an exact polynomial identity. The physical mode checks retain every flavor pair and use 90 decimal digits.

Three actual configurations cover delta=0.1 and1, gauge parameters1,0.3 and2.7, and a separate real kinetic-mixing stress case. Per configuration the audit inspects 1200 scalar-pair entries and1800 vector-pair entries. The maximum scalar numerical imaginary residual is below1.1e-99 and the vector residual is zero at the working arithmetic. These diagnostics support the analytic identities; they are not interval enclosures of nonzero loop amplitudes.

The next direct-matching order contains four flavor endpoints. Products such as

\[
\operatorname{Im}(V_{ia}V^*_{ib}V_{jb}V^*_{ja})
\tag{9}
\]

and charged/neutral combinations can survive. AppendixB of Valenti and Vecchi [2] describes the relevant weak flavor structures and explicitly distinguishes direct theta from Yukawa contributions. Neither (3) nor the zero-momentum trace identities in the companion note compute the full higher-order kernels. Banno et al. [1] demonstrate why this distinction matters in a closely related class of models. The completed claim here is therefore exactly the first radiative order at the aligned renormalizable boundary.

## Sources

1. T. Banno, J. Hisano, T. Kitahara and N. Osamura, *Closer look at the matching condition for radiative QCD theta parameter*, JHEP02(2024)195, arXiv:2311.07817v2. <https://arxiv.org/html/2311.07817v2>. Equation(3.28) supplies the direct scalar-pair factor; sections3–4 show the limits of replacing full matching with a mass-phase calculation.
2. A. Valenti and L. Vecchi, *The CKM Phase and theta-bar in Nelson-Barr Models*, JHEP07(2021)203, arXiv:2105.09122v2. <https://arxiv.org/html/2105.09122v2>. AppendixB supplies the higher-order mass-basis weak context; no estimate from that paper is treated as this model's evaluated kernel.
3. This repository, round005 `strong_cp_uv_loops/ONE_LOOP_CLOSURE.md`, round007 `strong_cp_gauge_matching/NEUTRAL_GAUGE_EMBEDDING.md`, round008 `strong_cp_matching`, and round009 `strong_cp_finite_gauge`. These declare the earlier theorem, changed gauging, benchmark, rephasings, actual mass-basis Yukawa matrices and finite-gauge convention used here.
