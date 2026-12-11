# Bounded independent cross-reviews

These are internal, read-only mathematical reviews by the matching agent, not external peer review or official Physics Commons validation. Neither result supplies the missing strong-CP angle.

## 1. Connected-lattice hard-norm obstruction

Reviewed `../vacuum_gaussian/HARD_CONSTRAINT_POSITIVITY.md` and the reflection section of `../vacuum_gaussian/verify_gaussian_constraint.py` directly.

For the connected three-interior-site chain with only the outer endpoints fixed, the matrix

$$
A=\begin{pmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{pmatrix},
\qquad
A^{-1}=\frac14\begin{pmatrix}3&2&1\\2&4&2\\1&2&3\end{pmatrix}
$$

is positive definite. The normalized measure is specifically
`delta(q^T A q-Phi) d^3q`, including its delta-function Jacobian, not unweighted ellipsoid surface area. Its sphere-derived moments give

$$
\langle q_+^2\rangle=\Phi/4,
\qquad
\langle q_+^2q_-^2\rangle=11\Phi^2/240.
$$

The strictly positive-time observable `F=q_+^2-Phi/4` therefore has reflection norm `-Phi^2/60`; the displayed Gram determinant is `-Phi^3/720`. Both signs and constants are correct. Whitening is used only to compute the moments and does not change the physical reflection or positive-time observable algebra.

For the canonical Gaussian, conditioning on the middle field factorizes the two halves and proves reflection positivity. Positive normalized mixtures preserve that inequality by linearity. The conditional half-norm theorem separately states the needed measurability and reflection-invariance hypotheses; no crossing link or fluctuating boundary term is silently placed in a strictly positive-time algebra. The finite action-shell counterexample does not establish a general no-go for gravitational or fixed-volume path integrals.

## 2. Zero-hypercharge-mixing one-loop continuation

Reviewed `../strong_cp_spectrum/verify_zero_mixing_continuation.py` and the relevant tree-potential and finite-condition definitions in `../strong_cp_spectrum/compute_spectrum.py`.

The exact claim requires zero **renormalized** hypercharge/new-vector kinetic mixing at the chosen scale, fixed renormalization scale, fixed new/new kinetic mixing, no tree Higgs/singlet portal, and ordinary one-loop functions evaluated with tree masses. Let the singlet deformation be

$$
V_{s,\delta}(s)=\delta^{-2}V_{s,1}(\delta s),
\qquad 0<\delta\leq1,
$$

with new Yukawas and gauge couplings multiplied by `delta`. Then the singlet tree Hessian at a general background is the original Hessian at `delta s`. The fermion matrices are equal at those paired backgrounds. With the new gauge block isolated from hypercharge, the canonically normalized gauge-background matrix is equal as well. Thus the whole specified one-loop potential obeys

$$
V^{(1)}_\delta(H,s)=V^{(1)}_1(H,\delta s).
$$

This equality includes the gauge-fixed scalar, vector and ghost operators; it is not inferred just from the physical scalar eigenvalues at the target vacuum.

The finite singlet tadpole mass condition scales by `delta^2`: its loop gradient has one power of `delta`, and the target singlet coordinate is enlarged by `1/delta`. The Higgs tadpole condition and the finite radial-Higgs-curvature quartic stay fixed. With

$$
D_\delta=\operatorname{diag}(I_H,\delta I_s),
$$

the retuned, truncated one-loop curvature is consequently

$$
\boxed{\mathcal H_\delta
=\mathcal H_T+D_\delta(\mathcal H_1-\mathcal H_T)D_\delta
=D_\delta\mathcal H_1D_\delta
 +(1-\delta^2)\operatorname{diag}(0_H,\mathcal H_{T,s}).}
$$

The Higgs and singlet gauge-orbit subspaces are separate; `D_delta` preserves their span. Positivity on the physical quotient therefore follows from the positive baseline and the nonnegative tree singlet block. If the normalized baseline correction has operator norm `r<1`, the stronger bound is

$$
\mathcal H_\delta\succeq
(1-r)\mathcal H_{T,H}+(1-r\delta^2)\mathcal H_{T,s}
$$

on that quotient. This agrees with the implemented finite-counterterm scaling and matrix identity.

The finite one-loop counterterms must not be reinserted into the loop masses: doing so would change the truncation and the identity. Zero hypercharge mixing is a renormalized boundary condition, not an RG-invariant property. The conclusion concerns local, gauge- and scheme-specified one-loop curvature; it says nothing by itself about pole masses, global or RG stability, higher-loop corrections, quality-induced vacuum shifts, or theta.
