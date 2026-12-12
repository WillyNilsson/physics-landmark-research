# Round010 scalar-quality matching

The previously fixed-reference, first-insertion estimate is extended to
finite scalar insertions at the certified one-loop vacuum. The exact
rational certificate gives

\[
|\theta_{\rm scalar}^{\rm direct}|<4.07\times10^{-11}
\qquad(0.1\leq\delta\leq1).
\]

The bound uses the complete scalar-exchange direct matching kernel of
Banno et al., not a mass-phase approximation. It includes all scalar
potential quality coefficients, all insertions in the exchanged scalar
matrix, quality-induced vacuum displacement, and changes of
renormalizable fermion masses and mass-basis Yukawa vertices. The
one-loop vacuum satisfies both the frozen unweighted enclosure and a
new coherent delta-squared weighted enclosure. The scalar calculation
retains the declared background R-xi gauge with xi=1.

An exact vectorial rephasing and constant eta-plane rotation restore
real fermion masses and definite neutral-vertex parity at each shifted
background. A two-sided diagonal mass factorization gives a uniform
singular-vector enclosure without dividing a heavy perturbation by the
smallest light squared-mass gap. The improved Yukawa sum is below
338.505. The finite weighted resolvent theorem from the sibling kernel
branch then controls portals that do not commute with the coherent
endpoint rescaling.

| Certified interval | Exact-comparison ceiling |
| --- | ---: |
| delta in [0.1,1] | 4.07e-11 |
| delta in [0.5,1] | 1.05e-11 |
| delta = 1 | 6.73e-12 |

The wider-interval numerical upper value is 4.064928835308836...e-11.
The related baseline-vacuum mixing is larger than the explicit quality
mixing, so vacuum transport is not negligible in the proof. A failed
coarser majorant of 3.55229196120739...e-8 is preserved as a reproducible
diagnostic; it was an upper bound, not a computed physical amplitude.

The [proof](FINITE_SCALAR_QUALITY_AT_QUANTUM_VACUUM.md) gives the physical
scope, exact matrix inequalities, coherent source calculation, basis
transport and reproduction commands. `verify_shifted_scalar_quality.py`
produces `shifted_scalar_quality_results.json`; the separate
`audit_moving_frame.py` checks the phase and singular-vector algebra.

The scalar coefficient box contains independent real ordinary-CP-even
potential coefficients. Higher-dimensional colored-fermion operators
inside loops, derivative operators, higher matching orders, a two-loop
vacuum and the complete physical strong angle remain unbounded here.
The earlier tree-quality bound is not silently combined into a total
theta certificate. PC-2 remains open.
