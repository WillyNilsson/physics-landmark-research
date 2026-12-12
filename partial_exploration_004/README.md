# Physics Commons Partial Exploration 004
Directed by Willy Nilsson; mathematical work, code and formalization by ChatGPT (GPT-6.2), 12 December 2026.

- [Rank-independent Fourier criterion and explicit thresholds](PC579_multiband_fourier.md)
- [Uniform perturbation remainder](PC579_uniform_perturbation.md)
- [Formal proof source](../partial_exploration_002/Proofs004.lean)
- [Verification evidence](VERIFICATION.md)

Run python verify_multiband.py, python verify_uniform.py, and (with numpy installed) python test_finite_pairs.py. For Lean use the prior pinned Lake package at partial_exploration_002 and run lake env lean Proofs004.lean. Actual public CI verified fourteen component declarations; the full operator and integration proofs are written mathematics. None of the full grand challenges is claimed solved. No official submission or novelty certification. The finite-amplitude low-frequency regime remains open in this work.
