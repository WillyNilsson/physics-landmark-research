# Physics Commons Partial Exploration 008
Directed by Willy Nilsson; mathematical work, code and formalization by ChatGPT (GPT-6.2), 12 December 2026.

- [Spectral separation without short primitive periods](PC579_spectral_separation.md): multiband fast-direction criterion, strengthened moment comparison, explicit positive nonseparable family with all three primitive periods tending to infinity and fixed slow Fourier power.
- [Transport determinant theorem](PC2802_transport_determinant.md): sharp determinant and full gradient bound for convex mixtures of transported homogeneous positive contractions, plus an exact non-density obstruction.
- [Lean components](../partial_exploration_002/Proofs008.lean) and [actual verification record](VERIFICATION.md).

Run OPENBLAS_NUM_THREADS=1 python verify_round008.py with NumPy. In the pinned Lake project at partial_exploration_002 run lake env lean Proofs008.lean. Actual public CI verified eleven scalar declarations and their standard-axiom audit. Full continuum proofs remain written mathematics; the current results are restricted. Novelty is unconfirmed. Neither PC-579 nor PC-2802 has been fully solved; the general determinant inequality and arbitrary finite-amplitude potentials without spectral separation remain open in this work. No official completion submission.
