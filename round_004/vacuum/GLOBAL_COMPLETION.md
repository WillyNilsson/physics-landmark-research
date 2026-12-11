# PC-109: a fixed-flux symmetry completion and a stable leading radius branch

> **Correction added in round 005, 11 December 2026:** the classical homogeneous flux constraints below cannot be imposed unchanged on a multiplier-dependent quantum effective action. The quantum curvature, zero multiplier-Hessian block and unchanged-geometry threshold interpretations are superseded. The conditional microscopic additive-shift identity and stated local potential algebra retain their original scope. See the [complete correction and recomputation](../../round_005/vacuum_control/CORRECTED_GLOBAL_SADDLE.md).

**Round 004 — 11 December 2026. A constructive reduced-action result, not a full solution of PC-109.**

The round-003 instability theorem can be evaded by changing the global action and adding a specified physical sector. This note gives an explicit completion with rigid topological compensators, a bosonic sector of free Abelian gauge fields, and an open positive-curvature interval with a positive **fixed-η leading local radius Hessian**. It also checks a massive Gaussian threshold without adjusting the prescribed flux data.

The protection statement is exact but conditional: additive vacuum constants factor out of normalized observables in a specified fixed-flux ensemble. The fluxes constrain global volumes and curvature. Their values, including the small curvature input, are not predicted. A complete Lorentzian theory, a nonperturbative measure, the altered theory's full coupled off-shell spectrum, and a realistic ultraviolet/phenomenological completion remain missing. Positive radius curvature is not labeled all-mode stability.

## 1. Explicit action and what has changed

Let \(Y\) have period one, unit spacelike winding, and \(X=\sqrt{g^{ab}\partial_aY\partial_bY}>0\). Put \(Q=\eta X\), with \(K<0\), \(Z>0\). A proposed local action is

\[
\begin{split}
S={}&\int d^5x\sqrt{-g}\left[
\frac{R_5}{2\kappa_5^2}-\rho_f-B+\Sigma
+Q(\mathcal L_m+\Lambda)
+\frac K2(Q-1)^2-\frac Z2X^2
+\Theta Q\mathcal E_4[q]
-\frac14\sum_{I=1}^{N_V}F_I^{ab}F_{Iab}
\right]\\
&-\int\left(\Lambda\mathcal F_Q+\Sigma\mathcal F_1
+\Theta\mathcal F_G+\eta\mathcal F_\eta\right).
\end{split}
\tag{1}
\]

Here \(\mathcal L_m=-V+\mathcal L_{\rm dyn}\). The new Maxwell fields couple to the full five-dimensional metric and have no charged matter in the specified low-energy sector. Their masslessness follows from gauge invariance. The original flux density is \(\rho_f=f^2/(2\kappa_5^2)\geq0\). Each \(\mathcal F_a\) is a new closed top-form strength with no local propagating polarization. Its four-form potential \(\mathcal A_{4,a}\) is defined patchwise, with \(\mathcal F_a=d\mathcal A_{4,a}\) locally, in a prescribed cohomology sector. Local variations at fixed total flux enforce rigidity of the paired scalar: \(d\Lambda=d\Sigma=d\Theta=d\eta=0\).

This distinction is necessary on the closed manifold used below: a globally exact five-form would have zero total flux, contradicting the nonzero-volume constraints. The displayed examples treat the fluxes as continuous prescribed ensemble data. No compact higher-form gauge group, charge lattice or flux quantization law has been supplied. Imposing such a law would discretize the allowed constraints; the existence and spacing of a suitable small-curvature sector would then need a separate demonstration.

In particular, \(\eta\) is now a **rigid scalar**, not an arbitrary leaf-space profile. This is an explicit additional modification of the round-003 theory. It avoids leaving unevaluated \(\eta(y)\) modes in the finite homogeneous audit.

The quantity \(\mathcal E_4[q]\) is the intrinsic four-dimensional Gauss–Bonnet combination of the leaves:

\[
\mathcal E_4=R_{\mu\nu\rho\sigma}^2-4R_{\mu\nu}^2+R_4^2.
\]

For smooth closed leaves of fixed topology, the coarea formula gives

\[
\int\sqrt{-g}\,Q\mathcal E_4
=\int_0^1dY\,\eta\int_{\Sigma_Y}\sqrt{|q|}\,\mathcal E_4.
\tag{2}
\]

When \(\eta,\Theta\) are rigid, this term has no local metric or foliation variation within that topology sector. It does have a global \(\eta\) variation. Boundaries require the appropriate Euler boundary term; only the closed Euclidean diagnostic is fully specified below. No Lorentzian boundary completion is silently assumed.

Using a topological curvature coupling to constrain a global curvature average has direct prior art in graviton-loop sequestering and Omnia Sequestra.[1,2] Equation (1) is a proposed foliated, fixed-volume completion. It is not asserted to be the same theory or the same boundary ensemble as those papers.

## 2. Exact constant-shift identity and its measure assumptions

At fixed form fluxes \(\Phi_a=\int\mathcal F_a\), the bulk action is invariant under

\[
V\mapsto V+\delta V,\quad\Lambda\mapsto\Lambda+\delta V,
\qquad
B\mapsto B+\delta B,\quad\Sigma\mapsto\Sigma+\delta B.
\tag{3}
\]

Only the field-independent topological term changes. The bulk and leaf vacuum densities need separate compensators because their measures are different.

The contour prescription can be stated without assuming that an unspecified complex contour may be translated. Integrate the locally varying four-form potentials first, within their fixed cohomology sectors, to impose rigidity. In a Euclidean fixed-flux definition, integrate the three rigid multipliers \(\Lambda,\Sigma,\Theta\) on Fourier contours. The rigid auxiliary \(\eta\) is not one of these Fourier multipliers: it retains its nonlinear action and an integral over the positive-real branch used here. The three Fourier integrations impose

\[
I_Q\equiv\int\sqrt g\,Q=\Phi_Q,
\quad
I_1\equiv\int\sqrt g=\Phi_1,
\quad
I_G\equiv\int\sqrt g\,Q\mathcal E_4=\Phi_G.
\tag{4}
\]

For any regulator and gauge-fixed measure that are independent of additive \(V,B\), their appearance in the constrained path integral is then exactly

\[
Z_{V+\delta V,B+\delta B}[\Phi]
=e^{-\delta V\Phi_Q-\delta B\Phi_1}Z_{V,B}[\Phi].
\tag{5}
\]

In Lorentzian signature this is the corresponding constant phase. It cancels in normalized fixed-sector observables. This algebraic identity survives any number of local field loops that respect the stipulated measure and constraints; it does not depend on a perturbative cancellation between separate vacuum diagrams.

There are material qualifications. Changing a particle mass changes finite winding and curvature-dependent operators as well as an additive vacuum constant. Equation (5) only removes the additive pieces. A sum over flux sectors acquires relative weights or phases and need not obey the same normalized identity. Fixing multiplier values instead of their conjugate fluxes defines another ensemble. Membranes, topology changes, the measure over sectors and a nonperturbative definition have not been supplied. Canonical treatments of sequestering explicitly distinguish fixed-parameter amplitudes from additional integrations over global parameters; that distinction matters here.[3]

## 3. Complete finite homogeneous constraint audit

Take a Euclidean product \(S^4\times S^1\), with four-volume \(v\), circumference \(L\), and constant \(\eta>0\). A round sphere has

\[
R_4^2v=384\pi^2,\qquad
\int_{S^4}\sqrt g\,\mathcal E_4=64\pi^2.
\]

Consequently (4) becomes

\[
\eta v=\Phi_Q,\qquad Lv=\Phi_1,\qquad
64\pi^2\eta=\Phi_G.
\tag{6}
\]

The unique positive solution for positive flux data is

\[
\eta=\frac{\Phi_G}{64\pi^2},\quad
v=\frac{64\pi^2\Phi_Q}{\Phi_G},\quad
L=\frac{\Phi_1\Phi_G}{64\pi^2\Phi_Q},\quad
\boxed{R_4^2=6\Phi_G/\Phi_Q}.
\tag{7}
\]

These are imposed geometric data, not a dynamical prediction of a small number.

The constraint Jacobian with respect to \((v,L,\eta)\) is

\[
J=\begin{pmatrix}
\eta&0&v\\L&v&0\\0&0&64\pi^2
\end{pmatrix},\qquad
\det J=64\pi^2\eta v\ne0.
\tag{8}
\]

For any homogeneous geometric Hessian \(H\), the complete multiplier/geometry Hessian has block form

\[
\mathcal H=\begin{pmatrix}H&J^T\\J&0\end{pmatrix},
\qquad \det\mathcal H=-(\det J)^2.
\tag{9}
\]

Its indefinite multiplier directions implement constraints on the Fourier contours. They are not propagating scalar masses. There is no nonzero homogeneous tangent \(\delta(v,L,\eta)\) with \(J\delta u=0\). Integrating \(\Lambda,\Sigma,\Theta\) gives the three delta functions, and the remaining \((v,L,\eta)\) integral has the ordinary Jacobian factor \(1/|\det J|\) at the constrained point. The real compensator values quoted below solve the constrained stationary equations; this finite delta-function evaluation does not establish a contour deformation or a nonperturbative measure for the full gravitational functional integral. This audits the finite homogeneous sector, including the compensators, rather than testing only a radius Hessian.

The same statement does not eliminate spacetime-dependent, zero-average radius fluctuations. Their leading local Hessian is calculated next. Nor does (9) replace a full five-dimensional Hamiltonian or gauge-fixed fluctuation analysis.

Our affine topological couplings and Fourier constraints intentionally fix geometric volumes. Omnia Sequestra's standard boundary prescription does not identify this choice with its generic nonlinear functions; its discussion explicitly warns that taking both functions affine loses the usual map to multiplier boundary data.[2, footnote 3] This note adopts a different, explicit ensemble. Its fixed-volume price and unselected small flux ratio are not concealed.

## 4. Added-field determinant and local reduced potential

One free five-dimensional Maxwell field has the Gaussian operator combination

\[
\Gamma_A^{(1)}=\tfrac12\operatorname{Tr}\log\Delta_1^{(5)}
-\operatorname{Tr}\log\Delta_0^{(5)}.
\tag{10}
\]

The second term is the Faddeev–Popov ghost. On a flat constant product it gives three real physical polarizations. Its finite winding term is exactly \(-3C/L^4\), where

\[
C=\frac{3\zeta(5)}{4\pi^2}.
\]

For an arbitrary constant product with curved four-metric the corresponding operator trace is \(\tfrac12\sum_n[\operatorname{Tr}_1\log(\Delta_1^{(4)}+k_n^2)-\operatorname{Tr}_0\log(\Delta_0^{(4)}+k_n^2)]\), with gauge zero modes and Wilson-line collective coordinates treated separately. Its first heat-kernel coefficients have rank three and total \(a_1=-R_4/2\). Thus the first finite curvature term is \(+R_4\zeta(3)/(16\pi^2L^2)\) per gauge field. The global zero-mode normalizations have not been used as a claim to the complete compact-space gravitational measure.

Define the invariant density \(D=V-\Lambda\), and the effective bulk density \(\rho=\rho_f+B-\Sigma\). The leading constant-product potential is

\[
U=\rho L+D\eta-\frac K{2L}(\eta-L)^2+\frac Z{2L}
-\frac C{L^4}\left[d+\left(\frac NT\right)^2\right],
\tag{11}
\]

\[
N=Z-K\eta^2,\quad T=N+\eta L(K+D),\quad
d=5+3N_V.
\]

The five ordinary-speed polarizations in \(d\) are the leading gravity contribution. The scalar term is the known fixed-metric principal determinant. Gravity mixing, curvature dependence and the altered theory's complete off-shell determinant are not silently supplied by this expression. The large-species limit below suppresses those unknown order-one contributions relative to the added free-field term, within a stated leading approximation.

The global Gauss–Bonnet coupling changes the auxiliary equation to

\[
U_\eta=\Theta\mathcal E_4-\Phi_\eta/v.
\tag{12}
\]

We take \(\Phi_\eta=0\) in the examples. The old condition \(U_\eta=0\) therefore no longer follows from the action. It has not been discarded by hand: the new topological term supplies its additional source.

The metric and local-radius equations retain

\[
U/L=R_4/(4\kappa_5^2),\qquad
U_L=R_4/(2\kappa_5^2),
\tag{13}
\]

because the intrinsic Gauss–Bonnet term has no local metric or radius variation in the stated sector.

## 5. An open positive-curvature interval with a positive radius Hessian

Set

\[
n=N/Z,\quad \tau=T/Z>0,\quad x=n/\tau=c_y^2>1,
\quad e=C/(ZL^3),\quad r=R_4L^2/(4\kappa_5^2Z).
\]

Differentiate at fixed \(\eta,D\), before imposing any global equation. Eliminating \(\rho\) with (13) gives

\[
\boxed{r=-\tau+eQ_d(x)},\qquad Q_d=5d+7x^2-2x^3.
\tag{14}
\]

For \(U_E=(L_{\rm ref}/L)^2U\), the standard positive Einstein–Hilbert radius normalization gives

\[
\boxed{m_\phi^2=\frac{2\kappa_5^2Z}{3L^2}
[n-eP_d(x)-2r]},
\qquad P_d=20d+42x^2-28x^3+6x^4.
\tag{15}
\]

Consequently, a strict positive-curvature, positive-radius-mass window is

\[
\frac\tau{Q_d}<e<
\frac{\tau(x+2)}{P_d+2Q_d}.
\tag{16}
\]

It exists precisely when \(xQ_d>P_d\). For positive \(d\), this requires

\[
\boxed{x>4,\qquad
d>\frac{x^2(8x^2-35x+42)}{5(x-4)}.}
\tag{17}
\]

The quadratic \(8x^2-35x+42\) is everywhere positive. The lower multiplicity threshold has numerical minimum \(333.882862\ldots\) at \(x=4.9103365\ldots\). At \(x=5\), the simple sufficient condition is \(d>335\).

This is an open inequality, not a cancellation imposed at one radius. It depends on both changes: the global auxiliary equation is modified, and the extra protected massless bosonic spectrum is present. It does not contradict the round-003 theorem, whose functional and auxiliary equation were different.

### An exact reference saddle

Choose

\[
N_V=332,\ d=1001,\ L=1,\ \eta=2,
\quad Z=4700C,\quad K=D=-4700C,\quad\rho_f=5956C,
\]

with \(B=\Sigma=0\). Then \(T=4700C>0\), \(N=23500C\), \(x=5\), \(\tau=1\), and \(e=1/4700\). The window is

\[
\frac1{4930}<\frac1{4700}<\frac7{31180}.
\]

The exact metric and radius equations give

\[
r=\frac{23}{470},\quad R_4=920\kappa_5^2C,
\quad U_E''=1720C>0,
\quad n-eP_d-2r=\frac{86}{235}>0.
\tag{18}
\]

The auxiliary equation is satisfied with

\[
\Theta\mathcal E_4=60C,\qquad
\Theta=360C/R_4^2.
\]

All three flux constraints are satisfied by the values in (6). The original \(\rho_f\) is positive. The compensators are determined by the stationary equations for those chosen geometric fluxes.

The example verifies the full finite homogeneous stationarity conditions and the leading fixed-\(\eta\) radius Hessian. It does not establish that the moderate-species example is valid to arbitrarily high loop momentum.

## 6. A controlled large-species limit and its costs

Hold \(x\) and \(\tau\) of order one, take \(d\to\infty\), and choose \(e\propto1/d\) inside (16). Then \(ZL^3\propto d\). At fixed \(\Lambda L\), canonical compact-scalar derivative vertices are small when

\[
\epsilon_X\sim\frac{(\Lambda L)^{5/2}}{\sqrt{ZL^3}}\ll1.
\tag{19}
\]

The finite prefactor of the square-root interaction is of order \(n-\tau\). This is a sufficient small-vertex check, not an inference of a scattering cutoff from a frozen-radius quartic. Radius-exchange cancellations remain relevant to physical scattering.

Gravity with many fields requires the species cutoff, rather than only \(M_5\):

\[
\Lambda_{\rm species}\sim(\kappa_5^2d)^{-1/3}.
\tag{20}
\]

This dimensional species scaling has established black-hole and quantum-gravity motivation.[4] The perturbative condition \(\kappa_5^2d\Lambda^3\ll1\) also bounds the induced Einstein coefficient and higher-curvature terms. For example, an induced five-dimensional \(R^2\) coefficient of order \(d\Lambda\) is small relative to Einstein gravity at momenta below \(\Lambda\) under the same condition. Finite curvature corrections to the winding potential are suppressed by \(|R_4|L^2\), and finite kinetic corrections relative to \(M_4^2\) by \(\kappa_5^2d/L^3\).

An intentionally extreme example uses

\[
d=10^{15}+1=5+3(333333333333332),\quad
e=1/(4.7d),\quad\kappa_5^2/L^3=10^{-40},\quad\Lambda L=100.
\]

It gives \(\epsilon_X\simeq0.00520\), \(\kappa_5^2d\Lambda^3\simeq10^{-19}\), and \(\Lambda_{\rm species}L\simeq2.15\times10^8\). The scalar winding energy is of order \(\sqrt{x}/L\), comfortably below the chosen cutoff. These numbers exhibit a controlled **formal leading EFT limit**. The enormous hidden gauge multiplicity is an explicit cost, not a realistic hidden sector already reconciled with cosmology or a known ultraviolet completion.

At fixed \(n=5\), the flux ratio can prescribe a much smaller positive \(r\). For example, the checker takes \(r=10^{-60}\) as an input and solves (14) for \(x\simeq4.7\); the radius mass bracket remains greater than \(0.7\). The microscopic \(K,Z\) and species count are not retuned for this solve; the global compensator changes \(D\), hence \(T\). The tiny number remains chosen boundary data. Its imposition is not an explanation of its value.

## 7. A massive Gaussian threshold, including its finite winding

Add one minimally coupled free real bulk scalar of positive mass \(M\). On a flat constant product, its entire Gaussian potential separates into a local bulk term and a finite winding term:

\[
\Delta B_{\rm DR}(M)=\frac{M^5}{120\pi^2},
\]

\[
W_M=-\frac{3}{4\pi^2L^4}\mathcal C(ML),\quad
\mathcal C(z)=\sum_{w\geq1}\frac{e^{-wz}}{w^5}
\left(1+wz+\frac{w^2z^2}{3}\right).
\tag{21}
\]

The displayed local finite coefficient uses dimensional regularization; power-divergent local terms in another regulator are also additive bulk densities. Their numerical values are scheme dependent and are absorbed by the same bulk compensator. Curvature-dependent threshold terms renormalize gravitational operators and are not erased by (5).

A space- or time-dependent vacuum transition is also not a constant shift in (5). It requires a history-dependent solution and compatible global boundary conditions. Omnia Sequestra analyzes such questions in its own model; those conclusions are not imported as a proof for (1).

Write \(c(z)=\mathcal C(z)/\zeta(5)\). The exact additional pressure and radius-Hessian kernels are

\[
Q_M=5c-zc',\qquad P_M=20c-8zc'+z^2c''.
\tag{22}
\]

Their individual winding summands are positive polynomials times \(e^{-wz}\). The equations become

\[
r=-n/x+e[Q_d(x)+Q_M],
\quad
m_\phi^2\propto n-e[P_d(x)+P_M]-2r.
\tag{23}
\]

The checker solves these equations at unchanged geometric fluxes and recomputes \(\Lambda,\Sigma,\Theta\). It checks \(ML=0,1,5,10,30\) algebraically around the reference leading saddle, and separately checks \(ML=1,5,10,30\) in the large-species controlled example with prescribed \(r=10^{-60}\). Every tested radius Hessian stays positive. The finite shift in \(x\) in the large-species examples is below \(10^{-13}\), while the bulk vacuum threshold can exceed the prescribed reduced vacuum energy by many orders of magnitude. No flux is readjusted during these threshold tests.

This is a nontrivial threshold calculation within the stated ensemble: it keeps the finite determinant rather than replacing the heavy field by a constant shift. It is not a proof of arbitrary interacting matter thresholds, all curvature operators, phase transitions, or all-loop stability of the radius potential.

The high-precision roots check the displayed leading equations. They do not assert that omitted quantum terms are smaller than \(10^{-60}\) relative to a natural vacuum scale. In this ensemble the global constraints prescribe the small geometric quantity; corrections to the local effective action would change the compensator saddle and must still be computed to establish a complete quantum solution. The large value \(\Theta\propto R_4^{-2}\) does not create local bulk vertices from an exactly topological term on the closed fixed-topology leaves, but its boundary and global consequences remain part of the uncompleted theory.

## 8. Local-mode audit and unresolved spectrum

| Sector | Established leading information | Remaining qualification |
|---|---|---|
| Local radius | Positive Einstein–Hilbert kinetic term and positive fixed-\(\eta\) Hessian in (16) | The altered full off-shell kinetic/action calculation has not been completed. |
| Compact scalar / graviphoton | \(T>0,N>0\); scalar principal speed \(N/T=x\); leading Proca mass \(2\kappa_5^2T/L^2>0\) | The exact round-003 AdS pole formula is not transplanted to this radiatively supported de Sitter background. |
| Nonzero KK modes | Principal gradients have positive signs; KK gaps dominate \(R_4\) and the weak-gravity background scales in the large-species hierarchy | A complete coupled determinant and constraint spectrum in the new action remains to be derived. |
| Added Maxwell fields | Exact Gaussian Maxwell operator with gauge ghosts; gauge-protected masslessness | Wilson-line zero modes are flat collective coordinates in the neutral EFT; charged UV states and cosmological populations are not specified. |
| Heavy test scalar | Positive mass and exact Gaussian product determinant | Its interactions and arbitrary heavy-sector completions are not covered. |
| \(\eta,\Lambda,\Sigma,\Theta\) and top forms | No local propagating modes after the rigidity constraints; complete finite homogeneous Jacobian and multiplier-contour calculation | This finite audit is not a full five-dimensional canonical quantization or Lorentzian boundary analysis. |

A quick alternative repair was also tested and rejected: adding only a topological curvature compensator to a classical spacelike \(F(X)\) product cannot yield healthy de Sitter space. The Einstein component difference gives \(R_4=4\kappa_5^2X F_X\). Positive \(R_4\) then needs \(F_X>0\), while the tangential scalar time-kinetic coefficient is \(-F_X/X\), so it has the wrong sign. The finite gauge winding stress is essential to the present leading construction.

The compact-scalar branch still has \(c_y>1\) and a nonanalytic square-root dependence at \(X=0\). Positivity and analyticity constraints on conventional Lorentz-invariant ultraviolet completions are relevant prior work.[5] Their hypotheses have not been checked sufficiently to turn that concern into a theorem about (1), and no acceptable ultraviolet completion is claimed.

## 9. What this does and does not accomplish

This round supplies an explicit action modification, a specified fixed-flux contour, an exact constant-shift identity for that ensemble, a complete finite homogeneous constraint audit, an open positive-radius-mass leading branch, a species-cutoff analysis and an added massive-field determinant with unchanged-flux threshold tests.

It does not predict the observed flux ratio, justify the enormous hidden species multiplicity, construct a complete Lorentzian cosmology, establish all-mode stability of the changed theory, or provide its full ultraviolet and off-shell quantum completion. The previous impossibility result was conditional on a smaller model; this construction evades its assumptions transparently. The remaining selection and quantum questions are substantive, not bookkeeping.

## Reproduction and sources

Run `python verify_global_completion.py`. The script differentiates the original reduced action before imposing global equations, verifies all reference stationarity conditions, checks the full finite bordered Hessian, and solves the massive-threshold equations at 80-digit precision. It writes `global_completion_results.json`; the captured run is `global_completion_output.txt`. These are symbolic and numerical checks, not a proof-assistant certificate or an official Commons verification.

1. N. Kaloper and A. Padilla, *Vacuum Energy Sequestering and Graviton Loops*, Phys. Rev. Lett. **118**, 061303 (2017), [arXiv:1606.04958](https://arxiv.org/abs/1606.04958). Full proposed Gauss–Bonnet mechanism and equations (8)–(13) read.
2. B. Coltman, Y. Li and A. Padilla, *Cosmological consequences of Omnia Sequestra*, JCAP **06** (2019) 017, [arXiv:1903.02829](https://arxiv.org/abs/1903.02829). Full global equations, footnote 3 and cosmological caveats read. This paper already discusses radiatively stable residuals and dependence on global histories/boundary data.
3. R. Bufalo, J. Klusoň and M. Oksanen, *Canonical formulation and path integral for local vacuum energy sequestering*, Phys. Rev. D **94**, 044005 (2016), [arXiv:1606.01282](https://arxiv.org/abs/1606.01282). Relevant canonical path-integral and boundary-state discussion read; no equivalence to the present measure is claimed.
4. G. Dvali and C. Gomez, *Species and Strings*, [arXiv:1004.3744](https://arxiv.org/abs/1004.3744). Primary abstract used for the dimension-dependent species scaling; the perturbative power counting in this note is independent.
5. A. Adams et al., *Causality, Analyticity and an IR Obstruction to UV Completion*, JHEP **10** (2006) 014, [hep-th/0602178](https://arxiv.org/abs/hep-th/0602178). Primary abstract used to identify the relevant ultraviolet-completion question, not as a proof against this model.

The source manifest records the primary PDFs retrieved for the broader symmetry-route audit. Supersymmetric compactification and sequestering have extensive prior literature; no novelty or priority claim is made for this completion or its ingredients.
