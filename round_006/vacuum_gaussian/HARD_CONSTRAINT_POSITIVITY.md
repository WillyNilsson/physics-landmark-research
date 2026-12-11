# A sharp Euclidean norm constraint can destroy reflection positivity

**Round 006 status, 11 December 2026.** This note proves a finite-regulator obstruction to the proposed quadratic-constraint repair. It gives a connected local lattice example whose unconstrained Gaussian measure is reflection positive and whose sharply constrained measure is not. It also proves that positive mixtures of the ordinary Gaussian theories preserve reflection positivity, while relinquishing the sharp norm constraint. These are complete statements within their stated assumptions. They do not solve the vacuum-energy landmark, and they are not a no-go theorem for every gravitational or fixed-volume path integral.

The associated new action and its exact finite-mode integral are in `GAUSSIAN_CONSTRAINT_MODEL.md`. The small homogeneous minimum calculated there is a diagnostic of a reduced Euclidean functional. It is not accepted as a conventional unitary quantum vacuum in view of the obstruction here.

## 1. Why Gaussianity at a fixed multiplier is insufficient

The earlier area source involved a nonlinear square root of the scalar gradient. Its source derivative was uncontrolled in the proposed small-field construction. Replacing the area by a quadratic gradient norm makes the scalar integral Gaussian **at each fixed positive kinetic coefficient**. Integrating a Fourier multiplier then fixes the norm exactly, however, and changes the field measure into a non-Gaussian action-shell measure.

A positive Euclidean probability density is not enough for the usual reconstruction of a positive-norm Lorentzian theory. For the scalar observable algebra one also tests reflection positivity. Let $\theta$ reverse Euclidean time, let $F$ depend only on the designated positive-time fields, and set

$$
 (F,F)_{\rm OS}=\int \overline{F(\theta\phi)}F(\phi)\,d\mu(\phi).
 \tag{1}
$$

The required inequality is $(F,F)_{\rm OS}\geq0$. This is one necessary positivity condition; it is not the entirety of the reconstruction hypotheses. The primary framework and scalar examples are reviewed and proved in [Jaffe and Ritter, *Reflection Positivity and Monotonicity*](https://arxiv.org/abs/0705.0712), especially Section 2 and Theorem 1. Our finite counterexample below is derived directly and does not rely on an inference about a gravitational conformal-factor contour.

## 2. A conditional exact theorem

Assume all of the following.

1. The background and regulator are fixed. The normalized measure $\mu$ is real, positive, and invariant under $\theta$.
2. There is a real observable $K_+$ in the positive-time algebra, with finite second moment. Its reflected counterpart is $K_-=K_+\circ\theta$.
3. The constraint is imposed sharply: $K_++K_-=\Phi$ almost surely.
4. The half-norm fluctuates: $\operatorname{Var}_{\mu}(K_+)>0$.

Then the measure is not reflection positive. In fact, for

$$
 F=K_+-\frac{\Phi}{2},
$$

reflection invariance gives $\langle K_+\rangle=\Phi/2$, while the constraint gives $F\circ\theta=-F$ on its support. Consequently,

$$
 \boxed{(F,F)_{\rm OS}=-\operatorname{Var}_{\mu}(K_+)<0.}
 \tag{2}
$$

The measurability assumption matters. A lattice link crossing the reflection plane cannot silently be assigned to a strictly positive-time algebra. A shared, fluctuating boundary term cannot silently be treated as a constant. Nor may one diagonalize a quadratic form by mixing the two halves and then regard the transformed coordinates as the original positive-time fields. The following connected lattice example avoids those shortcuts: its failing test function uses only a site strictly on the positive side.

## 3. Connected local lattice certificate

Take a one-dimensional lattice at positions $-2a,-a,0,a,2a$. Fix only the outer endpoints to zero, and retain the three real interior fields $q_-,q_0,q_+$. Set

$$
 K=q_-^2+(q_0-q_-)^2+(q_+-q_0)^2+q_+^2=q^{\mathsf T}Aq,
$$

$$
 A=\begin{pmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{pmatrix},
 \qquad
 A^{-1}=\frac14\begin{pmatrix}3&2&1\\2&4&2\\1&2&3\end{pmatrix}.
 \tag{3}
$$

Reflection exchanges $q_+$ and $q_-$ and fixes $q_0$. This is a connected, nearest-neighbor derivative action. No link is removed at the reflection plane.

### The ordinary canonical theory is reflection positive

For every $N>0$, use the measure

$$
 d\mu_N=Z_N^{-1}e^{-NK/2}\,dq_-dq_0dq_+.
$$

Conditioning on $q_0$, the two sides factor. For a test function $F(q_+)$, its reflection norm is

$$
 \frac1{Z_N}\int dq_0\left|
  \int dq_+\,F(q_+)
  e^{-N[q_+^2+(q_+-q_0)^2]/2}
 \right|^2\geq0.
 \tag{4}
$$

The same conditional argument includes test functions depending on the fixed-plane field when the chosen positive algebra includes it.

### The hard action shell has a negative reflection norm

Now use the normalized delta-shell measure

$$
 d\mu_\Phi=Z_\Phi^{-1}\delta(q^{\mathsf T}Aq-\Phi)\,d^3q,
 \qquad \Phi>0.
 \tag{5}
$$

This is the measure defined by a Fourier multiplier. It is not an unweighted Euclidean surface-area measure on the ellipsoid; the delta function includes its usual inverse-gradient Jacobian.

Changing coordinates only to evaluate moments, the standard sphere moments give

$$
 \langle q_iq_j\rangle=\frac{\Phi}{3}(A^{-1})_{ij},
$$

$$
 \langle q_iq_jq_kq_l\rangle=\frac{\Phi^2}{15}
 \left[(A^{-1})_{ij}(A^{-1})_{kl}
 +(A^{-1})_{ik}(A^{-1})_{jl}
 +(A^{-1})_{il}(A^{-1})_{jk}\right].
 \tag{6}
$$

In particular,

$$
 \langle q_+^2\rangle=\frac{\Phi}{4},\qquad
 \langle q_+^2q_-^2\rangle=\frac{11\Phi^2}{240}.
$$

Choose the **strictly positive-time** observable

$$
 F(q_+)=q_+^2-\frac{\Phi}{4}.
$$

It is bounded on the shell because $0\leq q_+^2\leq3\Phi/4$. Then

$$
 \boxed{\langle F(q_-)F(q_+)\rangle
 =\frac{11\Phi^2}{240}-\frac{\Phi^2}{16}
 =-\frac{\Phi^2}{60}<0.}
 \tag{7}
$$

Equivalently, the reflection Gram matrix of $1,q_+,q_+^2$ has determinant $-\Phi^3/720$. This is an exact sign certificate with a bounded test function. Whitening in the calculation of (6) does not redefine the observable algebra.

The example is a real scalar fluctuation regulator. A proposed compact-field or gauge construction must still identify its physical positive-time algebra and its allowed sectors. The general theorem applies wherever its half-norm assumptions hold. The counterexample proves that imposing a sharp norm does not automatically preserve the positivity of a Gaussian local theory; it does not assert that every possible regulator or gravitational constraint has already been covered.

## 4. A quantitative radial example

There is a useful exact tradeoff in another finite example. Let $J=2m$ real coordinates split evenly into positive and negative halves, let

$$
 K=|x_+|^2+|x_-|^2,
$$

and take a rotationally invariant probability measure. At a fixed $K$, the fraction $|x_+|^2/K$ has a beta distribution with parameters $m/2,m/2$. For $F=|x_+|^2-\langle K\rangle/2$, direct integration gives

$$
 (F,F)_{\rm OS}
 =\frac{J\operatorname{Var}(K)-2\langle K\rangle^2}{4(J+2)}.
 \tag{8}
$$

Reflection positivity therefore requires, in this specified radial model,

$$
 \operatorname{Var}(K)\geq\frac{2\langle K\rangle^2}{J}.
 \tag{9}
$$

A hard shell gives $-\Phi^2/[2(J+2)]$. A single canonical Gaussian saturates (9). For a positive mixture of canonical Gaussians, writing $u=1/N$, one obtains

$$
 (F,F)_{\rm OS}=\frac{J^2}{4}\operatorname{Var}(u)\geq0.
 \tag{10}
$$

Equation (9) is not asserted as a universal inequality for all field theories. It is an exact diagnostic of how eliminating norm fluctuations conflicts with positivity in this family.

## 5. The positive-mixture alternative

Suppose every normalized canonical measure $\mu_N$, $N>0$, is reflection positive on the same reflected background and observable algebra. Then

$$
 d\mu=\int_{0}^{\infty}p(N)\,d\mu_N\,dN,
 \qquad p(N)\geq0,\qquad \int p(N)dN=1,
 \tag{11}
$$

is reflection positive, simply because (1) is linear in the measure. This statement remains true for positive discrete mixtures.

With respect to the common underlying field measure, its norm-dependent factor has the form

$$
 w(K)=\int_0^\infty\rho(N)e^{-NK/2}\,dN,
 \qquad\rho(N)\geq0,
 \tag{12}
$$

where $\rho$ includes canonical normalization factors. Wherever finite, $w(K)>0$ for finite $K>0$ if the measure is nonzero. Its derivatives, when defined, obey

$$
 (-1)^j w^{(j)}(K)
 =\int_0^\infty\rho(N)(N/2)^j e^{-NK/2}\,dN\geq0.
 \tag{13}
$$

Such a weight cannot equal a sharp delta shell at a positive $\Phi$. At fixed finite $J$, (9) also quantifies the unavoidable fluctuations in the radial Gaussian example. A bulk limit with $J\to\infty$ can make relative fluctuations small; the statement is not that all canonical and microcanonical limits remain different.

This replacement is an honest surviving mathematical lead: use a positive prior over ordinary kinetic coefficients instead of a Fourier contour that fixes the norm. It does **not** by itself stabilize the radius, select that prior, or prove that a subsequently integrated gravitational measure is reflection positive. The old exact norm equation must be removed and rederived for such a new ensemble. Keeping the old equation while using (11) would combine two different theories.

## 6. Scope, prior work and conclusion

Fixed-action quantum field theory is established prior work. [Andrew Strominger, *Microcanonical quantum field theory*, Annals of Physics 146 (1983), 419–457](https://doi.org/10.1016/0003-4916(83)90040-4), explicitly describes canonical equivalence in an appropriate **bulk limit**. Only its primary abstract was audited here; no claim about the full proof is made. The finite-shell result above does not contradict a limit in which fixed finite subsets approach Gaussian distributions. For example, the finite-shell four-point correction relative to a Gaussian is of order $1/J$. A half-volume observable can nevertheless have the negative norm (8) at every finite $J$.

Fixing a Euclidean action is also different from selecting a fixed-energy density operator of a Hamiltonian quantum theory. No assertion about the positivity of the latter follows from this calculation.

The result excludes the proposed inference “the scalar is Gaussian at a multiplier saddle, therefore its exact sharp-constraint theory is a unitary completion.” For the stated fixed-background implementations, the positivity test must be passed separately, and the explicit local implementation fails it. A modified positive-mixture ensemble is compatible with reflection positivity at fixed background, but its stabilization and cosmological mechanism remain unproved. No novelty or full-landmark claim is made.

## Verification

Run `python verify_gaussian_constraint.py`. It checks the exact connected-chain moments and negative Gram determinant, the positive canonical and mixture Gram matrices, the radial variance identity, the finite-mode source equations, and the separately labeled reduced gravitational Hessian. `gaussian_constraint_results.json` records results and limits.

The connected-chain moment calculation and canonical conditioning proof were independently reviewed by another research agent. That review confirmed the sign and required the wording “delta-shell measure,” as used here. This is an internal mathematical audit, not external peer review.
