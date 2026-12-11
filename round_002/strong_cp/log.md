# Work log: PC-2 continuation 002

**Date:** 11 December 2026. **Executor:** ChatGPT / GPT-6 Astra Pro. **Direction:** Willy Nilsson, coordinated by the root research agent.

This is a work summary and reproduction record, not an exported full AI conversation, complete tool-call archive, or formal proof trace.

## Scope and input

Read the exact PC-000002 catalogue entry and the first exploration's `strong_cp/RESEARCH_NOTE.md`. The continuation was restricted to landmark PC-2 and concrete ultraviolet realizations of Hermitian flavor transmission. No files in exploration 001 were changed. No public write or external message was made by this branch.

## Research and model tests

1. Read primary treatments of supersymmetric wave-function protection, Nelson–Barr quality problems, complete 2025 one-loop matching, CP4, one-vectorlike-quark parameterization, and orthogonal/horizontal constructions. Source URLs and hashes are preserved in `sources/retrieval_manifest.json`. Initially attempted HTML conversion with BeautifulSoup; that dependency was unavailable, so the text extraction used Python's standard-library HTML parser instead. Later sources were obtained as PDFs and locally converted for research.
2. Built the minimal CP × Z2 one-scalar/vectorlike-down-quark Lagrangian and derived its full determinant and low-energy positive kinetic matrix. Added a concrete bounded scalar potential and checked its Hessian symbolically. Applied the existing leading-log scalar matching formula to a scale-consistent example; did not present that application as a new complete loop calculation.
3. Tested strengthening the Abelian symmetry, including generation-dependent charges. Proved the rephasing obstruction and checked charge assignments for Z2 through Z32. Explicitly retained the limitations to one scalar, one vectorlike quark, conventional CP, and renormalizable tree-level transmission.
4. Derived sharp minimum-mixing and real/imaginary-vector-product bounds from the exact rank-one matching geometry. Constructed saturating solutions for 250 random positive target matrices. A literature check found the underlying whitened antisymmetric parameterization already in arXiv:2004.11318, so the report describes the minimum as a corollary rather than a new mechanism.
5. Combined the mixing bounds with a symmetry-allowed dimension-five heavy-mass operator to obtain a sharp worst-case quality bound. Specified coefficient and coupling norms, fixed-CP-basis dependence, and the distinction between worst-case robustness and an unavoidable angle in every completion.
6. Supplied an explicit F-flat supersymmetric CP-breaking vacuum and selection rules. Added a symmetry-allowed neutral mediator pair and integrated it out symbolically, generating the dangerous holomorphic mass operator. This falsifies robustness against that allowed UV deformation; it does not disprove the fixed renormalizable model without those mediators.
7. Explored the constructive minimum-mixing alignment. It yields orthogonal CP-even/CP-odd scalar Yukawa vectors and a vanishing leading scalar invariant while retaining weak CP. Checked that SM Yukawa running has a nonzero orthogonality-breaking source in the exact benchmark. Prior orthogonal Nelson–Barr work was found and acknowledged. A complete two-loop matching was not completed.
8. Derived a finite aligned gluino/squark threshold with positive Hermitian LL and RR matrices. Obtained elementary integral coefficients, an exact determinant, and a positive-moment noncancellation proof. Checked the formulas with 75-digit quadrature and separately with full 4×4 squark mixing. Derived a controlled soft-splitting remainder for the part linear in the loop coupling and a sharp Frobenius sensitivity bound. Kept omitted gluino/Higgs contributions and higher-loop diagrams explicit.

## Corrections during the work

- The first dimensionless benchmark was rewritten with an explicit small light/heavy parameter before final reporting; full 4×4 diagonalization now verifies that its matching formula is used in a valid hierarchy.
- The separated scalar/VLQ example was made scale-consistent: its small Yukawa coupling sets both the mixing and the physical heavy mass, instead of treating an order-one coupling and a large scalar/VLQ hierarchy as independent.
- The report writes \(\operatorname{Im}(\langle S\rangle^2)\) explicitly, following the root review's notation request.
- The soft-threshold reviewer requested an explicit B0/LR sign convention. The actual squark LR block is now defined as \(-aD\), and the full matrix self-energy as \(-k m_{\tilde g}F(\mathcal S/m_{\tilde g}^2)_{LR}\). These two consistent sign choices reproduce the positive resolvent expression and leave the numerical benchmark unchanged.
- Novelty claims were narrowed after reading the 2020 parameterization and the 2024 orthogonal construction. No result is labeled a new solution to PC-2.

## Verification and internal review

Successful commands:

```bash
python verify_uv_leads.py
python verify_soft_threshold.py
```

Outputs and versions are stored in the corresponding JSON files; captured stdout files are also included. These scripts verify stated mathematical and model assumptions, not the physical truth of a proposed strong-CP mechanism. The root agent reviewed the charge argument, sharp geometry, quality bound, and neutral-mediator matching. See `REVIEW.md` for review scope and subsequent findings.

## Final status

PC-2 remains open in this investigation. The deliverable is the report, proofs, reproducible code/results, and source manifest. Research text/PDF caches should be excluded from a public package. Priority, realistic flavor matching, complete two-loop thresholds, the supersymmetry-breaking sector, and ultraviolet quality beyond the specified class remain unresolved.
