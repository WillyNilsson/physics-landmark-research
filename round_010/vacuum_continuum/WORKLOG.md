# Round010 continuum work log

Date: 2026-12-12. Baseline commit: `55c8db3f1b70432c11dfaa78e8636544b35ed57e`.

This branch was restricted to `round_010/vacuum_continuum/`. Earlier rounds were read as a frozen baseline and not edited. External publication and integration are left to the coordinating research workflow.

## Research decisions

The finite-grid bound in round009 loses its gap as the geometry mesh shrinks. The first step here was to separate a bound that becomes uninformative from an actual obstruction in the unbounded continuum operator. With a fixed finite set of even matter channels and positive volume endpoints, a unitary dilation gauge gives an explicit self-adjoint Dirichlet realization. This also supplies propagated form and graph domains.

The continuum excited compression is unbounded below, so the former ordered-band hypothesis is impossible. A stronger minmax calculation found exact excited/ground compressed eigenvalue crossings at an unbounded sequence of masses. For two channels, the crossing is unique for each descending excited branch, with an explicit quadratic mass enclosure. This makes the failure of a local-gap substitution for the full excited resolvent precise.

A separate wave-packet construction addresses dynamics directly. A compact carrier with momentum much larger than mass moves a finite distance in a time of order inverse momentum. The connection then rotates its fast vector by a finite amount. Its residual under the exact continuum Hamiltonian is bounded by the observation time times a fixed envelope derivative norm plus the raw bounded matter potential. Choosing momentum equal to mass squared disproves unrestricted heavy-mass operator decoupling on every fixed time interval. The carrier's diverging derivative and kinetic norms are part of the statement.

For regular states, direct Dirichlet integration by parts simplified the exact off-diagonal source to a weighted derivative norm minus a zeroth-order term. The resulting H1 source bound combines with the conserved raw scalar compression energy to give a grid-independent state comparison. A short-time derivative estimate and a lower-energy-cutoff operator estimate are included. These estimates are useful at fixed parameters and establish a small-alpha limit; they are not claimed as a heavy-mass rate.

The same domain estimates yield a quantitative sine-Galerkin limit. The principal scalar Laplacian commutes with the geometry projector; the remaining first- and zeroth-order terms are bounded against explicit sine tails. This proves an H2 rate and, by density, strong convergence for every L2 initial vector.

An attempted shortcut through the local inverse fast gap was rejected because its derivative correction generally violates the Dirichlet boundary trace. Even preparing zero derivative trace initially is insufficient: the raw compressed evolution of a sin-cubed packet generates that trace immediately. A stronger heavy-mass theorem requires a compatible boundary analysis.

## Sources and verification

Primary arXiv full texts by Panati, Spohn, and Teufel, and by Spohn and Teufel, were read for the established high-momentum limitation, finite-energy estimates, and corrected-subspace framework. Their molecular theorems were not automatically transferred to this negative-kinetic interval problem. Exact sections and roles are recorded in SOURCES.json.

The independent verifier builds sine-Galerkin weak-form matrices from smooth volume integrals. It checks oscillator algebra, the highest-channel correction, the weighted source identity, raw packet dynamics, a uniform scalar-energy subspace estimate, the constant-shift identity, spectral crossing enclosures, and high-momentum transport. Geometry cutoffs are compared where they address an actual convergence uncertainty.

An initial overly tight absolute convergence threshold failed for the highest resonance branch at 96 versus 192 sines. The measured mass shift was about 2.78e-5. A targeted refinement to 384 sines reduced the shift from the 192-sine value to about 4.88e-8. Both coarse and refined values remain in the scientific output; the work does not hide the coarse error or describe all printed eigenvalues as certified intervals.

The completed run passes 126 checks with numpy 2.3.5, scipy 1.17.0, sympy 1.14.0, and mpmath 1.3.0, using OPENBLAS_NUM_THREADS=1. The scientific JSON contains no timing fields or randomness. Reproduction and output hashes are recorded by the coordinating workflow.

## Scientific boundary

This is a fixed finite-channel continuum interval theorem, with explicit failures of unrestricted and naive-resolvent arguments. It does not remove the remaining regulators or provide cosmological state selection. PC109 remains open.
