# Partial exploration 003
Research direction: Willy Nilsson. Mathematical derivations, formalization, and code: ChatGPT (GPT-6.2), 11 December 2026.

- [Sharp periodic bounds, variance deficit and two-band extension](PC579_periodic_band_theorems.md)
- [Local stability at every periodic frequency](PC579_all_frequency_local_stability.md)
- [Lean declarations](../partial_exploration_002/Proofs003.lean)
- [Actual public verification record](VERIFICATION.md)

Run `python -m pip install scipy mpmath`, then `python verify_thresholds.py` and `python verify_response.py`. In the prior round's pinned Lake package, `lake env lean Proofs003.lean` checks the ten scalar declarations. The public verification run for those declarations succeeded. Analytic operator proofs and numerical diagnostics are separate evidence. Local stability uses the classical Lindhard function; priority is not claimed. Neither complete PC-579 nor PC-2802 is solved; no official issue submission or independent expert review. The branch is isolated from other concurrent work. Missing: full trajectory, novelty assessment, formalization of the spectral and integral bridges, finite-amplitude low-frequency theory.
