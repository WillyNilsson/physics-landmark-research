# PC-2 round 004: an explicit mixed scalar/up threshold cancellation

## Result and limit

We have calculated a previously uncomputed candidate in our benchmark: the two-loop down-Yukawa vertex with a heavy singlet scalar, its Higgs portal cubic, and an up-Yukawa pair. Its candidate phase contains an inverse down Yukawa and is **not** eliminated by the small polynomial invariant from round 003. Nevertheless, the three irreducible vertex graphs factorize into the product of two one-loop corrections. Their contribution to the logarithm of the down determinant cancels against the required one-loop cross term.

The cancellation holds in the **leading unbroken-electroweak matching**, for arbitrary positive heavy-scalar/vectorlike-quark mass ratio, with arbitrary scalar mixing inside the propagator. It holds before taking an imaginary part. It is not a numerical estimate and does not assume that its nonzero candidate invariant is small. A symbolic and numerical checker, including an explicit enumeration of Higgs contractions, accompanies the derivation.

**This is not a total-angle calculation or a solved strong-CP landmark.** Electroweak-suppressed two-loop operators and thresholds, complete three-loop terms, renormalization of the quality operators, and thresholds from a new UV completion remain uncomputed. The result applies to the renormalizable low-energy Nelson--Barr scalar/VLQ theory specified below. It does not cover the additional scalar, gauge, or fermion fields in the separate gauged tree embedding being investigated in this round.

The detailed calculation, including relative signs, UV/IR separation, and counterterms, is in [TWO_LOOP_PORTAL_DERIVATION.md](TWO_LOOP_PORTAL_DERIVATION.md). Two other agents independently checked the graph routing and SU(2) weights; the dedicated reviewer also checked relative signs, kernel factorization, and subtraction scope. Their scope refinements have been incorporated. This is an internal cross-check, not external peer review or a priority claim.

## 1. Theory and expansion

Work above electroweak breaking, in the basis in which the right-handed vectorlike mass mixing has been removed:

\[
 -\mathcal L_Y=\bar Q_LY_dHd_R+\bar Q_LY_BHB_R
 +\bar Q_LY_u\widetilde H u_R
 +\bar B_LMB_R+\bar B_LF_i s_i d_R
 +\bar B_LG_i s_iB_R+\text{h.c.},
\]

\[
 V\supset\frac12s_i(M_s^2)_{ij}s_j+\gamma'_i s_iH^\dagger H.
\]

There is one down-type singlet vectorlike quark, `M>0`, and real, color-singlet scalars. The calculation keeps `M` and the scalar masses exactly, expands to leading order in light masses and external momenta, and isolates one `F_i gamma'_j` insertion and one nontraced `H_u=Y_uY_u†` insertion. The mixed threshold then has the only possible open-chain flavor structure

\[
 \delta Y_d\ \propto\ H_uY_BM F_i\gamma'_j.
\]

The scalar propagator carries `i,j`. The corresponding phase candidate is

\[
 \mathcal J_i=M\operatorname{Im}
 \operatorname{Tr}(Y_d^{-1}H_uY_BF_i).
\tag{1}
\]

The choice of this operator is anchored in the complete one-loop scalar matching of Alves and Nishi [1]. Their tree coefficient is `C_BdHH=(M_s^-2 gamma')_i F_i`; it affects the Yukawa matching and theta running. Their paper does not supply the two-loop cancellation derived here.

In our aligned boundary model, the down, scalar, and gauge sector has a CP transformation that leaves its vacuum invariant; the real up Yukawa breaks it. This is the restricted, renormalizable-sector symmetry established in round 003. Higher-dimensional quality operators and extra UV fields are outside that symmetry statement.

## 2. Why the candidate cannot be dismissed by flavor power counting

The round-003 common-scale benchmark uses

\[
Y_0=\mathrm{diag}(7.4620907196\times10^{-5},\,
3.4900761335\times10^{-4},\,0.01321),
\]

`M=3 TeV`, `epsilon=1e-4`, and `B=r Mhat(1,-i,0)`, with `r=5.6198656604`. Let

\[
 w=B^\dagger/M,\qquad K=\sqrt{I-ww^\dagger},\qquad
 Y_d=Y_0K,\quad Y_B=Y_0w,
\]

\[
 F_1=\epsilon(1,0,0)K,\qquad
 F_2=-i\epsilon(0,1,0)K.
\]

The checker uses the full real `H_u` reconstructed in round 003 from the six Yukawa eigenvalues and four CKM inputs at 3 TeV [2]. It obtains

| Flavor contraction | Scalar 1 | Scalar 2 |
|---|---:|---:|
| `M Im(F_i Y_d^-1 Y_B)` | 0 | 0 |
| `M Im(F_i Y_d^-1 H_u Y_B)` | `-1.6856492e-5 GeV` | `7.7058127e-7 GeV` |

Thus (1) is nonzero. Its sum for equal cubic weights is `-1.6085911e-5 GeV`. These numbers are **flavor factors, not angle estimates**. Their purpose is to show that the cancellation below is doing substantive work. Replacing (1) by the much smaller polynomial `Y_0^T H_uY_0` contraction would be unjustified.

## 3. Complete contraction enumeration for this vertex suborder

The open fermion chain is forced to be

\[
 Q\to u\to Q\to B_R\xrightarrow{M}B_L\to d.
\]

Collapse the scalar propagator and cubic temporarily into the dimension-five vertex `bar B_L d_R H†H`. The external Higgs can be at the up-conjugate vertex, the heavy-down Yukawa vertex, or the dimension-five vertex. For each placement there are two Higgs contractions. The checker enumerates all six; exactly three graphs are one-particle irreducible. Their SU(2) weights are `-1,+1,-1`. The other three are external-field or tadpole configurations.

After a loop-momentum relabeling, the weighted sum of the three genuine Euclidean vertex integrals is

\[
 -I_A+I_B-I_C
 =\int_p\frac{1}{p^2(p^2+M^2)}
 \int_k\frac{-k\cdot(k-p)+k\cdot p-p^2}
 {(k^2)^2(p-k)^2}
 =-T I_0,
\tag{2}
\]

\[
 T=\int_k\frac1{(k^2)^2},\qquad
 I_0=\int_p\frac1{p^2(p^2+M^2)}.
\]

In the full scalar theory, insert `[(p² I+M_s²)^(-1)]_ij` in the outer integral. It is the same kernel in every graph, so (2) is unchanged. For one scalar of mass `m_s`, the finite outer integral is

\[
 I_0^{\rm full}=\frac1{16\pi^2}
 \frac{\log(m_s^2/M^2)}{m_s^2-M^2},
\tag{3}
\]

with continuous equal-mass limit `1/(16 pi² M²)`. At the benchmark scalar mass `9.4126183e6 GeV`, its coefficient after removing `1/(16 pi²)` is `1.81748e-13 GeV^-2` (the JSON output gives the unrounded value).

Equation (2) is an integrand identity: its numerator is exactly `-(p-k)²`. It is preferable to a naive statement that the three graphs sum to zero. The inner `T` is a scaleless integral in ordinary dimensional regularization, but has separate UV and IR pole origins. Dropping it prematurely would hide the subtraction mechanism.

## 4. Determinant and counterterm cancellation

With consistent relative Feynman-rule and Wick-rotation signs, (2) implies

\[
 \delta Y_{\rm up}=T H_uY_d,\qquad
 \delta Y_s=I_0^{\rm full}Y_BMF_i\gamma'_j,\qquad
 \delta Y_{\rm up,s}=T H_u\delta Y_s.
\tag{4}
\]

The first symbol means the up-induced vertex correction **to the down Yukawa**. The mixed coefficient in `log det Y_d` is consequently

\[
 \operatorname{Tr}\left[
 Y_d^{-1}\delta Y_{\rm up,s}
 -Y_d^{-1}\delta Y_{\rm up}Y_d^{-1}\delta Y_s
 \right]=0.
\tag{5}
\]

No commutation assumption is required. The matrix checker deliberately uses noncommuting complex matrices with a nonzero imaginary individual term; (5) still vanishes exactly.

The full scalar outer integral in (3) is UV and IR finite. Write the inner integral as `T_UV+T_IR`, keeping the pole origins distinct. The up-vertex counterterm for `Y_B`, inserted in the scalar one-loop graph, subtracts `T_UV H_u delta Y_s`. The ordinary up-vertex counterterm for `Y_d` subtracts `T_UV H_uY_d`. Equation (5) therefore remains true with `T_IR` replacing `T`. There is no new overall UV pole in this full-theory monomial.

The residual `T_IR I_0` is an IR-sensitive Green-function contribution, **not a hard Wilson coefficient**. In matching below the scalar and vectorlike thresholds, the same term is the ordinary EFT up-vertex graph with the matched `delta Y_s` inserted; full-theory-minus-EFT matching removes it. This and (5) are two descriptions of the same factorization. The **identical d-dimensional `I_0(d)` must be retained on every side**, including its `O(epsilon)` terms multiplying poles. Formula (3) is only its finite four-dimensional limit, suitable for reporting the kernel after the cancellation. The exact integrand identity avoids a mismatched evanescent remainder.

Remaining external-field factors have positive Hermitian determinants and do not introduce a phase. However, a graph reducible through a heavy line cannot simply be dropped from light-field matching. Its induced heavy-light mass mixing must be included in the full block determinant. The common left action on `Y_d,Y_B`, including the determinant cross terms, is what controls its mixed up contribution.

The reduction uses no gamma-five trace, only a two-gamma chain, and is exact in `d` dimensions. As an independent cross-check, the massless bubbles satisfy

\[
 p^2B_{21}=-(1-2\varepsilon)B_{11},\qquad d=4-2\varepsilon.
\]

The three inner integrals then have coefficients `1-epsilon`, `epsilon`, and `-(1-2 epsilon)` multiplying the common outer master. Their SU(2)-weighted sum is zero for arbitrary `epsilon`, rather than merely at `epsilon=0`. There is no discarded evanescent remainder in this reduction.

## 5. Relation to other two-loop terms and to running

The result closes the nontraced-up portal vertex class, including its finite scalar-mass dependence. The adjacent classes provide the following consistency checks; this table is not a substitute for a complete operator-matching calculation.

| Class at two Yukawa/mass loops and leading electroweak order | Reason it does not supply the missing CP-breaking phase in the aligned theory |
|---|---|
| One scalar Yukawa, one portal cubic, nontraced `H_u` on the open chain | Explicit equations (2)--(5) |
| Up pair in a closed loop | Carries the real trace `Tr(H_u)`, so does not break the restricted down/scalar CP symmetry |
| Two scalar Yukawas, one ordinary down Yukawa, and an up pair, without a portal | The single down Yukawa is the unique bridge between the `Q,u` and right-singlet/scalar parts. The reducible correction, including any heavy-light mass mixing, must be retained in the full block determinant; its common left up action then factors |
| Scalar mass-mixing/tadpole corrections combined with ordinary up renormalization | The up correction multiplies the entire top Yukawa row, including `Y_d` and `Y_B`, by the same real/Hermitian left factor. The full block determinant and its cross terms preserve the phase |
| Scalar and gauge contributions without a nontraced up insertion | Forbidden by the restricted CP symmetry of the aligned renormalizable sector |
| A direct, hard local `G Gtilde` term with a nontraced up pair and this scalar interaction | A closed flavor contraction needs an additional down-Yukawa bridge in the stated field content. This counting is a scope check; direct topological matching has not been calculated here. The open inverse-Yukawa vertex structure is accounted for by (5) |

The automated graph inventory covers the first row; the remaining entries are field-content and determinant arguments, not a claim that a general-purpose diagram generator has checked every amplitude. Terms with extra electroweak vevs evade the unique-bridge argument and are explicitly excluded.

There is also a useful exact running check. The nontraced up part of the one-loop Yukawa equations is the standard coefficient in [6], applied to two identical down-singlet gauge representations:

\[
 16\pi^2\beta_{Y_d}\big|_{H_u}=-\frac32H_uY_d,
 \qquad
 16\pi^2\beta_{Y_B}\big|_{H_u}=-\frac32H_uY_B.
\]

Therefore

\[
 \frac{d}{d\log\mu}(Y_d^{-1}Y_B)\big|_{H_u}=0.
\tag{6}
\]

The scalar-induced dimension-five coefficient has no nontraced up-flavor action at one additional loop; up effects on its Higgs legs are flavor traces. Thus a vanishing one-loop scalar source does not acquire a nontraced-up double logarithm by this one-loop flow. This agrees with the explicit threshold cancellation. It is **not** a computation of the full two-loop anomalous-dimension matrix or a precision refit with every threshold included.

Alves--Nishi provide the one-loop sequential matching and theta RG needed to define this problem [1]. Valenti--Vecchi separate the scalar-independent mediator corrections [3]. The 2026 doublet-Nelson--Barr paper also separates those irreducible corrections from model-dependent scalar thresholds [4]; its accidental-symmetry result cannot be imported as a proof of our calculation. Banno et al. show why a mass-phase calculation alone does not generally exhaust physical topological matching [5]. These distinctions are retained here.

A related SU(2) cancellation is known in the SM: Luo and Xiao's discussion after their equation (7) and Fig. 1 remove a proposed two-loop quartic/opposite-Yukawa term [6]. That is useful prior context; it is not the scalar/VLQ mass-dependent integral calculation above, and no novelty priority is inferred from finding our identity.

## 6. Remaining physical gap

The result removes a specific, potentially dangerous finite matching candidate. It does not make the round-003 local-operator bound `4.93006e-11` a bound on the total angle. In particular:

- Nonzero Higgs mass, external momentum, and electroweak-vev insertions generate higher-dimensional operators and can spoil the exact massless integral reduction. Their complete two-loop matching is not included.
- Extra Yukawa pairs, portal insertions, and scalar interactions enter at higher loop order. Small contractions are useful for organizing them but do not determine their coefficients or bound their sum.
- Chromodipoles, direct topological matching, and running/matching through the electroweak and hadronic thresholds must be included in a complete physical prediction.
- The tree UV embedding introduces additional threshold sources. Its couplings and particles are absent from this calculation.
- The benchmark was fitted at the effective matching scale in round 003. A complete common-order RG and threshold refit from an aligned high-scale boundary remains necessary.

The most concrete next calculation is the electroweak-suppressed remainder of the three-graph identity together with its required higher-dimensional counterterms and anomalous topological matching. It is a defined operator calculation, not an extrapolation from the zero in (5).

## Reproducibility

Run `python verify_portal_cancellation.py` with NumPy and SymPy. The script writes `portal_results.json`. It checks six contractions, three one-particle-irreducible weights, the exact loop-momentum identity, the gamma-function recurrence, a rational complex-matrix determinant cancellation, the exact pure-up running identity, and the benchmark flavor factors. The cached source documents are kept outside the publication artifact set.

## Primary sources

1. G. H. S. Alves and C. C. Nishi, *Effective description of Nelson--Barr models and the theta parameter*, arXiv:2506.03257v2, JHEP 09 (2025) 162. https://arxiv.org/html/2506.03257v2 . Matching equations (41), (51), (55), (95)--(98); SMEFT matching and running (102)--(111).
2. S. Antusch, K. Hinze, S. Saad, *Updated Running Quark and Lepton Parameters at Various Scales*, arXiv:2510.01312v2, Table 2, 3 TeV, MSbar, PDG-2024 inputs. https://arxiv.org/html/2510.01312v2 . The frozen round-003 verifier records the reconstruction and effective/full-matrix fit distinction.
3. A. Valenti and L. Vecchi, *The CKM phase and theta in Nelson--Barr models*, arXiv:2105.09122v2, JHEP 07 (2021) 203. https://arxiv.org/abs/2105.09122 .
4. G. H. S. Alves, C. C. Nishi, L. Vecchi, *Nelson--Barr Models with Vector-Like Quark Doublets*, arXiv:2604.02506v1, Sec. V. https://arxiv.org/html/2604.02506v1 .
5. T. Banno, J. Hisano, T. Kitahara, N. Osamura, *Closer look at the matching condition for radiative QCD theta parameter*, arXiv:2311.07817v2, JHEP 02 (2024) 195. https://arxiv.org/html/2311.07817v2 .
6. M. Luo and Y. Xiao, *Two-loop Renormalization Group Equations in the Standard Model*, arXiv:hep-ph/0207271v2, Phys. Rev. Lett. 90 (2003) 011601, equations (3)--(4) and discussion after (7), Fig. 1. https://arxiv.org/pdf/hep-ph/0207271 .
