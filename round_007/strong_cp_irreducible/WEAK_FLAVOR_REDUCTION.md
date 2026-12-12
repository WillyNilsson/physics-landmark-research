# Exact weak-flavor reduction and the missing loop-kernel bound

**12 December 2026.** The full broken-electroweak benchmark has a useful exact flavor restriction: its bottom state is a spectator of the new mixing, and every neutral down-sector current can be made real. Mixed charged/neutral two-loop flavor tensors therefore have no bottom contribution. We derive the remaining tensors without a small-mixing expansion, give an exact rational bound on the total heavy charged-current admixture, and quantify what a subsequent bound on specified real loop kernels would have to establish.

These are flavor and matrix results. No physical two-loop strong-angle amplitude, complete chirality classification, or bound on its renormalized kernels is supplied. Numerical flavor factors are not substituted for those kernels.

Willy Nilsson directed the project. ChatGPT performed the derivation and implementation. The underlying Nelson–Barr framework and the weak-loop flavor structures are established prior work; no historical-priority claim is made for them.

## 1. Exact mass-basis construction

Use the literal Yukawa benchmark and full six-state down matrix from round006. In the ordering $(d_1,d_2,d_3,D,F_1,F_2)$, the vectorlike rephasing

$$
P=\operatorname{diag}(1,i,1,1,1,i)
$$

makes $M_r=P^\dagger M P$ real. It does not change the quark determinant phase. Real orthogonal matrices $R_L,R_R$ can then give

$$
R_L^T M_r R_R=\widehat m.
$$

The original real up Yukawa is diagonalized by a real orthogonal $O$. Its input was specified through a rounded matrix in earlier rounds. The verifier constructs that literal real matrix and diagonalizes it again; it does not pretend the rounded input rotation was exactly orthogonal.

Let $R_Q$ be the first three rows of $R_L$. The charged current, weak neutral projector, and radial-Higgs Yukawa matrix in the convention $\bar d_LY_h d_Rh$ are

$$
V=O^T\operatorname{diag}(1,i,1)R_Q,\qquad
Z=R_Q^TR_Q=V^\dagger V,\qquad
Y_h=Z\widehat m/v.
\tag{1}
$$

Here $VV^\dagger=I_3$, while $Z$ is a rank-three projector in six dimensions. It must not be replaced by the one-extra-row formula appropriate to a single mediator. Both $Z$ and $Y_h$ are real in this basis. Neutral Goldstone couplings have the corresponding explicit pseudoscalar factors; they do not supply a new CP phase. Purely neutral down-sector flavor words are real in the common CP basis.

The third original down family is an exactly disconnected block of $M_r$. Calling its mass eigenstate $b$, its column in $R_Q$ is $(0,0,\pm1)^T$. Thus

$$
Z_{\alpha b}=\delta_{\alpha b},\qquad
(Y_h)_{\alpha b}=\delta_{\alpha b}\,m_b/v,
\tag{2}
$$

and the analogous row relations hold. This is a property of the specified aligned texture, not of generic Nelson–Barr models.

The neutral-SM gauge re-embedding in this round also has zero bottom rows and columns in each new left/right gauge current. Indeed its original bottom charges vanish, and the same real diagonalizations leave this spectator disconnected. This additional statement uses the changed gauge assignment; the original gauging charged the bottom.

## 2. A two-row formula for all active CP factors

For every active down eigenstate $\alpha\ne b$, set

$$
x_\alpha=(R_Q)_{1\alpha},\qquad
y_\alpha=(R_Q)_{2\alpha},\qquad
a_i=O_{1i},\quad b_i=O_{2i},\quad c_i=O_{3i}.
$$

Then

$$
V_{i\alpha}=a_ix_\alpha+i b_iy_\alpha,
\qquad V_{ib}=\pm c_i.
$$

Writing $W_{\alpha\beta}=y_\alpha x_\beta-x_\alpha y_\beta$, direct multiplication yields

$$
\operatorname{Im}(V_{i\alpha}V_{i\beta}^*)
=a_i b_i W_{\alpha\beta}.
\tag{3}
$$

The four-current tensor is

$$
\begin{split}
T^{WW}_{ij\alpha\beta}
&=\operatorname{Im}(V_{i\alpha}V_{i\beta}^*V_{j\beta}V_{j\alpha}^*)\\
&=W_{\alpha\beta}(a_i b_j-a_j b_i)
\left(b_i b_j y_\alpha y_\beta-a_i a_j x_\alpha x_\beta\right).
\end{split}
\tag{4}
$$

For one bottom index it instead equals

$$
T^{WW}_{ij\alpha b}
=-c_i c_j(a_i b_j-a_j b_i)x_\alpha y_\alpha.
\tag{5}
$$

Consequently the bottom does **not** disappear from the four-charged-current class.

For mixed charged and weak-neutral products, use the mass-basis invariant

$$
T^{WZ}_{i\alpha\beta\sigma}
=\operatorname{Im}\left[
V_{i\alpha}V_{i\beta}^*Z_{\sigma\beta}Z_{\sigma\alpha}^*
\right].
\tag{6}
$$

The corresponding radial-Higgs product in the four-component convention is

$$
T^{Wh}_{i\alpha\beta\sigma}
=\operatorname{Im}\left[
V_{i\alpha}V_{i\beta}^*(Y_h)_{\alpha\sigma}(Y_h)_{\beta\sigma}^*
\right]
=\frac{m_\sigma^2}{v^2}T^{WZ}_{i\alpha\beta\sigma}.
\tag{7}
$$

Equations (2), (6), and (7) prove that a term with $\alpha=b$ or $\beta=b$ vanishes separately. The diagonal case has a real charged-current product; the off-diagonal case has zero neutral matrix product. The same support argument applies to two new real neutral-current matrices in the changed gauging, even if their left and right charges differ.

This does not require the real mass-dependent kernel multiplying each term to be equal for different $\sigma$. No single-mediator rank-one simplification is used. It removes the generic bottom-enhanced mixed-neutral estimate for this texture, but leaves strange/down and heavy indices and all their actual kernel functions.

Orthogonality gives $\sum_i a_i b_i=0$. Hence an up-mass-independent kernel also cancels after summation over $i$. At the literal benchmark the three weights are approximately

$$
(0.1000720461,\ -0.1000481201,\ -0.00002392593919).
$$

The exact formulas, including the convention of (7), pass independent mass-eigenstate rephasings in the verifier. These checks are useful because formulas written with two-component Weyl mass matrices can place complex conjugates differently.

## 3. A rigorous upper bound on heavy weak mixing

The numerical diagonalization gives a total heavy charged-current probability

$$
p=\sum_{i=1}^3\sum_{\alpha=4}^6|V_{i\alpha}|^2
=2.1078758416093434\ldots\times10^{-10}.
$$

There is a separate exact rational upper bound that does not rely on numerical eigenvectors. Write

$$
M_rM_r^T=\begin{pmatrix}A&B\\B^T&C\end{pmatrix},
\qquad A=\operatorname{diag}(a_1,a_2,a_3),\quad a_3=\max a_i.
$$

The three light eigenvalues are at most $a_3$ by interlacing. For a normalized light eigenvector $(x,y)$ with eigenvalue $\lambda$, diagonalize $C$ and use

$$
y=-(C-\lambda I)^{-1}B^Tx.
$$

The upper components of the three orthonormal light eigenvectors obey $\sum xx^T\preceq I_3$. If $C-a_3I\succ0$, summing the componentwise bounds in the eigenbasis of $C$ gives

$$
p=\sum_{\rm light}\|y\|^2
\le \operatorname{Tr}\!\left[B(C-a_3I)^{-2}B^T\right].
\tag{8}
$$

The equality of the two definitions of $p$ follows from the trace of the complementary spectral projectors.

For this texture let

$$
b=M_F^2+f^2-a_3,\quad
c=M_D^2+2u^2-a_3,\quad
d^2=2u^2M_F^2.
$$

The symmetric and antisymmetric messenger combinations reduce (8) to

$$
p\le\frac{f^2(a_1+a_2)}2
\left[\frac{c^2+d^2}{(cb-d^2)^2}+\frac1{b^2}\right]
<2.107879\times10^{-10}.
\tag{9}
$$

All inputs to this last expression are rational after squaring the declared masses and Yukawas. The code checks $b,c,cb-d^2>0$ and the final rational inequality exactly. It is not a leading-order $v/M$ expansion.

Let $V_\ell$ be the light $3\times3$ charged-current block, and define its unitary polar reference

$$
U_0=(V_\ell V_\ell^\dagger)^{-1/2}V_\ell.
$$

Since $V_\ell V_\ell^\dagger=I-V_hV_h^\dagger$,

$$
\|V_\ell-U_0\|_{\rm op},\ \|V_\ell-U_0\|_F
\le\frac{p}{1+\sqrt{1-p}}\le\frac{p}{2-p}.
\tag{10}
$$

This rigorously bounds how much the heavy states spoil the light charged-current unitarity at this tree benchmark.

## 4. Conditional bounds on explicitly defined kernel contractions

For any real array $F_A$, a finite flavor tensor satisfies

$$
\left|\sum_A T_AF_A\right|\le\|T\|_1\|F\|_\infty.
\tag{11}
$$

The bound is optimal over unrestricted real arrays, attained by $F_A=\operatorname{sign}(T_A)$. Physical kernels form a much more restricted family. Establishing their form and size remains a separate calculation.

Extend $U_0$ by three zero heavy columns and form $\Delta T^{WW}=T^{WW}(V)-T^{WW}(U_0,0)$. For the light terms, expand the four-factor difference and apply Cauchy–Schwarz to each index sum. Each of the four terms is at most $3\sqrt3\|V_\ell-U_0\|_F$. The union of terms containing a heavy down column contributes at most $6p$. Therefore

$$
\|\Delta T^{WW}\|_1
\le6p+12\sqrt3\frac{p}{2-p}
<6p+21\frac{p}{2-p}
<3.478001\times10^{-9}.
\tag{12}
$$

This is a rigorous rational upper envelope. Direct high-precision evaluation gives a considerably smaller tensor norm. The following table records those numerical norms and a deliberately declared common prefactor $L_g=(g^2/16\pi^2)^2$, $g=0.65$:

| Tensor | Numerically evaluated $\|T\|_1$ | $L_g\|T\|_1$ | Kernel sup norm giving a contraction at most $10^{-11}$ |
| --- | ---: | ---: | ---: |
| $\Delta T^{WW}$ | $9.37832\times10^{-11}$ | $6.71334\times10^{-16}$ | $14895.7$ |
| $T^{WZ}$, retaining all three down indices | $1.55805\times10^{-10}$ | $1.11531\times10^{-15}$ | $8966.12$ |
| $T^{Wh}$ | $4.68198\times10^{-9}$ | $3.35153\times10^{-14}$ | $298.371$ |

**The last column is a matching target, not a result about an actual loop kernel.** Different gauge normalizations, diagram multiplicities, counterterms and additional chirality or mass factors must all be included in $F$ before using it. In particular, the Higgs row uses the same displayed prefactor only by definition; it does not assert that a physical Higgs graph carries four powers of $g$.

The WW row bounds a difference from a unitary reference. That reference need not vanish for an arbitrary real kernel. The published Standard Model two-loop cancellation concerns the correctly summed physical diagrams, and cannot be imposed on a freely chosen test function.

The program also records mass-weighted sums suggested by the GIM organization in Valenti–Vecchi Appendix B. They are explicitly diagnostics: the full multi-mediator diagram set and its remaining functions have not been derived here. They are not used in (9) or (12).

## 5. Relation to the prior literature and remaining calculation

Valenti and Vecchi, *The CKM Phase and theta-bar in Nelson–Barr Models*, JHEP 07 (2021) 203, [arXiv:2105.09122v2](https://arxiv.org/html/2105.09122v2), Appendix B, organize charged, neutral and Higgs two-loop contributions in the mass basis and discuss GIM suppression. Their displayed appendix has one extra down family. Equations (1)–(7) above use the full rank-three projector for this three-mediator texture; a one-extra-row identity has not been silently imported. Their estimates are not values or rigorous bounds for our kernels.

Banno, Hisano, Kitahara and Osamura, *Closer look at the matching condition for radiative QCD theta parameter*, JHEP 02 (2024) 195, [arXiv:2311.07817v2](https://arxiv.org/html/2311.07817v2), show why direct topological matching must be checked in addition to a selected mass correction. That obligation is not removed by any flavor identity here.

The next step for this branch is a gauge-complete computation or validated bound for the actual mass-dependent kernels, with their chirality factors and direct topological terms. The exact support reduction and rational mixing bound reduce the input to that calculation. They do not prove a total strong-angle bound, and neither a numerical invariant nor a freely chosen logarithmic weight is called a physical amplitude.

## Reproduction

Run `python verify_weak_flavor_reduction.py`. It proves the polynomial identities with symbolic algebra; computes the full tree mass basis at 85 decimal digits; checks the charged-current isometry, rank-three projector, spectator exclusions, Higgs relation, and invariance under independent mass-state rephasings; and checks (9) and (12) with exact rational arithmetic. It writes `weak_flavor_results.json`, including the full coupling matrices for a future matching calculation.

The common-scale Yukawa inputs were not run or refit in this round. The displayed singular masses are tree parameters, not pole masses or new experimental inputs. No Lean certificate or external expert review is claimed.
