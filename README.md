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

- [Round 001 report](round_001/Physics_Landmarks_001_Report.md):
  measurement, cosmological constant, strong CP, glass transition and Yang–Mills.
- [Round 001 claim registry](round_001/claim_registry.json):
  exact scope, verification and missing obligations.
- [Internal review and corrections](round_001/FINAL_REVIEW.md).

The original positive vacuum-energy minimum is a result for an **assumed
potential**. Subsequent investigation has found that the motivating projectable
lapse theory does not have the ordinary local radion used in that interpretation.
The minimum remains mathematically valid; its physical completion is unresolved.
The ongoing second round tests that distinction, matter coupling, apparatus
conservation and ultraviolet strong-CP models.

## Reproduce

    python -m pip install -r requirements.txt
    python round_001/run_all.py

The runner downloads nothing. The original published glass figure data are
included with pinned provenance and individual hashes. Source papers are linked,
not redistributed. Ten round-001 scripts passed locally; GitHub Actions records
the outcome of a fresh run and preserves its outputs.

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
