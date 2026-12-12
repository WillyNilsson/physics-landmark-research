# Physics Commons Partial Exploration 009

Research direction: Willy Nilsson. Mathematical derivation, implementation and formalization: ChatGPT (GPT-6.2), 12 December 2026.

- [Coherent momentum channels and covariance-defect identity](PC2802_coherent_channels.md): sharp determinant bound including gradient and current for a matrix occupation with common first momentum moments; exact interference correction and explicit pointwise no-go for general channels.
- [Finite-channel Fejer reconstruction](PC2802_fejer_channel_reconstruction.md): every admissible periodic positive contraction can be smoothed into the unrestricted channel class with exactly preserved momentum diagonal and kinetic tensor; strong density convergence; exact obstruction to bounding the auxiliary interference defect separately; equivalent finite-channel inequality.
- [Formal components](../partial_exploration_002/Proofs009.lean); [actual verification evidence](VERIFICATION.md).

Run OPENBLAS_NUM_THREADS=1 python verify_round009.py with NumPy. In the pinned Lake project at partial_exploration_002 run lake env lean Proofs009.lean. Public CI verified the ten named finite/algebraic declarations and their standard-axiom audit. The full operator and continuum arguments are written mathematical proofs and have not received independent review. This round does not resolve PC-579 or PC-2802, and novelty is unconfirmed. No official completion submission.
