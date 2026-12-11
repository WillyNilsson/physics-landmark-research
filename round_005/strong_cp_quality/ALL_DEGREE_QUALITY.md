# An all-degree tree-quality bound for the gauged messenger model

**Result:** in the renormalizable model of round004, a stated box of higher-dimensional Wilson coefficients produces a total derivative-free **tree** contribution to the strong-CP angle below $9.8580\times10^{-12}$ at $M_F=10^{10}\,\mathrm{GeV}$, $\epsilon=10^{-3}$. A lower-scale branch with $M_F=10^5\,\mathrm{GeV}$, $\epsilon=0.1$ improves this bound to $1.1253\times10^{-13}$ while preserving the original tree flavor benchmark. The estimate includes every allowed colored-fermion mass operator, every Higgs-pair insertion, and a specified basis of direct topological operators, to arbitrarily high scalar degree. It is uniform in both CP-scalar phases at fixed magnitudes. It does not bound radiative corrections, changes of scalar magnitudes, or an arbitrary ultraviolet completion.

Research, derivation and code: ChatGPT. Project direction: Willy Nilsson. 11 December 2026.

## 1. The missing block and why it matters

The round004 charge audit established a renormalizable Nelson–Barr mass texture and inspected some leading quality operators. It expressly left the full quality problem open. Inspecting every mass block reveals an additional allowed operator:

$$
\frac{c_{ia}}{\Lambda}X\eta_a^*\,\bar F_L^iD_R+\mathrm{h.c.}
\tag{1}
$$

Its scalar charge is $(-1,-1)$, which cancels the $(+1,+1)$ charge of the fermion bilinear. It is dimension five and respects the residual gauge parity before the $\eta$ fields condense. Thus the absence of a dimension-five $\bar D_LD_R$ operator does not protect the full messenger theory by itself.

Order the six down-type rows and columns as $(d_1,d_2,d_3,D,F_1,F_2)$. The unperturbed matrix is

$$
M_0=\begin{pmatrix}m&0&0\\0&M_D&G\\A&0&M_F I_2\end{pmatrix},
\quad
G=(-\eta_1,-\eta_2),\quad
A=f\begin{pmatrix}1&0&0\\0&1&0\end{pmatrix}.
\tag{2}
$$

At $X=f$, the perturbation (1) fills the $F_L,D_R$ block $e$. If it is the only perturbation, its determinant is exactly

$$
\det(M_0+\Delta M)=\det m\,M_F^2\left(M_D-GM_F^{-1}e\right).
\tag{3}
$$

Take $\eta_1=u$, $\eta_2=-iu$, $c_{12}=+1$, $c_{21}=-1$, and the other coefficients zero. Then

$$
\delta\theta=\arctan\!\left(\frac{2\epsilon u^2}{\Lambda M_D}\right),
\qquad \epsilon=f/M_F.
\tag{4}
$$

For the previous $\epsilon=10^{-4}$ point, this is $9.85694\times10^{-11}$, already close to the conventional $10^{-10}$ target. There is no cancellation assumption in this example. The exact determinant check therefore gives both a diagnostic of a real danger and a near-saturating example for the bound below.

Higher-dimensional quality operators and chiral gauge protection are established issues in Nelson–Barr models [1,2]. The claim here concerns this particular messenger extension and its explicitly defined operator basis; it is not a new general solution to the quality problem.

## 2. Parameters and coefficient assumptions

Use the round004 charges and interactions without changing their field content. The new scalar charges under $U(1)_A\times U(1)_T$ are

| Scalar | Charge |
|---|---|
| $X$ | $(1,0)$ |
| $\chi$ | $(4,2)$ |
| $\eta_1,\eta_2$ | $(2,1)$ |

The two gauge transformations can put $X=f>0$ and $\chi=w>0$. We allow arbitrary phases $\eta_a=u e^{i\phi_a}$. The full anomaly-free colored determinant is independent of those phases before the quality perturbations. The exotic $E$ determinant cancels the phase of $X$; it must be retained.

Set $\Lambda=2.4\times10^{18}\,\mathrm{GeV}$, $w=M_F$, and $v_h=246/\sqrt2\,\mathrm{GeV}$. The first five tests use $M_F=10^{10}\,\mathrm{GeV}$; three additional tests use lower messenger scales. Set the exotic coupling **$\lambda_E=1$**, so $m_E=f$. If that coupling were made small, its determinant certificate would need to be recomputed. The benchmark parameters copied from round003 are

$$
\widehat M=374.5152576900933\,\mathrm{GeV},\quad
r=5.619865660388614,
$$

with the bare down Yukawa entries and real up matrix reproduced in the verifier. For each chosen $\epsilon$, define

$$
u_0^2=\frac{(r\widehat M)^2(1+\epsilon^2)}{\epsilon^2},\quad
u^2=\frac{u_0^2}{1-2u_0^2/M_F^2},\quad
M_D=\widehat M\sqrt{1+2u^2/M_F^2}.
\tag{5}
$$

This continues the previous canonically normalized tree texture. In particular, increasing $\epsilon$ reduces $u$ while keeping the desired low-energy mixing fixed. It is a change of the renormalizable boundary parameters, not a proof that the potential dynamically selects their values.

The precise Wilson-coefficient assumption is as follows. For each commuting scalar monomial

$$
\mathcal O=X^{a_1}X^{*a_2}\chi^{a_3}\chi^{*a_4}
\eta_1^{a_5}\eta_1^{*a_6}\eta_2^{a_7}\eta_2^{*a_8}(H^\dagger H)^k,
\quad n=\sum_j a_j+2k,
$$

include every gauge-invariant higher-dimensional operator of the following forms, with an independent **real** coefficient of absolute value at most one for each monomial and flavor entry:

$$
\Lambda^{1-n}\mathcal O\,\bar\psi_L\psi_R
\quad(n\ge2),\qquad
\Lambda^{-n}\mathcal O\,\bar Q_L H\psi_R
\quad(n\ge1),
\tag{6}
$$

and the analogous up Yukawa using $\widetilde H$. The coefficient box refers to this monomial basis, without factorial normalizations. Hermitian conjugation of the Lagrangian is understood; it does not identify independent mass coefficients multiplying $\mathcal O$ and $\mathcal O^*$ in the same chiral bilinear. The chosen renormalizable coefficients are held fixed.

For direct topological terms, use the stated normalization

$$
\mathcal L\supset\frac{g_s^2}{32\pi^2}
\left[\theta+\sum_{\mathcal O}c_{\mathcal O}
\operatorname{Im}(\mathcal O/\Lambda^n)\right]G\widetilde G,
\quad |c_{\mathcal O}|\le1,
\tag{7}
$$

with one representative of each conjugate pair. This defines the direct-theta coefficient convention; it is not the same numerical box as coefficients multiplying an unnormalized $G\widetilde G$. These direct terms are numerically negligible here. The CP-even bare-theta branch is zero, and the original real mass determinants have positive product.

An all-degree coefficient bound is an assumption on the convergent effective series. A generic asymptotic effective expansion or unknown quantum gravity does not automatically satisfy it. Scalars are evaluated at the stated magnitudes. Higher-dimensional scalar-potential terms that change those magnitudes are outside this theorem. Arbitrary shifts of the two $\eta$ phases are already covered.

## 3. Complete operator coverage at constant backgrounds

At a constant electrically neutral Higgs background, the scalar invariants of the single Higgs doublet reduce to powers of $H^\dagger H$. Additional antisymmetric contractions of identical commuting Higgs fields vanish. Electric charge forbids mass mixing between $E$, up quarks and down quarks. The colored determinant therefore separates into a six-dimensional down block, a three-dimensional up block, and the exotic $E$ mass.

The finite enumeration includes every scalar degree through four, counting each Higgs pair as degree two. The generated `operator_catalogue.json` records every monomial and its phase exponents. The number of allowed monomials per flavor entry is:

| Chiral block | Required scalar charge | Number through degree four |
|---|---|---:|
| $\bar QH d$ | $(0,0)$ | 40 |
| $\bar QH D$ | $(0,-1)$ | 4 |
| $\bar QH F$ | $(1,0)$ | 14 |
| $\bar D d$ | $(1,1)$ | 16 |
| $\bar D D$ | $(1,0)$ | 13 |
| $\bar D F$ | $(2,1)$ | 30 |
| $\bar F d$ | $(-1,0)$ | 13 |
| $\bar F D$ | $(-1,-1)$ | 16 |
| $\bar F F$ | $(0,0)$ | 40 |

The up block uses the neutral Yukawa list, and $E$ uses the $(-1,0)$ mass list. These counts exclude renormalizable terms and include all permitted Higgs-pair insertions. Derivative operators, dipoles, four-fermion condensates and loop effects are not being reclassified as tree mass operators. Positive Hermitian kinetic normalizations have positive real determinants and do not change the tree determinant phase.

For the unenumerated tail, introduce nine formal nonnegative weights: the magnitudes of the eight singlet fields divided by $\Lambda$, and $v_h/\Lambda$. Let their sum be

$$
t=\frac{2f+2w+4u+v_h}{\Lambda}<1.
$$

Every monomial of total scalar degree $n$ corresponds injectively to a term in the multinomial expansion of $t^n$, whose positive combinatorial coefficient is at least one. Discarding charge restrictions only enlarges the bound. Thus the entire degree-five-and-higher tail in **each** singlet mass entry is at most

$$
\Lambda\frac{t^5}{1-t},
\tag{8}
$$

and in each Higgs Yukawa mass entry at most $v_h t^5/(1-t)$. The analogous dimensionless bound applies to the direct topological series. This treats infinitely many operators explicitly, rather than assuming the finite enumeration is exhaustive.

## 4. Bounding the determinant without losing the light-mass hierarchy

The inverse of (2) is

$$
M_0^{-1}=\begin{pmatrix}
m^{-1}&0&0\\
M_D^{-1}G M_F^{-1}A m^{-1}&M_D^{-1}&-M_D^{-1}G M_F^{-1}\\
-M_F^{-1}A m^{-1}&0&M_F^{-1}I_2
\end{pmatrix}.
\tag{9}
$$

This expression exposes why a crude matrix norm is misleading. Some entries are large because the ordinary down masses are small, while the perturbations that can complete a determinant cycle are very small.

Let $E$ be an entrywise upper bound on $|\Delta M|$, including (8), and $R\ge|M_0^{-1}|$ an entrywise bound. Set $A=RE$. Then $|M_0^{-1}\Delta M|\le A$. If a positive vector $w$ obeys $Aw\le r_w w$, with $r_w<1$, diagonal similarity by $\operatorname{diag}w$ gives a convergent matrix-log series and the bound

$$
\left|\sum_{k=2}^\infty\frac{(-1)^{k+1}}k
\operatorname{Tr}[(M_0^{-1}\Delta M)^k]\right|
\le\frac{N r_w^2}{2(1-r_w)}.
\tag{10}
$$

Indeed, in that weighted infinity norm each power is bounded by $r_w^k$, so its trace is bounded by $Nr_w^k$, and $1/k\le1/2$ for $k\ge2$. The determinant stays nonzero throughout this coefficient box, and the logarithm selects the phase continuously connected to the original zero angle.

The first-order imaginary trace is bounded more sharply than the full complex trace. The nonzero inverse entries in (9) have a known real sign and either no phase, phase $\phi_1$, or phase $\phi_2$. Multiplying by each monomial gives a phase $p_1\phi_1+p_2\phi_2$. A term with $(p_1,p_2)=(0,0)$ is real for every allowed vacuum and contributes no first-order angle. Every other term is bounded by its magnitude. The unenumerated tail is bounded in absolute value without phase cancellation. This is valid for all values of the two phases simultaneously.

All input decimals are treated as exact rationals. Square roots receive rational outward enclosures certified using integer-square inequalities. Floating-point linear algebra only **proposes** a positive vector $w$; the final inequalities $Aw\le r_w w$, positivity, and $r_w<1$ are checked with exact rational arithmetic. The real up matrix is inverted as an exact rational matrix before its Higgs factor is enclosed; its rounded mixing matrix is not assumed to be exactly orthogonal.

At $\epsilon=10^{-3}$, the unscaled six-dimensional infinity-norm bound is $1.8824\times10^{-4}$. Using it directly would give an unhelpful remainder. The certified positive similarity instead gives $r_w<10^{-8}$, and the full nonlinear determinant remainder is below $3\times10^{-16}$. The improvement reflects the actual small closed cycles in the matrix.

## 5. Numerical certificate and interpretation

The resulting bounds include the down determinant, up determinant, exotic determinant, direct topological terms, and all-degree tails:

| $\epsilon$ | $u$, GeV | Total tree-quality upper bound |
|---:|---:|---:|
| $10^{-4}$ | $2.1047348\times10^7$ | $9.86436\times10^{-11}$ |
| $3\times10^{-4}$ | $7.0157552\times10^6$ | $3.28649\times10^{-11}$ |
| $10^{-3}$ | $2.1047266\times10^6$ | $9.85795\times10^{-12}$ |
| $3\times10^{-3}$ | $7.0157831\times10^5$ | $3.28605\times10^{-12}$ |
| $10^{-2}$ | $2.1048307\times10^5$ | $1.01561\times10^{-12}$ |

Rounded entries in this table are outward upper bounds. The exact rational bounds and rational similarity certificates are in `quality_results.json`. At $\epsilon=10^{-3}$, the dominant first-order messenger term contributes at most $9.85691\times10^{-12}$. The direct topological terms are below $7.691\times10^{-25}$ in convention (7), and the up determinant contribution is below $3.189\times10^{-19}$. The fifth row has a looser nonlinear similarity bound; the table is a certified bound, not a claim of monotonic optimality.

Equation (4) shows that the leading estimate is nearly attainable: the danger cannot be dismissed by a formal determinant identity for the renormalizable texture. Increasing $\epsilon$ from $10^{-4}$ to $10^{-3}$ gives approximately a factor-ten margin against this particular quality sector, because at fixed target mixing $u$ scales approximately as $1/\epsilon$.

### A lower-scale branch

The companion heavy-messenger effective-potential calculation exposed a large scalar hierarchy cost at $M_F=10^{10}\,\mathrm{GeV}$. There is no tree or one-loop CP theorem requiring that scale. Repeating the entire certificate with $M_F=w=10^5\,\mathrm{GeV}$, $\epsilon=0.1$, gives

$$
f=10^4\,\mathrm{GeV},\quad u=22167.2690402\,\mathrm{GeV},\quad
\lambda_D=0.03924872663,\quad
|\delta\theta_{\rm quality,tree}|<1.1253\times10^{-13}.
$$

An 85-decimal diagonalization of the full six-by-six matrix gives a maximum relative light-mass difference of $3.43\times10^{-15}$ and maximum CKM-modulus difference of $3.78\times10^{-15}$ from the previous effective four-by-four target. The weak Jarlskog invariant remains $3.256077435812\times10^{-5}$. These are direct matrix comparisons, not a fresh global fit to every experimental observable. The second lower-scale point $M_F=10^6\,\mathrm{GeV}$, $\epsilon=0.1$ has quality bound $1.00346\times10^{-13}$; the balanced $\epsilon=0.05$ point used in the companion note is included in the machine-readable results as well.

This establishes a complete conditional theorem about an infinite, precisely defined set of tree corrections. It does **not** establish that the total physical angle lies below the experimental bound. Renormalizable loop matching, quality-operator loop insertions, the radiatively shifted scalar magnitudes, and the other phenomenological obligations remain separate. Lowering the messenger scale makes the calculated scalar hierarchy considerably less severe, but also makes previously decoupled thresholds more relevant. No claim is made that the selected Wilson box is enforced by the stated gauge symmetries.

## Reproduction and sources

Run `python verify_quality.py`. It generates the operator catalogue, eight parameter certificates, full six-by-six flavor comparisons, and an independent 85-decimal evaluation of the explicit determinant in (3), compared against the closed arctangent formula. The mathematical guarantee comes from the operator/tail argument and exact rational inequalities; sampling is not used as a proof. This is not a Lean formalization or an official Physics Commons checker.

[1] P. Asadi, S. Homiller, Q. Lu and M. Reece, *Chiral Nelson–Barr Models: Quality and Cosmology*, Phys. Rev. D 107 (2023) 115012, https://arxiv.org/abs/2212.03882v3 . Prior chiral gauge protection and its quality/cosmology obligations.

[2] C. Murgui and S. Patrone, *Leptogenesis in automatic Nelson–Barr models*, JHEP 09 (2025) 113, https://arxiv.org/html/2506.18963v2 . Prior discussion of higher-dimensional and radiative quality effects.

[3] G. H. S. Alves and C. C. Nishi, *Effective description of Nelson–Barr models and the theta parameter*, JHEP 09 (2025) 162, https://arxiv.org/html/2506.03257v2 . The distinction between tree determinants, threshold matching and effective operators is essential to interpreting this certificate.
