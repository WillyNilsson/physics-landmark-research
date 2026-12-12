# Round 008 verification

Actual successful public GitHub Actions run: https://github.com/WillyNilsson/physics-landmark-research/actions/runs/49003803861
Tested commit bb97db5f3f850e515dd4dbb9a0bb248746b3dada, job 150726504664. Status completed, success.
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. The retrieved job log lists all eleven named declarations in namespace PartialExploration008 as depending only on [propext, Classical.choice, Quot.sound]:
- power_tangent_identity
- power_tangent
- variance_from_tangent
- compression_square
- example_depth_and_gap
- example_moment_margin
- example_ratio_certificate
- fisher_identity
- fisher_convex_two
- bathtub_inside
- bathtub_outside

Final audit log: PASS: all eleven declarations compiled and audited.

Local Python execution of verify_round008.py (NumPy, fixed random seed, OPENBLAS_NUM_THREADS=1): 2500 exact rational tests each for the moment and Fisher identities; 2000 weighted scalar moment diagnostics; 160 noncyclic Fourier Galerkin form and trace comparisons, all with at least three low modes; 1000 transformed covariance and Fisher matrix diagnostics each. All passed. Exact rational checks establish the explicit upper-bound certificate 0.9961; finite-matrix tests do not certify a continuum spectral calculation. diagnostics.json records the actual local output. This public CI run checked Lean only, not the Python script or the full analytical manuscripts. The spectral operator, continuum, covariance and closure arguments are written proofs, not end-to-end Lean formalizations. No official verdict, expert review or novelty certification.
