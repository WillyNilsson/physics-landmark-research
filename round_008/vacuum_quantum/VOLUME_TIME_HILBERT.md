# A positive Hilbert-space realization of volume time, and its selection problem

**12 December 2026. Project direction: Willy Nilsson. Derivation, code and internal review: ChatGPT.**

This note replaces the round-007 positive Euclidean fixed-total-volume proposal with a precisely defined Lorentzian minisuperspace. It constructs a self-adjoint Hamiltonian on a positive Hilbert space, proves exact insensitivity to an additive vacuum coefficient at unchanged initial geometric state, and identifies the state data still required for small curvature. A second note calculates a finite massive-field threshold that survives this protection.

This is a changed four-dimensional flat-FLRW test model. It does not complete the earlier five-dimensional compactification, the inhomogeneous gravitational constraints, a positive Euclidean gravity measure, or PC-109. Unimodular Schrödinger evolution and its self-adjoint extension families are established prior work. The results below are a concrete project construction and exact deductions within it; historical novelty is not certified.

## 1. Declare the clock, spatial topology, measure and domain

Take a cubic three-torus whose three coordinate periods are one, with metric

\[
 ds^2=-N(t)^2dt^2+a(t)^2\delta_{ij}dx^idx^j,
 \qquad v=a^3>0.
\]

The volume v is the physical volume of the whole torus, not the volume of an arbitrarily resized fiducial cell. Set reduced Planck mass M and \(\hbar=1\). After the Einstein boundary term is handled in the usual FLRW reduction, the pure-gravity plus constant-density action is

\[
 S=\int dt\left[-\frac{M^2}{3Nv}\dot v^2-NvB\right].
 \tag{1}
\]

We **define** the original fixed-volume-form version of the reduced theory by prescribing

\[
 dT=Nv\,dt,
 \tag{2}
\]

and varying its reduced action at fixed T. In this definition, T is the elapsed four-volume evolution label. We do not vary a lapse afterwards and impose a second Hamiltonian constraint. The action and canonical quantities are

\[
 S=\int dT\left[-\frac{M^2}{3}(v')^2-B\right],\qquad
 p_v=-\frac{2M^2}{3}v',\qquad
 H_B=-\alpha p_v^2+B,\qquad \alpha=\frac3{4M^2}.
 \tag{3}
\]

This is a definition of a quantum reduction; it is not asserted equivalent to every quantization of covariant Henneaux-Teitelboim gravity. Buchmüller and Dragon distinguish a prescribed volume form and its Schrödinger description from their covariant three-form boundary-state construction, and leave the small cosmological constant as state data [1]. Daughton, Louko and Sorkin already study unitary Friedmann minisuperspaces with four-volume time and self-adjoint boundary conditions [2].

The Hilbert space and primary domain are

\[
 \mathcal H=L^2((0,\infty),dv),\qquad
 \mathcal D(K_D)=H^2(0,\infty)\cap H^1_0(0,\infty),\qquad
 K_D=-\frac{d^2}{dv^2},\qquad H_B=-\alpha K_D+B\mathbf1.
 \tag{4}
\]

The Dirichlet half-line Laplacian is nonnegative and self-adjoint. The unitary sine transform diagonalizes it as multiplication by \(k^2\) on \(k>0\). Thus H_B is self-adjoint on the same B-independent domain, and

\[
 U_B(T)=e^{-iBT}e^{i\alpha K_DT}
 \tag{5}
\]

is unitary in an ordinary positive Hilbert norm. Its Hamiltonian is unbounded below, as expected from the sign of the FLRW volume kinetic term. Self-adjointness still gives unitary evolution. We do **not** infer a convergent conventional Euclidean heat kernel \(e^{-\tau H_B}\), a positive Euclidean measure, or reflection positivity from (5).

The excluded variables are also explicit: anisotropy, inhomogeneous metric and matter modes, a dynamical clock sector, and all ordering alternatives to (4). These are additional physics, not proved harmless by the reduction.

## 2. What the shift identity means physically

At fixed initial density operator \(\rho_0\), fixed domain, and any bounded geometric observable A,

\[
 \operatorname{Tr}\bigl(U_B(T)\rho_0 U_B(T)^\dagger A\bigr)
 =\operatorname{Tr}\bigl(U_0(T)\rho_0 U_0(T)^\dagger A\bigr).
 \tag{6}
\]

This is exact for every real B. Volume v may fluctuate in the state. The interval T is an external evolution label, so it is not the fluctuating half-volume observable in the round-007 positive-measure obstruction. There is no conditioning of a positive Euclidean probability measure on a fluctuating total volume.

Classically, write Hubble expansion with respect to proper time as \(H_{\rm Hub}=\dot a/(Na)\). Equations (2)–(3) give

\[
 p_v=-2M^2H_{\rm Hub},\qquad
 \rho_{\rm eff}=3M^2H_{\rm Hub}^2=\alpha p_v^2.
 \tag{7}
\]

If \(\lambda=-H_B\) denotes the constant energy-density integration parameter, then \(\rho_{\rm eff}=\lambda+B\). In the quantum model the vacuum curvature spectral operator is therefore

\[
 \widehat\rho_{\rm eff}=\alpha K_D,
 \qquad \widehat R=\frac4{M^2}\widehat\rho_{\rm eff}.
 \tag{8}
\]

An additive change of B shifts the spectral distribution of \(\lambda=-H_B\), while leaving the geometry state and (8) unchanged. Holding the numerical distribution of \(\lambda\) fixed instead is a different boundary-state prescription. Equations (6)–(8) do not establish invariance in that different ensemble. Padilla and Saltas emphasize the importance of such choices in evaluating claimed unimodular solutions of the cosmological-constant problem [3].

## 3. A sharp curvature versus state-width bound

For a normalized Dirichlet wavefunction with finite \(E=\int|\psi'|^2dv\) and \(S=\int v^2|\psi|^2dv\), completing a square gives, for every \(b>0\),

\[
 0\leq\int_0^\infty\left|\psi'+\left(bv-\frac1v\right)\psi\right|^2dv
 = E+b^2S-3b.
 \tag{9}
\]

The identity first holds on a smooth Dirichlet core; the half-line Hardy inequality and closure extend the inequality to the stated form domain. Minimizing the quadratic in b gives

\[
 ES\geq\frac94,
 \qquad
 \boxed{\langle\rho_{\rm eff}\rangle\langle v^2\rangle\geq\frac{27}{16M^2}},
 \qquad
 \boxed{\langle R\rangle\langle v^2\rangle\geq\frac{27}{4M^4}}.
 \tag{10}
\]

The constants are sharp. Equality holds for the normalized family

\[
 \psi_b(v)=\frac{2b^{3/4}}{\pi^{1/4}}v e^{-bv^2/2},\qquad
 \langle K_D\rangle=\frac{3b}{2},\qquad
 \langle v^2\rangle=\frac3{2b}.
 \tag{11}
\]

For mixed normal states the same bound follows by decomposing the state, applying (10) to each component, and using Cauchy-Schwarz. This is a lower bound involving the **uncentered second moment** \(\langle v^2\rangle\), not a claim about a sharply measured volume or its variance. M, v and \(\rho\) carry their ordinary dimensions; in particular v has units of length cubed.

There is no normalizable zero-curvature eigenvector: \(K_D\psi=0\) implies an affine function, and the only affine Dirichlet function in \(L^2(0,\infty)\) is zero. Nevertheless arbitrarily small positive mean curvature is attainable by taking \(b\to0\), with a correspondingly broad volume state. The theorem supplies a relation, not the observed curvature or a preferred b.

The choice of self-adjoint extension matters. A Robin domain \(\psi'(0)=h\psi(0)\) is also self-adjoint. For \(h<0\), \(\sqrt{-2h}\,e^{hv}\) is a normalizable eigenstate of \(-d^2/dv^2\) with eigenvalue \(-h^2\). Positive Hilbert norm and unitary evolution by themselves therefore do not force the nonnegative curvature spectrum in (8). That spectrum follows from our selected Dirichlet domain. Neumann boundary conditions have a different sharp constant, \(ES\geq1/4\). A finite nonzero h introduces a boundary scale. We do not select h dynamically.

## 4. Evolution does not concentrate curvature near zero

The complete evolved state corresponding to (11) is

\[
 \psi_b(v,T)=e^{-iBT}\frac{2b^{3/4}}{\pi^{1/4}}
 \frac{v}{z^{3/2}}\exp\left[-\frac{bv^2}{2z}\right],
 \qquad z=1-2i\alpha bT.
 \tag{12}
\]

The branch is the one continuous from T=0. Its norm is one,

\[
 \langle v^2\rangle_T=\frac{3|z|^2}{2b},\qquad
 \langle K_D\rangle_T=\frac{3b}{2}.
 \tag{13}
\]

The full curvature spectral distribution is conserved, not only its mean. For (11), the probability below \(\rho_*\geq0\) is

\[
 \Pr(\rho_{\rm eff}\leq\rho_*)
 =\operatorname{erf}(x)-\frac{2x}{\sqrt\pi}e^{-x^2},
 \qquad x=\sqrt{\frac{\rho_*}{\alpha b}}.
 \tag{14}
\]

It is independent of T and B. Free unitary volume-time evolution cannot turn an initially high-curvature spectral distribution into a low-curvature one. This statement concerns the operator (8) in this autonomous vacuum model; adding interactions changes which operator represents curvature and requires a new calculation.

Nor is a scale-free normalizable state available as an automatic initial prescription. The unitary dilations \((D_s\psi)(v)=\sqrt{s}\psi(sv)\) preserve the Dirichlet theory and rescale \(\langle K_D\rangle\) by \(s^2\). If a normal density operator were invariant under all dilations, its volume probability measure would assign the same mass to every disjoint interval \([e^n,e^{n+1})\), \(n\in\mathbb Z\). Finite normalization would force all these masses to zero, contradicting total mass one. Thus neither a pure nor a mixed normal dilation-invariant state exists on the positive half-line.

A proposed imaginary-time filter is a different, nonunitary state prescription. Even that has no normalized zero-curvature endpoint here: applying \(e^{-\tau\alpha K_D}\) to (11) and renormalizing replaces b with \(b/(1+2\alpha b\tau)\). The curvature tends to zero while the volume distribution escapes every bounded interval. There is no normalizable limiting zero-curvature state. A finite filtering time supplies another free scale.

## 5. Relation to the earlier obstruction and next obligation

This model realizes the volume-time escape from the round-007 reflection obstruction with an actual FLRW kinetic action and a fully stated physical Hilbert space. It shows why that obstruction is conditional: Lorentzian unitary evolution at prescribed T does not obey the positive Euclidean tilted-volume hypotheses. It does not retroactively make the failed Euclidean fixed-volume construction positive.

The remaining selection problem is now explicit. The domain, initial geometry state, topology, matter content and quantization choice are data. Small curvature can be represented consistently, but the model does not predict the required state. A recent connection-representation study uses different basic variables and regularity conditions to constrain its curvature sectors [4]; its conclusions are not transferred to the present metric-volume quantization.

The finite-threshold calculation in [CASIMIR_RESPONSE.md](CASIMIR_RESPONSE.md) adds another limitation. A genuine massive-field determinant contributes a nonconstant function of volume. That function changes observable evolution even though its additive bulk piece is exactly removed by (6).

## Primary sources and verification

1. W. Buchmüller and N. Dragon, [*The cosmological constant as a boundary term*](https://arxiv.org/abs/2203.15714), sections 4–5. Read the actual fixed-volume-form versus covariant boundary-state distinction; no full-theory equivalence is inferred.
2. A. Daughton, J. Louko and R. D. Sorkin, [*Initial conditions and unitarity in unimodular quantum cosmology*](https://arxiv.org/abs/gr-qc/9305016), equations (3)–(7) and the self-adjoint-extension discussion. Their positive-spatial-curvature model and our flat model are distinct; the half-line construction and its domain issue are established.
3. A. Padilla and I. D. Saltas, [*A note on classical and quantum unimodular gravity*](https://arxiv.org/abs/1409.3573). Cited for the interpretation and boundary-prescription issue, not as a proof of our inequality.
4. S. Yamashita, [*Unimodular quantum cosmology in the connection representation: A minimal model*](https://arxiv.org/abs/2602.19704). Read the action, reduction and representation qualifications. Our result does not claim their quantum model is identical to (4).

[verify_unimodular_hilbert.py](verify_unimodular_hilbert.py) checks the reduced Legendre transform, exact Schrödinger solution, Gaussian normalizations, sharp-bound saturation, Robin counterexample, sine-transform spectrum and differential response identity. The probability and self-adjointness arguments are analytical proofs above; numerical examples supplement them. The program is not a Lean formalization.
