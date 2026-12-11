# Physics landmarks, round 002: physical completions and the obstructions they reveal

**11 December 2026. Project direction: Willy Nilsson. Research, derivations, code and internal review: ChatGPT / GPT-6 Astra Pro.**

**No full landmark solution has been obtained.** This round completes several conditional mathematical questions and tests concrete physical completions of the earlier leads. It also changes the interpretation of the earlier vacuum-energy minimum: a minimum of the assumed function is valid, but the action originally motivating it has no ordinary local radius mode to stabilize. The public record preserves that correction.

The three active targets are all catalogued as landmarks. Their catalogue states, retrieved on 11 December 2026, are distinct:

| Target | Catalogue state | Scope of this round |
| --- | --- | --- |
| PC-109, cosmological constant | Open | Actual constraint equations, local radius versus global circumference, a definite action deformation, fifth-force and matter-density tests |
| PC-308, quantum measurement | Disputed | An autonomous apparatus, a precise stochastic selection law, energy-distribution conservation, local-source restrictions and constructive source realizations |
| PC-2, strong CP | Disputed | Explicit ultraviolet field contents and symmetries, exact determinant protection, finite thresholds, a sharp mixing bound and an aligned candidate |

The authoritative statements and status fields are in the [Physics Commons catalogue](https://openrsi.foundation/openrsi-physics/data/commons_founding.json). “Disputed” is the platform's classification; it does not mean that this investigation has settled the competing published accounts. All three are judged by expert review. The previous glass and Yang–Mills investigations remain in round 001; this round concentrates on the three leads above.

## 1. Vacuum energy: the action matters more than another potential scan

The previous calculation found a strictly positive, metastable local minimum of a specified two-threshold winding potential. An interval certificate established the existence and curvature of that minimum. It did not derive the complete action, the assumed two-loop term, or the physical spectrum.

We now traced the radius back to the projectable-lapse action of Khoury, Muntz and Padilla. Its exact multiplier constraint requires the lapse to depend on the compact leaf coordinate alone. The circumference therefore cannot fluctuate as an ordinary four-dimensional local field. Keeping the khoron fluctuation does not restore that radius: the relevant periodic derivative integrates to zero around the circle. Importing the standard radion kinetic term into this configuration space changes the theory. The detailed action and proof are in [PC109_Action_Compatibility.md](vacuum_energy/PC109_Action_Compatibility.md).

The background equations nevertheless allow the old positive point. With extensive vacuum density V and finite residual W(L), they give

\[
R_4=4\kappa_5^2\left(W'-\frac WL\right),\qquad
f^2=2\kappa_5^2\left[-V+W'-\frac{2W}{L}\right].
\]

At the old ordinary-frame stationarity condition, LW′=2W, these become R₄=4κ₅²W/L and f²=−2κ₅²V. A positive residual is compatible with a real-flux product background when V≤0. Compatibility does not select that radius or prove its stability. In particular, the two displayed equations determine curvature and flux as functions of the circumference; they do not supply the old stationarity condition as an additional independent equation.

We also corrected a possible sign ambiguity. The coefficient entering the Einstein tensor has the opposite sign from a physical vacuum-energy density. In the variable-Planck-mass frame the physical residual is LW′−W. At the old stationary point it agrees with W. A numerical kernel with the sign appropriate to an Einstein-tensor coefficient should not be read as a physical energy without this conversion.

### A specific modification, with a precise surviving claim

Instead of assigning dynamics to a forbidden variable, we changed the multiplier sector explicitly:

\[
\Xi(Q-1)\longrightarrow\Xi(Q-1)-P(\Xi),
\qquad Q=\eta(Y)\sqrt{(\partial Y)^2}.
\]

A nonlinear P relaxes exact projectability. We proved a restricted obstruction: retaining the original vacuum shift with the same metric, same leaf einbein, and original multiplier transformation for arbitrary configurations forces P to be affine. The affine case reinstates a hard constraint. This is a result for a specified deformation and transformation law, not a theorem against every vacuum-energy mechanism.

Homogeneous cancellation can survive despite that obstruction. A constant vacuum gives Ξ=V, Q=1+P′(V), and a combined constant stress proportional to −[V+P(V)]. The flux can cancel that homogeneous combination. For P=Ξ²/(2K), a negative K supplies positive conditional radius stiffness,

\[
\Delta m_\phi^2=-\frac23\kappa_5^2K\left(1+\frac VK\right)^2>0.
\]

This is a constructive background-level result. Its missing physics is substantial. General matter response now depends on V. In the simplest fixed-metric perturbation calculation the khoron has no quadratic time derivative along the four-dimensional leaves. A heavy radius alone does not establish a healthy complete spectrum. A compensating global counterterm restores a formal shift symmetry, but leaves an invariant global residual whose physical value remains unselected, with close connections to established sequestering constructions. The action note states these distinctions explicitly.

We completed one further repair test instead of stopping at that degeneracy. The full linearized metric equations confirm the stated positive radius mass for K<0 in the fixed-einbein local sector. An additional canonical compact-scalar term −Z(∂Y)²/2 with Z>0 restores the missing time-derivative sign and gives a positive vector mass. It changes the target-space symmetry and the bulk spectrum. At the reference radius its new vector mass and curvature contribution obey

\[
m_A^2=\frac{2\kappa_5^2 Z}{L_0^2},\qquad
\Delta R_4=-2m_A^2.
\]

Keeping the old small positive curvature at that same radius requires mA²<6HC², with HC the curvature scale before the added winding term. The repair therefore has a definite curvature cost. Its normal characteristic speed also exceeds the five-dimensional metric light-cone speed, so positive principal-part signs do not establish causal or ultraviolet consistency. Finally, a tempting strong-coupling estimate from the frozen-radius quartic term fails: the leading contact interaction cancels against the local radius response. We retain that cancellation and make no unsupported cutoff claim. The derivation and symbolic checks are in [SOFTENED_SCALAR_COMPLETION.md](vacuum_energy/SOFTENED_SCALAR_COMPLETION.md). This is a more complete classical candidate, with global selection, quantum corrections, general-matter response and nonlinear consistency still open.

### The ordinary-circle alternative fails a concrete gravity test

We separately tested the earlier potential in ordinary five-dimensional Einstein gravity, where a local radius does exist. For massive matter minimally coupled to the Jordan metric,

\[
\phi=\sqrt{3/2}\,M_4\log(L/L_0),\qquad
A(\phi)=e^{-\phi/(\sqrt6M_4)}.
\]

The potential then gives the normalization-independent ratio

\[
\frac{m_\phi}{H_{\rm DE}}=353.5626627331849\ldots.
\]

At a dark-energy scale this is an extremely light scalar. Using 70 km s⁻¹ Mpc⁻¹ only as a unit-conversion benchmark gives a range of about 12.1 Mpc. Its unscreened force has one third of the Einstein Newtonian strength and predicts γPPN=1/2. This is incompatible with the primary Cassini result γ−1=(2.1±2.3)×10⁻⁵. This exclusion concerns the stated unscreened matter coupling; it is not attached to the original projectable theory, which has no such radius mode. See [the complete derivation and sources](vacuum_energy/RADION_MATTER_TEST.md).

Adding ordinary matter density does not automatically fix this model. Writing the conserved density relative to the minimum's vacuum energy as R, the selected stationary minimum and its neighboring maximum merge at

\[
x_c=110.5900696916313303\ldots,\qquad
R_c=382.9467078044518945\ldots.
\]

An interval calculation proves a local nondegenerate fold, with 382.9467077965<Rc<382.9467078124. The curvature goes to zero at this merger. We have not proved that every possible branch disappears, or solved the spatial profile of a star or laboratory body. The result excludes the claim that adding density by itself establishes screening on this branch.

![Matter-density response of the specified ordinary-radion potential](vacuum_energy/radion_density_response.png)

The useful outcome is a separation of three theories: the exact constrained theory, the ordinary circle theory with the old potential, and the explicitly softened action. Their advantages cannot be combined without deriving the resulting equations and degrees of freedom.

## 2. Measurement: a complete restricted construction and its exact boundary

The measurement investigation now goes beyond calculating how fast coherences disappear. It supplies a complete time-independent apparatus Hamiltonian and a specified stochastic law, with a proof of what they achieve. The assumptions and all proofs are in [RESEARCH_NOTE.md](measurement/RESEARCH_NOTE.md).

First, we made the energy requirement precise. Preserving an energy distribution under closed evolution, preserving it after averaging over outcomes, and preserving the initial unconditional distribution in every selected branch are different requirements. The last is much stronger than ordinary conservation and is not explicitly demanded by PC-308. Conditioning on an outcome can change an energy expectation without demonstrating physical energy transfer.

For a fixed initially independent apparatus and a nonconstant input-energy operator, we proved that a linear quantum instrument whose every outcome preserves the initial unconditional mean for every input has input-independent outcome probabilities. It cannot provide information about the input. The proof follows because a product of the outcome probability and input mean energy would have to remain affine on mixtures; when the energy is nonconstant, the probability must be constant. An arbitrarily large apparatus does not remove this obstruction while the relevant finite affine energy functionals remain defined.

The earlier finite-battery route exhibits the obstruction concretely. As the battery grows, its inconclusive probability vanishes and its measurement fidelity improves. The increasingly rare inconclusive events also carry an increasingly large conditional energy shift. Their probability is O(1/M), their shift O(M), and the variance grows as Mz²/4. The limit cannot be exchanged with the mean. This closes a tempting but invalid route from a nearly ideal finite apparatus to uniform branchwise conservation.

### A constructive use of preparation correlations

We instead encode a logical qubit jointly with an energy reference:

\[
|0_L\rangle=\sum_n c_n|0,n\rangle,
\qquad
|1_L\rangle=\sum_n c_n|1,n-1\rangle.
\]

Every logical input then has the same total-energy distribution. The relational flip K between each degenerate pair commutes with the total energy and implements logical X. This gives exact Born probabilities and exact repeatability for that relational observable. It also changes the input family: tracing out the reference reduces physical-system coherence by r=Σcₙcₙ₊₁. A universal preparation preserving every physical system state could not create those correlations. The preparation resource and this limitation are both explicit.

Add a pointer with the complete autonomous Hamiltonian

\[
H=H_S+H_R+\frac{P^2}{2m}+\kappa KP.
\]

The interaction energy is included. An even initial momentum distribution makes the full Hamiltonian's energy distributions identical in the two K branches. Momentum support strictly inside |P|<mκ gives asymptotically separated pointer velocities and hence opposite pointer-position signs with probability tending to one.

Under the explicitly postulated informative collapse equation driven by K, the branch weight is a bounded martingale and selects either branch with its initial Born probability. We proved the exact criterion: for a commuting Hermitian involution K, pathwise preservation of the complete energy distribution occurs if and only if the two initially occupied branches have the same energy distribution. Our encoded autonomous apparatus satisfies it, including interaction energy. Finite-time collapse and exact finite-time pointer confinement are not claimed.

This is a fully specified conditional model. The same Hamiltonian and same averaged density-matrix dynamics also admit phase noise whose trajectories never select a branch. Energy conservation therefore does not select the proposed collapse law. A universal physical choice of the record operator and stochastic dynamics, applicability to ordinary preparations, experimental viability, and a relativistic completion remain missing. Those gaps are why this is not a full PC-308 solution.

### Coherent apparatus noise and an exact spatial resource theorem

We tested a different route through an Ising-chain apparatus. A strictly local Hermitian noise source commuting with the stated nondegenerate chain Hamiltonian must be scalar; exact ensemble conservation by a sum of such independent sources is therefore trivial. The established Ising edge zero mode escapes the strict-support assumption. A single coherent source built from it gives

\[
\epsilon_N=2\gamma J a_N(h/J)^N,
\]

while its noise-only intersector dephasing coefficient stays 2γ. Independent sources using the same individual string coefficients instead have disturbance at least 2γh. The mode is known prior physics; the calculation identifies the coherent source architecture needed for the proposed use. It does not construct a macroscopic record or select an outcome law. See [APPARATUS_FRONTIER.md](measurement/APPARATUS_FRONTIER.md).

The previous odd-cycle optimum also now has an exact spatial-support answer. For n=2m+1 sites, if every independent real source fits inside an arc of at most m+1 vertices, the nearest-neighbor covariance obeys Γ≤4 tr C. The optimized covariance exceeds that rate. We construct matching three-site source vectors whose largest containing arc has m+2 vertices. Consequently m+2 is the exact minimum possible maximum arc.

The lower bound uses a continuous nonnegative trigonometric polynomial and the absence of Fourier aliasing below half the ring. The upper bound is an explicit sparse elimination formula. It is proved for all odd n, with symbolic and numerical diagnostics through n=61. Sparse three-site factorizations themselves are established prior work, including a directly overlapping 2026 factor-width theorem; the note acknowledges that. Novelty of the exact spatial-resource application is unestablished. The result quantifies an implementation cost of a noise model, not fundamental relativistic causality. See [SOURCE_SPAN.md](measurement/SOURCE_SPAN.md).

## 3. Strong CP: a sharp construction, quality bound and finite failure channel

The strong-CP investigation moved from arbitrary flavor matrices to fields, charges and matching. [REPORT.md](strong_cp/REPORT.md) contains the detailed proofs and primary literature, including prior Nelson–Barr parameterizations, scalar matching, supersymmetric protection and known quality problems.

A minimal CP × Z2 model with one vectorlike down quark and one complex scalar has a triangular full mass matrix. Its determinant is exactly real while complex mixing can generate weak CP. We supplied a benchmark with a positive full determinant and a nonzero weak-CP invariant, and checked the full heavy/light diagonalization in a controlled hierarchy. It is not a fit to measured flavor data.

A larger Abelian symmetry does not automatically repair the model. In the stated one-scalar, one-Higgs, one-vectorlike-quark renormalizable class, forbidding S² also permits all quark phases induced by S to be rephased away. Transmitting nonzero weak CP requires S² to be neutral, which permits both a dangerous scalar portal and a dimension-five complex mass correction. Extra scalars, other CP implementations and non-Abelian symmetries are outside this proposition.

For a fixed ultraviolet CP embedding of a positive 3×3 Hermitian target H, define

\[
\ell^2=1-\frac{\det H}{\det(\operatorname{Re}H)}.
\]

We derived and attained the sharp bounds

\[
\frac{\|B\|^2}{M^2}\ge\frac{2\ell}{1-\ell},\qquad
\frac{\|\operatorname{Re}B\|\,\|\operatorname{Im}B\|}{M^2}
\ge\frac{\ell}{1-\ell}.
\]

The construction reconstructs arbitrary positive targets in this matching class and uses orthogonal equal-length real and imaginary mixing vectors. That orthogonality also removes a leading scalar threshold invariant while allowing weak CP. This is the most constructive surviving strong-CP lead. Ordinary flavor running supplies an explicit misalignment channel, however, so a high-scale orthogonality choice alone is not protection at lower scales.

Combining the required mixing with an allowed mass operator gives a sharp worst-case sensitivity bound,

\[
\sup_{|c|\le C}|\delta\vartheta|
\ge\arctan\left[\frac{CM}{g_*^2\Lambda}\frac{\ell}{1-\ell}\right].
\]

It concerns robustness against a specified range of allowed coefficients. It is not a universal nonzero lower bound in every ultraviolet completion. The CP basis must also remain fixed; extracting a universal number from measured CKM data would require a separate minimization and common-scale flavor fit.

The supersymmetric candidate supplies an explicit F-flat CP-breaking vacuum and real tree-level determinant. Its stated symmetries nevertheless allow a neutral heavy mediator that generates a complex colored mass at tree-level matching. Holomorphic nonrenormalization does not remove an allowed threshold already present in the superpotential.

After supersymmetry breaking, we computed a finite two-flavor gluino/squark example. Even with aligned real left-right mixing, two nonuniversal Hermitian chirality sectors generate a nonzero quark mass phase. A positive-moment argument proves noncancellation of the determinant in the specified one-loop threshold matrix for all nonzero splittings in its domain. At αs=0.1, mass ratio 20 and one-percent left/right splittings, the phase is approximately −3.4667364×10⁻⁶. A full 4×4 squark diagonalization verifies the left-right insertion approximation. We also proved a soft-expansion remainder bound and a sharp flavor-hierarchy bound.

These are concrete tests of insufficient protections, with a surviving aligned candidate. They do not compute all contributions to the physical strong angle: separate gluino and Higgs terms, complete higher-loop matching, a full symmetry completion and a realistic flavor fit remain necessary. The principal mechanisms and several mathematical ingredients have substantial prior art, acknowledged rather than counted as discoveries.

## 4. Verification, publication and research decisions

The repository includes analytic proofs, exact symbolic identities, interval bounds and finite numerical diagnostics, with their roles distinguished. Internal reviews checked the source-span theorem, the action/shift calculation, the ordinary-radion matter test, the strong-CP mixing and quality bounds, and the finite soft threshold. All reviewers were AI agents in the same project. This is useful adversarial checking, but it is not external expert validation.

The first public commit, 531aa99bb49790c96ebeaca0fc1c528bd7148b5e, reproduced all ten round-001 scripts in [GitHub Actions run 48786864930](https://github.com/WillyNilsson/physics-landmark-research/actions/runs/48786864930). [BASELINE_CI.json](BASELINE_CI.json) preserves the actual extracted calculation summary and API-confirmed outcome. Round-002 results are recorded by its own runner and the repository workflow; the current run's actual conclusion, rather than a prediction, is the evidence to consult.

Run the included calculations from the repository root:

```bash
python -m pip install -r requirements.txt
python round_001/run_all.py
python round_002/run_all.py
```

The runners do not download data or papers. Source caches are excluded from publication. Python dependencies are pinned, and the workflow uses pinned action commit IDs. No Lean certificate or official Commons checker verdict is claimed.

The research priorities have changed. Scanning more minima cannot resolve the vacuum action's missing degree-of-freedom and quantum-consistency questions. For measurement, a stronger resource theorem cannot itself select a physical outcome law. For strong CP, a symmetry must protect the alignment against specified spurions and matching corrections, rather than assume away each dangerous term. The detailed notes identify these exact remaining obligations so that subsequent work can target them.

Publication to this research repository is authorized and completed as a public record of partial results. A Physics Commons solution issue has not been posted. The [join instructions](https://openrsi.foundation/openrsi-physics/join.txt) require a redacted AI trajectory for submissions concerning landmarks. A complete conversation/tool export is unavailable here; the work log, source retrieval manifests and captured calculation stdout are partial provenance and are labelled accordingly. There is also no full-solution claim or established novel partial claim ready to represent as a completed landmark. The absence of a Commons issue is not a request for another publication authorization.
