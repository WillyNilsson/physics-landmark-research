# Round 007 verification

Public GitHub Actions run https://github.com/WillyNilsson/physics-landmark-research/actions/runs/48991316319
Tested commit 22252a895350a600ee06ad8d753cb0782095a516; job 150686290955; completed successfully. The display name still says "Partial exploration 006 public verification" due to a copied title; the workflow path, branch filter, Lean file, run commit and audit log specifically identify Round 007.

Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Actual retrieved log lists all twelve named declarations in namespace PartialExploration007 as depending only on [propext, Classical.choice, Quot.sound]:

- harmonic_tangent_numerator
- harmonic_tangent
- weighted_harmonic_moment
- harmonic_effective_bound
- example_frequency_certificate
- scale_gap_identity
- scale_gap_bound
- affine_scale_near_optimal
- stress_gap_identity
- stress_gap_bound
- stress_near_optimal
- fifth_power_bregman

Final audit log: PASS: all twelve declarations compiled and audited.

Local Python execution (NumPy, fixed random seed): 2500 exact rational harmonic identities, 1001 exact scale and stress identities each, exact example frequency certificate, 300 finite Hermitian form comparisons, 2000 weighted scalar harmonic mean comparisons, 1000 affine trial checks passed. The example moment ratio is floating-point quadrature, not a certified spectral ratio. The angular factors are numerical illustrations of the elementary analytical no-go proof. The public script is an equivalent transcription of the local test driver, with an additional binary-slice certificate and shortened comments; diagnostics.json records actual local output. This CI run did not independently verify the Python diagnostics or the full written operator, density, and continuum arguments. The later skew-lattice extension and slice no-go are written mathematics. No official verdict, independent expert review or novelty certification.
