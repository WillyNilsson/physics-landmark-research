# Round 004 evidence

Actual public CI run: https://github.com/WillyNilsson/physics-landmark-research/actions/runs/48910508615
Tested commit b321a3a39417688446ff2eff51b7b707c4d33704, job 150424342199. Completed, success.
Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Lean source Git blob b0fd05aaaa6643a26b6d3fd889b74fe73548908a.

Retrieved audit lists all fourteen declarations in Proofs004.lean as depending only on [propext, Classical.choice, Quot.sound], including the full ordered_pair_budget. Log conclusion: PASS: all fourteen declarations compiled and audited.

Local Python evidence: all eight threshold comparisons passed, 306 intervals and 39168 exact upper-sum bins; 1280 complex matrix diagnostics (1132 with at least three low modes) passed; exact uniform perturbation example passed. Public scripts are equivalent transcriptions of local scripts; exact local files and outputs are in the downloadable package. This CI run did not independently verify the Python diagnostics or the complete written spectral proofs. No official verdict, expert review or novelty certification.
