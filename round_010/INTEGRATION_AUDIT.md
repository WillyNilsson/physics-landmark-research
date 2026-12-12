# Round010 integration audit

12 December 2026. Research directed by Willy Nilsson. Internal integration
audit by ChatGPT, GPT-6 Astra Pro.

## Conclusion

The completed branch results can be reported together without a new total
strong-angle or cosmological-constant claim. Their proof notes generally
preserve the necessary distinctions. The most consequential progress is:

- A finite scalar-quality direct-matching bound at the specified one-loop
  vacuum, including renormalizable fermion transport.
- Closure of the ordinary-electroweak two-loop **zero-momentum mass-phase**
  inventory at the aligned reference boundary, with the numerical crossed
  value inherited unchanged.
- A genuine continuum theorem for the **geometry coordinate** on a fixed
  positive volume interval with finitely many oscillator channels, together
  with state restrictions and counterexamples identifying what cannot be
  inferred from it.

The two landmark problems remain open. No new external acceptance,
proof-assistant certificate or historical novelty certification follows
from these results or from the calculation runner.

One precise summary wording defect was found and corrected with the
coordinator's explicit authorization: the geometry-Galerkin rate requires
the Dirichlet operator domain \(H^2\cap H_0^1\), not arbitrary \(H^2\)
data. No scientific proof, code or result file was changed during this
audit. No calculation verifier was rerun; the checks below are document,
dependency and file-hash checks only.

## 1. Material read and review boundary

The audit read the round010 matching report and both matching proof notes,
the finite weighted-kernel theorem and its review, the scalar-quality
report and proof, and the continuum README, theorem and review. It compared
them with the top-level README's round009 status, the round009 report and
continuation priorities, the round009 claim registry, and the finite-new-
gauge scope statements relevant to the mixed-counterterm boundary.

No separate `STATUS.md` or round009 `STATUS.md` exists in the restored
repository. The top-level README's current-results table and narrative,
plus `round_009/claim_registry.json`, supply that status information.

This instance developed the scalar-quality branch. Its independent
mathematical review is therefore the coordinating instance's review, not
this integration audit. The present audit primarily checks consistency
between claims, hypotheses, dependencies and unresolved tasks. Internal
AI cross-review remains distinct from external scientific review.

## 2. Strong CP: the scalar bound is a completed functional, not total theta

The exact result in
[the scalar-quality proof](strong_cp_quality/FINITE_SCALAR_QUALITY_AT_QUANTUM_VACUUM.md)
is

\[
|\theta_{\rm scalar}^{\rm direct}|<4.07\times10^{-11},
\qquad0.1\leq\delta\leq1.
\]

The reported bound is consistent with the final exact result JSON and its
fraction comparison. It closes the reference-insertion limitations listed
in the historical round009 claim `R009-CP-REFERENCE-SCALAR-THETA` for this
specified scalar class. It includes finite scalar propagator insertions,
quality-induced vacuum motion, and the changed renormalizable fermion
masses and mass-basis vertices.

The following qualifications must travel with the number in the combined
report and claim registry:

| Question | Correct scope |
| --- | --- |
| Which kernel? | The complete Banno one-scalar-exchange direct kernel, with its subtraction; no mass-phase replacement |
| Which insertion order? | All powers of the scalar Hessian within that one exchanged propagator |
| Which background? | A certified local minimum of the stated one-loop potential, with fixed quality-zero finite conditions |
| Which enclosure? | Vacua satisfying both the original coordinate bounds and the new delta-squared weighted bounds |
| Which gauge? | The declared background R-xi gauge with xi=1 |
| Which coefficient box? | Independent real ordinary-CP-even, derivative-free scalar-potential coefficients of dimension at least five |
| Which fermion changes? | Renormalizable background, phase-frame and diagonalization changes; higher-dimensional fermionic loop vertices remain excluded |
| Which loop counting? | One extra scalar exchange; two Feynman loops when the anomalous colored loop is counted |
| What does it not establish? | The full physical strong angle, all matching orders, fermionic-quality loops, a two-loop vacuum, pole observables or ultraviolet/RG stability |

The sibling kernel theorem does not establish a vacuum on its own. Its
positive matrices, parity relation and Yukawa envelope are supplied by the
scalar-quality branch. Conversely, the vacuum certificate alone is not a
matching theorem. The final result correctly supplies both halves.

The smaller final upper bound relative to round009's 4.35e-11 first-order
bound does not mean the extra terms vanish. The proof uses a stronger
kernel constant, coherent delta weighting and a sharper odd-block norm.
The separately bounded vacuum displacement/rotation contribution is
material. The preserved 3.55e-8 diagnostic is an inferior upper bound,
not an actual large amplitude or a counterexample to small scalar theta.

**Do not add** 4.07e-11 to the old tree-quality envelope and describe the
sum as a total-angle certificate. The tree-quality coefficient boxes may
include fermion operators whose loop effects are still absent, and the
higher direct matching classes remain open. A sum of selected retained
terms can be defined, but that is not the physical conclusion presently
sought and should not be substituted for it.

The old round009 registry should remain frozen. Its exclusions correctly
describe its old linear reference claim. The living README and a new
round010 claim should say which of those exclusions the new scalar result
now removes, rather than retroactively broadening the old result.

## 3. Strong CP: electroweak closure and direct matching remain distinct

The statement in
[EW_MASS_PHASE_CLOSURE.md](strong_cp_matching/EW_MASS_PHASE_CLOSURE.md)
is a closed ordinary-EW **two-loop, p=0 mass phase**, in Feynman gauge,
at the aligned renormalizable boundary and the stated subtraction/tadpole
convention. Its value

\[
-2.01511020238841767020041096575236096564235\ldots\times10^{-26}
\]

is inherited exactly from round009. The new proof closes the remaining
ordinary-EW inventory; it does not newly integrate that number. The new
JSON says both `crossed_value_recomputed_here: false` and
`direct_GtildeG_matching_completed: false`, correctly.

“Complete ordinary EW” must retain the graph-class definition. In
particular, counterterms generating a Higgs-singlet or hypercharge/new-
vector mixing and attaching a new-sector fermion endpoint are expressly
classified as **mixed** contributions and excluded. A renormalized
mixing set to zero is not a proof that its counterterm is absent. The
round009 new-gauge theorem also has explicit leading-mixing and portal
boundary hypotheses. These results should not be concatenated into a
claim that every possible mixed-sector counterterm at this order has
already been covered.

The literal-input decimal is not an interval certificate or experimental
precision. The new fixtures test exact cancellations with arbitrary
symbolic masses in finite flavor fixtures; the written general proofs
supply the arbitrary-isometry/all-size statements. Neither the fixture
count nor its nonzero CP invariant alone proves the universal theorem.

The separate
[two-boson representation](strong_cp_matching/DIRECT_TWO_BOSON_ROUTE.md)
is correctly labeled incomplete. It constructs a concrete three-Feynman-
loop background functional, keeps all quadratic field-strength placements,
and finds one nonzero actual spin-curvature numerator component at a
finite algebra fixture. The remaining placements, slash and orbital
terms, orientations, counterterms and integrations can still cancel it.
Its sign and size are not a physical direct theta prediction.

Recommended short wording for the combined report:

> The ordinary-EW p=0 two-loop mass-phase class is closed at the aligned
> reference boundary in Feynman gauge. The corresponding three-loop
> direct gluonic matching remains uncomputed; an explicit background
> representation and a nonzero individual numerator diagnostic guide
> that separate calculation.

## 4. Gravity: what “continuum” removes, and what it leaves

The result in
[CONTINUUM_THEOREMS.md](vacuum_continuum/CONTINUUM_THEOREMS.md)
removes the **geometry sine/Galerkin cutoff** at fixed parameters. It
does not remove the finite oscillator-channel count, the positive lower
wall \(a>0\), the upper wall, or a full-field ultraviolet cutoff.

The model has a declared self-adjoint Dirichlet realization on
\(L^2((a,b);\mathbb C^r)\), with operator domain
\(H^2\cap H_0^1\), finite \(r\), and negative gravitational kinetic
term. A positive conserved form is obtained from \(c-H\). This is a
well-defined continuum interval problem, not an unrestricted continuum
quantum-gravity construction or a classification of extensions at zero
volume.

### Correction made

The original continuum README item 5 said that its explicit
\(O(M^{-1})\) rate held for “every H2 initial state.” The proof's sine
tail and graph-domain bounds require the Dirichlet endpoint trace.
With the coordinator's explicit authorization, that item now states
\(H^2\cap H_0^1\) and separately states strong convergence for all
\(L^2\) data without assigning that rate to arbitrary \(L^2\) states.
The proof, verifier and result JSON were already correctly scoped.

### Claims that require their restrictions

| Result | Qualification needed in every summary |
| --- | --- |
| High-momentum nondecoupling | A counterexample to unrestricted operator control; the mass-dependent carriers have diverging derivative norms and increasingly negative kinetic energy |
| Regular-state comparison | A finite-time bound at fixed parameters; its general mass dependence does not prove a heavy-mass decay rate at fixed alpha |
| Small-alpha limit | Fixed mass, fixed regular packet and bounded time; it is a different limit from heavy-mass decoupling |
| Compressed spectral crossings | Singularities of the compressed excited resolvent at ground compressed eigenvalues; not by themselves a theorem of full population transfer |
| Geometry convergence | Fixed finite channel count, fixed positive interval and fixed mass; no simultaneous fast-cutoff or mass limit |
| Constant B shift | An overall phase at fixed initial vector and common B-independent domain; it does not select a state or observed curvature |
| Numerical trajectories | Floating-point Galerkin regressions with recorded refinements, not directed interval certificates or asymptotic transfer theorems |

The uniform source estimate's independence of the finite channel count
does not by itself construct the infinite-channel self-adjoint operator.
Other propagated-domain and convergence constants depend on r and m.
Likewise, the high-momentum obstruction does not establish failure for
every fixed regular packet: it intentionally leaves a state-restricted
heavy-mass theorem possible.

The older small-volume tail results and the new positive-wall continuum
theorem should not silently be treated as one unrestricted model. Taking
\(a\to0\) reintroduces singular coefficients and domain questions that
the current bounded-potential argument avoids. The raw \(m/(2v)\)
term remains throughout; removing a constant B does not remove that
volume-dependent force.

## 5. Dependency and numerical provenance audit

No mismatched recorded hash was found.

| Read-only check | Result |
| --- | --- |
| Round007 artifact manifest | All 66 entries match current files |
| Round008 artifact manifest | All 80 entries match current files |
| Round009 artifact manifest | All 97 entries match current files |
| Embedded round010 source hashes present at audit time | All 9 entries match current files |
| New EW inherited decimal versus round009 crossed-result field | Exact string match |

The round010 embedded hashes are in the scalar-quality result, its
symbolic audit and its preserved diagnostic. The other branch JSON files
do not embed their own source/dependency hashes. This is a provenance
coverage issue to address in the coordinating manifest, **not an observed
scientific mismatch**.

The integration record should bind these actual reuse paths:

| New calculation | Material dependency to preserve |
| --- | --- |
| Finite-kernel audit | Round008 `compute_gaugeless_mass_phase.py` and its `Masters` implementation; its imported input module should remain pinned as part of the frozen dependency tree |
| EW closure | Round009 `explore_ew_crossed.py::cubic_species`; its imports and frozen round009 crossed proof/result establish the inherited basis and numerical value |
| Direct representation | Same-round `verify_ew_closure.py` fixture and vertex definitions, which transitively load the preceding catalogue |
| Shifted scalar quality | Round009 reference and quantum-quality helpers/result; round008 quantum-vacuum helper; round007 potential-quality helper; the frozen same-round finite-kernel proof |
| Continuum calculation | Its source and pinned NumPy/SciPy/SymPy/mpmath versions; no assertion that its ordinary floating-point values are exact intervals |

Source hashes of a main script alone do not describe the complete import
tree. The older manifests match, and the sources are frozen, so there is
no current drift to fix. The coordinator can make that condition
reviewable by recording the inherited manifest identities and the
specific helper paths in the round010 provenance or manifest.

The scalar-quality JSON hashes the finite-kernel proof. A later
substantive edit to that proof requires a renewed result/hash record;
its current frozen hash matches. The authorized continuum README domain
correction changes documentation only and should be captured by the
new round010 artifact manifest.

No remote round010 CI outcome is inferred from individual local runs or
from old CI records. The combined runner and publication workflow should
record the actual tested commit, actual stdout/results and retrieved
remote outcome. Scientific JSON files contain no intentional random or
timing fields, but a claim of cross-host byte identity for floating-point
gravity outputs still requires comparison; round009 already provides a
good model for documenting harmless numerical differences without
pretending exact identity.

## 6. Living status and registry updates

At the audit snapshot, the top-level README still describes round009 as
the latest round. Its current strong-CP row lists quality-deformed
vacuum/vertex amplitudes as wholly open. The round010 update should
replace that broad statement with the narrower remaining obligations:
fermionic-quality loop vertices, excluded mixed-sector terms and the
next direct matching order. It should retain the original historical
round009 description unchanged.

Suggested new registry entries are separate claims, rather than one
combined “strong CP solved” or “continuum vacuum solved” entry:

| Suggested claim | Status and indispensable exclusion |
| --- | --- |
| Finite scalar-quality direct bound | Exact rational functional bound at the specified one-loop vacua; no total theta or fermionic-quality loops |
| Finite weighted-kernel theorem | General finite-matrix analytic inequality; benchmark/vacuum assumptions supplied separately |
| Ordinary-EW mass-phase closure | Closed fixed-gauge p=0 ordinary class; direct matching and excluded mixed CT endpoints remain open |
| Two-boson direct representation | Exact representation/insertion checks and one nonzero numerator component; integrated coefficient not computed |
| Finite-channel continuum realization and geometry limit | Self-adjoint interval model, graph-domain rate and strong limit; finite r and a>0 remain |
| Unrestricted-decoupling obstruction | Explicit varying high-momentum family; no refutation of uniformly restricted states |
| Regular-state continuum comparison | Finite-time and small-alpha theorem; no fixed-alpha heavy-mass rate |
| Compressed crossings and boundary obstruction | Exact resolvent/domain diagnoses; no automatic population-transfer or full-field conclusion |

Keep `full_landmark_solution`, `external_acceptance`,
`official_commons_full_solution_submission`, `lean_certificate` and
`novelty_certified` false unless their independent requirements actually
change. Publication authorization is not scientific acceptance.

## 7. Precise next completion tasks

### PC-2: physical matching and operator quality

1. **Complete one direct three-loop subfamily with an anomaly-consistent
   prescription.** Start from the written two-chord functional, retain
   the background coordinate derivatives, all twenty ordered source
   placements, slash and orbital terms, orientations and chiral
   contractions. Fix its normalization by reproducing the known
   one-exchange direct kernel and the one-mass anomaly before evaluating
   the new coefficient.
2. **Close the direct graph inventory at that same order.** Add bosonic
   connectors, two-point insertions, multiple colored loops, one-point
   terms and the joint counterterm prescription. Derive and evaluate or
   bound the resulting three-loop scalar master integrals with the
   benchmark masses. A nonzero component and a closed mass-phase
   inventory are inputs to this work, not replacements for it.
3. **Resolve explicitly excluded mixed counterterm classes.** Put
   radiatively generated Higgs-singlet and hypercharge/new-vector
   mixing counterterm endpoints into one common mass-phase/direct
   inventory. Prove a zero or compute the term under a declared
   renormalization condition. Do not equate a zero renormalized boundary
   value with absence of its counterterm.
4. **Insert fermionic-quality operators in the actual loop objects.**
   Build the field-dependent higher-dimensional mass/Yukawa matrices and
   canonical derivatives with their independent coefficient boxes.
   Enclose the resulting fermion determinant and matching contributions
   at the same vacuum and scale. The special real phase frame and
   diagonal factorization need a new proof or replacement once generic
   fermionic-quality entries are present.
5. **Control the remaining vacuum and boundary assumptions.** A
   higher-loop potential, running and generated renormalizable
   CP-prime-odd/portal/mixing coefficients need compatible finite
   conditions and uniform estimates. Only after matching conventions,
   backgrounds and operator bases agree should the retained contributions
   be assembled into one physical angle and confronted with a
   common-scale phenomenological fit.

### PC-109: restricted continuum dynamics and the physical model

1. **Choose a precise admissible state family for a heavy-mass theorem.**
   State the uniform kinetic/graph/scaled-energy restrictions, the time
   interval, and how the family depends on mass. The unrestricted
   operator-norm target is now ruled out for the declared model.
2. **Construct a boundary-compatible corrected subspace.** Repair the
   nonzero Dirichlet trace of the local inverse-gap dressing, propagate
   the required regularity, and handle the compressed resonances without
   assuming a global excited resolvent gap. Prove a fixed-alpha
   heavy-mass error bound or produce a counterexample within the chosen
   restricted family.
3. **Remove remaining regulators in a stated order.** Establish an
   infinite-fast-channel self-adjoint construction with uniform estimates
   before claiming that limit; separately treat the singular lower-volume
   endpoint and any upper-volume limit. The current geometry-Galerkin
   theorem alone establishes none of these additional limits.
4. **Return to the full physical problem.** Renormalize the full-field
   Born–Huang/derivative sums, include inhomogeneous geometry and relevant
   correlations, and supply a physical boundary and state prescription
   that determines a curvature distribution. Constant-shift invariance
   remains a symmetry of a chosen state's evolution, not a selection
   principle for the observed cosmological constant.

These are scientific completion tasks. The coordinator's remaining
runner, manifest, publication and CI steps preserve the research record;
they do not close any of the physical obligations above.
