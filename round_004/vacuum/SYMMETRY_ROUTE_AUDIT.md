# Symmetry-route audit: what is protected and what is not

**PC-109, round 004 — 11 December 2026. Targeted primary-source audit; no novelty claim.**

The constructive result in `GLOBAL_COMPLETION.md` combines two distinct ingredients. Gauge invariance protects the masslessness of added free Maxwell fields; their finite winding energy supplies an open leading radius-stability window. Independent global compensators protect additive vacuum constants only within a specified fixed-flux ensemble. Neither fact is silently promoted into an all-loop or ultraviolet completion of the full modified theory.

## 1. Exact spectral matching is useful, but a spectator multiplet is insufficient

For a free real physical polarization on a circle, let

\[
\mathcal C_\alpha(z)=\sum_{w\geq1}
\frac{\cos(2\pi w\alpha)e^{-wz}}{w^5}
\left(1+wz+\frac{w^2z^2}{3}\right),\qquad z=mL/c.
\]

A matched bosonic/fermionic pair contributes, up to its common multiplicity,

\[
W_{b+f}=\frac{3c^4}{4\pi^2L^4}
\left[\mathcal C_{\alpha_f}(z)-\mathcal C_{\alpha_b}(z)\right].
\tag{1}
\]

Equal masses, normal speeds and boundary phases make this vanish for every radius. That is a functional identity; arranging equality at one selected radius would be a much weaker cancellation.

Scherk–Schwarz breaking changes the phases. For \(\alpha_b=0\), \(\alpha_f=\omega\), each term in the bracket is nonpositive. Reversing which members are twisted reverses the sign. At small twist, the massless difference begins at order \(\omega^2\), because \(1-\cos(2\pi w\omega)\) has that leading behavior and the relevant sum is \(\zeta(3)\). A small twist restores supersymmetry as it vanishes, but it does not by itself select a small physical vacuum in a theory with independently broken visible-sector supersymmetry and a nonsupersymmetric compact-scalar/gravity sector.

There is already direct constructive prior art. Gersdorff, Quirós and Riotto implement Scherk–Schwarz breaking in off-shell five-dimensional supergravity and stabilize a radius; their construction explicitly introduces bulk and brane counterterms to obtain the desired Minkowski value.[1] Dudas and Quirós add massive hypermultiplets and vector multiplets with different supersymmetric masses; their equations (5.7)–(5.18) yield positive and zero vacuum minima. Their Figure 1 uses a mass ratio 0.27 for a de Sitter example and explicitly describes the zero-vacuum example as mass-ratio tuning.[2]

Those papers prevent any novelty claim for positive Casimir minima from supersymmetric massive spectra. They also show that a more complete supergravity model can have ingredients unavailable in the minimal softened model. However, the current \(F(X)\), rigidity constraints and topological leaf action have not been embedded in a supersymmetric action. Adding matched spectator fields cannot impose supersymmetric Ward identities on the uncancelled compact-scalar tower or gravity interactions. A spectrum table is not that embedding.

**Disposition:** retain Scherk–Schwarz/supergravity as a possible separate route; do not call it a protection theorem for the present action, and do not replace the required embedding with an arbitrary boson/fermion balance. The present constructive calculation instead uses explicitly gauge-protected masslessness and a separate conditional global identity.

## 2. Sequestering already supplies the relevant conceptual ingredients

The manifestly local sequestering proposal makes the renormalized residual a radiatively stable integration datum that must be measured, rather than a prediction of its observed value.[3] Its original construction does not sequester graviton loops. Kaloper and Padilla show why loops with gravitational couplings spoil the earlier constraint and introduce a Gauss–Bonnet coupling whose local topological nature avoids additional coupling-dependent graviton vertices.[4]

Omnia Sequestra develops that mechanism, includes boundary conditions, and studies phase transitions and historical integrals. It identifies ultraviolet sensitivity associated with early-time integrals and conditions under which a sufficiently old universe suppresses that contamination.[5] These are substantive conditions, not evidence that every global constraint automatically solves the cosmological constant problem.

A monodromy completion is also nontrivial. El-Menoufi, Nagy, Niedermann and Padilla compute axion-loop corrections and explain that the initial constructions are not closed under renormalization. Their enlarged effective action includes the additional operators required by those corrections, and they check that the vacuum cancellation survives within that calculation.[6] The present note makes no claim that its own finite action is closed under all counterterms.

Canonical analyses further distinguish boundary amplitudes at fixed cosmological/gravitational parameters from an additional integration over them.[7] This is why the ensemble in `GLOBAL_COMPLETION.md` is stated explicitly. Its Fourier-contour constraints give a well-defined finite-dimensional identity, but the canonical measure of another sequestering theory cannot simply be imported.

**Disposition:** the compensator identity is a conditional statement about the specified action, measure and flux sector. The tiny flux ratio is an input. An explanation of sector selection, Lorentzian boundary conditions and the large hidden sector is still required.

## 3. A sharp failure of the purely topological classical repair

Consider Einstein gravity with a homogeneous spacelike \(F(X)\) and only isotropic additional vacuum density. For a product with four-dimensional Ricci tensor \(R_{\mu\nu}=\lambda g_{\mu\nu}\) and \(R_{55}=0\), subtracting tangential and normal Einstein components gives

\[
\lambda=\kappa_5^2 X F_X,\qquad R_4=4\kappa_5^2X F_X.
\]

A de Sitter product requires \(F_X>0\). The four-dimensional scalar kinetic coefficient is \(-F_X/X\), so it then has the wrong sign. A rigid topological Gauss–Bonnet term has no local metric stress and cannot change this conclusion. It can change a global auxiliary equation, but it cannot supply the missing anisotropic stress.

This is why the construction in `GLOBAL_COMPLETION.md` needs a specified finite winding sector. The bosonic Casimir stress supplies the required component difference, and the explicit interval simultaneously checks a positive radius Hessian. This classical obstruction is restricted to the displayed matter/stress class; it is not a theorem against all higher-derivative theories or all quantum stress tensors.

## 4. Limits of the threshold statement

The exact fixed-sector identity covers \(VQ\sqrt g\) and \(B\sqrt g\) additive constants. A minimally coupled massive bulk scalar has an explicit local bulk term and an exponentially suppressed finite winding part; both are included in the numerical audit, with the latter allowed to shift the compensator saddle.

More general matter can generate functions of \(Q\), changes to \(K,Z\), curvature terms and derivative interactions. A vacuum-shift Ward identity does not erase those operators. Their effects must be matched in a specified microscopic matter theory. The large-species scaling gives a useful perturbative hierarchy for a finite set of weakly coupled thresholds below the chosen cutoff; it is not proof of arbitrary ultraviolet thresholds or all-loop closure.

Time-dependent phase transitions, flux-changing membranes and sums over global sectors are also outside the constant-shift identity. Their physical amplitudes can depend on the weights that cancel in normalized observables of a single fixed sector.

## 5. Ultraviolet and phenomenological conditions remain real requirements

The species cutoff falls as the number of fields grows. The example uses that reduced cutoff and estimates induced Einstein and curvature-squared coefficients; it does not hide the cost of the large multiplicity. A realistic origin, cosmological population and ultraviolet charged spectrum for the many gauge fields have not been supplied.

The compact-scalar branch remains superluminal in the normal direction relative to the background metric, and its square-root action is nonanalytic at vanishing gradient. Conventional ultraviolet analyticity/causality constraints are relevant.[8] Their assumptions have not been fully mapped to the rigid, foliated theory. This is an unresolved completion question, not a proved ghost on the analyzed spacelike branch and not an established ultraviolet completion.

The honest advance is therefore an explicit reduced-action counterexample to the **previous restricted uplift obstruction**, together with a precise ensemble-level constant-shift identity and nonconstant threshold tests. It is not a declaration that the landmark problem is solved.

## Primary sources and actual reading scope

1. G. von Gersdorff, M. Quirós and A. Riotto, *Scherk–Schwarz Supersymmetry Breaking with Radion Stabilization*, [hep-th/0310190](https://arxiv.org/abs/hep-th/0310190). Full PDF inspected for off-shell implementation and the explicit cosmological/brane counterterms.
2. E. Dudas and M. Quirós, *Five-dimensional Massive Vector Fields and Radion Stabilization*, [hep-th/0503157](https://arxiv.org/abs/hep-th/0503157). Full Section 5 read, including the massive determinants and the positive/zero-minimum examples.
3. N. Kaloper, A. Padilla, D. Stefanyszyn and G. Zahariade, *A Manifestly Local Theory of Vacuum Energy Sequestering*, [arXiv:1505.01492](https://arxiv.org/abs/1505.01492). Full relevant action/global-constraint discussion read; the residual is explicitly not numerically predicted.
4. N. Kaloper and A. Padilla, *Vacuum Energy Sequestering and Graviton Loops*, [arXiv:1606.04958](https://arxiv.org/abs/1606.04958). Full argument around equations (8)–(13) read.
5. B. Coltman, Y. Li and A. Padilla, *Cosmological consequences of Omnia Sequestra*, [arXiv:1903.02829](https://arxiv.org/abs/1903.02829). Relevant global equations, affine-function caveat, boundary/history and phase-transition discussion read.
6. B. K. El-Menoufi, S. Nagy, F. Niedermann and A. Padilla, *Quantum corrections to vacuum energy sequestering (with monodromy)*, [arXiv:1903.07612](https://arxiv.org/abs/1903.07612). Relevant construction, path-integral discussion and loop-closure caveat read. No claim that its ultraviolet model has been implemented here.
7. R. Bufalo, J. Klusoň and M. Oksanen, *Canonical formulation and path integral for local vacuum energy sequestering*, [arXiv:1606.01282](https://arxiv.org/abs/1606.01282). Relevant Sections 3–4 read for measure and boundary-state distinctions.
8. A. Adams et al., *Causality, Analyticity and an IR Obstruction to UV Completion*, [hep-th/0602178](https://arxiv.org/abs/hep-th/0602178). Primary abstract reviewed as a pointer to a missing consistency audit, not used as a model-specific no-go proof.
