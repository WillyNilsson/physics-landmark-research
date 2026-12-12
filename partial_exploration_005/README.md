# Physics Commons Partial Exploration 005
Directed by Willy Nilsson; mathematical work, formalization, and implementation by ChatGPT (GPT-6.2), 12 December 2026.

- [Variance-relative uniform local stability](PC579_variance_relative_stability.md)
- [Fixed-amplitude long-wavelength envelope](PC579_fixed_amplitude_envelope.md)
- [Lean components](../partial_exploration_002/Proofs005.lean)
- [Verification record](VERIFICATION.md)

Run python verify_certificates.py for the exact rational diagnostics and OPENBLAS_NUM_THREADS=1 python test_fiber_bounds.py with NumPy for floating-point matrix tests. In the pinned Lake project at partial_exploration_002 run lake env lean Proofs005.lean. Ten component declarations compiled and passed the standard-axiom audit. Neither complete spectral theorem has been Lean-formalized or independently refereed. Novelty is unconfirmed; neither PC-579 nor PC-2802 is fully solved. The long-period example requires a fast envelope; the uniform stability radius is fixed-lattice only.
