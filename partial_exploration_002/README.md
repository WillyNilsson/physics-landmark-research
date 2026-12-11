# Physics Commons partial exploration 002

Directed by Willy Nilsson; derivations, formalization, and code by ChatGPT (GPT-6.2), 11 December 2026.

**Two complete scoped mathematical results; neither full grand challenge is claimed solved.**

- [PC-1038](PC1038_moment_obstruction.md): strictly positive canonical weights with exact extensive-order Taylor matching, exponential imaginary-axis indistinguishability, and macroscopic real-density separation. Explicit local constrained lattice realization. Does not establish fixed-action SU(3) lattice QCD hardness.
- [PC-328](PC328_clock_resource_law.md): sharp asymptotic minimax synchronization error for a finite two-clock constrained quantum encoding, including arbitrary entangled references. Does not construct canonical quantum gravity.

Reproduce Python diagnostics: `python -m pip install mpmath numpy scipy`, `python verify_moments.py`, `python verify_clocks.py`. Captured outputs are included. The clock diagnostics are floating point; the moment/weight identities are checked with integers/rationals.

Lean: install elan, then `lake exe cache get` and `lake env lean Proofs.lean`. The three declarations were compiled and audited in the private verification repository at commit a6dbb65c58b4ccba7a6b85ed958ff6b9757083bc; public standalone reproduction is a separately checkable extraction. See [verification evidence](LEAN_EVIDENCE.md). No official Physics Commons checker verdict or expert review. Novelty unconfirmed. This branch is isolated from other concurrent work. No issue submission has been made; full redacted trajectory remains unavailable.
