# Physics Landmarks 001

Research date: 11 December 2026.

**No full landmark solution was obtained.** Start with Physics_Landmarks_001_Report.md for the findings, limitations, sources and next research targets.

Willy Nilsson directed the project. ChatGPT (GPT-6 Astra Pro) performed the research, derivations, computations and internal cross-review. The latter is not external expert peer review.

## What is included

| Directory or file | Purpose |
| --- | --- |
| measurement/ | Exact covariance optimization and ring tradeoff; finite-reservoir construction; physical and novelty limits |
| vacuum_energy/ | Winding calculations and conditional positive local minimum; separate interval audit |
| strong_cp/ | Topological-cutoff certificate and failures; flavor transport and threshold diagnostics |
| glass/ | Reversible-generator results; descriptive published-data reanalysis; pinned numeric data |
| yang_mills/ | Exact finite-correlator obstruction and conditional transfer certificate |
| claim_registry.json | Status, assumptions, evidence and unresolved obligations |
| verification_summary.json | Actual script hashes, exit codes and captured-output hashes |
| verification/ | Actual stdout from successful calculation runs |
| trace/README.md | Provenance and the absence of a full trajectory export |
| catalogue_selection.json | Source provenance and selection of actual landmark entries |

## Reproduce

Use Python and the dependency versions in requirements.txt:

    python -m pip install -r requirements.txt
    python run_all.py

The runner executes ten scripts, uses the included figure data and downloads nothing. All ten passed in the recorded environment. It writes numerical results, plots, verification stdout and verification_summary.json. It does not submit anything or invoke an official Physics Commons verifier.

The branch notes contain the analytic proofs; finite checks are not substitutes for those proofs. The vacuum checker provides an interval certificate conditional on the specified potential and interval implementation, not a proof-assistant certificate. Lean was unavailable and was not used.

## Source data and rights

The original glass figure data are from Federico Ghimenti's public repository, pinned to commit 20430a5bde665468c95e8aea38977a72a68d523a. See glass/data_manifest.json for source URLs, paper attribution and per-file hashes. They are third-party numerical inputs; the calculations performed on them are identified separately.

The package excludes downloaded third-party papers, their extracted full texts, the complete copied catalogue, and personal account data. Primary sources are linked in the reports.

No landmark submission or external publication has been made. Novelty is unestablished. Logs are work summaries and are not a complete conversation/tool trajectory.
