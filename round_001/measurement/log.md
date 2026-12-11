# Execution log: PC-308 exploratory branch

This is a work log, not a reconstructed or complete AI-session transcript.

## Scope and first route

- Read the landmark catalog entry for PC-308 and the join instructions supplied by the root agent.
- Opened the 2025 source review and downloaded its HTML for inspection.
- Queried the public GitHub issue search API for `repo:OpenRSI-Foundation/physics-commons "PC-308"`. The returned JSON in `issues.json` had `total_count: 0`.
- Investigated Hermitian local stochastic collapse with exact energy conservation. Literature search identified Pearle's energy-degeneracy objection and the local Lindblad conservation results of Žnidarič, Benenti and Casati. Rejected this as a route to a new full solution.

## Constructive explorations

- Derived the covariance-dependent dephasing coefficient and energy-disturbance norm for arbitrary diagonal spin interactions plus transverse fields.
- Found an exact reduction of covariance-graph optimization to weighted Lovász theta of the complement graph.
- Distinguished covariance sparsity from physical factorization into independent local channels. Derived a separate bound for channels with at most k sites.
- Constructed a five-cycle primal/dual certificate with optimum sqrt(5), above the factor-2 bound for independently generated two-site channels.
- Built a finite ladder reservoir with an exactly energy-commuting exchange operator. Derived a uniform-battery, three-outcome instrument and its explicit failure and repeatability errors.
- Derived the optimal sine-state visibility and then found the exact formula in Navascués–Popescu, equations (32)–(34). Marked it reproduced known work.
- Checked two inequivalent stochastic unravelings with the same dephasing master equation. This prevents a false inference from the noise-design theorem to actual outcome selection.

## Computation

Command: `python verify.py`.

The first attempt failed because SymPy returned generic cubic-root expressions whose nonnegativity was not automatically decidable. This was an algebraic verification issue, not a counterexample. Replaced that step by exact matrix annihilating-polynomial identities, characteristic-polynomial identities, and explicitly positive roots. The second execution completed with exit code zero and wrote `results.json`.

Confirmed calculations:

- Exact five-cycle primal and dual PSD certificates and product zero.
- Five-qubit matrix evaluation: cycle coefficient 2*sqrt(5), energy-disturbance norm 1.4 at h=0.7 and trace C=1.
- All five random nonuniform Hamiltonian identity residuals were zero in the reported double-precision evaluation; weighted objective residuals were below 2e-15.
- Exact finite-reservoir commutators, projectors and effects at M=1,2,3,5.
- Optimized sine-battery effects at M=1,2,3,7,15,31; largest measured mean-energy preservation residual over the tested random density matrices was approximately 6.12e-16.

The exact proofs, their scope, and the remaining PC-308 gap are in `REPORT.md`. No public writes, external messages, or solution claim were made. Source PDFs/HTML in this working directory are research inputs; the distributable deliverable should retain source URLs and our own report/code/results, rather than bundling copies of the papers.

## Root stress tests and audit corrections

Corrected generator terminology and qualified equality of the k-supported bound when a graph restriction remains in force. Enumerated all 496 record pairs for the selected-cat optimizer. An initial guess that an adjacent two-site difference was the slowest pair failed; the actual minimum comes from four alternating differences and is (14-6sqrt(5))/5. Added a complete cycle tradeoff envelope for odd and even rings, with an analytic symmetrization proof and integer enumeration of 29,504 nonzero ternary patterns across n=3,...,9. This concerns noise-only coefficients and does not establish physical outcome selection.
