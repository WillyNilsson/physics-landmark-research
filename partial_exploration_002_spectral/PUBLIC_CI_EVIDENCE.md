# Public verification evidence
Public run https://github.com/WillyNilsson/physics-landmark-research/actions/runs/48823573326
Commit e31e7efa042a381ad08c0ce616691b045c8a93df, job 150118661974. Completed successfully.
Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Actual retrieved log lines:
    'PartialExploration002.binomial_head_tail' depends on axioms: [propext, Classical.choice, Quot.sound]
    'PartialExploration002.extensive_moment_kernel' depends on axioms: [propext, Classical.choice, Quot.sound]
    'PartialExploration002.clock_shift_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
    PASS: 80 sizes, exact canonical coefficient identity, all matched derivatives, TV bound, all-charge positivity and exact compressed local-chain enumeration.
    PASS: 73 (N,W) cases; 730 random pure-state trace-distance checks; exact W=1 agreement to numerical tolerance.
The public run independently compiled the standalone Lean extraction and reran both Python diagnostics. The later spectral proof is an analytic supplement with local tests, not part of this CI run. The spectral code here is a shortened equivalent copy of the local test driver; the exact original is in the downloadable research package.
