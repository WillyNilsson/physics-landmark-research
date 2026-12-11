# Retrieved GitHub Actions evidence

Private verification run: https://github.com/WillyNilsson/Physics-challenge-solution/actions/runs/48821683694
Commit: a6dbb65c58b4ccba7a6b85ed958ff6b9757083bc
Job: 150112144532
Status: completed, success.
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Relevant verbatim audit lines (timestamps removed):

    Build completed successfully (9070 jobs).
    'PartialExploration002.binomial_head_tail' depends on axioms: [propext, Classical.choice, Quot.sound]
    'PartialExploration002.extensive_moment_kernel' depends on axioms: [propext, Classical.choice, Quot.sound]
    'PartialExploration002.clock_shift_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
    Audited 188 distinct names; all use only permitted axioms.

The private run audits existing results too. Only the three declarations named above belong to this round. Proofs.lean copies their source from that exact revision, excluding unrelated private imports/declarations. This evidence does not formalize the thermodynamic or quantum-gravity bridges. Public extraction has not itself been independently compiled at the time of this note.
