# Round 006 verification record

Public successful GitHub Actions run: https://github.com/WillyNilsson/physics-landmark-research/actions/runs/48987015498

Tested commit: `751ac565cf8cdb1fa8966ae60a7ccb2df7696c3d`. Job: `150672719011`. Lean 4.35.0, Mathlib commit `56a005855ea17e0b0958f73ec801ae140b0a1679`. Lean source Git blob `e817a92d3f72d5d2ce62cebc6ef6cf97c3384c74`.

The actual retrieved log records that all ten named declarations compiled and each depends only on the standard axioms `propext`, `Classical.choice`, and `Quot.sound`:

- `PartialExploration006.jacobi_position`
- `PartialExploration006.jacobi_momentum`
- `PartialExploration006.wkb_residual`
- `PartialExploration006.kink_moment_budget`
- `PartialExploration006.one_sided_stationarity`
- `PartialExploration006.dilation_energy_split`
- `PartialExploration006.integrated_weyl_coefficient`
- `PartialExploration006.gradient_coefficient`
- `PartialExploration006.nonseparable_example`
- `PartialExploration006.example_margin`

Final log: `PASS: all ten declarations compiled and audited`.

Earlier runs were cancelled by manuscript commits. Run `48986787270` failed before compilation because a workflow template substitution inadvertently changed the expected pinned Mathlib hash from `56a005...` to `56a006...`. The corrected workflow checks the original exact pinned hash, and is restricted to triggering on the Lean file or workflow changes rather than manuscript edits. No mathematical claim is inferred from the unsuccessful run.

The local Python symbolic and rational checks ran successfully; the six-scale Bloch diagonalization completed and recorded its output. These are separate from CI. The spectrum calculations are floating point. The Lean checks are component scalar/algebraic statements, not an end-to-end formalization of the microlocal spectral, geometric, Sturm oscillation, or density arguments. The full conjecture has not been solved. No external referee review, novelty determination, or official Physics Commons acceptance is claimed.
