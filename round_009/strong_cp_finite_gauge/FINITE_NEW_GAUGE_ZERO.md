# Finite new-vector and Goldstone mass-phase cancellation

## Result and domain

The aligned neutral-SM gauging of round007 has an exact zero for its mixed two-loop, zero-external-momentum **quark mass phase** with one new neutral exchange and one charged weak/Higgs exchange. The new neutral exchange may be either physical massive U(1) vector or its eaten Goldstone. The charged exchange may be the charged Higgs components or the massive W. All internal fermion masses and heavy-light mixing are retained. The result holds separately for each physical new vector and each unequal-mass eaten Goldstone, including their covariant-gauge longitudinal parts.

This is a statement about the declared renormalizable aligned texture, with zero leading-order hypercharge/new kinetic mixing and zero tree Higgs-singlet portals. It is not a statement about direct gluonic matching, general higher-dimensional vertices, a shifted quality-deformed texture, higher radiative orders, or the full physical strong angle. In particular, ordinary electroweak crossed diagrams have additional endpoints and are not removed by the new-neutral topology proof.

The calculation does not extend Martin's massless-vector two-loop expressions to a massive vector. The vector zero follows from an explicit chiral-block contraction and all-momentum matrix identities. Martin's no-vector expressions are used only for the independent numerical scalar/Goldstone check, where arbitrary scalar masses are within their stated domain [1].

## 1. Unchanged texture and the finite Goldstone directions

Use the real down-fermion basis of rounds007–008. The active block, ordered as (d1,d2,D,F1,F2), is

\[
M=\begin{pmatrix}
m_1&0&0&0&0\\
0&m_2&0&0&0\\
0&0&d&-u&-u\\
f&0&0&F&0\\
0&f&0&0&F
\end{pmatrix},\qquad H=MM^T,\qquad c=d^2+2u^2.
\tag{1}
\]

All six parameters are real and positive. Here f and u are fixed fermion mixing masses. They must not be confused with their scalar expectation values after the coherent delta deformation: the corresponding Yukawa coupling times expectation value stays fixed.

Write P for the D-row projector, PF for the two F-row projector, and PQ for the light-doublet projector. The bottom state is an exactly disconnected spectator in H and in every new-sector vertex. Charged bilinears involving that spectator cannot close a new-sector trace. On the active block the imaginary part of each up-eigenstate bilinear is a real multiple of

\[
E=e_1e_2^T-e_2e_1^T.
\]

The convention is \(E_{ab}=\operatorname{Im}(V_{ia}^*V_{ib})\) in the down mass basis. The useful support relations are

\[
PE=PHE=EP=0.
\tag{2}
\]

The new neutral-SM charges, with the physical real gauge coupling already included, are

\[
Q_L=\operatorname{diag}(0,0,a+b,-a,-a),\qquad
Q_R=\operatorname{diag}(0,0,b,-a,-a).
\tag{3}
\]

The two real numbers a,b can be any physical linear combination of the two canonically normalized new vectors. Thus their kinetic and mass mixing need not be diagonal in the original A,T basis.

Let Gamma be the matrix whose columns are the real gauge generators acting on the canonical scalar vacuum. The vector matrix is Gamma^T Gamma. At the stationary tree vacuum, the potential Hessian annihilates Gamma, and the R_xi scalar matrix is

\[
V_0''+\xi\,\Gamma\Gamma^T.
\]

The normalized eaten direction of a vector eigenmode o_r is Gamma o_r/m_r; its Goldstone mass is sqrt(xi) m_r. These facts follow from gauge invariance and the singular-value decomposition, and agree with the general construction in [2, equations35–43]. We implement the full canonical-coordinate matrix and compare the resulting Yukawa derivatives with the fermionic Ward identity [3, AppendixD]:

\[
C_{G_r}=\frac{i}{m_r}(Q_L^r M-MQ_R^r).
\tag{4}
\]

An overall Goldstone sign changes no result.

Define the real matrices

\[
(B_X)_{DD}=d,\quad(B_X)_{F_1d_1}=(B_X)_{F_2d_2}=-f,
\qquad
(B_\eta)_{DF_1}=(B_\eta)_{DF_2}=-u,
\]

with every other entry zero. The charge mismatch is exactly

\[
Q_LM-MQ_R=a B_X+(2a+b)B_\eta.
\tag{5}
\]

Consequently finite gauge mixing rotates the old X-phase and chi/eta-phase Goldstones into nontrivial combinations. It cannot be treated by giving the two old adapted modes different masses while leaving their vertices unchanged.

At delta=.1, gA=gT=.01, K_AT=.01, and zero leading Y/new mixing, the two computed vector roots are

\[
m_{V_1}=634.8759538718078654\ldots\ {\rm GeV},\qquad
m_{V_2}=63776.91639746961648\ldots\ {\rm GeV}.
\tag{6}
\]

For example, the lighter eaten mode has X-imaginary coefficient approximately -0.9998036325, chi-imaginary coefficient 0.01957752525, and each aligned eta-phase coefficient 0.002169901347. Its small eta component is retained. The heavier mode has X-imaginary coefficient 0.01981656980 and much larger chi/eta components. The numerical output contains all normalized components and verifies the coordinate and Ward vertices independently.

## 2. Arbitrary finite Goldstone mixing still closes on a quadratic polynomial

For a neutral scalar vertex C define

\[
J_C=C M^{-1} C M^T.
\tag{7}
\]

Round008 proved polynomial closure for the separate X directions and zero for a pure chi/eta direction. The missing finite-gauge ingredient is the cross term. Direct arbitrary-parameter algebra gives

\[
-B_XM^{-1}B_XM^T=P p_{XX}(H),\qquad
p_{XX}(H)=\frac{(c+F^2)H-H^2}{F^2}-2d^2I,
\tag{8}
\]

\[
-\left(B_XM^{-1}B_\eta+B_\eta M^{-1}B_X\right)M^T
=P p_{X\eta}(H),
\]

\[
\boxed{p_{X\eta}(H)=\frac{H^2-(c+2F^2)H}{F^2}+2d^2I,}
\tag{9}
\]

and \(B_\eta M^{-1}B_\eta=0\). For a completely general real eaten combination C=i(a B_X+t B_eta)/mV,

\[
\boxed{J_C=\frac{P}{m_V^2}\left[a^2p_{XX}(H)+at p_{X\eta}(H)\right].}
\tag{10}
\]

Thus every finite-gauge Goldstone individually has J_C=P times a polynomial of degree at most two. The proof does not sum two degenerate propagators, and does not assume t=0. The physical value is t=2a+b.

For a real analytic function f on the positive spectrum of H, let Df_H[E] be its full divided-difference linear map on arbitrary matrix directions: its mass-basis entries are f[lambda_a,lambda_b] E_ab. E is antisymmetric and is not a tangent direction within the symmetric matrices. This map is the analytic matrix-function Frechet derivative; its symmetric divided differences map E to an antisymmetric matrix. The relevant Euclidean loop kernels obey this condition, with coincident-mass values taken by continuity. The product rule and (2) give

\[
P\,Dp_H[E]=0,
\qquad
\operatorname{Tr}\{P D(pf)_H[E]\}=0.
\]

Hence

\[
\operatorname{Tr}\{J_C Df_H[E]\}=0,
\qquad
\operatorname{Tr}\{HJ_C Df_H[E]\}=0.
\tag{11}
\]

For the second identity use Df_H[E] H=D(Hf)_H[E]-f(H)E and EP=0. Equivalently, for R=(zI+H)^-1,

\[
\boxed{\operatorname{Tr}(J_C RER)=\operatorname{Tr}(HJ_C RER)=0.}
\tag{12}
\]

These are the two scalar nested contractions found in round008. Equation(10) therefore extends that proof to unequal-mass finite-gauge Goldstones, for any real scalar kernel. The physical X-real scalar still obeys the earlier polynomial identity; all six other scalar directions retain their CP-prime character. No finite-gauge shift mixes a physical scalar with an eaten mode at this stationary tree point, because V0'' Gamma=0.

## 3. Massive-vector inverse-mass trace

For an outer new vector, the relevant matrix in the original real left basis is different:

\[
J_V=M Q_R M^{-1}Q_L.
\tag{13}
\]

It is obtained from the actual chiral vertices, not by replacing C with a charge in the scalar formula. Exact multiplication gives

\[
\boxed{
J_V=a^2P_F+P\left[\frac{a(a+b)}{F^2}H+
\left(b(a+b)-\frac{a(a+b)c}{F^2}\right)I\right].}
\tag{14}
\]

This is a diagonal projector plus P times a linear polynomial. Also

\[
J_VE=EJ_V=0.
\tag{15}
\]

Since RER is antisymmetric, its diagonal entries vanish. The PF and constant P terms of Tr(JV RER) are therefore zero. For the remaining term use HR=I-zR and PE=0:

\[
\operatorname{Tr}(PHRER)=\operatorname{Tr}(PER)-z\operatorname{Tr}(PRER)=0.
\]

Therefore

\[
\boxed{
\operatorname{Tr}(J_V RER)=
\operatorname{Tr}(J_V RHER)=
\operatorname{Tr}(HJ_V RER)=0.}
\tag{16}
\]

The second and third follow by replacing HR or RH with I-zR and applying the two support relations in (15). No integration, expansion in light masses, or upper bound on a loop function is used.

## 4. Explicit chiral contraction, including charged W and longitudinal vectors

This section identifies the physical numerator to which (16) applies. Work first in the positive down mass basis D. For one internal up mass mu let Q_ab=V_ia* V_ib. The two real charged Higgs modes are equivalent to one complex charged field. After its one-loop integration, the down self-energy has the chiral blocks, up to a shared real coupling/sign normalization,

\[
\Sigma_G(k)=
\begin{pmatrix}
\mu^2 B\,D Q&-\slashed k_{LR} B_1 DQD\\
-\slashed k_{RL}\mu^2 B_1 Q&\mu^2 B\,QD
\end{pmatrix}.
\tag{17}
\]

The real scalar functions B and B1 depend on k^2, mu^2 and the charged-Goldstone mass. Their exact values and normalizations are irrelevant to a zero, but their independent flavor structures must be retained. In particular, the DQD term is not replaced by a universal current.

Sandwich (17) between two down propagator numerators. Suppressing their diagonal denominators, the chirality-diagonal blocks are

\[
T_{LL}=\left[\mu^2 B(D^2Q+k^2Q)
-k^2B_1(D^2Q+\mu^2Q)\right]D,
\tag{18}
\]

\[
T_{RR}=D\left[\mu^2B(QD^2+k^2Q)
-k^2B_1(QD^2+\mu^2Q)\right].
\tag{19}
\]

The verifier derives these equations with D and Q as **noncommuting** symbols. The outer vector vertex is gamma^nu(QL PL+QR PR). Its mass block is proportional to QL T_LL QR. Restoring the propagator denominators and cyclically taking the external D^-1 trace produces precisely Tr(JV RER) and Tr(JV RHER), with real scalar functions multiplying them. Both vanish by (16).

For an inner charged W, the couplings are purely left handed. Lorentz covariance leaves

\[
\Sigma_W(k)=\slashed k\,F_W(k^2)Q P_L.
\]

The corresponding blocks are T_LL=k^2 QD F_W and T_RR=k^2 DQ F_W. The outer vector trace is only Tr(JV RER); the outer scalar trace is only Tr(JC RER). They vanish by (12) and (16). This applies to the longitudinal as well as transverse part of the inner W: both leave a real scalar F_W multiplying the same chiral/flavor structure.

At zero external momentum the outer vector momentum equals the adjacent fermion momentum k. The chirality-diagonal block T_LL is a Lorentz scalar. Contracting the outer vector with g_nu_rho multiplies this block by the spacetime dimension; contracting with k_nu k_rho multiplies it by k^2. The usual massive R_xi propagator is a real combination of these tensors, with denominators k^2-mV^2 and k^2-xi mV^2. Both multiply the same zero flavor traces. The explicit four-dimensional Clifford check is supplemented by the algebraic fact gamma^nu I gamma_nu=D I in dimensional regularization: an evanescent factor cannot revive an identically zero trace.

Thus the new-vector zero is valid for finite mV and arbitrary nonnegative covariant gauge parameters. It is not inferred from a cancellation between two uncomputed gauge-dependent functions.

## 5. Remaining graph placements, products and counterterms

At two loops the two charged endpoints change down to up and back. A new vector or new Goldstone has no original up vertex. Every crossed ordering NCNC or CNCN therefore contains an impossible new-sector endpoint on an up segment. The only possible two-chord nested assignments are NCCN on an external down line, handled above, and CNNC on an external up line.

For the latter assignment with an outer charged Higgs, the external up inverse mass removes its single external up Yukawa from the chirality-flip trace. The internal new-sector matrix is real in the common CP-prime basis, and the remaining sum over external up flavors gives V^dagger V=Z, also real. Its trace is real without a hierarchy approximation. With an outer W, two purely left-handed endpoint vertices have no chirality-flip block at zero external momentum. Hermitian kinetic normalization has a real positive determinant and supplies no independent mass phase.

No additional two-loop bosonic connector joins the charged weak sector to one new exchange at this boundary. H has zero new charge; the singlets have zero weak charge; the gauge generators commute; and there is no tree H-singlet portal. Abelian ghosts have no fermion vertex. Pure new-sector or down-neutral subgraphs remain CP-prime even. These exclusions would fail for a leading hypercharge/new mixing or for additional connecting interactions.

The one-loop determinant product must also be included. A new-sector chirality-changing correction has zero original-Q rows, so its left multiplicative factor satisfies Z L_new=0. The charged-Higgs factor satisfies L_ch=Z L_ch Z. Thus Tr(L_ch L_new)=0. The same row-support statement holds for new-vector and new-Goldstone counterterms at this order. The pure-left W contributes no zero-momentum mass block.

Subdivergence subtraction preserves the zero integrand: local charged self-energy subtractions have the chiral structures in (17)–(19), with B,B1 replaced by real polynomials. For completeness, the potentially CP-odd weak mass counterterm is a common-left perturbation deltaM=L M, where its imaginary part is proportional to iE on Q. For an outer new vector, deltaJV=0 and the variation of Tr(JV R) contains only Tr[JV R(EH+HE)R], zero by (16). For an outer new scalar, deltaC=LC=0, deltaJC=JC L, and

\[
\delta\operatorname{Tr}(J_C R)\big|_{L=iE}/i
=\operatorname{Tr}(J_C E R)-\operatorname{Tr}[J_C R(EH+HE)R]
=-\operatorname{Tr}(EJ_C R)+2z\operatorname{Tr}(J_C RER)=0.
\tag{20}
\]

Here EJ_C=0 follows from the new scalar's zero Q rows. Counterterms within the CP-prime new sector are real and cannot supply another CP source. Conversely, consistently changing the mass and Higgs vertices in the one-loop charged trace preserves its exact reality for an arbitrary down mass matrix; it is not legitimate to vary a propagator while freezing the gauge-related Higgs vertex.

Scalar/gauge one-point corrections can be handled in the stationary tadpole prescription used in the earlier rounds. Their equivalent tree-mass shift has no phase: the full down-plus-exotic colored determinant is proportional to |X|^2, with no eta dependence. This statement refers to the renormalizable texture; quality-induced forbidden entries have their own treatment.

These arguments close the mixed two-loop **mass-phase** class under its stated hypotheses. They do not prove that attaching external gluons to the closed diagrams yields zero direct topological matching. The extra momentum/Dirac structures in that problem must be computed separately.

## 6. Ordinary neutral vectors: a useful limited extension

For the ordinary Z on down quarks, omit its common real coupling and write QR=q I, QL=q I-PQ/2. Then JV=q QL is symmetric, and JV E=q(q-1/2)E. Therefore Tr(JV RER)=0 by symmetry and Tr(JV RHER)=Tr(JV ER)=0 because R is symmetric. This establishes the analogous **nested** mass-phase zero. Photon and gluon universal charges satisfy the same condition.

The ordinary neutral vectors also couple to up quarks and/or the Higgs. Their crossed and bosonic-connector diagrams therefore survive the topology test. This note does not set them to zero. Valenti and Vecchi's AppendixB explicitly distinguishes direct theta and Yukawa/mass contributions and leaves the relevant decoupling loop functions uncomputed [4]. The new nested identities do not determine those functions or justify a total-angle extrapolation.

## 7. Numerical checks and exact versus numerical status

Run:

```bash
python verify_finite_gauge_identities.py
python verify_finite_gauge.py
```

The first program checks arbitrary-parameter matrix identities, the Ward mismatch, support identities, noncommuting chiral algebra, Clifford contractions and the finite endpoint-word enumeration. The mathematical proof of the all-function zero is equations(10)–(16), not the numerical scan.

The second program independently diagonalizes the finite gauge/Goldstone system; compares scalar-coordinate derivative vertices with the Ward vertices; tests 42 combinations of physical new vector, up flavor and Euclidean momentum per precision; and evaluates the actual mixed scalar M/V integrals with finite Goldstone masses. Its residual mixed scalar phase changes from approximately 4.48e-76 at65 digits to -6.42e-102 at90 digits. These are numerical residuals around an exact zero, not predicted nonzero angles. The summed absolute V2 contributions are approximately 1.18e-16, so the test contains nonzero terms. At xi_new=3 and xi_weak=7 the zero persists with different scalar kernels.

The pointwise vector trace residual is below 3.6e-97 at90 digits, while its nonzero component sum reaches 9.54e-11 in the declared dimensionful resolvent normalization. These numbers verify cancellation; they are not bounds on an uncomputed physical angle.

## Primary sources and their exact use

1. S. P. Martin, *Fermion self-energies and pole masses at two-loop order in a general renormalizable theory with massless gauge bosons*, Phys. Rev. D72 (2005)096008, https://arxiv.org/abs/hep-ph/0509115 . SectionIV.1 supplies the no-vector scalar functions reused from round008. The title's massless-vector restriction is respected; no massive-vector formula is imported.
2. M. D. Goodsell and S. Passehr, *All two-loop scalar self-energies and tadpoles in general renormalisable field theories*, EPJC80 (2020)417, https://doi.org/10.1140/epjc/s10052-020-7657-8 , equations35–43. Used for the canonical gauge/Goldstone mass construction and the stationary Hessian null directions. Their scalar self-energy package is not represented as a fermion matching calculation.
3. M. D. Goodsell, S. Liebler and F. Staub, *Generic calculation of two-body partial decay widths at the full one-loop level*, EPJC77 (2017)758, https://doi.org/10.1140/epjc/s10052-017-5259-x , AppendixD, equationsD.18–D.25. Used for gauge covariance and the fermion-Goldstone coupling relation; our matrix convention is independently checked by differentiating the actual scalar mass texture.
4. A. Valenti and L. Vecchi, *The CKM Phase and theta-bar in Nelson–Barr Models*, https://arxiv.org/html/2105.09122v2 , AppendixB.2. Used to keep the surviving ordinary weak/direct-topological problem distinct from the completed new-sector mass-phase class. No guessed coefficient from their order-of-magnitude estimate is used.
