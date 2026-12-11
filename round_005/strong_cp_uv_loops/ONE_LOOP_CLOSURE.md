# The gauged aligned model at one radiative order

**Status:** the aligned **renormalizable** theory has no CP-odd strong-angle correction at one radiative order on the specified CP′-invariant vacuum branch. This statement includes the two heavy messengers, the exotic colored quark, neutral and charged scalar/gauge diagrams, scalar-vev shifts, and real abelian kinetic mixing. It does not bound mixed higher-loop corrections involving the up Yukawa matrix, or loops with arbitrary higher-dimensional quality operators.

The companion calculation gives an exact two-heavy-messenger Coleman–Weinberg potential, a finite $X$-$\eta$ portal, and the Higgs-mass threshold. It exposes a large radial hierarchy at the previous high-scale benchmark and verifies a much less hierarchical, finite-adjustment alternative. This is a substantial check of one model, not a complete solution of the strong-CP problem.

Research and derivation: ChatGPT. Direction: Willy Nilsson. 11 December 2026.

## 1. Theory and assumptions

We use the gauge theory of round 004, whose full charge/anomaly certificate is in the published strong_cp_uv/GAUGED_TREE_EMBEDDING.md. Charges below refer to four-component fermions:

| Field | $Y$ | $A$ | $T$ |
|---|---:|---:|---:|
| Standard Model fermions, including $\nu_R$ | Standard Model | $3(B-L)$ | 0 |
| $D_L,D_R$ | $-1/3$ | $2,1$ | $1,1$ |
| $E_L,E_R$ | $+1/3$ | $-2,-1$ | $-1,-1$ |
| $F_L^{1,2},F_R^{1,2}$ | $-1/3$ | 0 | 0 |
| $X$ | 0 | 1 | 0 |
| $\chi$ | 0 | 4 | 2 |
| $\eta_1,\eta_2$ | 0 | 2 | 1 |
| Higgs $H$ | $1/2$ | 0 | 0 |

All scalars except $H$ are electroweak singlets. The $D,E,F$ fermions are color triplets and weak singlets. $D$ and $E$ have opposite hypercharges and cannot mix through the neutral scalars.

The aligned renormalizable terms are

$$
\begin{split}
-\mathcal L_Y={}&\bar Q_LY_dHd_R+\bar Q_LY_u\widetilde H u_R
-\bar D_L(\eta_1F_R^1+\eta_2F_R^2)\\
&+X^*(\bar F_L^1d_R^1+\bar F_L^2d_R^2)
+M\sum_{a=1}^2\bar F_L^aF_R^a
+\lambda_DX\bar D_LD_R+\lambda_EX^*\bar E_LE_R+\text{h.c.}
\end{split} \tag{1}
$$

$M,\lambda_D,\lambda_E$ are real, $Y_d$ is real diagonal, and $Y_u$ is a generic real matrix. $Y_u$ need not respect the family reflection below. The scalar potential is the CP-invariant sum of squares given in round 004, augmented as necessary by CP′-even renormalized terms and counterterms. Its target vacuum is

$$
X=f,\quad\chi=w,\quad\eta_1=u,\quad\eta_2=-iu,
\qquad f,w,u>0. \tag{2}
$$

We assume the CP-even bare topological branch $\theta=0$ and positive real determinant factors, rather than the alternative $\pi$ branch. The scalar-vacuum statement is local to a stable continuation of (2). A symmetry does not guarantee that its invariant stationary point is the global vacuum.

Higher-dimensional quality operators are **not** included in the protection theorem. For example, independent real cross-flavor coefficients of $X\eta_a^*\bar F_L^iD_R/\Lambda$ generally break the reflection. The separate quality certificate bounds a specified class of their tree effects at a matching scale; it does not turn them into reflection-invariant vertices.

Chiral gauge protection, anomaly-canceling spectators, and generalized CP in Nelson–Barr models are established prior work [1–2]. In particular, CP4 models with vanishing one-loop strong angle already exist. Our contribution is the checked application and threshold calculation for this particular gauged texture.

## 2. Exact protection of the restricted neutral sector

Define the reflection $R$ to change the sign of $\eta_2$, both chiralities of $F^2$, and the complete second Standard Model family, including $Q_L^2,u_R^2,d_R^2,L_L^2,e_R^2,\nu_R^2$. The generalized transformation is

$$
\mathrm{CP}'=R\circ\mathrm{CP}. \tag{3}
$$

On scalar backgrounds it maps
$$
(X,\chi,\eta_1,\eta_2,H)
\longmapsto(X^*,\chi^*,\eta_1^*,-\eta_2^*,H^*).
$$
The vacuum (2) is fixed. With $Y_u$ omitted, (1), the chosen scalar potential, and the gauge interactions are invariant. The family reflection commutes with every gauge charge matrix. Real kinetic mixing $F_YF_A,F_YF_T,F_AF_T$ is also invariant. The previous color and weak anomaly parity checks include $u_R$ and the leptons; reflecting only $Q_L,d_R$ would not have supplied this result. We claim perturbative CP protection, not an unproved classification of global CP/gravity anomalies.

Order the six down rows and columns as $(d_1,d_2,d_3,D,F^1,F^2)$. With
$$
P_6=\operatorname{diag}(1,-1,1,1,1,-1),
$$
the mass matrix on (2) obeys
$$
P_6\mathcal M_d^*P_6=\mathcal M_d. \tag{4}
$$
Its background-dependent form is covariant under (3). Counterterms, scalar mixing matrices, and full propagators in the restricted CP′-invariant theory obey the same Ward identity. Thus its CP-odd effective-action coefficients vanish, including $G\widetilde G$. This forbids the **sum** of pure-down/scalar/gauge contributions at every perturbative order, independent of heavy mass ratios.

This includes the real mode of $X$, the CP-breaking scalar modes, $\chi$, $E$, both $F$'s, the neutral Higgs mode and neutral electroweak gauge bosons, gluons, and the new abelian vectors. It continues to hold with arbitrary CP′-even Higgs portals. Small or zero Higgs portals are not needed for this restricted-sector zero.

A generic $Y_u$ breaks (3), so this is not an all-orders theorem for the complete model. Enforcing an unbroken CP′ on the complete theory would also eliminate physical weak CP violation.

## 3. Every one-loop up-sector exception has real coupling products

Let $v_H=\langle H^0\rangle$, $P=(I_3\;0_{3\times3})$, and define unitary mass rotations by
$$
U_{uL}^\dagger\mathcal M_uU_{uR}=\widehat m_u,\qquad
U_{dL}^\dagger\mathcal M_dU_{dR}=\widehat m_d.
$$
The right sides are real nonnegative singular masses, including all six down states. The rectangular charged-current matrix is
$$
V=U_{uL}^\dagger P U_{dL}. \tag{5}
$$
Only the three $Q_L$ rows of $\mathcal M_d$ arise from the Higgs. With $Y_H=(Y_d\;0\;0)$,
$$
P\mathcal M_d=v_HY_H. \tag{6}
$$
The two charged-Higgs/Goldstone chiral couplings satisfy the **exact** identities
$$
g_R=U_{uL}^\dagger Y_HU_{dR}
=\frac{V\widehat m_d}{v_H},\qquad
g_L=U_{uR}^\dagger Y_u^\dagger P U_{dL}
=\frac{\widehat m_uV}{v_H}. \tag{7}
$$
An overall relative real minus sign depends on the convention for $\widetilde H$ and does not change the result. For every up state $i$ and down state $j$,
$$
\operatorname{Im}\big[(g_R)_{ij}(g_L)_{ij}^*\big]
=\frac{m_{u_i}m_{d_j}}{v_H^2}\operatorname{Im}|V_{ij}|^2=0. \tag{8}
$$
Chirality-preserving products are absolute squares as well. Charged $W$ vertices have only $V$, so their two-vertex products are real. These are pointwise flavor statements: arbitrary real loop functions of light, heavy, or comparable masses cannot turn them into a CP-odd contribution. There is no expansion in $m_D/M_F$ or $v_H/M_F$.

Equation (8) covers the up self-energy with a heavy down state inside the loop, which must not be dropped. It also covers the down self-energy with an up state inside the loop. The absence of extra charged scalars matters: an independent charged-scalar Yukawa matrix would invalidate the shared-$V$ argument.

Neutral one-loop up diagrams involve real up masses, flavor-universal neutral charges, and Higgs Yukawa proportional to the up mass matrix. The new scalars have no separate renormalizable up Yukawa. Neutral Higgs–singlet mixing on the CP′ branch supplies real radial-Higgs components, not another complex up-flavor tensor.

### Direct topological matching

For general models, using only $\operatorname{Im}\operatorname{Tr}(M^{-1}\delta M)$ does **not** prove that every physical topological threshold vanishes. Direct matching can contain effects not determined by the zero-momentum mass correction, especially for comparable heavy masses [3].

Here neutral classes are prohibited by the CP′ Ward identity, including their direct topological matching. For a graph with a single charged-boson exchange, attach the required external gluons: gluon vertices are flavor diagonal, each up and down propagation segment remains a fixed mass eigenstate, and the two charged vertices still multiply to a real product in (8) or $|V_{ij}|^2$. No CP-odd invariant is available. The same argument excludes a one-loop charged-scalar chromoelectric dipole, which would require the imaginary part in (8). Thus the zero is not inferred solely from a mass-phase approximation.

**One radiative order** here counts one virtual scalar/gauge correction to the colored mass/interaction sector. The corresponding direct external-gluon diagram has the extra fermion/anomaly loop; in the direct-matching convention of [3], it is a two-loop graph.

## 4. Vacuum shifts and normalization

At one-loop order the effective potential comes from quadratic fluctuation determinants [4]. At zero fermion background, the down determinant contains the CP′-covariant six-by-six matrix. The up determinant depends only on $H^\dagger H$ and the singular values of $Y_u$; it has no $\eta,X,\chi$ dependence. Scalar, vector, Goldstone, and ghost quadratic operators derive from the CP′-invariant bosonic action, with a CP′-preserving gauge fixing.

Therefore the **full one-loop effective potential** is CP′ invariant despite the full Lagrangian's up-Yukawa breaking of CP′. Its odd tadpoles vanish on the invariant field subspace. After gauge fixing, the implicit-function theorem gives a CP′-invariant local continuation of a nondegenerate stable tree minimum whenever the perturbation is controlled. This does not claim that arbitrary radial shifts are small.

There is a second independent check. At arbitrary scalar backgrounds the full tree colored determinant includes $E$ and is
$$
\det\mathcal M_{\rm colored}
=\det\mathcal M_u\det m_d\,\det M_F\,
\lambda_D\lambda_E|X|^2. \tag{9}
$$
It is independent of every $\eta$ phase and the phase of $X$. An infinitesimal vev shift has no tree strong phase even before using the vanishing odd tadpole. Omitting $E$'s determinant would spoil this check artificially.

Hermitian positive wavefunction normalizations have positive real determinants. Their canonical field redefinitions do not shift the strong angle. Keeping all colored states, their anomalous matching phases, and the same CP-preserving counterterms is essential in sequential matching, consistently with the general EFT treatment [2].

| One-radiative-order class | Reason its CP-odd contribution vanishes |
|---|---|
| Neutral down/scalar graphs, including $D,F,E,X,\eta,\chi$ | Restricted-sector CP′ Ward identity |
| Gluon, photon, $Z$, new neutral gauge exchange, real kinetic mixing | Same identity; charge matrices commute with reflection |
| Neutral up/scalar and up/gauge graphs | Real up masses/couplings; no independent singlet up Yukawa |
| Charged $W$, Goldstone, Higgs with any heavy down state | Exact shared-$V$ identities (7)–(8) |
| Scalar/fermion/gauge one-loop tadpoles | Full one-loop potential is CP′ even; full determinant obeys (9) |
| Fermion canonical normalization | Hermitian positive factors have real positive determinants |
| Direct topological matching and dipoles at this order | Neutral CP′ symmetry or real charged two-vertex products |
| CP′-breaking quality insertions, extra charged/up Yukawas | Outside theorem |
| More than one virtual interaction loop with $Y_u$ and down/scalar sector | Outside theorem |

## 5. Where up-sector breaking first becomes possible

The right-handed down-flavor breaking tensor is
$$
C_R=Y_d^\dagger Y_uY_u^\dagger Y_d. \tag{10}
$$
For the continued fitted benchmark, its $12$ entry is nonzero (about $-4.46\times10^{-13}$ before canonical rescalings). Its smallness is **not** a total-theta bound: inverses of $Y_d$, nonanalytic mass functions, and other contractions can occur in matching. The preceding mixed-portal study demonstrates this issue.

The following statements specify the external backgrounds:

* The one-loop up contribution to $Y_d$ is a common left-flavor action $\delta Y_d\propto(Y_uY_u^\dagger)Y_d$. It breaks the reflection texture but has real determinant trace. The parallel threshold branch additionally checks a bounded zero: in the unbroken theory with one external Higgs, exactly $Y_u,Y_u^\dagger$, one down-Higgs Yukawa, and two neutral-singlet Yukawas, the open fermion chain is forced to be $U,U^\dagger,Y,S,S$. The bridge after $Y$ separates the scalar correction from the up correction. Treating the full down mass block, including heavy-light mixings, the common left factor and the logarithmic determinant cross term remove the mixed phase. Putting the external Higgs on $U^\dagger$ instead of $Y$ does not remove that bridge. This statement excludes portals, gauge links, extra down Yukawas, and background vevs; it cannot be extrapolated to all two-loop matching.
* For a pure $\eta,X$ potential in the **unbroken electroweak phase**, an off-diagonal $F^1\leftrightarrow F^2$ closed fermion chain needs $Y_d,Y_d^\dagger$ to reach $Q$, and $Y_u,Y_u^\dagger$ to break reflection. Closing the two Higgs pairs gives a three-loop candidate for $X^*X\operatorname{Re}(\eta_1^*\eta_2)$. This is an allowed topology/spurion classification, not a computed nonzero coefficient.
* With a Higgs background, the down-Yukawa legs can use background insertions. A two-loop candidate for $X^*X(H^\dagger H)\operatorname{Re}(\eta_1^*\eta_2)/M^2$ is then allowed. Charged-current graphs also carry up-mass dependence after symmetry breaking. These effects prevent extrapolation to a universal three-loop protection theorem.
* Real kinetic mixing alone does not break CP′. Combining its portals or thresholds with $Y_u$ is a separate higher-loop matching problem.

No statement assigns loop order solely from word degree in a spurion polynomial. No sign, coefficient, or total-angle upper bound is claimed for the uncomputed mixed classes.

## 6. The radial calculation changes the useful benchmark

COLEMAN_WEINBERG.md derives the exact two-heavy-$F$ potential and verifies its Higgs derivative against the full matrix. At $\mu=M_F$, its leading radial terms are
$$
\Delta V_F=
\frac{N_cM_F^2}{8\pi^2}(2|X|^2+\rho)
-\frac{N_c(1-\lambda_D^2)}{8\pi^2}|X|^2\rho+\cdots,
\quad \rho=|\eta_1|^2+|\eta_2|^2. \tag{11}
$$
They are phase blind but far too large to leave the previous high-scale **unretuned** scalar parameters at the target vevs. Increasing $\epsilon=f/M_F$ improves one radial ratio and worsens the other.

These numbers use the **exact** heavy-branch potential, the same flavor continuation, and all six tree scalar quartics equal to one. The Yukawa inputs are copied from the previous 3 TeV benchmark and treated as displayed boundary parameters for this $\overline{\mathrm{MS}}$ calculation at $\mu=M_F$. A renormalization-group-improved fit at the new messenger scale has not been performed:

| $M_F=w$ (GeV) | $\epsilon$ | $f$ (GeV) | $u$ (GeV) | $\lambda_D$ | $\Delta m_X^2/f^2$ | $\Delta m_\eta^2/u^2$ |
|---:|---:|---:|---:|---:|---:|---:|
| $10^{10}$ | $10^{-4}$ | $10^6$ | $2.10473\times10^7$ | $3.74517\times10^{-4}$ | $7.59906\times10^6$ | $8.57703\times10^3$ |
| $10^{10}$ | $10^{-3}$ | $10^7$ | $2.10473\times10^6$ | $3.74515\times10^{-5}$ | $7.59909\times10^4$ | $8.57709\times10^5$ |
| **$10^5$** | **0.1** | **$10^4$** | **22167.269** | **0.0392487** | **7.24568** | **0.762597** |
| $10^6$ | 0.05 | $5\times10^4$ | 42222.163 | 0.00750365 | 30.3423 | 21.2601 |

For the $100$ TeV messenger point, allowed CP′-even finite quadratic adjustments
$$
\delta m_X^2=-7.24568\times10^8\ {\rm GeV}^2,\qquad
\delta m_\eta^2=-3.74731\times10^8\ {\rm GeV}^2 \tag{12}
$$
retain the specified vevs. They are explicit choices of renormalized mass parameters, not a dynamical prediction. The full eight-real-field Hessian for tree potential plus the two-heavy-$F$ correction then has six positive eigenvalues and exactly two gauge zero modes. This remains true throughout the interval where all six tree quartics are rescaled together from 0.1 to 1: the checker verifies positivity at 0.1, and adding a positive multiple of the tree physical Hessian preserves it. This is a perturbative scalar-coupling interval for the **specified heavy-$F$-corrected potential**, not every bosonic loop.

The separate round-005 flavor/quality branch independently checks this low point's full six-by-six light-mass and CKM continuation, with errors of order $4\times10^{-15}$, and obtains a conditional all-degree derivative-free tree-quality bound $1.12522\times10^{-13}$. That certificate has its own Wilson-coefficient and fixed-magnitude assumptions; it does not bound the missing mixed loop terms here.

## 7. Kinetic mixing preserves CP′ but affects the hierarchy

The complete one-loop abelian charge matrix is
$$
b_{ab}=\frac23\sum_{\rm Weyl}n_fq_aq_b+
\frac13\sum_{\rm complex\ scalar}n_sq_aq_b
=\begin{pmatrix}
155/18&12&-8/3\\
12&373/3&16\\
-8/3&16&10
\end{pmatrix}_{Y,A,T}. \tag{13}
$$
One cannot declare all off-diagonal terms zero at every scale. To avoid a factor-of-two ambiguity, write $D=\partial-iq^T\mathcal A$, and the charge-normalized kinetic term as $-\mathcal F^TZ\mathcal F/4$. Then
$$
\frac{dZ}{d\log\mu}=-\frac{b}{8\pi^2}. \tag{14}
$$
This is standard matrix-valued abelian running [5]. Canonical coupling vectors are $v_\phi=Z^{-1/2}q_\phi$. For singlet backgrounds,
$$
\mathcal M_V^2=2|X|^2v_Xv_X^T+2|\chi|^2v_\chi v_\chi^T
+2\rho v_\eta v_\eta^T. \tag{15}
$$
It depends only on magnitudes and is CP′ even. A real mixing matrix cannot by itself generate a strong phase. It does couple the hypercharged Higgs to the new massive vectors.

In Landau gauge and $\overline{\rm MS}$, the gauge-potential Higgs-mass coefficient is
$$
\Delta m_H^2\big|_V=\frac3{16\pi^2}\sum_{a\in{\rm massive}}
m_{V_a}^2|v_H\cdot e_a|^2
\left(\log\frac{m_{V_a}^2}{\mu^2}-\frac13\right), \tag{16}
$$
where $e_a$ is a normalized vector mass eigenstate. The additive pure-gauge contribution to the portal beta function, with $V\supset\kappa_{H\eta}|H|^2|\eta_a|^2$, is
$$
\beta_{\kappa_{H\eta}}\big|_{g^4}
=\frac{12}{16\pi^2}(v_H\cdot v_\eta)^2. \tag{17}
$$

For illustration, take diagonal $Z(2.4\times10^{18}{\rm GeV})$, $g_Y=0.35$, $g_A=g_T=0.1$, and run (14) with all fields to the common scale $M_F=w$. For $M_F=10^{10}$, $\epsilon=10^{-3}$, equation (16), at the heavier vector mass, is about $-1.78\times10^{13}\ {\rm GeV}^2$. Using $g_A=g_T=3\times10^{-4}$ instead reduces this specified correction to about $-2.64\times10^3\ {\rm GeV}^2$. At $M_F=10^5$, $\epsilon=0.1$, the original 0.1 gauge couplings give about $-2.74\times10^3\ {\rm GeV}^2$.

These are specified potential thresholds, not gauge-independent observable scalar masses or experimental fits. Common-threshold evolution omits detailed decoupling and higher-loop running. The low point's new-vector masses/couplings require a separate experimental analysis. The chosen high-scale $g_Y$ is illustrative, not a precision electroweak match.

If mixing is generated only at one loop, using it in a one-loop gauge potential gives a higher-order leading-log effect in the ultraviolet unmixed couplings. It is also a one-loop threshold in the effective theory with its actual renormalized mixing. Neither counting convention makes it CP′ odd.

## 8. Open obligations and reproducibility

The result removes the need to leave all messenger thresholds unspecified. It does **not** supply complete mixed two-loop physical strong-angle matching. That calculation must include finite masses, the newly matched Higgs/singlet portals, neutral gauge contributions, all necessary operator/EOM and topological matching, and any chosen quality insertions. A tree-quality certificate and a vanishing one-loop result cannot be added to an uncomputed quantity and called a total bound.

The low point also needs running and a common-scale flavor refit, experimental gauge/flavor/EDM constraints, a decay or cosmological treatment for $E$, the CP domain-wall history, and a complete neutrino sector. Scalar magnitudes are adjusted renormalized parameters, not predictions.

Run **python verify_uv_loops.py** with NumPy, SymPy, and mpmath. It writes uv_loop_results.json. Checks include the exact characteristic polynomial and expansion, 128 phase/CP covariance tests, 128 arbitrary-mass charged-coupling checks, a 70-digit Higgs derivative comparison against the full matrix, finite-adjustment scalar Hessians, abelian charge sums, and specified kinetic-mixing thresholds. Source metadata is in sources.json; cached papers are working copies, not publication artifacts.

## Primary sources

1. P. Asadi, S. Homiller, Q. Lu, M. Reece, *Chiral Nelson–Barr Models: Quality and Cosmology*, Phys. Rev. D 107 (2023) 115012. https://arxiv.org/abs/2212.03882v3 . Prior chiral gauge protection, spectator cancellation, quality and cosmological obligations.
2. G. H. S. Alves, C. C. Nishi, *Effective description of Nelson–Barr models and the theta parameter*, JHEP 09 (2025) 162, Sections V–VII and the CP4 example. https://arxiv.org/abs/2506.03257v2 . One-loop EFT matching and an existing nonconventional-CP one-loop zero. The primary earlier CP4 construction is Cherchiglia–Nishi, JHEP 03 (2019) 040, cited there; our comparison relies on the explicitly read analysis in this source.
3. T. Banno, J. Hisano, T. Kitahara, N. Osamura, *Closer look at the matching condition for radiative QCD theta parameter*, JHEP 02 (2024) 195, Sections 3–4. https://arxiv.org/abs/2311.07817v2 . Direct topological matching need not equal a mass-phase approximation.
4. S. P. Martin, *Two-loop effective potential for a general renormalizable theory and softly broken supersymmetry*, Phys. Rev. D 65 (2002) 116003, Section 3, equations (3.1)–(3.4). https://arxiv.org/abs/hep-ph/0111209v2 . One-loop scalar, fermion, and vector potential conventions.
5. R. M. Fonseca, M. Malinský, F. Staub, *Renormalization group equations and matching in a general quantum field theory with kinetic mixing*, Phys. Lett. B 726 (2013) 882–886, equations (1)–(5), (10)–(13). https://arxiv.org/abs/1308.1674v2 . Matrix abelian couplings and normalization.
