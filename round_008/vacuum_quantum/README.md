# Round 008 vacuum-energy branch

This branch constructs an explicitly unitary **four-dimensional flat-FLRW volume-time minisuperspace**. It proves exact cancellation of an additive scalar Hamiltonian term at unchanged initial state, a sharp state-width/curvature relation, and the absence of a normalizable zero-curvature endpoint or dilation-invariant normal state. It then calculates a massive periodic scalar's finite torus threshold and proves both a geometric response and a state-tail-dependent heavy-mass decoupling theorem.

This changes the gravitational prescription. It is not a quantization of the earlier five-dimensional compactification, a positive Euclidean gravity measure, a selection of the observed curvature, or a full PC-109 solution. Unimodular Schrödinger evolution, half-line extension families and torus Casimir determinants are established prior work.

## Results

1. [VOLUME_TIME_HILBERT.md](VOLUME_TIME_HILBERT.md): declared action, Hilbert space, domain, exact packet, curvature-width inequality, state-selection limitations.
2. [CASIMIR_RESPONSE.md](CASIMIR_RESPONSE.md): exact static determinant, finite-threshold observable response, general state-tail theorem, Gaussian-family global bounds and compact-support comparison.
3. [REVIEW.md](REVIEW.md): internal checks, limits, and independent reviews of the root resolvent and quantum-vacuum certificates.
4. [SOURCES.json](SOURCES.json): primary sources actually inspected, with the role of each.

The general density-tail theorem states that, for a fixed normalized density p(v)~c v^s near zero with c>0 and s>1/3, the mean finite threshold scales as m^(1-3s), with an explicit positive gamma/Epstein coefficient. For the regular Dirichlet Gaussian packet s=2 this gives m^-5, with a global m^-11 remainder bound. This is still decoupling. A state supported away from zero volume has an exponential bound instead. These statements concern the static adiabatic potential's expectation; full derivative corrections and matter-geometry entanglement have not been computed.

## Reproduction

Use the pinned requirements, then run:

```bash
python verify_unimodular_hilbert.py
python verify_casimir_threshold.py
python verify_quantum_decoupling.py
```

Each script writes the corresponding `*_results.json`. The mathematical arguments are in the notes. Symbolic and numerical checks do not replace them, and no Lean or outside acceptance is claimed. Numerical eigenvector phases have no physical significance; all reported finite-evolution diagnostics use phase-invariant quantities or the analytically predicted common phase. All calculations have fixed inputs, no network, no random numbers and no timing fields.

Credit: Willy Nilsson directed the research. ChatGPT performed the derivations, computations and internal review.
