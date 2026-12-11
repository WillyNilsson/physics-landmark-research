# PC-2: a realistic aligned Nelson–Barr benchmark and its remaining gap

## Result and status

The minimum-mixing alignment from round 002 can reproduce **all six running quark Yukawa eigenvalues and all four CKM parameters at one common scale**. Its aligned renormalizable boundary theory also has an exact generalized CP symmetry in the down-quark, scalar, and gauge sector considered by itself. That sector symmetry is stronger than cancellation of one scalar leading logarithm. The real up-quark Yukawa matrix breaks it and supplies weak CP violation. The separately admitted CP-breaking higher-dimensional quality operators are outside this symmetry statement.

A concrete application of the **existing Murai–Nakayama approximate-discrete-symmetry mechanism** gives a useful numerical window. For a physical vectorlike-quark mass of 3 TeV, a real symmetry-breaking spurion of size `epsilon = 1e-4`, and the stated coefficient assumptions at a cutoff of `2.4e18 GeV`, the exact block-determinant bound from the leading dimension-five mass operators is

\[
 |\delta\bar\theta|_{\text{specified dim-5 operators}}
 \leq 4.93006\times10^{-11}.
\]

**This number is not a bound on the total physical angle. The complete finite thresholds containing both up-quark interactions and the heavy scalar sector have not been computed here.** The spurion symmetry has also not been given a complete anomaly-free gauged or renormalizable ultraviolet realization. The numerical window is consequently a conditional EFT consistency result, not a fully solved Physics Commons landmark or a new established strong-CP mechanism.

The main exact results developed here are a six-contraction certificate for protected flavor reflection, two delayed-alignment examples, a real-matrix CKM reconstruction, an exact upper-block quality bound with its inverse-Yukawa enhancement, and a discrete-spurion coefficient count. Their ingredients overlap established flavor-invariant and Nelson–Barr work; priority has not been established.

## 1. What is inherited from the literature

The triangular Nelson–Barr mass matrix and its matching to light quarks are established constructions. Alves and Nishi give complete one-loop effective matching, including scalar-generated dimension-five terms [1]. Valenti and Vecchi identify the leading analytic mediator invariant and estimate decoupling corrections; their decoupling coefficient is not a completed two-loop calculation [2]. The approximate discrete selection rule used below is due to Murai and Nakayama [3]; Takahashi's later application writes its spurion explicitly and notes the allowed dimension-six gluonic quality operator [4]. CP4 provides a distinct, existing two-vectorlike-quark route to one-loop protection [5].

The low-energy inputs come from Antusch, Hinze, and Saad, Table 2 of arXiv:2510.01312v2, published in 2026 [6]. The table uses PDG-2024 inputs, runs them in the Standard Model, and reports the MSbar scheme. We use its **3 TeV column throughout**, rather than combining quark masses from different scales. These tabulated inputs are rounded, so the invariant computed from their rounded angles need not equal the separately tabulated median invariant exactly.

## 2. A fully specified matching benchmark

Let one vectorlike down quark have the mass matrix

\[
 \mathcal M_d=\begin{pmatrix}v_HY_0&0\\B&\widehat M\end{pmatrix},
 \qquad Y_0\in\mathbb R^{3\times3},\quad\widehat M>0.
\]

We take the CP-conserving zero branch of the bare topological angle and positive determinants of the real quark matrices. This branch choice is an assumption of the CP mechanism. The effective light matrix is

\[
 H_d=Y_0\left(I-\frac{B^\dagger B}{\widehat M^2+BB^\dagger}\right)Y_0^T,
 \qquad H_u=Y_uY_u^T.
\]

This expression is exact in `B/Mhat` and is the leading term in the light-to-heavy mass hierarchy. The benchmark fixes the following common-scale physical inputs [6]:

| Parameter at 3 TeV | Value used |
|---|---:|
| `y_u`, `y_c`, `y_t` | `5.84e-6`, `2.95e-3`, `0.8242` |
| `y_d`, `y_s`, `y_b` | `1.28e-5`, `2.54e-4`, `0.01321` |
| `theta_12`, `theta_23`, `theta_13`, `delta` in radians | `0.22705`, `0.04307`, `0.00380`, `1.139` |

The reconstructed real down Yukawa matrix and complex mixing are

\[
 Y_0=\operatorname{diag}
 (7.4620907196\!\times\!10^{-5},\ 3.4900761335\!\times\!10^{-4},\ 0.01321),
\]

\[
 B=5.6198656604\,\widehat M(1,-i,0),\qquad
 \widehat M=374.51525769\ {\rm GeV}.
\]

Thus `sqrt(Mhat^2+|B|^2)=3000 GeV`. The real up-sector matrix is

\[
H_u=\begin{pmatrix}
2.9637480345\!\times\!10^{-7}&-1.7123690787\!\times\!10^{-5}&3.7566252018\!\times\!10^{-4}\\
-1.7123690787\!\times\!10^{-5}&1.2775308469\!\times\!10^{-3}&-2.9331907527\!\times\!10^{-2}\\
3.7566252018\!\times\!10^{-4}&-2.9331907527\!\times\!10^{-2}&0.67803651531
\end{pmatrix}.
\]

A concrete real Yukawa matrix is `Y_u=O diag(y_u,y_c,y_t)`, where the orthogonal matrix `O` is in `window_results.json` and has determinant +1. It is not necessary to choose an unspecified complex up-sector matrix.

The construction writes

\[
 V=O^TU_{12},\quad
 U_{12}=\begin{pmatrix}c&i s&0\\i s&c&0\\0&0&1\end{pmatrix},
 \quad\vartheta=0.20488155895.
\]

Starting from the target CKM matrix, its third-column moduli fix the third row of `O`. The remaining real plane rotation and `vartheta` are determined using the first-row modulus and the Jarlskog invariant; the branch reproducing the remaining moduli is selected. This is a constructive fit at the supplied point, not a claim that this particular decomposition covers every possible unitary matrix.

With `H_d=U_12 diag(y_d^2,y_s^2,y_b^2) U_12^dagger`, put

\[
 q=\frac{|(H_d)_{12}|}{\sqrt{(H_d)_{11}(H_d)_{22}}},\quad
 r^2=\frac q{1-q},\quad \tau=\frac q{1+q}.
\]

Then `Y_0,ii=sqrt(H_d,ii/(1-tau))` for the first two entries and `Y_0,33=y_b`. This proves the matching relation directly.

The effective reconstruction reproduces every target CKM modulus to `1.39e-16` and gives

\[
 J=3.2560766577\times10^{-5}.
\]

An independent singular-value decomposition of the **full 4 by 4 mass matrix**, using `v_H=174 GeV` as a normalization for the hierarchy check, gives maximum CKM-modulus displacement `1.02e-10`, maximum light-mass relative displacement `8.84e-11`, and unitarity-defect norm `2.11e-10`. These are approximations to the full fit, explicitly distinguished from the machine-precision effective fit. They are much smaller than the input precision. A collider/flavor likelihood and a complete threshold refit are not supplied.

## 3. What symmetry actually protects

Write `S=(S_1+i S_2)/sqrt(2)` and take the scalar Yukawa matrices proportional to

\[
 F_1=\epsilon(1,0,0),\qquad F_2=-i\epsilon(0,1,0),
 \qquad\langle S_1\rangle=\langle S_2\rangle=u.
\]

An additional unitary reflection acts as

\[
 S_2\longmapsto-S_2,\qquad
 Q_L\longmapsto P Q_L,\quad d_R\longmapsto P d_R,
 \quad u_R\longmapsto P u_R,
 \qquad P=\operatorname{diag}(1,-1,1),
\]

and leaves the vectorlike quark unchanged. The `u_R` transformation is included even when its Yukawa interaction is omitted: together with the up component of `Q_L`, this makes the colored reflection vectorlike and avoids an anomalous QCD-angle shift. If electroweak spectator interactions are retained, also reflect the second lepton doublet and its charged singlet in a basis with real diagonal charged-lepton Yukawas. The four sign-flipped weak doublets, counting quark colors, then have even electroweak instanton parity. No claim about a quantum-gravity completion of this reflection is needed or made.

Combining the reflection with ordinary CP gives `CP'`. Both scalar vevs are invariant under `CP'`. The diagonal `Y_0`, both scalar Yukawas, the real vectorlike mass, and any scalar potential even in each real component respect this transformation. For `P_4=diag(1,-1,1,1)`, the checker verifies exactly

\[
 P_4\mathcal M_d^*P_4=\mathcal M_d,
 \qquad P_4(Y^{S_i})^*P_4=Y^{S_i}.
\]

Consequently, diagrams involving only the **aligned renormalizable boundary theory** of this down/scalar sector and the indicated CP-conserving gauge and spectator interactions cannot generate a strong phase, at any perturbative loop order in that restricted sector. This includes the familiar scalar-only one-loop contribution and the scalar/gluon two-loop heavy-mass topology discussed by Dine and Draper [7]. The CP-breaking dimension-five quality operators admitted in Sections 4–5 are outside this protection statement. Nor does it make the complete model CP conserving: the real up Yukawa matrix fails to respect `P`, and the weak invariant above is nonzero.

The explicit breaking is transmitted through up-quark interactions. A small polynomial contraction relevant to the alignment is

\[
 A=Y_0^TY_0,\qquad C=Y_0^TH_uY_0,
 \qquad C_{12}=-4.4595681225\times10^{-13}.
\]

This small number is useful but must not be substituted for an unperformed matching calculation. Flavor functions with inverse Yukawas or mass-dependent logarithms need separate treatment. The next section does that explicitly for the most dangerous local upper-block mass operator.

## 4. The quality operator missed by a heavy-mass-only estimate

In the plain CP times Z2 theory, the dimension-five operator

\[
 \frac{S_1 k_1+iS_2 k_2}{\Lambda}\,\overline Q_L H D_R
\]

is allowed. Here the real flavor vectors `k_1,k_2` are independent. It fills the zero upper-right block with

\[
 E=\frac{v_Hu}{\Lambda}(k_1+i k_2).
\]

The exact determinant is

\[
 \det\mathcal M_d=\det(v_HY_0)
 \left[\widehat M+\delta M-B(v_HY_0)^{-1}E\right].
\]

For `||k_1||,||k_2||<=1`, `B=r Mhat(1,-i,0)`, and `u=r Mhat/g`, the imaginary Schur correction obeys

\[
 \frac{|\operatorname{Im}[B(v_HY_0)^{-1}E]|}{\widehat M}
 \leq\frac{r^2\widehat M}{g\Lambda}
 \left(\frac1{y_{01}}+\frac1{y_{02}}\right).
\tag{1}
\]

The vector-norm bound is attained for the imaginary part by choosing the two vectors along their respective contributing axes. It is not a lower bound on the actual angle. It is a worst-case coefficient sensitivity. At the tiny coupling used below, the plain-Z2 bound would be `8.02e-7`, so the dimension-five heavy-mass operator alone would give a misleading assessment. Making `g` smaller increases the scalar vev needed for fixed CKM mixing and worsens (1).

Hermitian, positive kinetic corrections have a real positive canonical-normalization determinant; they do not supply a separate mass-determinant phase. Derivative operators related by equations of motion must be counted through their resulting local mass operators. This observation does not remove a threshold from genuinely additional ultraviolet fields.

## 5. A prior-art spurion completion and a numerical window

We apply the existing approximate-discrete construction [3,4], with `n=k=1`. The relevant exact NB parity makes `S,D_L,D_R` odd and the SM fields even. The additional approximate Z4 charges are

| Field/spurion | S | D_L | D_R | Q_L | d_R | u_R | H | X |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Charge mod 4 | 2 | 2 | 1 | 1 | 1 | 1 | 0 | 1 |

We assign the real spurion value `X/Lambda=epsilon`. Mass and lower-block mixing require one spurion, whereas the upper-block operator requires two. In particular,

\[
 \widehat M=\epsilon M_0,\qquad
 F_i=\epsilon f_i,\qquad E\propto\epsilon^2,
 \qquad\delta M_{S^2}\propto\epsilon.
\]

The last relation is essential: `S^2` is neutral, so this construction does not eliminate the heavy-mass quality term. We retain it. We also retain the gluonic and light-Yukawa dimension-six operators below.

There are **two** independent lowest-degree upper-block spurions, `X^2` and `X*^2`. For coefficient bounds per monomial, counting only one loses a factor of two. At a real spurion value, the absolute monomial sums are

\[
 s_1=\sum_{p-q=1\ {\rm mod}\ 4}\epsilon^{p+q}
 =\frac{\epsilon}{(1-\epsilon^2)^2},
\]

\[
 s_2=\sum_{p-q=2\ {\rm mod}\ 4}\epsilon^{p+q}
 =\frac{2\epsilon^2}{(1-\epsilon^2)(1-\epsilon^4)}.
\tag{2}
\]

These sums cover the nonnegative powers of `X/Lambda` and its conjugate in this coefficient class. They do not sum an unspecified new particle spectrum.

Choose

\[
 \epsilon=10^{-4},\quad\Lambda=2.4\times10^{18}\ {\rm GeV},\quad
 u=2.1047254360\times10^7\ {\rm GeV}.
\]

A simple scalar benchmark is a positive, separable potential `sum_i lambda_i(S_i^2-u^2)^2/4`, with the Higgs-dependent quadratic terms adjusted for the specified vacuum. With `lambda_i=0.1`, the singlet masses are `9.41262e6 GeV`. Take the portal-matrix norm at most `1e-10`. Small portal values can be compared with the much smaller parametric quark-loop scale `epsilon^2 y_02^2/(16 pi^2)`; the exact beta coefficient is not being calculated here. No supersymmetric particles or soft-breaking parameters occur in this benchmark.

The coefficient convention is explicit: every real-scalar-basis dimension-five mass monomial has absolute coefficient at most one; every upper-block flavor vector per spurion monomial has Euclidean norm at most one. These are EFT assumptions, not measured facts. In that convention let

\[
 \eta_M=\frac{s_1u^2}{\widehat M\Lambda},\qquad
 \eta_E=\frac{s_2 r u}{\Lambda}
 \left(\frac1{y_{01}}+\frac1{y_{02}}\right).
\]

The real scalar-mass operators `S_1^2 Dbar_L D_R`, `S_2^2 Dbar_L D_R`, and `H^dagger H Dbar_L D_R` shift the denominator. The CP-odd mass term is `i S_1 S_2 Dbar_L D_R`. A triangle bound on the exact Schur complement gives

\[
 |\arg\det\mathcal M_d|
 \leq\arctan\left[
 \frac{\eta_M+\eta_E}{1-2\eta_M-\eta_E-s_1v_H^2/(\widehat M\Lambda)}
 \right].
\tag{3}
\]

All terms in the denominator are positive bounds on possible negative real shifts. Their sum is much smaller than one here.

| Contribution | Result | Meaning |
|---|---:|---|
| `i S_1 S_2 Dbar_L D_R` | `4.92845e-11` | Conditional coefficient bound |
| All counted upper-block spurion monomials | `1.60336e-14` | Conditional coefficient bound |
| Exact combined dimension-five phase (3) | `4.93006e-11` | Includes possible real denominator shifts |
| Generic CP-odd dimension-six light-quark Yukawa corrections | `1.45e-17` | Unit operator-norm coefficient bound; both up and down sectors |
| `Im(S^2) (alpha_s/8 pi) G Gtilde / Lambda^2` | `7.69e-23` | Coefficient-one scale in the stated convention |

**The combined value in this table is a local-operator bound, not a total-angle prediction. Mixed heavy-scalar/up-quark finite thresholds and the complete UV implementation remain uncomputed.** An independent 2,000-sample coefficient check agrees with the exact Schur formula and stays within (3); sampling corroborates the algebra but is not its proof.

For the light-Yukawa row, the first-order trace bound is

\[
 (u/\Lambda)^2\left[\sum_i1/y_{0i}+\sum_i1/y_{ui}\right],
\]

when each CP-odd matrix coefficient has operator norm at most one. Its expansion parameter is below `1e-17`, so quadratic corrections are negligible on the quoted scale. The displayed gluonic operator is allowed because `S^2` is neutral; its presence was explicitly emphasized in [4]. Higher powers of `S/Lambda` are negligible for bounded coefficients at the supplied vev. This does not justify a bound on arbitrary ultraviolet thresholds that violate the assumed spurion rule.

### A useful quality tradeoff

At small `epsilon`, the two dominant coefficient bounds have opposite behavior:

\[
 \eta_M+\eta_E\simeq\frac{A_q}{\epsilon}+B_q\epsilon,
 \quad A_q=\frac{r^2\widehat M}{\Lambda},\quad
 B_q=2A_q\left(1/y_{01}+1/y_{02}\right).
\]

Their minimum alone is at `epsilon=[2(1/y_01+1/y_02)]^(-1/2)`, approximately `0.00554`, with quality contribution approximately `1.78e-12`. This does **not** optimize the full model: scalar radiative corrections, running, and unknown finite thresholds must also be considered. It explains why shrinking every mediator coupling is not uniformly beneficial.

## 6. Radiative information that is actually available

For the aligned down-sector boundary, the restricted-sector CP proof eliminates scalar/down-only contributions rather than merely estimating them. For comparison, applying the norm bound to the known scalar leading logarithm [1] while discarding alignment gives

\[
 |\theta_{\rm LL}|\leq
 \frac{\epsilon^2\|\Gamma\|}{8\pi^2\lambda_s}
 \log(m_S/M_{\rm VLQ})=1.02\times10^{-18}.
\]

This formula bounds that leading logarithm only. Finite matching terms are not folded into it.

For the leading mediator invariant [2], use

\[
 w=B^\dagger/M_{\rm VLQ},\qquad Y=Y_0w,\qquad
 H_d=Y_0Y_0^T-YY^\dagger.
\]

The commutator with `YY^dagger` drops out between `Y^dagger` and `Y`. Our independently evaluated invariant is

\[
 I_3=\operatorname{Im}\{Y^\dagger[H_d,H_u]Y\}
 =5.1029280530\times10^{-20}.
\]

Thus its contribution in the convention of [2, Eq. (26)] is

\[
 \theta_{\rm analytic}=c_{\rm analytic}\,1.29587\times10^{-26}.
\]

The coefficient `c_analytic` has not been determined here. This is an evaluated invariant, not a complete three-loop calculation. For comparison, applying the broad scaling estimates of [2] with the same `r` gives approximately `1.89e-16` for analytic terms and `5.18e-13` for the two-loop decoupling estimate after a conservative logarithm-cubed factor. The latter is an order estimate, not a rigorous inequality; it is retained because a very small analytic invariant does not by itself control nonanalytic mass functions.

The input fit is a boundary construction at 3 TeV. Transporting all full-theory couplings to the scalar scale, performing threshold matching, and fitting back down remains necessary. The tiny singlet Yukawas and small heavy-light Higgs coupling make the construction promising, but they do not replace that calculation.

## 7. A finite obstruction to making the protection exact

There is a useful exact statement in the one-vectorlike-quark, three-generation class. It identifies why suppressing a few contractions can work whereas protecting every relevant flavor insertion can remove the weak phase itself.

**Proposition.** Let `m` be a real invertible 3 by 3 matrix, `H_u` real symmetric, and `B=a^T+i b^T` with real vectors. Set `A=m^T m` and `C=m^T H_u m`. If

\[
 a^TXb=0\quad\text{for}\quad
 X\in\{I,A,C,A^2,C^2,AC+CA\},
\tag{4}
\]

then there is a real orthogonal involution `R` commuting with `A,C`, fixing `a`, and reversing `b`. Consequently the matched quark sector has a generalized CP symmetry and every weak CP-odd invariant vanishes.

**Proof.** If either vector is zero the conclusion is immediate. Otherwise `a^T b=0` permits a real orthonormal basis with `a` along axis 1 and `b` along axis 2. Conditions (4) give

\[
 A_{12}=C_{12}=0,\quad A_{13}A_{23}=0,\quad C_{13}C_{23}=0,
 \quad A_{13}C_{23}+C_{13}A_{23}=0.
\]

Therefore the product of linear polynomials

\[
 (xA_{13}+yC_{13})(xA_{23}+yC_{23})
\]

vanishes identically. A polynomial ring over the reals has no zero divisors, so one factor is identically zero. One of the first two axes is consequently an eigenvector of both matrices. Reflect that axis or its orthogonal complement to obtain `R a=a`, `R b=-b` and `[R,A]=[R,C]=0`.

Define `L=m R m^(-1)`. Commutation with `A` gives `L L^T=I`. Commutation with `C` gives `L H_u L^T=H_u`; the condition on `B` gives `L H_d L^T=H_d*`. This real flavor transformation implements CP on the matched matrices. In particular, the determinant of their commutator is mapped to its complex conjugate without changing its value, so its imaginary part vanishes. This proves the claim. Conversely, such an `R` forces all six contractions to vanish, so (4) is a finite certificate for this specified reflection property.

This is not a no-go theorem for arbitrary Nelson–Barr models. It does not cover multiple mediator families, CP4, supersymmetric holomorphy, axions, or mechanisms that need only small rather than exactly zero strong CP. Nor does word degree alone establish the loop order of an actual threshold.

### Two exact escapes from premature truncation

With `B=(1,i,0)`, `M=1`, the following examples have real positive up spectra and nonzero weak CP:

| Real `m`; real `H_u` | Six contractions in the order (4) | `Im det[H_u,H_d]` |
|---|---|---:|
| `m=[[1,0,1],[0,2,1],[0,0,3]]`; `H_u=diag(1,16,81)` | `(0,0,0,2,32,34)` | `-936000` |
| `m=diag(1,2,3)`; `H_u=[[2,0,1],[0,3,1],[1,1,4]]` | `(0,0,0,0,18,0)` | `-628/9` |

The second example suppresses every listed contraction except `a^T C^2 b`. It is a useful algebraic model of collective breaking. If

\[
 H_u=\begin{pmatrix}p&0&r\\0&q&s\\r&s&t\end{pmatrix},\qquad
 H_d=\begin{pmatrix}\alpha&-i\kappa&0\\i\kappa&\beta&0\\0&0&\gamma\end{pmatrix},
\]

direct evaluation gives

\[
 \operatorname{Im}\det[H_u,H_d]
 =2\kappa rs(p-q)[(\alpha-\gamma)(\beta-\gamma)-\kappa^2].
\]

The two connections through the third axis are precisely what make weak CP survive. Requiring their product to vanish closes this escape. The realistic fit in Section 2 instead uses a small but nonzero `C_12`; exact `C_12=0` is an additional phenomenological restriction, not a requirement for solving strong CP.

## 8. A calculable delayed running channel

For completeness, the checker implements a noncommutative leading-log diagnostic. With `t=log(mu/mu_0)/(16 pi^2)`, the nonuniversal one-loop SM equations are

\[
 \dot Y_d=\tfrac32(G-H_u)Y_d,\quad
 \dot Y_u=\tfrac32(H_u-G)Y_u,\qquad G=Y_dY_d^T.
\]

Their relative coefficient follows from the usual matrix beta functions [8]; flavor-independent trace and gauge terms merely add scalar multiples. In this subsystem `d(Y_d^T Y_u)/dt=0`, hence

\[
 \dot A=3A^2-3C,\quad\dot C=0.
\]

Combine this with the right-handed probe transport `dot a=Aa`, `dot b=Ab` and define `F=a^T b`. Differentiation gives

\[
 F'=2a^TAb,\qquad F''=10a^TA^2b-6a^TCb,
\]

\[
 F'''=80a^TA^3b-36a^T(AC+CA)b,
\]

\[
 F''''=a^T[880A^4-384(A^2C+CA^2)-312ACA+216C^2]b.
\]

For diagonal `A`, vectors on axes 1 and 2, and `C_12=0`, the first four values `F(0)` through `F'''(0)` vanish and

\[
 F(t)=9a^TC^2b\,t^4+O(t^5).
\]

For the second exact example the coefficient is `162`. For the realistic fit, the nonzero `C_12` instead gives the leading double-log term `-3 a^T C b t^2`, of absolute magnitude `3.48e-23` across the benchmark scalar/heavy hierarchy. Here `b=-epsilon e_2` follows the chosen CP-conjugate vacuum convention, so the signed overlap in the JSON file is negative.

These are exact statements about the specified one-loop subsystem. Direct higher-loop beta functions, additional-field terms, and finite thresholds can enter earlier than the fourth iterated logarithm. In particular `Y_d^T H_u^2 Y_d = C A^(-1) C` is another allowed symmetric structure. The calculation does not establish that the full strong angle starts at five loops.

## 9. Alternative routes and next decisive calculation

CP4 evades the one-mediator reflection proposition by using two vectorlike quarks and a nonconventional CP operation; its one-loop cancellation is prior art [5]. Supersymmetric nonrenormalization with mediation below the CP scale is another established route [9]. The symmetry-allowed UV mass deformation and finite soft-threshold obstruction from round 002 remain relevant to the previously specified supersymmetric candidate. No replacement symmetry that removes every such deformation has been constructed in this round.

The most useful next calculation for the present benchmark is a complete two-loop matching with the up Yukawa matrix retained, followed by full-theory RG transport and matching to the 3 TeV inputs. That calculation must include finite pieces, inverse-Yukawa structures where they survive, and the gluonic threshold. Separately, an explicit ultraviolet mediator construction must demonstrate the assumed spurion selection rule without introducing an unsuppressed CP-sensitive mass term. An approximate global symmetry written as a spurion is not by itself a demonstrated quantum-gravity protection mechanism.

The model also needs a cosmological history that selects one CP-breaking branch without later regenerating walls, and an experimental likelihood. Existing papers propose cosmological realizations, but none has been independently integrated with this numerical fit here. The exact algebra and the conditional quality window therefore constitute progress toward a complete candidate, while the full PC-2 claim remains open.

## Reproducibility

Run `python verify_flavor_protection.py` and `python verify_consistency_window.py` from this directory. The first uses exact symbolic algebra and 64 numerical changes of basis. The second reconstructs the common-scale flavor inputs, compares effective and full mass matrices, verifies the charge sums, and checks the exact Schur bound for 2,000 coefficient samples. Results are in `flavor_results.json` and `window_results.json`; complete command output is saved alongside them. No network access is needed to reproduce these calculations.

## Primary references

1. G. H. S. Alves and C. C. Nishi, *Effective description of Nelson-Barr models and the theta parameter*, arXiv:2506.03257v2 (2025), especially Sections VI–VII and Eq. (152): https://arxiv.org/html/2506.03257v2
2. A. Valenti and L. Vecchi, *The CKM Phase and bar-theta in Nelson-Barr Models*, JHEP 07 (2021) 203, arXiv:2105.09122v2, especially Eqs. (26)–(28), Appendix B: https://arxiv.org/pdf/2105.09122
3. K. Murai and K. Nakayama, *Revisiting the Minimal Nelson-Barr Model*, JHEP 11 (2024) 098, arXiv:2407.16202v2, Section 2.2, Table 1, Eqs. (11)–(13): https://arxiv.org/html/2407.16202v2
4. F. Takahashi, *Nelson–Barr Inflation*, arXiv:2608.00498v1 (2026), Section II, Table 1, Eqs. (2), (20), (26)–(28): https://arxiv.org/html/2608.00498v1
5. A. L. Cherchiglia and C. C. Nishi, *Solving the strong CP problem with non-conventional CP*, JHEP 03 (2019) 040, arXiv:1901.02024v2, Section IV: https://arxiv.org/abs/1901.02024
6. S. Antusch, K. Hinze, and S. Saad, *Updated Running Quark and Lepton Parameters at Various Scales*, arXiv:2510.01312v2, Phys. Rev. D 113 (2026) 095011, Table 2: https://arxiv.org/html/2510.01312v2 ; DOI https://doi.org/10.1103/fdcc-ycph
7. M. Dine and P. Draper, *Challenges for the Nelson–Barr Mechanism*, arXiv:1506.05433v2, scalar corrections and supersymmetric discussion: https://arxiv.org/html/1506.05433v2
8. A. V. Bednyakov, A. F. Pikelner, and V. N. Velizhanin, *Three-loop SM beta-functions for matrix Yukawa couplings*, arXiv:1406.7171v3, Eqs. (23)–(24); their derivative with respect to log(mu squared) accounts for the factor of two: https://arxiv.org/pdf/1406.7171
9. G. Hiller and M. Schmaltz, *Strong-Weak CP Hierarchy from Non-Renormalization Theorems*, arXiv:hep-ph/0201251: https://arxiv.org/abs/hep-ph/0201251

Research direction: Willy Nilsson. Analysis and implementation: ChatGPT. Date: 2026-12-11. No novelty or full-landmark completion is asserted.
