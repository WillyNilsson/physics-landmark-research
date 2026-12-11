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

- [Round 003 report](round_003/REPORT.md): the current continuation, with an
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
| Cosmological constant, PC-109 | Coupled local AdS scalar/gravity spectrum and positive residue; physical-mode winding integrals; reduced global-response identities; conditional instability of every nonnegative-curvature stationary point in a specified leading ansatz | Complete off-shell quantum functional; stable small positive solution; protected heavy-threshold response; global selection and nonlinear/causal viability |
| Quantum measurement, PC-308 | Exact conditioning-bias minimax; finite apparatus for arbitrary independent qubits; bounded-below autonomous clock/pointer model with a specified collapse law and Born limiting records | A universal choice of record dynamics; microscopic/local implementation; environmental and experimental/relativistic viability |
| Strong CP, PC-2 | Common-scale six-Yukawa/four-CKM benchmark; renormalizable down-sector generalized CP; exact specified-operator quality bound; six-contraction reflection theorem | Mixed scalar/up finite thresholds; complete running/matching; ultraviolet protection; full phenomenological and cosmological completion |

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

## Reproduce

    python -m pip install -r requirements.txt
    python round_001/run_all.py
    python round_002/run_all.py
    python round_003/run_all.py

The runner downloads nothing. The original published glass figure data are
included with pinned provenance and individual hashes. Source papers are linked,
not redistributed. The three rounds contain ten, eight and six calculation
scripts respectively. The latest local results are in the
[round-003 verification summary](round_003/verification_summary.json).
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
