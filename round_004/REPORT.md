# Physics landmark research, round 004

> **Correction added in round 005, 11 December 2026:** the classical homogeneous flux constraints below cannot be imposed unchanged on a multiplier-dependent quantum effective action. The quantum curvature, zero multiplier-Hessian block and unchanged-geometry threshold interpretations are superseded. The conditional microscopic additive-shift identity and stated local potential algebra retain their original scope. See the [complete correction and recomputation](../round_005/vacuum_control/CORRECTED_GLOBAL_SADDLE.md).

**The strongest progress is on strong CP: an explicit gauged tree embedding and a cancellation of a specified two-loop vertex contribution. No full Physics Commons landmark has been solved.** The vacuum investigation has a stable positive-curvature window in a modified leading reduced model, together with an exact conditional vacuum-shift identity. The measurement investigation closes the apparatus-dependent law by adopting established Bell dynamics.

Willy Nilsson directed the research. ChatGPT performed the derivations, coding, literature checks and internal cross-review. Date: 11 December 2026. This report continues [round003](../round_003/REPORT.md); it does not change the scope of earlier claims.

## What changed

| Landmark | Gap addressed in this round | Result | Remaining full-problem obligation |
|---|---|---|---|
| Strong CP, PC-000002 | The small spurion had no explicit anomaly-free field-theory embedding | A renormalizable two-gauge-factor model, a stable scalar vacuum, an exact real colored determinant and matching to the previous quark benchmark | Compute its new messenger, gauge and scalar thresholds, its complete quality operators, and common-scale phenomenology |
| Strong CP, PC-000002 | An inverse-Yukawa mixed scalar/up correction could defeat the alignment argument | Three genuine vertex graphs reduce to a factorized one-loop product; the specified renormalized log-determinant suborder cancels | Electroweak-suppressed terms, other operators and higher orders remain; this is not a bound on the total physical angle |
| Cosmological constant, PC-000109 | The prior leading positive-curvature branch was unstable | A changed global action plus additional massless fields has an open positive local-radion window; fixed-flux additive vacuum shifts factor exactly | Explain the chosen flux ratios, establish the complete local quantum dynamics and obtain a viable Lorentzian cosmology |
| Measurement, PC-000308 | The prior selecting law was constructed for a particular apparatus | Established Bell configuration dynamics supplies one law for every finite interacting Hamiltonian, with an explicit programmed apparatus | This is an application of an existing interpretation; no new empirically discriminating or regulator-independent physical completion is supplied |

The named problems are the landmark entries in the retrieved Physics Commons catalogue. Their questions concern full physical explanations. A determinant identity, a stable radius, or a finite apparatus does not by itself answer those questions.

## 1. Strong CP: from an effective texture to specified fields

The previous benchmark reproduced the six quark Yukawa couplings and four CKM parameters at a common reference scale while keeping the tree determinant real. Its small parameter, ε, still appeared as an assumed symmetry-breaking spurion. We asked what happens when ε comes from an actual scalar field and the protecting symmetry is gauged.

The first simple gauging failed its color-anomaly test. The surviving construction uses U(1)_A×U(1)_T, with A=3(B−L) for Standard Model fermions and three right-handed neutrinos. It introduces two heavy down-type messengers and an exotic color triplet with the opposite hypercharge to the Nelson–Barr quark. The latter cancels the new gauge anomalies without permitting the dangerous neutral-scalar mass mixing that an ordinary down-type spectator would allow.

All 20 continuous anomaly sums vanish, including the mixed cubic sums involving both new gauge factors. The Standard Model weak-doublet parity test also passes. This check is explicit in the [embedding verifier](strong_cp_uv/verify_gauged_embedding.py); it is not an assertion that an arbitrary discrete charge assignment can be gauged.

The scalar potential is a sum of positive renormalizable terms. Its minimum has two CP scalars with a relative phase of π/2. All six physical scalar directions have positive quadratic curvature; the two zero directions are gauge orbits. This establishes a stable tree vacuum for the specified potential. It leaves the naturalness of the scalar hierarchy and the preservation of the potential under loops open.

The full down-type mass matrix has the structure

\[
\mathcal M_d=
\begin{pmatrix}
m&0&0\\
0&\lambda_DX&G(\eta)\\
H_FX^*&0&M_F
\end{pmatrix}.
\]

Its determinant is independent of the complex CP-breaking row G. Including the exotic spectator gives

\[
\det\mathcal M_{\rm colored}
=\det m_u\det m\det M_F\lambda_D\lambda_E|X|^2.
\]

On the stated positive-determinant, zero-bare-θ branch, the tree strong-CP angle vanishes. The weak mixing matrix is complex. Integrating out the messengers gives ε=〈X〉/M_* and the desired lower mixing row, with the wavefunction normalizations included explicitly.

For M_*=10^10 GeV and 〈X〉=10^6 GeV, a 90-decimal calculation diagonalizes the full 6×6 down-type matrix. Its light masses and CKM moduli agree with the previous effective 4×4 benchmark to approximately 3×10^−25. The weak Jarlskog invariant is approximately 3.25608×10^−5. This extremely small comparison error establishes the accuracy of this tree matching; it is not an experimental precision or a prediction of equally tiny quantum corrections.

The audit also finds a concrete source of new corrections. The abelian kinetic-mixing beta traces are nonzero: b_YA=12, b_YT=−8/3 and b_AT=16. Higgs–new-scalar portals therefore cannot be dismissed by observing that the Higgs has zero charge under the new factors. The messengers also have new Yukawa interactions. Their thresholds require their own calculation.

The [complete construction](strong_cp_uv/GAUGED_TREE_EMBEDDING.md) states the allowed operators and the unresolved hierarchy, spectator-abundance and domain-wall questions. Chiral gauge protection and anomaly-canceling spectators belong to the existing Nelson–Barr literature; the note credits that work. The proposed charge assignment and exact benchmark matching have been checked here, but novelty has not been established.

## 2. Strong CP: an actual cancellation replaces an unreliable estimate

The dangerous candidate from the mixed scalar/up sector contains an inverse down Yukawa. Consequently it cannot be bounded merely by observing that a polynomial flavor contraction is small. In our benchmark its two component invariants are approximately −1.686×10^−5 GeV and +7.706×10^−7 GeV. They do not vanish.

The [two-loop derivation](strong_cp_thresholds/TWO_LOOP_PORTAL_DERIVATION.md) studies a precise contribution: one scalar Yukawa, one scalar–Higgs cubic, one heavy-quark/Higgs Yukawa and two up Yukawas, at leading unbroken-electroweak order. Light masses and external momenta are zero in that matching expansion. The heavy scalar masses need not be widely separated from the vectorlike-quark mass.

There are six Higgs contractions for the forced fermion chain. Three are genuine one-particle-irreducible vertex graphs. Their SU(2) weights are −1,+1,−1. Before performing the integrals, their weighted sum obeys

\[
-I_A+I_B-I_C=-T I_0,
\qquad
T=\int\frac{d^dk}{(k^2)^2}.
\]

The right side is a factorized one-loop product. Although T is scaleless in dimensional regularization, setting it to zero immediately would conceal the ultraviolet and infrared subtraction issue. Keeping those parts separate shows how the product is removed by the cross term in the logarithm of the determinant, with corresponding counterterms. The common scalar propagator can be retained inside the outer integral, so the reduction is not restricted to an infinitely heavy scalar.

This calculation addresses the specified vertex contribution. It does not include every contribution to the physical θ angle. In particular it leaves electroweak-suppressed matching, chromodipoles and other effective operators, complete higher-loop terms, and the extra fields in the new gauged embedding. The two advances in this round cannot be multiplied together into an all-orders solution: the additional UV fields create interactions absent from the vertex calculation.

The [verifier and numerical output](strong_cp_thresholds/portal_results.json) record the graph enumeration, tensor weights, integrand identity, dimensional bubble relation, determinant cancellation and benchmark invariants. Feynman-rule and completeness assumptions remain subject to expert review; passing symbolic identities alone is not an independent field-theory verification.

## 3. Vacuum energy: a stable branch after a genuine change of theory

Round003 established an instability within a specified leading bosonic model. Repeating the old stationary-point search could not evade that result. This round changes the global action and adds a protected massless sector, while preserving the previous result for its original assumptions.

The new construction uses rigid compensators enforced by form fields, with explicit Fourier contours in a Euclidean fixed-flux ensemble. On the homogeneous S^4×S^1 family, its three global constraints determine the four-volume, circle size and auxiliary constant. An additive leaf vacuum term δV and an additive bulk vacuum term δB change the partition function only by

\[
Z[V+\delta V,B+\delta B]
=e^{-\delta V\Phi_Q-\delta B\Phi_1}Z[V,B].
\]

The factor cancels from normalized observables in that fixed sector. This is an exact conditional identity. Changes to masses, couplings, curvature operators or relative weights of flux sectors are not additive constants of that form and are not removed by this argument.

In the leading local-radion calculation, let x=N/T>1 describe the anisotropic scalar coefficient, τ=T/Z>0, d count the ordinary bosonic polarizations, and e=C/(ZL³). Positive curvature and positive local-radion mass require an overlapping interval for e. The overlap exists precisely when

\[
x>4,\qquad
d>\frac{x^2(8x^2-35x+42)}{5(x-4)}.
\]

At x=5 the threshold is d>335. A reference point with d=1001, supplied by 332 additional free bulk U(1) fields plus the ordinary gravitational polarizations, has the strict interval

\[
\frac1{4930}<e<\frac7{31180}.
\]

The choice e=1/4700 is inside it. All homogeneous stationarity equations of the specified modified action hold, and the leading fixed-η Einstein-frame radial Hessian is positive. Thus this is an open window rather than a single cancellation point.

The construction also treats a free massive scalar: its Gaussian local vacuum term and its finite winding term are handled separately, with the latter recomputed. A separate large-species scaling example checks the species cutoff and loop-expansion parameters. The very large field multiplicity needed for that explicit hierarchy is a cost of the construction, not a phenomenologically established sector.

The decisive unresolved issue is visible directly in the global equations:

\[
R_4^2=6\Phi_G/\Phi_Q.
\]

The curvature is supplied through flux data. The conditional shift identity protects it within that ensemble, but it does not select the observed tiny ratio. Full off-shell quantum stability, the altered theory's complete local spectrum, boundaries, and a Lorentzian cosmological history also remain. See the [vacuum research note](vacuum/GLOBAL_COMPLETION.md) and [checked reduced-action output](vacuum/global_completion_results.json) for the action, contour prescription and exact scope.

Sequestering, Gauss–Bonnet compensators and Casimir stabilization have substantial prior literature. The notes compare against those constructions rather than claiming that an arbitrary affine form coupling inherits every result of Omnia Sequestra.

## 4. Measurement: the broad finite model is complete by adopting known dynamics

The previous apparatus required a specially chosen selecting stochastic equation. The new [measurement note](measurement/RESEARCH_NOTE.md) replaces that postulate with established Bell configuration dynamics. The universal wavefunction evolves unitarily. A single actual spatial occupation configuration follows transition rates fixed by the wavefunction, Hamiltonian and a fixed configuration basis. That same rule applies to the system, clock, device and environment.

For every finite interacting Hamiltonian, the Born configuration distribution is equivariant: if it holds initially, the dynamics preserves it. Existing mathematical results establish the corresponding jump process; the note supplies the finite-case node and non-explosion arguments. Initial quantum equilibrium remains a postulate. It is not derived as a universal attractor.

The explicit implementation has one autonomous, time-independent 192-dimensional Hamiltonian. An initial program bit selects an X or Z measurement. Across twelve program/input combinations and 14,400 synthetic trajectories, the output frequencies agree with the Born predictions within 1.25 sampling standard deviations, and the three redundant record bits always agree. This checks an apparatus implementation of an existing theory. It is not experimental evidence or a new interpretation of quantum mechanics.

The exploration also rejected a tempting extension. If an actual hidden configuration can be read noninvasively by a classical controller and then fed back into the wavefunction, an explicit entangled two-qubit protocol permits signalling. Bob obtains a zero record with probability one or one half depending on Alice's local choice, despite initially identical reduced density matrices. Ordinary quantum copying and feedback gives the same answer for both choices. The [feedback calculation](measurement/verify_feedback.py) identifies the extra assumption that creates the defect.

The finite Bell completion supplies precise definite records and ordinary quantum statistics. It also changes the earlier collapse hypothesis, remains nonlocal in the Bell sense, and supplies no new prediction within quantum equilibrium. It therefore closes a model-construction gap while leaving no basis for claiming a newly solved landmark.

## Verification, publication and the next decisive calculation

Run `python round_004/run_all.py` from the repository root after installing the pinned requirements. It executes five scripts and records their actual stdout and generated JSON. The combined GitHub workflow includes all previous rounds as well. This is numerical and symbolic reproduction, not Lean compilation, external peer review or an official Physics Commons verdict.

The [claim registry](claim_registry.json) separates exact identities, specified-model constructions, adopted prior art and unresolved physical claims. The [review record](REVIEW.md) documents internal checks and qualifications. The research log and provenance record are partial reconstructions; they are not represented as a complete conversation/tool export.

Strong CP remains the most concrete route to pursue. It now has specified fields, a stable tree vacuum and a realistic quark matrix. The next decisive calculation is the complete leading nonzero quantum correction for that **same** gauged model, including its new messenger and gauge interactions, with higher-dimensional operators and experimental constraints evaluated in one parameter region. Until that is done, the total |θ|<10^−10 claim remains open. This round is published as research progress, without a full-solution submission to Physics Commons.
