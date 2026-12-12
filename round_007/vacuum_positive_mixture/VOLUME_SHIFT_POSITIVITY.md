# Positive volume ensembles: an exact conditional obstruction

**Round 007 status.** The positive scalar mixture avoids the hard scalar-norm constraint examined in round 006. It does not automatically make a fixed-total-volume gravitational prescription reflection positive. This note proves the relevant conditional obstruction, gives a complete finite scalar-and-volume example, and identifies the assumptions that prevent extending the result to every formulation of gravity.

The outcome is not a universal no-go theorem for unimodular gravity or vacuum energy sequestering. It excludes a specific combination: a positive Euclidean measure, a bulk term that tilts a fluctuating physical volume, exact shift independence at unchanged ensemble data, and reflection positivity for fluctuating measurable half-volumes.

## 1. Bulk-shift response in a positive ensemble

Let $\mu_0$ be a positive measure, independent of the additive bulk vacuum coefficient $B$, on a fixed configuration space. It may include any number of positive auxiliary mixtures. Let $V$ be a real volume functional, and suppose

$$
 Z(B)=\int e^{-BV}\,d\mu_0
 \tag{1}
$$

is finite on an open interval with the moments needed for differentiation. The normalized measure is $d\mu_B=Z(B)^{-1}e^{-BV}d\mu_0$. For every suitable observable $O$ independent of $B$,

$$
 \frac{d\langle O\rangle_B}{dB}
 =-\operatorname{Cov}_B(O,V).
 \tag{2}
$$

In particular,

$$
 \boxed{\frac{d\langle V\rangle_B}{dB}
 =-\operatorname{Var}_B(V),\qquad
 \frac{d^2\log Z}{dB^2}=\operatorname{Var}_B(V).}
 \tag{3}
$$

Thus exact independence of all normalized observables, including $V$, forces $V$ to be deterministic. The commonly proposed exact identity

$$
 Z(B+\delta B)=e^{-\delta B\Phi_V}Z(B)
 \tag{4}
$$

also forces $V=\Phi_V$ almost surely under these assumptions: the second derivative of its logarithm is zero, and its first derivative fixes the value. Conversely, fixing $V=\Phi_V$ gives (4) immediately.

This elementary fact is useful because positive mixing of scalar kinetic coefficients cannot alter it. Nor can an additional correlated, positive, $B$-independent prior over other auxiliary constants: after integrating those constants, the remaining positive base measure still has the form (1).

The assertion is about a specified additive shift with other couplings, domains and states held fixed. A physical massive threshold can also change finite-size terms, kinetic coefficients and curvature operators; (3) is not a substitute for calculating those effects.

## 2. Reflection positivity makes the tradeoff quantitative

Now assume that the normalized measure is reflection invariant and that

$$
 V=V_++V_-,\qquad V_-=V_+\circ\theta,
 \tag{5}
$$

where $V_+$ is a real observable of the **physical positive-time algebra** with finite second moment. Define

$$
 F=V_+-\frac{\langle V\rangle}{2}.
$$

The ordinary variances obey

$$
 \operatorname{Var}(V)
 =2\operatorname{Var}(V_+)+2\operatorname{Cov}(V_+,V_-).
$$

Its reflection norm is consequently

$$
 \boxed{\langle(\Theta F)F\rangle
 =\frac12\operatorname{Var}(V)-\operatorname{Var}(V_+).}
 \tag{6}
$$

Reflection positivity requires the right-hand side to be nonnegative. Combining (3) and (6) gives

$$
 \boxed{-\frac{d\langle V\rangle}{dB}
 =\operatorname{Var}(V)\geq2\operatorname{Var}(V_+).}
 \tag{7}
$$

Within this class of measures, suppressing the response to a bulk shift suppresses physical half-volume fluctuations as well. If the total volume is fixed exactly while the half-volume still fluctuates, then

$$
 \langle(\Theta F)F\rangle=-\operatorname{Var}(V_+)<0.
 \tag{8}
$$

Equation (8) is the same mathematical obstruction as the hard-norm result, now applied to volume. Its physical-algebra assumption is indispensable. Reflection positivity is the condition used to construct the physical inner product; a negative expression for an unphysical gauge coordinate does not establish a negative-norm physical state. The general framework is described in [Jaffe and Ritter, *Reflection Positivity and Monotonicity*](https://arxiv.org/abs/0705.0712).

## 3. Complete finite example with a positive scalar mixture

The following finite model removes possible ambiguities about contours and measurable halves. It is not asserted to discretize all the constraints of general relativity.

There are two physical cell volumes $u_+,u_-\in\{1,2\}$, real scalar variables $q_+,q_-$, and a global label $s\in\{1,2\}$ with positive prior weights $\rho_s$. Reflection exchanges the two cells and fixes $s$. Take $N_1,N_2>0$ and

$$
 I_s=B(u_++u_-)
 +\frac{N_s}{2}(u_++u_-)
 +\frac{N_s}{2}\left(\frac{q_+^2}{u_+}+\frac{q_-^2}{u_-}\right),
 \tag{9}
$$

with local scalar measures $\sqrt{N_s/(2\pi)}\,dq_\pm$. All sums and Gaussian integrals are convergent for finite real $B$. The second term is a simple unit-radius winding-energy contribution. No norm of $q$ is fixed.

At fixed $s$, the two half-measures factor. The reflection norm of any square-integrable positive-half function is an integral of an absolute square. The positive sum over $s$ preserves this property, including observables that also depend on the shared label. Thus the complete unconstrained finite model is reflection positive.

Integrating each scalar gives $\sqrt{u_\pm}$. With $t=e^{-B}$ and $c_s=e^{-N_s/2}$,

$$
 Z(B)=\sum_s\rho_s
 \left[c_st+\sqrt2(c_st)^2\right]^2.
 \tag{10}
$$

The volume fluctuates and responds to $B$ as in (3). Conditional on $s$, the two volumes are independent. If $p_s$ is the resulting posterior label probability and $m_s=\langle u_+\rangle_s$, then

$$
 \operatorname{Cov}(u_+,u_-)
 =\operatorname{Var}_{p_s}(m_s)\geq0,
 \tag{11}
$$

which gives another explicit positivity check.

Next impose only $u_++u_-=3$. The allowed allocations are $(1,2)$ and $(2,1)$. Their weights are equal by reflection, even after the scalar fields and the positive label mixture are integrated. The partition function becomes

$$
 Z_{V=3}(B)=2\sqrt2\,e^{-3B}\sum_s\rho_sc_s^3.
 \tag{12}
$$

It has exact bulk-shift independence after normalization. But the bounded positive-half observable $F=u_+-3/2$ satisfies

$$
 \boxed{\langle(\Theta F)F\rangle=-\frac14.}
 \tag{13}
$$

The reflection Gram matrix of $1,u_+$ is

$$
 \begin{pmatrix}1&3/2\\3/2&2\end{pmatrix},
 \qquad \det=-\frac14.
$$

There is also a complete finite-algebra certificate. The indicators of $u_+=1$ and $u_+=2$ span every volume observable on a half. Before conditioning, their reflection matrix is

$$
 \mathsf R=\frac1Z\sum_s\rho_s\,v_sv_s^{\mathsf T},
 \qquad v_s=\begin{pmatrix}c_st\\\sqrt2(c_st)^2\end{pmatrix},
$$

which is positive semidefinite. After conditioning it is

$$
 \mathsf R_{V=3}=\begin{pmatrix}0&1/2\\1/2&0\end{pmatrix},
 \qquad \operatorname{spec}(\mathsf R_{V=3})=\{-1/2,+1/2\}.
$$

By contrast, the ordinary probability covariance matrix of $(u_+,u_-)$ after conditioning is $\tfrac14\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$ and remains positive semidefinite. Positive probability and reflection positivity are different requirements. For the full scalar-field algebra, conditional factorization proves the unconstrained model's reflection positivity; numerical Gaussian integration is only a normalization check.

This is a fully specified finite counterexample to the idea that a positive canonical scalar mixture makes subsequent fixed-total-volume conditioning harmless. The scalar mixture remains positive; the new failure comes from the volume conditioning.

## 4. A proper positive prior over a cosmological coefficient does not fix this

Suppose one tries to absorb $B$ by positively integrating a compensating coefficient $\lambda$ with a fixed prior. Provided the integral exists, the weight at a given volume is

$$
 w_B(V)=e^{-BV}\int\rho(\lambda)e^{\lambda V}\,d\lambda.
 \tag{14}
$$

The universal tilt remains. For example, a uniform normalized prior on $[-A,A]$ gives

$$
 w_B(V)=e^{-BV}\frac{\sinh(AV)}{AV}.
 \tag{15}
$$

The ratio of weights at two distinct volumes has logarithmic derivative $-(V_1-V_2)$ with respect to $B$, independently of $A$.

Reparametrizing $\lambda\mapsto\lambda+\delta B$ would require an exactly translation-invariant prior to leave the theory unchanged. There is no nonzero finite positive translation-invariant measure on the real line. All disjoint unit intervals would have the same mass, forcing either infinite total mass or the zero measure. The constant improper density also makes $\int e^{\lambda V}d\lambda$ diverge for $V>0$.

A Fourier contour is a different object: it can impose a delta constraint, but it is not the positive-prior construction. Choosing a new $B$-dependent prior can compensate the change by definition, but then the ensemble data have changed. These observations exclude this particular proposed repair, not every possible auxiliary-field action.

## 5. Why this is not a universal gravitational no-go

Several essential qualifications remain.

**Fixed background.** If the metric and coordinate region are fixed, $V$ and its coordinate half-volumes are numbers, so all these variances vanish. The positive canonical scalar-mixture theorem has no volume obstruction in that setting. It does not thereby solve gravitational backreaction.

**Gauge observables.** In a diffeomorphism-invariant theory, a coordinate half-volume need not be a physical observable. A gauge-fixed measure may violate positivity for gauge coordinates without introducing physical negative-norm states. One cannot apply (8) to such a coordinate and call it a proof about the gravitational Hilbert space.

**Relational regions.** Matter clocks might define diffeomorphism-invariant half-volumes. The theorem would apply if those quantities belonged to a common reflected positive-time algebra and the remaining assumptions held. That membership, including gravitational dressing and the treatment of the clocks, has not been established here. Merely writing an integral over a clock-defined region does not establish it.

**Gravitational contour.** A gauge-fixed gravitational functional integral, with its conformal factor, ghosts or complex contour, need not be a positive measure of the form (1). The ordinary probability-variance proof then cannot simply be transplanted. A physical positivity construction is still needed; failure of this proof to apply is not such a construction.

**Pointwise prescribed volume form.** With $\sqrt g=\omega(x)$ and a fixed coordinate domain, coordinate half-volumes are deterministic separately. Equation (8) gives zero for them. This is a genuine distinction from conditioning a fluctuating positive metric measure only on its total volume. It does not prove positivity for all physical gravitational observables; relational regions can still fluctuate.

**Volume as an external evolution parameter.** For a self-adjoint Hamiltonian $H_B=H_0+B\mathbf1$ on a prescribed time interval $\tau$, the evolution operator is $e^{-iB\tau}e^{-iH_0\tau}$. Normalized observables can be shift independent, and ordinary quantum positivity is intact. Here $\tau$ is an external parameter, not the fluctuating positive-time observable in (5). The verifier includes a two-level example. A valid unimodular-time construction must show that it realizes such a physical interpretation; the Euclidean total-volume conditional probability alone does not establish it.

## 6. Established unimodular and sequestering context

The distinction between prescribed volume data and a cosmological constant supplied as a boundary or state parameter is established prior work.

[Fiol and Garriga, *Semiclassical Unimodular Gravity*](https://arxiv.org/abs/0809.1371), explicitly distinguish fixed-volume histories from integration over volume with an arbitrary weight. Their Section 4 shows that the added volume variation changes the classical equations, while Section 3 discusses finite-volume semiclassical difficulties. We do not infer a positivity theorem from those results.

[de Brito, Melichev, Percacci and Pereira](https://arxiv.org/abs/2105.13886) give a formal equivalence between a suitable fixed-total-volume gravity path integral and a unimodular one, using a specified partial gauge fixing and measure. Their construction is a reason to audit the measure and physical algebra carefully, rather than equating a coordinate-volume probability toy with all unimodular quantizations.

[Buchmüller and Dragon, *The cosmological constant as a boundary term*](https://arxiv.org/abs/2203.15714), distinguish a nondynamical volume element from the covariant form-field construction and their corresponding state/evolution descriptions. Their discussion leaves the small cosmological constant as state data. This supports the boundary-condition qualification; it does not supply the missing positive gravitational measure for the present compactification.

[Padilla and Saltas, *A note on classical and quantum unimodular gravity*](https://arxiv.org/abs/1409.3573), emphasize the radiative-instability issue when an integration constant is held as boundary data. Our fixed-volume identity cannot be used to claim invariance in that different ensemble. In particular, if the full stress tensor includes $-Bg_{AB}$, maintaining the same five-dimensional geometry under $B\mapsto B+\delta B$ shifts the corresponding integration constant by $-\kappa_5^2\delta B$. Holding its numerical value fixed is not the operation tested by (4).

The local sequestering construction of [Kaloper, Padilla, Stefanyszyn and Zahariade](https://arxiv.org/abs/1505.01492) contains additional auxiliary structure and an arbitrary residual curvature contribution. [Bufalo, Klusoň and Oksanen](https://arxiv.org/abs/1606.01282), Section 4, already discuss integrating over constant sectors with state-dependent weights and boundary conditions. Those integrations are not a novelty of the present mixture. Their Lorentzian amplitudes and auxiliary-dependent protected volume must not be identified with the positive Euclidean measure assumed in (1) without checking the hypotheses.

## 7. Conclusion and remaining obligation

The positive scalar mixture closes the earlier scalar-norm positivity failure at fixed background. If exact additive-shift cancellation is then obtained by sharply conditioning a positive Euclidean metric ensemble on total volume, the next necessary test is the physical half-volume algebra. The complete finite example fails that test, and equations (3)–(8) give the general conditional reason.

A pointwise volume form, a different physical clock, a different boundary-state ensemble, or a complex gravitational contour may evade a hypothesis. Each is a substantive change requiring its own quantum construction. None is automatically supplied by finding a stationary radius. No complete gravitational reflection-positivity construction, observed-curvature selection, ultraviolet completion or solution of PC-109 is established here.

## Reproducibility

`verify_volume_obstruction.py` checks the covariance and reflection identities, the complete finite two-cell model, the hard-volume negative Gram matrix, independent scalar Gaussian integrals, the positive compensator-prior example, and the external-time qualification. Its results are in `volume_obstruction_results.json`. The theorem statements and proofs above are elementary exact derivations; no priority claim is made.
