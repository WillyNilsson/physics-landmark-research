# PC109: time-dependent matter and quantum-volume control

This round goes beyond the static Casimir potential of round008. It contains complete, scoped results for a time-dependent scalar oscillator, the first finite torus kinetic threshold, vacuum-bundle domains, and a finite coupled geometry–matter model.

**Status:** 179 checks pass across four verifiers. No full cosmological-constant solution, state-selection mechanism, continuum ultraviolet completion, or external acceptance is claimed.

## Main results

- The exact homogeneous oscillator on a prescribed de Sitter trajectory has particle production bounded by \(c^2/(m^2-c^2)\) for \(m>|c|\), with \(c=3H/2\).
- The first finite topology kinetic coefficient is a positive Bessel winding sum. For a fixed density \(p(v)\sim cv^s\), its expectation scales as \(m^{-1-3s}\). At a fixed positive volume it remains exponentially suppressed.
- The old linear Dirichlet packet has a finite inverse-gap correction norm, but divergent Hamiltonian source norm and divergent fast-excitation energy form. A quadratic packet has all three finite at the initial-state level.
- A declared finite coupled model satisfies an all-time matter-excitation bound \(4g^2/(m^2d^2)\) and a finite-time error bound against its compressed Hamiltonian.
- The raw finite model, retaining the original mode ground energy, also has an all-time theorem under an explicit separated-band condition. At \(m=400\), its exact transition-probability upper bound is approximately 0.00274426.
- Independently evolved calibrated and unsubtracted models preserve the constant-shift phase identity even when matter and volume entangle.
- The first coefficient average cannot be substituted for a quantum kinetic form. Derivatives change the state-tail power; an explicit positive-form diagnostic establishes the difference.

## Files

| File | Content |
|---|---|
| [MODE_AND_QUANTUM_DYNAMICS.md](MODE_AND_QUANTUM_DYNAMICS.md) | Exact mode evolution, shift theorem, domain repair, finite coupled theorem and massless boundary sector |
| [KINETIC_THRESHOLD.md](KINETIC_THRESHOLD.md) | Two independent coefficient derivations, winding formula, state-tail theorem, remainder bounds and kinetic-form diagnostic |
| [RAW_BAND_THEOREM.md](RAW_BAND_THEOREM.md) | All-time excitation theorem for the raw unsubtracted finite Hamiltonian |
| [verify_mode_dynamics.py](verify_mode_dynamics.py) | 37 symbolic and numerical checks |
| [verify_coupled_evolution.py](verify_coupled_evolution.py) | 42 coupled evolution and regulator checks |
| [verify_kinetic_threshold.py](verify_kinetic_threshold.py) | 27 moment, heat-kernel, lattice and state-average checks |
| [verify_raw_band.py](verify_raw_band.py) | 73 raw-band, spectral-projection and coupled-evolution checks |
| [mode_dynamics_results.json](mode_dynamics_results.json) | Mode and domain results |
| [coupled_evolution_results.json](coupled_evolution_results.json) | Calibrated and unsubtracted coupled results |
| [kinetic_threshold_results.json](kinetic_threshold_results.json) | Finite coefficient, state asymptotics and form diagnostics |
| [raw_band_results.json](raw_band_results.json) | Exact rational raw-band bounds and independent dense evolution |
| [SOURCES.json](SOURCES.json) | Primary source metadata and exact roles |
| [REVIEW.md](REVIEW.md) | Mathematical scope and internal audit |
| [WORKLOG.md](WORKLOG.md) | Round-specific research decisions |
| [requirements.txt](requirements.txt) | Tested dependency versions |

## Reproduce

From the repository root, using the listed dependencies:

    OPENBLAS_NUM_THREADS=1 python round_009/vacuum_dynamics/verify_mode_dynamics.py
    OPENBLAS_NUM_THREADS=1 python round_009/vacuum_dynamics/verify_coupled_evolution.py
    OPENBLAS_NUM_THREADS=1 python round_009/vacuum_dynamics/verify_kinetic_threshold.py
    OPENBLAS_NUM_THREADS=1 python round_009/vacuum_dynamics/verify_raw_band.py

Each script writes the corresponding deterministic scientific JSON beside itself and fails on a violated check. The passing counts are 37, 42, 27, and 73. No timing data is written to scientific results.

The positive-kernel inequalities, graph-closure argument and finite-matrix theorem are proved in the notes. Floating-point regressions are identified as numerical evidence. Decimal lattice sums and quadratures do not implement directed-rounding interval arithmetic.

## Remaining physical gap

A physical continuum boundary/state prescription and controlled renormalized matter–geometry evolution are still required. The finite theorem is not uniform as the geometry grid is removed, and the density determining the algebraic state-tail law is not dynamically selected. The work completes these reduced calculations and clarifies the next missing estimates; it does not report PC109 as solved.
