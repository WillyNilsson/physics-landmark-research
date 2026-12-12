# Round 009 verification

Public GitHub Actions run https://github.com/WillyNilsson/physics-landmark-research/actions/runs/49006238572
Tested commit 39753fe3592ceb32fb48ad4db450ce732d0be305, job 150734380926. Completed successfully.
Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Source blob 50caad221310767c0f9a5863427898467d200fd5.
Actual retrieved log confirms ten declarations in PartialExploration009 each use only propext, Classical.choice, Quot.sound: channel_square, two_projection_budget, interval_overlap, interval_overlap_weight, diagonal_overlap, three_factor_deficit, diagonal_functional, local_cancellation, square_sum, symmetric_shift_variance. Final line: PASS: all ten declarations compiled and audited.
The initial run 49005932994 failed on a redundant successor rewrite in square_sum; corrected in the tested commit. Both runs are preserved.

Local execution (NumPy, fixed random seed, OPENBLAS_NUM_THREADS=1) passed 2,800 one-dimensional and 2,555 three-dimensional exact overlap tests, 2,000 exact square identities, 500 rational cancellation vectors (three directions each), 1,200 complex-matrix moment tests, and 240 finite shifted Bloch reconstruction tests. The small negative residual eigenvalue -2.72e-15 is within the stated numerical tolerance; the exact positive semidefinite conclusion is mathematical, not interval-certified numerics. diagnostics.json records the actual local output. The public script is the same computation with shorter comments. This Lean CI did not check the complete continuum proof or run the Python tests. No official verdict, independent expert review or novelty certification.
