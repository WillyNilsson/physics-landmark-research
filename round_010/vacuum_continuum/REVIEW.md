# Internal review: continuum branch

## What is proved

- The model is the explicit finite even-channel compression, including its negative highest-level correction, on a fixed positive interval with Dirichlet values in every channel. The unitary gauge maps the stated domain exactly to the ordinary Dirichlet domain.
- Self-adjointness uses a bounded Hermitian perturbation of a self-adjoint negative Laplacian. No semiboundedness of the original Hamiltonian is assumed. The positive form used for regularity is \(c-H\).
- The raw ground potential remains \(m/(2v)-\alpha/(8v^2)\). Only a scalar \(B\) is factored out, as an overall phase.
- The two-channel crossing theorem is a minmax and continuity argument about the exact continuum compressed operators. Its mass enclosures force infinitely many crossings at unbounded mass. A singular \((QHQ-E)^{-1}\) is not inferred merely from a large kinetic norm.
- The high-momentum theorem is a residual estimate for an explicit smooth Dirichlet comparison state that stays away from both walls. Momentum and observation time are specified together. Its limiting excitation is positive, while the error is \(O((1+m)/p)\).
- The regular-state comparison follows from the exact source identity and a conserved scalar form energy. It does not silently use a full spectral gap. The comparison and cutoff bounds apply to full vectors, and hence also bound excitation probabilities.
- The continuum Galerkin theorem uses a scalar second-order principal part commuting with sine projection. Lower-order residuals and propagated \(H^2\) norms give an explicit rate. Density extends convergence to all \(L^2\) initial vectors.

## Domain points checked explicitly

The covariant first derivative has a finite-dimensional smooth connection on the closed interval. Multiplication by its unitary gauge preserves both endpoint traces and Sobolev classes. The ground projection is constant in the moving oscillator representation and preserves the full operator domain.

The source identity contains a negative zeroth-order term after integration by parts. Its sign is not a negative squared norm: the complete expression is the sum of the two nonnegative channel norms in equation (24). The vanishing Dirichlet boundary term is essential. For two retained channels, the four-quanta term is absent and the coefficient changes from \(17/32\) to \(5/8\).

The local inverse fast-gap correction is an \(L^2\) function but generally has a nonzero endpoint trace proportional to \(f'\). It therefore cannot be inserted into a full-Hamiltonian commutator proof on the stated domain. An initially vanishing derivative trace is not preserved; the \(\sin^3\) packet gives an explicit first-time-derivative example.

## What the obstructions do not establish

The high-momentum carriers have diverging \(H^1\) norms and increasingly negative energy. They do not disprove an adiabatic theorem on a uniformly restricted family. The compressed-spectrum crossings do not alone prove complete transition or a transition time in the full Hamiltonian. Numerical nonzero couplings and large selected-time transitions are recorded as finite Galerkin observations.

The state bound gives a useful continuum estimate and a small-\(\alpha\) limit. Its mass dependence does not prove a heavy-mass decoupling rate. The numerically decreasing excitation of one packet is not promoted to such a theorem.

## Numerical scope

The verifier uses the weak-form sine matrix, checks its integration-by-parts identity and gravitational sign, and retains the original raw matter term. It compares geometry cutoffs for the main packets and the high-momentum fixture. The branch-32 resonance required a targeted third cutoff: the 96-to-192 mass shift was about \(2.78\times10^{-5}\), while the 192-to-384 shift was about \(4.88\times10^{-8}\). The refined value is reported with that provenance.

Numerical integrals and eigenvalues are floating-point regressions. Analytic continuum theorems are established in the proof note, independently of decimal values. The finite resonance trajectories do not certify long-time cutoff convergence; they are illustrative calculations only.

## Limits that remain open

The fast-channel cutoff, positive lower-volume wall, full-field ultraviolet renormalization, physical boundary/state selection, and inhomogeneous degrees of freedom remain unresolved. The source bound's independence of the finite channel count does not itself give an infinite-channel self-adjoint construction. The general propagation and Galerkin constants grow with the fast cutoff and with mass. PC109 is not solved.
