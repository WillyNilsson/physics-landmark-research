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

- [Round 002 report](round_002/REPORT.md): the current continuation, with explicit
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
| Cosmological constant, PC-109 | Projectability/radius distinction; actual background equations; a definite softened action and canonical scalar repair; ordinary-radion fifth-force and interval-certified density-fold tests | Actual quantum spectrum and residual; general-matter threshold response; nonlinear and causal consistency; global radius/flux selection and observed small value |
| Quantum measurement, PC-308 | Autonomous relational apparatus; exact energy-balanced-branch criterion for the specified selecting law; product-input obstruction; coherent Ising-source comparison; tight odd-cycle spatial-source theorem | A universal physical outcome law, ordinary input preparation, microscopic implementation and experimental/relativistic viability |
| Strong CP, PC-2 | Explicit UV candidates; sharp fixed-CP-basis mixing and quality bounds; a constructive alignment; allowed mediator and finite soft-threshold tests | Symmetry protection under running and matching; complete higher-loop calculation; realistic flavor fit and physical identification |

The original positive vacuum-energy minimum is a result for an **assumed
potential**. The motivating exactly projectable action does not have the
ordinary local radion used in that interpretation. The minimum remains valid
as a mathematical result. Round 002 separates that action from an ordinary
circle completion and from the explicitly modified action; no physical
stabilization claim is borrowed across these different theories.

The general three-site factorization of cycle covariance matrices, Ising
strong zero modes, Nelson–Barr matching and several other ingredients have
established prior art. The notes acknowledge that overlap. Novelty of the
derived applications and bounds is not certified.

## Reproduce

    python -m pip install -r requirements.txt
    python round_001/run_all.py
    python round_002/run_all.py

The runner downloads nothing. The original published glass figure data are
included with pinned provenance and individual hashes. Source papers are linked,
not redistributed. Ten round-001 and eight round-002 scripts passed locally.
[GitHub Actions](https://github.com/WillyNilsson/physics-landmark-research/actions)
records fresh combined runs and preserves their actual outputs. The
[baseline CI record](round_002/BASELINE_CI.json) also contains the independently
retrieved result of the first public ten-script run.

Both rounds then passed together in
[run 48790405057](https://github.com/WillyNilsson/physics-landmark-research/actions/runs/48790405057),
testing commit `949b0a7d4ce20b7e390b6ddfde0f0a01481126b5`.
The [retrieved CI record](ci/round_002_github_actions.json) preserves all eighteen
exit codes and script hashes from the actual job log.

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
