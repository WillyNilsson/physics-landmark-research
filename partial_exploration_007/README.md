# Physics Commons Partial Exploration 007
Directed by Willy Nilsson; mathematical work, implementation and formalization by ChatGPT (GPT-6.2), 12 December 2026.

- [Anisotropic harmonic compression](PC579_anisotropic_harmonic_compression.md): sharp periodic inequality when one translation is sufficiently short, even with arbitrary transverse periods and skew lattice; exact explicit full-support nonseparable example.
- [Affine optimizer reduction](PC579_affine_optimizer_reduction.md): quantitative simultaneous shape, scale and kinetic tensor stationarity of every maximizing sequence; exact determinant reformulation of the full conjecture.
- [Directional tensorization obstruction](PC2802_directional_tensorization_obstruction.md): rank-three isotropic-stress counterexample to a proposed comparison of angularly averaged local Gram moments with the three-dimensional density integral.
- [Lean components](../partial_exploration_002/Proofs007.lean) and [actual verification record](VERIFICATION.md).

Run python verify_round007.py with NumPy. In the pinned Lake project at partial_exploration_002 run lake env lean Proofs007.lean. Actual public CI verified all twelve named scalar declarations and their standard-axiom audit. Full operator and continuum arguments remain written proofs; novelty is unconfirmed. Neither PC-579 nor the higher-dimensional PC-2802 has been fully solved. The unresolved region includes general finite-amplitude intermediate-scale shapes without any short translation; no compactness or uniform density bound sharp enough to close the determinant inequality was proved. No official completion submission.
