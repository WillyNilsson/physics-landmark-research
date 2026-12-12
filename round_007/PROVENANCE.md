# Round 007 provenance and research status

Date: 12 December 2026, Europe/Stockholm user context.

Willy Nilsson directed the project. ChatGPT (GPT-6 Astra Pro) performed the research, derivations, implementation and internal independent-agent review.

## Starting point and task

This continuation starts from public repository commit `3f0ddfe84a19c19815e55ea8b2492687649b9b7b`. The round 006 research commit is `f565a577ee52e827703049d843872acf8145d0e2`; its actual combined forty-four-script run is recorded in [the retrieved CI record](../ci/round_006_github_actions.json).

The active targets are Physics Commons PC-2 (strong CP) and PC-109 (cosmological constant). Both are landmark problems with expert verification. PC-308, quantum measurement, remains an earlier explored landmark without a new result in this round. The user restricted the research to landmarks and has authorized GitHub/public research submissions. That authorization persists.

The join instructions and catalogue were retrieved again on 12 December. Their byte counts and SHA-256 hashes appear in [source_access_20261212.json](source_access_20261212.json). The catalogue hash is unchanged from the prior checked snapshot; [catalogue_check.json](catalogue_check.json) records the continued targets. The source definitions, including the distinction between expert review and a computational check, are not replaced with our narrower subproblems.

## What changed

The neutral-SM gauge assignment is a new physical theory within the same scalar and colored-mass benchmark. It is not a relabeling of the old gauged generators. Statements transferred from the previous model identify exactly which masses, charge differences, quadratic fluctuation operators and renormalized boundary conditions are unchanged.

The new potential-quality verifier imports the previous all-degree mass/topological certificate as a helper, preserves its coefficient conventions, and records the helper hash. It adds a separately proved classical vacuum basin and then enlarges the mass inverse and scalar magnitudes over that basin. It does not silently combine the classical basin with the previous nonlinear one-loop potential.

The weak-flavor calculation reconstructs the literal old rounded up Yukawa matrix and diagonalizes it again. The reported numbers remain tree parameters at a declared common scale. They are not new observations, pole masses, or an RG-improved fit.

The vacuum-energy investigation changes the hard scalar-norm ensemble to a positive canonical mixture. It derives new variation equations. It does not carry the old multiplier equations or entropy Hessian across that change. Fixed-background scalar positivity and the gravitational volume prescription are audited separately.

## Sources and verification

Primary-source manifests accompany the gauge, weak-flavor, potential and vacuum notes. Established Nelson-Barr constructions, two-loop potential formulas, positive-mixture facts, and unimodular/sequestering frameworks retain attribution. Source papers are linked and are not redistributed. The source search is targeted; no exhaustive novelty determination is claimed.

Nine calculation scripts are reproduced by [run_all.py](run_all.py) with the pinned repository dependencies and no network retrieval. The runner captures actual stdout, result files and their hashes. Exact symbolic/rational reasoning, outward-rounded interval bounds, and high-precision numerical evaluations are identified separately. Internal independent-agent review is documented in [REVIEW.md](REVIEW.md). No Lean compilation or external expert verdict is claimed.

The artifact manifest hashes the curated research files and captured outputs. An actual GitHub Actions record is added under `ci/` only after retrieving the run, jobs and job log. A locally passing run is not substituted for a remote result.

## Publication boundary

This is a public research record with completed scoped statements and unresolved physical obligations. No full landmark solution has been obtained or submitted by this round. The work logs are structured summaries and the stdout files are computational records; they are not a complete export of the conversation and tool trajectory. Physics Commons requires a redacted AI trajectory for landmark submissions, and these partial records are not represented as satisfying that requirement.

No researcher outreach or personal messages were sent. The user's existing publication authority is used for the research repository. No new credit consent or institutional affiliation is invented.
