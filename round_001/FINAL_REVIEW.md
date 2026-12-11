# Final integration review

Date: 11 December 2026.

This is an internal AI integration review, not external expert review. All five full landmark problems remain unresolved by this work.

## Material corrections retained

1. The five-cycle covariance maximizes one selected coherence, not all record rates. Exhaustive exact checking identifies the slowest rate as (14−6√5)/5 = 0.1167184270..., attained by four alternating changes along a path. An earlier two-flip expectation, 0.30557..., was rejected and corrected.
2. The independent edge-source construction attains selected rate 4 and worst-pair rate 0.4. Covariance sparsity does not guarantee independent edge-source realizability; known factor-width and network-covariance results are cited.
3. A strong-CP candidate expression mixed left and right flavor spaces. Its value changed from 282 to -966 under an allowed basis change. The corrected same-space conditional invariant is 8112. Both the failed interpretation and repair are documented, and the script was rerun.
4. The vacuum minimum is strict and positive only locally. Its dimensionless normalization includes the reference-radius factor, and its potential has a lower-energy runaway. The assumed coefficient signs, kinetic terms and full gravitational completion are unresolved.
5. The vacuum positivity conclusion was checked using a separate implementation with analytic derivatives and interval arithmetic, with explicit omitted-winding bounds. The quoted decimal energy is a dimensionless model result and not an observed cosmological density.
6. The glass data comparison uses reported simulation time. Its descriptive mismatches have no independent trajectory errors, and the finite-state autocorrelation theorem cannot automatically be applied to collective top-hat overlaps.
7. The Yang–Mills transfer-norm equivalence now explicitly assumes a unique zero-energy vacuum in the chosen phase. This is separate from uniqueness across infinite-volume subsequences. The scalar counterexample is not a Yang–Mills construction or counterexample.

## Verification scope

Ten bundled Python scripts completed with passing assertions. Script hashes and captured stdout hashes are recorded. The interval audit and transfer example were added after the initial eight-script pass; hashes of the initial eight scripts were checked unchanged before combining the records. The package's run_all.py includes all ten.

The final measurement note review checked the exact constants, full cycle proof, source-support caveats and prior-art limits. The reviewer found no remaining material inconsistency after the explicit Yang–Mills vacuum assumption was added.

No proof-assistant build, external expert acceptance, formal originality determination or full landmark solution is claimed.
