# An anomaly-free renormalizable embedding of the aligned tree texture

**Status:** exact tree-level construction and finite operator audit. This closes the absence of an explicit dynamical origin for the small mixing parameter at tree level. It does **not** close the quantum strong-CP problem. Its additional heavy-particle thresholds have not been computed. The round003 bound for a different effective operator basis must not be copied onto this model.

Research and derivation: ChatGPT. Direction: Willy Nilsson. 11 December 2026.

## 1. Why change the field content?

Round003 used an approximate discrete symmetry with a small real spurion. Merely naming that spurion does not specify a quantum theory. Gauging the initial charge assignment alone also fails: its new down quark contributes a nonzero color anomaly. A single continuously charged CP scalar creates another difficulty, since the two conjugate Yukawa couplings that were independently allowed by the discrete symmetry need not both survive continuous gauging.

We replace that description by two continuous gauge factors, two complex CP scalars, two heavy messenger quarks, and one exotic anomaly-canceling quark. This is a concrete implementation within the established chiral Nelson–Barr strategy. The use of chiral gauge symmetries and anomaly-canceling spectator quarks is prior art [1]; two charged CP scalars and their phenomenological obligations also appear in automatic Nelson–Barr models [2]. We do not claim those ideas as new. The checked contribution here is the explicit charge assignment, positive scalar potential, messenger matching, and continuation of our particular aligned benchmark.

## 2. Charges and all continuous anomaly sums

The gauge group is the Standard Model group times U(1)_A times U(1)_T. The Standard Model fermions have A=3(B−L), T=0, including three right-handed neutrinos. The Higgs has A=T=0. Charges in the following table are for four-component left/right fermion fields, not charge-conjugated right-handed Weyl fields.

| Field | Standard Model representation | A | T |
|---|---|---:|---:|
| D_L | (3,1,−1/3) | 2 | 1 |
| D_R | (3,1,−1/3) | 1 | 1 |
| E_L | (3,1,+1/3) | −2 | −1 |
| E_R | (3,1,+1/3) | −1 | −1 |
| F_L^a,F_R^a, a=1,2 | (3,1,−1/3) | 0 | 0 |
| X | (1,1,0) | 1 | 0 |
| χ | (1,1,0) | 4 | 2 |
| η_1,η_2 | (1,1,0) | 2 | 1 |

The exotic quark E has the opposite hypercharge to D but is also a color triplet. Its neutral-scalar mass mixing with D is therefore forbidden. Charge conjugation cannot circumvent this: the corresponding color representations do not admit a singlet mass contraction. Its absence of ordinary Higgs-mediated mixing with the Standard Model is a cosmological obligation discussed below.

The new D/E pair cancels every anomaly containing the new gauge charges. For example, with 2T(fundamental)=1,

\[
\mathcal A_{33A}=(2-1)+(-2+1)=0,
\qquad
\mathcal A_{AAA}=3(2^3-1^3)+3((-2)^3-(-1)^3)=0.
\]

The less automatic-looking mixed sums also cancel:

\[
\mathcal A_{AAT}=9-9=0,\quad
\mathcal A_{ATT}=3-3=0,\quad
\mathcal A_{YAT}=-1+1=0.
\]

The checker converts every right-handed fermion to its left-handed conjugate and evaluates all ten cubic combinations of Y,A,T, all three mixed gravitational sums, the six mixed non-Abelian sums, and SU(3)^3. All 20 sums vanish. There are 12 weak doublets, so the usual SU(2) Witten parity test also passes. This is a perturbative anomaly certificate and that SU(2) global-anomaly test, not a construction of quantum gravity or a classification of all possible global forms of the gauge group.

After X and χ acquire vevs, the transformation exp(iπT) remains and gives η,D,E odd parity while Standard Model fields and F are even. This is a residual gauge parity, rather than a separately postulated anomalous discrete symmetry. The η vevs subsequently break it.

## 3. Renormalizable interactions and a complete tree determinant identity

Take all coefficients real in the CP-symmetric Lagrangian. In the down-type sector the allowed singlet Yukawa and mass terms have the form

\[
-\mathcal L\supset
\bar Q_LY_dHd_R+
\bar D_L G(\eta) F_R+
\bar F_L H_F X^*d_R+
\bar F_LM_FF_R+
\lambda_DX\bar D_LD_R+
\lambda_EX^*\bar E_LE_R+\text{h.c.},
\]

where G is a row of real-coefficient linear combinations of η_1,η_2 and H_F is a real 2×3 matrix. The letter H_F denotes a matrix; H is the Standard Model Higgs.

The charge audit forbids renormalizable QHD_R, QHF_R, D_Ld_R, and F_LD_R terms. The sole D_LD_R scalar coupling is X; the sole F_Ld_R scalar coupling is X*. All D_LF_R scalar couplings use η rather than η*. The use of two η fields now supplies the two independent complex directions.

After electroweak breaking, order the down-type rows and columns as (d,D,F). Then

\[
\mathcal M_d=
\begin{pmatrix}
m&0&0\\
0&\lambda_DX&G\\
H_FX^*&0&M_F
\end{pmatrix}.
\]

Expanding along the D_R column and then using block triangularity proves

\[
\det\mathcal M_d=\det m\,\lambda_DX\,\det M_F.
\]

The full colored determinant includes E, giving

\[
\det\mathcal M_{\rm colored}
=\det m_u\det m\det M_F\lambda_D\lambda_E|X|^2.
\]

It is independent of every η phase, and even of the phase of X. Choose the real determinants and λ_Dλ_E with positive product and the CP-even bare-θ branch at zero. Then the tree physical angle is zero. CP symmetry alone also allows a π branch, so the branch/sign assumption is explicit. Integrating out E must retain its determinant contribution; dropping its phase would give a spurious matching conclusion.

This identity is checked symbolically with an arbitrary real 3×3 m, arbitrary 1×2 G, arbitrary 2×3 H_FX*, and arbitrary 2×2 M_F. Hermitian positive wavefunction normalizations have positive real determinants and cannot change this tree phase.

## 4. A stable CP-breaking scalar vacuum exists explicitly

Let f,w,u be positive, c=u²/w, and all λ,κ below be positive. Consider the renormalizable, gauge-invariant, CP-invariant potential

\[
\begin{split}
V={}&\lambda_X(|X|^2-f^2)^2+
\lambda_\chi(|\chi|^2-w^2)^2+
\sum_{a=1}^2\lambda_a(|\eta_a|^2-u^2)^2\\
&+\kappa_1|\eta_1^2-c\chi|^2+
\kappa_2|\eta_2^2+c\chi|^2.
\end{split}
\]

The c coefficients have mass dimension one. Each square has mass dimension four; no nonrenormalizable interaction is hidden in this formula. Every term is nonnegative, and the configuration

\[
X=f,\qquad\chi=w,\qquad\eta_1=u,\qquad\eta_2=-iu
\]

sets every square to zero. It is consequently a global minimum, not a numerically found saddle. Its ordinary CP-odd gauge invariant Im(η_1*η_2)=−u² is nonzero.

For positive coefficients, the only zero modes of the Hessian are gauge modes. One can see this without diagonalizing: zero quadratic variation requires δRe X=δRe χ=δRe η_1=δIm η_2=0 and

\[
2u\,\delta\operatorname{Im}\eta_1=c\,\delta\operatorname{Im}\chi,
\qquad
2u\,\delta\operatorname{Re}\eta_2=c\,\delta\operatorname{Im}\chi.
\]

The remaining two directions are exactly the A,T gauge orbits. The checker gives an exact rational witness with f=3,w=5,u=2: Hessian rank six, six strictly positive eigenvalues, and two gauge zero modes. This proves local stability for this potential. It does not show that the chosen hierarchical parameters are radiatively natural.

There is a useful generalized CP in the aligned down sector: ordinary CP followed by the reflection of η_2, both chiralities of F^2, and the full second Standard Model family, including u_R and the leptons/right-handed neutrino. Reflecting Q_L and d_R alone would introduce a QCD-anomalous chiral reflection. The stated full-family extension has even color and weak instanton sign exponents (six and four, respectively, including the messenger); the checker also records the even integer-normalized abelian parity sums. The chosen vacuum and full down mass matrix preserve this transformation. A generic real up-Yukawa matrix breaks it, which is why a nonzero weak CKM invariant can coexist with protection in the restricted down sector. An ordinary CP-odd scalar invariant alone would not have established physical CP violation in the presence of that extra reflection; the full quark mixing calculation does establish it here. These parity checks do not claim a classification of every possible gravitational/global CP anomaly.

## 5. Canonical matching reproduces the previous flavor benchmark

Set M_F=M_*I_2, H_F=(e_1^T,e_2^T)^T, and G=(−η_1,−η_2). Tree elimination gives

\[
B_{\rm eff}=-GM_F^{-1}H_FX^*
=\epsilon(u,-iu,0),\qquad\epsilon=f/M_*.
\]

There are wavefunction factors already at the first derivative order:

\[
K_{D_L}=1+2u^2/M_*^2,\qquad
K_{d_R}=\operatorname{diag}(1+\epsilon^2,1+\epsilon^2,1).
\]

Keeping these factors matters when stating an exact match. For target b=r Mhat, define

\[
u_0=\frac{b\sqrt{1+\epsilon^2}}\epsilon,
\qquad
u=\frac{u_0}{\sqrt{1-2u_0^2/M_*^2}},
\qquad
\lambda_D=\frac{\widehat M\sqrt{K_{D_L}}}{f}.
\]

Choose the ultraviolet bare down Yukawa to be the previous Y_0 times sqrt(K_dR). The canonically normalized tree mass matrix is then the previous aligned 4×4 matrix, up to higher derivative effects. The construction requires M_*>sqrt(2)u_0.

An explicit point uses M_*=w=10^10 GeV, f=10^6 GeV and ε=10^−4. The resulting values are u=2.10473477022817×10^7 GeV and λ_D=3.74516916754724×10^−4. A 90-decimal calculation diagonalizes the **full 6×6 mass matrix**, without integrating out the messengers, and compares it with the prior 4×4 matrix. The maximum relative light-mass difference is 2.48×10^−25 and the maximum CKM-modulus difference is 2.85×10^−25. Its weak Jarlskog invariant is 3.2560774×10^−5. The ordinary heavy quark remains approximately 3 TeV; the two messenger masses are approximately 10^10 GeV. These comparisons validate the stated tree matching, not the experimental fit of all new states.

## 6. The audit also exposes new obligations

**Kinetic mixing is regenerated.** With the stated field content, the off-diagonal one-loop abelian beta traces b_YA=12, b_YT=−8/3, and b_AT=16 are nonzero. Even though the Higgs has zero A,T charge, setting every kinetic mixing coefficient to zero is not a symmetry argument. Gauge-mediated Higgs–η portals and their threshold corrections must be computed or bounded with an explicit choice of gauge couplings.

**Quality operators are a different problem from the renormalizable texture.** The finite enumeration finds no dimension-five correction to D_LD_R and no upper QHD_R operator through dimension six. It does allow dimension-six terms Xη_a*η_b bar D_LD_R/Λ², and dimension-seven upper terms X²η_a* bar Q_LHD_R/Λ³. Terms with χ enter at higher canonical dimension. Since χ can have a large vev, that dimension counting alone is insufficient to bound the complete effective series. A dimension-five X bar Q_LHF_R/Λ term is also allowed. Its real vev gives a real tree correction, but it changes the matching problem and must be retained in a general quality audit. We have **not** transferred the round003 coefficient convention or numerical θ bound to this enlarged operator basis.

**The new heavy spectrum has not had a threshold analysis.** The two messengers have order-one η and X Yukawa couplings. Their scalar, gauge, and mixed up-Yukawa thresholds are distinct from the scalar/VLQ suborder calculated in the parallel round004 note. The sum-of-squares scalar potential and chosen alignment are boundary data; their radiative stability is not implied by the tree Hessian. The scalar and Higgs hierarchy problems also remain.

**Cosmology and experimental viability remain open.** E has no ordinary renormalizable decay to Standard Model quarks with the listed fields. A viable abundance/decay or reheating history is required. Spontaneous CP breaking requires a domain-wall analysis, and gauge-boson, flavor and electric-dipole constraints require a common parameter analysis. A full nonzero neutrino and baryogenesis sector has not been supplied.

The resulting statement is therefore precise: this particular flavor texture has an explicit, continuously anomaly-free, renormalizable tree embedding with a stable scalar vacuum and a small mixing parameter supplied by a scalar vev ratio. The value of that ratio is chosen in the potential, not predicted. Whether the embedding is a successful physical strong-CP solution depends on the listed quantum and phenomenological calculations.

## Primary sources and reproducibility

[1] P. Asadi, S. Homiller, Q. Lu, M. Reece, *Chiral Nelson–Barr Models: Quality and Cosmology*, Phys. Rev. D 107 (2023) 115012, https://arxiv.org/abs/2212.03882v3 and https://doi.org/10.1103/PhysRevD.107.115012 . Continuous chiral protection, spectator anomaly cancellation, higher-dimensional operators and cosmological obligations are prior work.

[2] C. Murgui, S. Patrone, *Leptogenesis in automatic Nelson–Barr models*, JHEP 09 (2025) 113, https://arxiv.org/abs/2506.18963v2 . Prior automatic gauge protection, multiple charged scalars, quality and cosmological analysis.

[3] G. H. S. Alves, C. C. Nishi, *Effective description of Nelson–Barr models and the theta parameter*, JHEP 09 (2025) 162, https://arxiv.org/html/2506.03257v2 . Threshold matching explains why tree determinant checks do not suffice for the physical angle.

Run `python verify_gauged_embedding.py`. The script performs the exact anomaly sums, allowed-operator enumeration, scalar Hessian witness, arbitrary-block determinant identity and 90-decimal numerical matching. It writes `embedding_results.json`. It is not a Lean formalization or a loop-amplitude calculation.
