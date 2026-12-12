# Ordinary electroweak two-loop mass phase at the aligned boundary

## Completed statement and its limits

The remaining ordinary-electroweak two-loop **zero-momentum mass-phase**
classes vanish at the aligned renormalizable boundary used in round009.
Consequently the complete ordinary-electroweak contribution in this scheme
equals the crossed contribution already computed and reviewed there:

\[
\boxed{\Delta\theta^{(2)}_{\rm mass,EW}(p=0,\xi=1)
=-2.01511020238841767020041096575236096564235\ldots\,10^{-26}.}
\tag{1}
\]

The number is inherited, not newly integrated in this note. The new result is
the organized closure of the other classes and the counterterm bookkeeping.
The loop convention is the coefficient at two open-fermion self-energy loops;
the associated direct topological matching has three Feynman loops. Equation
(1) is **not** that direct coefficient, a physical pole observable, or a full
strong-angle bound. Banno et al. explicitly exhibit direct contributions
missed by a loop-corrected mass determinant [1].

The domain is the unchanged literal benchmark: three up states, six down
states, the separate colored exotic, all four ordinary Higgs components,
\(W^{1,2},Z,\gamma\), positive tree fermion masses, finite tree weak-boson
masses, and the same aligned background and finite scalar conditions as
round009. There are no quality vertices, tree Higgs-singlet portals or leading
hypercharge/new-vector mixing in this contribution. Pure new-sector and
mixed new-sector results are not recalculated here. In particular a label
“complete ordinary EW” does not include every allowed deformation of the
full ultraviolet theory.

In particular, counterterms that generate Higgs–singlet mixing or
hypercharge/new-vector mixing and then attach a new-sector fermion vertex
are mixed-sector classes. They are outside equation (1), even though such
mixing can be radiatively generated at a boundary where its renormalized
value is zero. “No leading mixing” does not mean “no mixing counterterm.”

We use dimensional regularization, \(n=4-2\epsilon\), an anticommuting
\(\gamma_5\) on the non-anomalous open line, MS-bar parameters at
\(\mu=100\) TeV, \(\xi=1\), and the unchanged stationary tadpole convention.
The finite scalar mass/curvature counterterms are the already declared real
ones; they are not fitted to cancel a mass phase. The no-vector normalization
and finite basis are those of the source-audited preceding computation [2].
Its massive-vector numerator was derived explicitly, rather than imported
from the massless-vector approximation in [2]. The UV and evanescent proof
for the crossed class remains the proof in round009, section 4 [3].

## 1. One common inventory

Quadratic masses are included in tree propagators. A renormalizable fermion
line has only trivalent fermion-boson vertices: there is no tree fermion–two-
boson seagull. With these vertices, the two-loop 1PI self-energy has the
following classes. Closed fermion, ghost and boson loops are included in the
bosonic two-point class, not silently omitted.

| Class | Actual endpoint or insertion | CP-odd result and proof |
|---|---|---|
| Four endpoints, crossed | \(A\,B\,A\,B\) | Nonzero: round009 crossed calculation, including its poles and finite subtractions |
| Four endpoints, nested | \(A\,B\,B\,A\) | Zero: sections 3–4 below, before integration |
| Three endpoints | One tree cubic SSS, SSV, SVV or VVV joining the three emitted bosons | Zero: section 5, separately for both internal fermion masses |
| Two endpoints | One-loop boson two-point insertion, including scalar-vector mixing, bubbles, quartic tadpoles and ghosts | Zero: section 6 |
| One-point insertions | Tree and one-loop mass functions evaluated on the tadpole shift | Zero: section 8, including the exotic determinant |
| Local counterterms | Ordinary-EW mass, Yukawa, gauge coupling, scalar mass, ordinary-vector mixing and gauge-related vertices, with external inverse-mass variation | Joint zero: section 7 |
| Determinant expansion | \(-\tfrac12\operatorname{Tr}(M^{-1}\Sigma_1)^2\) | Zero: section 2 |
| Kinetic normalization | Positive Hermitian left and right field matrices | Exactly real determinant: section 8 |

The separated ordering \(AABB\) on an open fermion line is one-particle
reducible and is not included in the 1PI self-energy. The logarithmic
determinant product is included as its own algebraic term; no reducible
chain is inserted into \(\Sigma_2\). These classes also cover the exceptional
cases in which a scalar line ends in a tadpole: those are variations of the
tree or one-loop mass functional. A closed fermion loop attached by two
boson lines is a bosonic two-point insertion. This inventory uses the actual
allowed renormalizable vertices, not a count of powers in a flavor word.

## 2. A one-loop identity on a larger parameter domain

Let \(D=\operatorname{diag}(U,d)\) and let the rectangular charged matrix
obey

\[
VV^\dagger=I,\qquad Z=V^\dagger V=Z^\dagger=Z^2.
\tag{2}
\]

The scalar matrices and gauge matrices are exactly equations (2)–(3) of the
round009 crossed note. In particular

\[
C_h=v^{-1}\operatorname{diag}(U,Zd),\quad
C_0=v^{-1}\operatorname{diag}(-iU,iZd),
\]
\[
C_1=v^{-1}\begin{pmatrix}0&Vd\\-V^\dagger U&0\end{pmatrix},\quad
C_2=v^{-1}\begin{pmatrix}0&iVd\\iV^\dagger U&0\end{pmatrix}.
\tag{3}
\]

An arbitrary zero-momentum scalar loop has left mass factor
\(L_S=C_S D f_S(D^2)C_SD^{-1}\), up to a shared real sign/coupling, with
\(f_S\) real. In the down block these factors are real multiples of

\[
Z F_d Z,\qquad V^\dagger F_uV,
\tag{4}
\]

where \(F_u,F_d\) are real diagonal weights, including masses. They are
Hermitian and satisfy \(ZL_S=L_SZ=L_S\). Their up blocks are diagonal real
matrices or \(VF_dV^\dagger\), also Hermitian.

An ordinary neutral vector has right charge \(qI\) in each electric-charge
block. Its left factor is

\[
L_V=q(\ell_0I+\ell_1 Z)f_V(d^2)
\tag{5}
\]

on the down block and a real diagonal matrix on the up block. Its trace is
real even though (5) need not be Hermitian. A charged \(W\) has no right
vertex and no chirality-flip block at \(p=0\).

It follows that, for *every* isometry \(V\), including complex \(Z\), and
every positive mass spectrum,

\[
\boxed{\operatorname{Im}\operatorname{Tr}(D^{-1}\Sigma_{1,\rm EW})=0.}
\tag{6}
\]

This is true for the regulated one-loop functions, including their full
Laurent series: no equality between distinct masses is required.

The determinant product also vanishes on this larger domain. Products of
two scalar factors have real trace because both are Hermitian. For a scalar
factor and (5), support gives

\[
\operatorname{Tr}[L_S(\ell_0I+\ell_1Z)f]
=(\ell_0+\ell_1)\operatorname{Tr}(L_Sf)\in\mathbb R.
\tag{7}
\]

For two vector factors, expand the trace into \(\operatorname{Tr}(fg)\),
\(\operatorname{Tr}(Zfg)\), and

\[
\operatorname{Tr}(ZfZg)=\sum_{a,b}|Z_{ab}|^2 f_b g_a\in\mathbb R.
\tag{8}
\]

Thus \(\operatorname{Im}\operatorname{Tr} L_1^2=0\). This proof keeps the
actual different one-loop weights of each species. It does not assert that
the full electroweak left factor is Hermitian.

## 3. Every scalar outer loop has the same collapsed matrix

The external inverse mass can be summed before either internal momentum is
integrated. The two scalar endpoints of a chirality-flip block are both
\(C_A\), independent of the inner boson and of the zero/two-slash choice.
Direct multiplication, using (2), gives

\[
\boxed{C_A D^{-1}C_A
=\frac{s_A}{v^2}\operatorname{diag}(U,Zd),\qquad
(s_h,s_0,s_1,s_2)=(1,-1,-1,-1).}
\tag{9}
\]

This includes a charged *outer* scalar. In particular the external flavor
sum may not be retained as an unrelated charged bilinear after (9). The
outer propagator has no external-flavor mass dependence at \(p=0\), so this
collapse does not combine distinct internal-mass kernels.

For an internal charged loop and a fixed internal up eigenstate \(i\),
\(Q_i=V^\dagger e_ie_i^TV\) is Hermitian and supported on \(Z\). At the
aligned boundary the down matrix \(Z\) is real; write
\(E_i=\operatorname{Im}Q_i\), so

\[
E_i^T=-E_i,\qquad ZE_i=E_iZ=E_i.
\tag{10}
\]

Let \(H=d^2\), \(R=(zI+H)^{-1}\), \(z>0\). The explicitly derived
noncommuting charged-scalar self-energy blocks in round009, equations
(17)–(19), reduce the nested scalar trace to real kernels multiplying

\[
\operatorname{Tr}(J R E_iR),\qquad
\operatorname{Tr}(HJ R E_iR),\qquad J=ZH.
\tag{11}
\]

For the first trace use \(HR=I-zR\):

\[
\operatorname{Tr}(ZHRE_iR)
=\operatorname{Tr}(ZE_iR)-z\operatorname{Tr}(ZRE_iR)=0.
\tag{12}
\]

The first term is \(\operatorname{Tr}(E_iR)=0\), and the second is the trace
of a symmetric matrix times an antisymmetric one. For the other trace,
\(HZH\) is symmetric while \(RE_iR\) is antisymmetric. An internal charged
\(W\) has only the first structure in (11). The identical argument in the up
block has \(Z=I\), with arbitrary \(E_i\) from the internal down state.

Every remaining inner neutral subgraph is CP-prime real at the aligned
boundary. Its matrices contain only real masses and real \(Z\), with the
fixed intrinsic factors of \(i\) in the neutral Goldstone vertices. Those
factors obey the neutral CP transformation and do not supply a CKM source.
This establishes every ordinary scalar-outer nested placement. The argument
does not rely on equal charged or neutral Goldstone masses.

## 4. Every vector outer loop

The inverse-mass matrix for vector endpoints is

\[
J_V=D R_A D^{-1}L_A.
\tag{13}
\]

An outer charged \(W\) has \(R_A=0\), so its chirality-flip block is zero.
For a neutral vector on the down block,
\(J_V=q(\ell_0I+\ell_1 Z)\) is real symmetric and satisfies
\(J_VE_i=q(\ell_0+\ell_1)E_i\). The noncommuting chiral contraction gives
only

\[
\operatorname{Tr}(J_VRE_iR),\qquad
\operatorname{Tr}(J_VRHE_iR).
\tag{14}
\]

The first is zero by symmetry. The second is
\(\operatorname{Tr}(J_VE_iR)-z\operatorname{Tr}(J_VRE_iR)=0\).
The up block has scalar charges, so the same proof applies. This is the
ordinary-vector extension already present in round009, now placed in the
complete ordinary-EW inventory.

At \(p=0\), the transverse contraction of the scalar chirality block gives
\(\gamma^\mu I\gamma_\mu=nI\), and a longitudinal contraction gives
\(k^2I\). Hence the flavor zeros hold in arbitrary dimension; evanescent
factors cannot multiply a CP-odd pole here. Inner charged-vector covariance
leaves only \(\slashed k\,F(k^2)Q_iP_L\), also in arbitrary dimension.
The completed numerical statement (1) retains \(\xi=1\), since its crossed
kernel was evaluated in that gauge; the stronger nested gauge statement
does not establish gauge independence of (1).

## 5. All bosonic cubic connectors

For a three-endpoint connector label the vertices from left to right
\(A,B,C\) and the two internal fermion flavors \(a,b\). Before either loop
integral, the flavor coefficient is

\[
\mathcal C_{ab}=
(\Gamma_C D^{-1}\Gamma_A)_{ba}(\Gamma_B)_{ab}
\times\text{real internal mass factors}.
\tag{15}
\]

Starting on the right-handed mass block fixes the first scalar endpoint to
\(C_A\), the first vector endpoint to \(L_A\), the last scalar endpoint to
\(C_C\), and the last vector endpoint to \(R_C\). Middle endpoints can be
either chirality. These are precisely the assignments checked by the
noncommuting spinor chain, not an assumption that all endpoints are alike.

Every allowed SM cubic has zero or two charged species. The twenty nonzero
real-component species triples follow by expanding \((D_\mu H)^\dagger
D^\mu H\), the single-doublet potential and the Yang–Mills cubic. The
derivation is executable in the inherited `cubic_species()` catalogue.

**Two charged endpoints outside.** Two charged scalar endpoints collapse
to phases times \(\operatorname{diag}(U,Zd)\) by
\(VV^\dagger=I\) and \(V^\dagger V=Z\). A scalar last endpoint with a
charged-vector first endpoint collapses to phases times
\(\operatorname{diag}(I,Z)\). A charged-vector last endpoint is zero.
The remaining neutral middle endpoint leaves diagonal real entries or
\(Z_{ba}Z_{ab}=|Z_{ab}|^2\).

**One neutral endpoint outside.** A neutral scalar at the last endpoint
gives \(C_ND^{-1}=\operatorname{diag}(s_uI,s_dZ)/v\).
A neutral scalar at the first endpoint gives the analogous collapse from
the right, since \(VZ=V\). A neutral vector at the last endpoint has a
diagonal right charge and fixes that external flavor. A neutral vector at
the first endpoint gives
\(V(\ell_0I+\ell_1Z)=(\ell_0+\ell_1)V\).
In every nonzero case the remaining charged pair in (15) is proportional
to \(|V_{ia}|^2\), with real masses and a species-dependent intrinsic
phase. Its dependence on CKM conjugation is zero separately for each
\(a,b\).

**No charged endpoint.** Only neutral down matrices occur. The same scalar
collapse or diagonal right charge leaves \(|Z_{ab}|^2\) or a real diagonal
\(Z_{aa}\), and the up block is diagonal. This last reduction in fact also
works for complex \(Z\); it is stronger than merely invoking alignment.

The intrinsic phases in (15) are unchanged when flavor data are CP
conjugated, and the corresponding real-field Lorentz/cubic conventions are
unchanged. Thus the connector contains no CP-odd flavor coefficient. The
argument is before the Lorentz kernel, holds in arbitrary dimension, and
does not combine unequal internal masses. It covers SSS, SSV, SVV and VVV
and their orderings. `verify_ew_closure.py` checks every permitted chiral
component exactly on a dense rational complex isometry with arbitrary
fermion mass symbols. This fixture supplements the general collapse proof.

## 6. Bosonic two-point insertions

A one-loop boson self-energy has two fermion endpoints on a closed loop.
An ordinary charged pair gives \(|V_{ia}|^2\); an ordinary neutral pair
gives real diagonal charges or \(|Z_{ab}|^2\), multiplied by real masses.
There is no CKM-odd coefficient. The scalar, vector and ghost subloops use
only the CP-conserving ordinary bosonic action. Consequently all their
scalar, vector and scalar-vector two-point kernels are CP even, including
their UV subtractions. A possible intrinsic imaginary scalar-vector
mixing coefficient is fixed by the real-field CP transformation; it is not
a new CP source.

The outer one-loop inverse-mass trace also has only two endpoints. Equal
or unequal charged species again leave \(|V_{ia}|^2\), and neutral species
leave the same two-neutral-vertex real products. Hence putting an arbitrary
allowed CP-even two-point kernel on the boson line leaves zero mass phase.
Quartic scalar or gauge seagull tadpoles are part of these boson insertions.
Ghosts have no direct fermion endpoint and occur only here or in the
one-point class. This includes charged Goldstone–\(W\) mixing and allowed
neutral mixing, rather than assuming every boson self-energy is diagonal.

## 7. Counterterms must be grouped with the inverse-mass variation

Work with the bare determinant first. Denote the underlying gauge-invariant
renormalizable parameters by \(p_B\), including the scalar background. The
coefficient of one loop in the determinant is the exact identity

\[
F_1(p_B,\epsilon)=
\operatorname{Im}\operatorname{Tr}[M(p_B)^{-1}
\Sigma_{1,\rm EW}(p_B,\epsilon)]=0.
\tag{16}
\]

It holds for arbitrary complex isometry, not merely along the aligned
surface. A one-loop weak counterterm need not preserve that alignment. On
substituting \(p_B=p+\hbar\delta p_1+\cdots\), differentiating (16) gives

\[
\boxed{
\operatorname{Im}\operatorname{Tr}
\left[M^{-1}\delta\Sigma_1
-M^{-1}\delta M_1M^{-1}\Sigma_1\right]=0.}
\tag{17}
\]

The first term inserts **all** parameter counterterms in the propagators,
both vertices and bosonic masses/couplings of the one-loop diagram. The
second is the variation of its external inverse mass. In the direct
expansion of \(\log\det(M+\delta M_1+\hbar\Sigma_1+\cdots)\), it is the
cross term between \(\delta M_1\) and \(\Sigma_1\). Thus (17) proves their
joint cancellation; it does not set an isolated mass-insertion diagram
to zero while freezing its gauge-related Higgs vertex. Field-counterterm
factors are handled by the real kinetic determinants in section 8.

The tangent in (17) is the underlying gauge-invariant ordinary-EW
Lagrangian tangent. It preserves \(C_H=ZD/v\) and the related gauge/Goldstone
vertices after diagonalization. It is not a license to vary the mass,
Yukawa and current matrices independently, or to apply (16) to a graph
whose external boson endpoint is a new singlet or new vector.

The full bare tree colored determinant is

\[
\det M_{\rm colored,B}=
\det M_{u,B}\det m_{d,B}\det M_{F,B}
\lambda_{D,B}\lambda_{E,B}|X_B|^2.
\tag{18}
\]

The gauge-forbidden upper-right Nelson–Barr links stay absent under
renormalizable counterterms. In the original CP basis the allowed Yukawa
and vectorlike-mass counterterm coefficients are real. Therefore (18) has
fixed real sign on the connected perturbative branch. Its order-two
variation includes the local two-loop mass counterterm and the tree
counterterm products, and has zero phase. It is not necessary to assume
that counterterms retain the accidental equalities of the aligned texture.

Equations (16)–(18), together with the one-loop product proof (7)–(8),
account for mass/vertex counterterms without an additional on-shell CKM
counterterm prescription. They simply renormalize the underlying
Lagrangian before diagonalization. Unitary changes needed to rediagonalize
that Lagrangian are coordinate changes; any anomalous determinant phase
is retained in (18), not dropped. Degenerate eigenvalues can be reached by
continuity without differentiating singular choices of eigenvectors.

All statements hold for the full Laurent series in \(\epsilon\). There is
therefore no omitted CP-odd finite term from an evanescent one-loop
numerator times a pole counterterm. For the genuine two-loop diagrams,
the nested and connector zeros precede integration, the bosonic
insertions are CP even, and round009 separately proves the crossed UV and
finite-bubble cancellation using the bare-to-finite identities of [4].
Applying MS-bar subtractions to this complete expression gives (1).

## 8. Normalization and tadpoles

Let \(K_L,K_R\) be the positive Hermitian kinetic matrices near the
perturbative identity. Canonical normalization gives

\[
M_{\rm can}=K_L^{-1/2}M_{\rm eff}K_R^{-1/2},\qquad
\arg\det M_{\rm can}=\arg\det M_{\rm eff}.
\tag{19}
\]

Both normalization determinants are real and positive. If instead expanded
as separate mass terms, their corresponding product terms must also be
expanded; (19) proves the aggregate statement exactly.

Equation (18) holds at arbitrary electrically neutral scalar backgrounds,
including arbitrary eta phases and the phase of \(X\), with the exotic
\(E\) retained. Any tree mass variation from a one- or two-loop tadpole
shift therefore has zero total colored phase. A one-loop tadpole inserted
in the one-loop EW functional is its background derivative. Equation (16)
holds at that varied background as well, so this derivative is zero.
Equivalently, the stationary prescription cancels the one-point diagrams
and retains the same real finite mass/curvature conditions. Neither
description changes (1).

## 9. Verification status

Run `python round_010/strong_cp_matching/verify_ew_closure.py`.
It writes deterministic `ew_closure_results.json` and checks:

- The four scalar outer collapses with symbolic masses and a complex
  projector fixture.
- Four polynomial resolvent identities for a fully symbolic symmetric
  three-state matrix and arbitrary spectral parameter; the all-size proof
  is equations (10)–(14).
- Every one-loop mass trace and every pair product, with independent real
  loop weights and genuinely complex \(Z\).
- A nonzero unitary tangent of the charged isometry and all independent
  one-loop trace variations; the all-parameter CT proof is (16)–(18).
- Every chiral component for the twenty cubic species with arbitrary
  positive fermion masses, before loop integration.

These are exact algebraic fixtures. They do not re-evaluate the crossed
integrals, determine a direct-theta kernel, certify novelty, or replace
independent scientific review. The inherited number retains its literal-
input reproducibility meaning, not experimental precision.

## Primary sources and their exact roles

1. T. Banno, J. Hisano, T. Kitahara and N. Osamura, *Closer look at the
   matching condition for radiative QCD theta parameter*,
   https://arxiv.org/html/2311.07817v2 . Sections 2–3 and conclusion:
   background-field matching can contain terms beyond the mass phase.
2. S. P. Martin, *Fermion self-energies and pole masses at two-loop order in
   a general renormalizable theory with massless gauge bosons*,
   https://arxiv.org/abs/hep-ph/0509115 . Inherited no-vector normalization
   and basis only; its massless-vector restriction is not extended.
3. Project derivation, round009,
   `strong_cp_finite_gauge/EW_CROSSED_MASS_PHASE.md`, and its independent
   internal review `EW_PEER_REVIEW.md`. This is project evidence, not an
   external primary literature claim.
4. M. D. Goodsell and S. Passehr, *All two-loop scalar self-energies and
   tadpoles in general renormalisable field theories*,
   https://doi.org/10.1140/epjc/s10052-020-7657-8 , equations 18–20. Used
   only for the inherited bare/finite \(B,U\) identities in the crossed
   subtraction; no scalar self-energy formula is represented as a fermion
   amplitude.
5. A. Valenti and L. Vecchi, *The CKM Phase and theta-bar in Nelson–Barr
   Models*, https://arxiv.org/html/2105.09122v2 , Appendix B.2. Prior
   discussion of distinct ordinary-weak flavor structures; its estimated
   unknown loop functions are not substituted for the calculation here.
