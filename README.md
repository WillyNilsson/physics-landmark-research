# Physics landmark research

Exploratory investigations of Physics Commons landmark problems, with explicit
assumptions, proofs, numerical checks, failed approaches and unresolved physical
obligations.

**No full landmark solution has been obtained.** Passing the calculation workflow
checks the included results under their assumptions; it is not Physics Commons
acceptance, a novelty determination, or a proof of the full physical problems.

Willy Nilsson directed the project. ChatGPT (GPT-6 Astra Pro) performed the
research, derivations, code and internal cross-review. Internal AI review is
distinct from external expert review.

## Read the work

- [Round 005 report](round_005/REPORT.md): the current continuation, with a
  scoped one-radiative-order strong-CP zero, an all-degree conditional tree-quality
  bound and a lower messenger-scale branch, a finite two-loop kernel and another
  factorization zero, plus corrected vacuum global equations and a small-spectrum
  control obstruction.
- [Round 005 claim registry](round_005/claim_registry.json) and
  [internal cross-review](round_005/REVIEW.md).
- **[Vacuum correction notice](round_005/vacuum_control/CORRECTED_GLOBAL_SADDLE.md):**
  round 004's classical geometric constraints were incorrectly imposed unchanged
  on its multiplier-dependent quantum effective action. The quantum-background
  and unchanged-geometry threshold interpretations are superseded explicitly.
- [Round 004 report](round_004/REPORT.md): the previous continuation, with an
  anomaly-free gauged tree embedding of the strong-CP benchmark, a specified
  two-loop vertex cancellation, an explicit fixed-flux vacuum completion, and
  a finite measurement completion using established Bell dynamics.
- [Round 004 claim registry](round_004/claim_registry.json) and
  [internal cross-review](round_004/REVIEW.md).
- [Round 003 report](round_003/REPORT.md): the previous continuation, with an
  arbitrary-input measurement construction, a realistic strong-CP benchmark,
  the coupled vacuum spectrum and a conditional instability theorem.
- [Round 003 claim registry](round_003/claim_registry.json) and
  [internal cross-review](round_003/REVIEW.md).
- [Round 002 report](round_002/REPORT.md): the previous continuation, with explicit
  physical completions, obstructions and surviving leads for three landmarks.
- [Round 002 claim registry](round_002/claim_registry.json) and
  [internal cross-review](round_002/REVIEW.md).
- [Round 001 report](round_001/Physics_Landmarks_001_Report.md):
  measurement, cosmological constant, strong CP, glass transition and Yang–Mills.
- [Round 001 claim registry](round_001/claim_registry.json):
  exact scope, verification and missing obligations.
- [Internal review and corrections](round_001/FINAL_REVIEW.md).

### Current results and limits

| Landmark | Checked results | What remains unresolved |
| --- | --- | --- |
| Cosmological constant, PC-109 | Prior conditional instability theorem; conditional fixed-sector additive-shift identity; corrected global quantum equations; explicit scalar-composite obstruction to a small-spectrum shortcut | Selected flux data; renormalized composite constraints, all vertices and full off-shell gravity spectrum; Lorentzian and ultraviolet completion; viable hidden-field content |
| Quantum measurement, PC-308 | Prior finite apparatus results; established Bell law applied to arbitrary finite interacting Hamiltonians and a programmed X/Z apparatus; explicit noninvasive-feedback signalling counterexample | An original empirically discriminating or regulator-independent physical completion; the broad finite law is adopted prior art |
| Strong CP, PC-2 | Anomaly-free tree embedding; scoped renormalizable one-radiative-order zero; all-degree conditional derivative-free tree-quality bound; lower-scale messenger branch; two specified two-loop zeros and a finite positive-mass kernel | Complete physical-angle matching, genuine linked and electroweak-suppressed higher-loop terms, quality insertions, scalar spectrum, running/refit, phenomenology and cosmology |

The original positive vacuum-energy minimum is a result for an **assumed
potential**. The motivating exactly projectable action does not have the
ordinary local radion used in that interpretation. The minimum remains valid
as a mathematical result. Round 002 separates that action from an ordinary
circle completion and from the explicitly modified action; no physical
stabilization claim is borrowed across these different theories.

Round 003 additionally shows that the old illustrative tiny-positive completion
requires scalar winding momenta far above its gravitational effective-theory
cutoff. Its formal enormous loop values are not physical predictions. A separate
controlled AdS example exists, but it does not explain an observed positive
vacuum. The strong-CP numerical quality bound applies only to its specified
operators and coefficient assumptions; it is not a bound on the total angle.

The general three-site factorization of cycle covariance matrices, Ising
strong zero modes, Nelson–Barr matching and several other ingredients have
established prior art. The notes acknowledge that overlap. Novelty of the
derived applications and bounds is not certified.

Round 004 changes the vacuum action and global auxiliary equation explicitly.
Its positive local-radion result does not imply stability of every mode or
explain the selected flux ratio. The strong-CP tree embedding introduces new
quantum thresholds absent from the separate two-loop vertex calculation. Those
results cannot be combined into an uncomputed total-angle bound. Bell dynamics
closes a finite measurement-model gap through an established theory.

Round 005 corrects the global quantum saddle: multiplier derivatives of the loop
functional must appear in its constraint equations. The old exact quantum
curvature/unchanged-geometry interpretation is withdrawn; the conditional
microscopic additive-shift identity survives. The minimal fermion alternative
fails its next composite-source loop test. In the strong-CP branch, the
100 TeV messenger point has a conditional all-degree **tree** quality bound
below 1.1253e-13 and a checked one-radiative-order zero for the aligned
**renormalizable** theory. The latter excludes generic quality insertions;
neither result bounds the uncomputed higher-loop sum.

## Reproduce

    python -m pip install -r requirements.txt
    python round_001/run_all.py
    python round_002/run_all.py
    python round_003/run_all.py
    python round_004/run_all.py
    python round_005/run_all.py

The runner downloads nothing. The original published glass figure data are
included with pinned provenance and individual hashes. Source papers are linked,
not redistributed. The five rounds contain ten, eight, six, five and five calculation
scripts respectively. The latest local results are in the
[round-005 verification summary](round_005/verification_summary.json).
[GitHub Actions](https://github.com/WillyNilsson/physics-landmark-research/actions)
records fresh combined runs and preserves their actual outputs. The
[baseline CI record](round_002/BASELINE_CI.json) also contains the independently
retrieved result of the first public ten-script run.

Both rounds then passed together in
[run 48790405057](https://github.com/WillyNilsson/physics-landmark-research/actions/runs/48790405057),
testing commit `949b0a7d4ce20b7e390b6ddfde0f0a01481126b5`.
The [retrieved CI record](ci/round_002_github_actions.json) preserves all eighteen
exit codes and script hashes from the actual job log.

All twenty-four calculations then passed together in
[run 48800528888](https://github.com/WillyNilsson/physics-landmark-research/actions/runs/48800528888),
testing research commit `a21c34854fff162a034524bc6dcf5e8d0f3104a4`.
The [round-003 CI record](ci/round_003_github_actions.json) contains the actual
three runner summaries, all exit codes and script hashes retrieved from the job
log. The six new script hashes match the published local run. Generated result
files are preserved by the workflow along with stdout.

All twenty-nine calculations passed together in
[run 48807659681](https://github.com/WillyNilsson/physics-landmark-research/actions/runs/48807659681),
testing research commit `826115fae11919a8572abe2dab7ec586791589d2`.
The [round-004 CI record](ci/round_004_github_actions.json) contains all four
runner summaries from the actual completed job log. Every new script, stdout
and generated-result hash matches the published local run.

All thirty-four calculations passed together in
[run 48816758319](https://github.com/WillyNilsson/physics-landmark-research/actions/runs/48816758319),
testing research commit `357a049fa345e2fd96cacd054db2fa900e805b6a`.
The [round-005 CI record](ci/round_005_github_actions.json) contains all five
runner summaries extracted from the actual completed job log. Every new script,
stdout and generated-result hash matches the published local run. Historical
scripts reproduce their stated calculations; a passing run does not reinstate
a physical interpretation explicitly corrected in a later round.

## Evidence and publication status

Analytic proofs, exact algebra, finite numerical tests and interval certificates
are distinguished in the notes. No Lean certificate is claimed. Neither internal
cross-review nor a successful workflow substitutes for expert assessment of the
physical assumptions.

This repository is a public research record. It has not been submitted as a full
Physics Commons solution. A complete redacted conversation/tool trajectory is
not available; the logs and captured computational stdout are accurately
described as partial provenance.

Third-party numerical inputs retain their original attribution. No license is
granted here on behalf of their authors.
