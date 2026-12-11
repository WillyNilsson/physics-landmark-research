# Physics landmark research — round 006

**11 December 2026. No full landmark problem has been solved.** This round completes a specified strong-CP scalar-potential cancellation, computes the complete one-loop local scalar curvature of the stated model, derives an exact gauge-sensitive obstruction, and develops a mass-preserving coupling deformation with a certified tree-quality window. The parallel vacuum-energy route produces an exact finite-regulator integral and an explicit reflection-positivity obstruction to its hard-constraint prescription.

Willy Nilsson directed the project. ChatGPT (GPT-6 Astra Pro) performed the research, derivations, code and internal cross-review. Independent calculations by other instances of the same model are internal review, not external expert acceptance.

## 1. What changed

The strongest surviving physical direction remains the aligned gauged Nelson–Barr construction for **PC-2, the strong CP problem**. The previous positive-Higgs-mass remainder did not yet include all interactions required by the Higgs potential. Completing that calculation gives an exact zero in its specified sector. The remaining gauge class has a different outcome: an explicit nonzero invariant prevents a proposed universal symmetry shortcut.

That obstruction motivated a constructive change of parameters. New singlet vevs can be enlarged while their Yukawa couplings are reduced, leaving the full fermion mass texture unchanged. The corresponding scalar potential has an exact scaling identity. A tenfold deformation retains a conditional all-degree tree-quality bound below $1.126\times10^{-11}$. It also reduces the new-boson radiative terms, although it leaves a calculable Standard Model/heavy-fermion sector to be matched.

For **PC-109, the cosmological constant problem**, a quadratic replacement for the troublesome nonlinear scalar constraint is exactly integrable at finite regulator. Its global equation includes the full fluctuation contribution. However, imposing that quadratic norm sharply can destroy reflection positivity even on a connected local Gaussian lattice. A stationary point of the resulting reduced gravitational action therefore cannot establish a unitary physical completion. A positive mixture of canonical scalar theories preserves that positivity property, but no longer imposes the same sharp norm constraint.

| Workstream | Completed result | Remaining physical limitation |
| --- | --- | --- |
| PC-2, scalar matching | Exact stationary-vacuum cancellation of the stated gaugeless portal/up mass sector, with arbitrary tree neutral mixing | Extra Yukawa/vev orders, gauge graphs and broader direct matching remain |
| PC-2, scalar spectrum | Complete one-loop constant-background potential and positive local curvature spectrum in a declared gauge and finite scheme | Curvature masses are not poles; vevs and Higgs curvature are renormalization inputs |
| PC-2, gauge algebra | Closed resolvent invariant and exact classification of its vanishing charge assignments | An allowed invariant does not compute a loop amplitude |
| PC-2, coupling deformation | Exact mass preservation, one-loop curvature continuation for every $0<\delta\le1$ along the specified deformation at a stated boundary, and recomputed infinite-series tree-quality certificate | New-boson coefficients and the surviving Standard Model sector are not yet a total-angle bound |
| PC-109, quadratic constraint | Exact finite-mode norm integral, source and reduced Hessian identities | Renormalized continuum constraints and the full gravity determinant remain separate |
| PC-109, consistency test | Negative reflection norm in an explicit connected three-site model | Scoped obstruction to the hard scalar-norm prescription, not every gravitational path integral |

PC-308, quantum measurement, receives no new claim in this round. The finite Bell-dynamics construction from round004 remains an application of established prior work.

## 2. Strong CP: the Higgs-potential completion cancels

The round005 common-positive-mass integral was a completed Green-function calculation, but it could not be identified with the physical broken-electroweak contribution. The radial Higgs and charged Goldstone have different masses, and the same potential generates additional cubic vertices. Omitting those vertices changes the answer.

Write $H=(G^+,(v+h+iG^0)/\sqrt2)^T$ and let the scalar potential be any real $V(H^\dagger H,s)$ for canonically normalized new neutral scalars $s_j$. Define the neutral Hessian $\mathbb M^2$, charged-Goldstone mass squared $g=V_\rho$, cubic vector $c_A=\partial_{\phi_A}\partial_{G^+}\partial_{G^-}V$, and radial unit vector $e_h$. Direct differentiation gives

$$
v c=(\mathbb M^2-gI)e_h.
$$

For $D(P)=(PI+\mathbb M^2)^{-1}$ and every new-scalar endpoint $j\ne h$,

$$
(Dc)_j=-\frac{P+g}{v}D_{jh}.
$$

The Higgs stationarity equation is $vg=0$. At a broken tree vacuum with $v\ne0$, $g=0$. The entire weighted graph sum then reduces to an inner integrand whose numerator is

$$
K-2C+P-Q=0,
\qquad K=k^2,\quad P=p^2,\quad C=k\cdot p,\quad Q=(p-k)^2.
$$

The logarithmic determinant product is included. This is a cancellation before integration, valid in arbitrary dimension; it does not discard an evanescent factor or rely on setting a scaleless integral to zero.

The graph count is also explicit. At this order the open chain contains two up Yukawas, one down-Higgs Yukawa and one new-scalar Yukawa endpoint. The external down-doublet component permits at most one original Yukawa vev. After quadratic mixing is resummed, two-loop topology allows either the neutral-mixing graph or one charged-pair cubic graph, with the two allowed vev placements. The remaining placements factorize or are treated by the stated tadpole conditions. This establishes completeness within that scalar-potential monomial.

For a single portal, the completed first mass-dependent coefficient is proportional to $m^2+\lambda v^2$, which vanishes at the classical Higgs vacuum. The earlier finite common-mass kernel remains mathematically correct; its physical potential completion is now resolved in this sector.

A separate flavor argument excludes an independent analytic hard pure-gluon coefficient at exactly that open flavor degree: $H_uY_BF_j$ has one doublet and one down-singlet index and cannot form a flavor singlet without another down-sector spurion. This does not exclude infrared mass phases, dipoles, other endpoints or higher Yukawa orders. It is not inferred solely from the mass-sector zero. The distinction matters because direct topological matching can contain information absent from a selected loop-corrected mass determinant [Banno et al.](https://arxiv.org/html/2311.07817v2).

The full derivation and scope are in [PORTAL_VACUUM_CANCELLATION.md](strong_cp_matching/PORTAL_VACUUM_CANCELLATION.md) and [DIRECT_THETA_SCOPE.md](strong_cp_matching/DIRECT_THETA_SCOPE.md).

## 3. Strong CP: close the one-loop local vacuum calculation

The previous radial calculation retained only the heavy messengers. We now include every scalar, colored fermion, charged lepton, vector, Goldstone and ghost contribution of the specified renormalizable model. The displayed neutrino Yukawas are zero; adding realistic neutrino masses remains a separate task.

The calculation uses background-field $R_\xi$ gauge with $\xi=1$ and a field-dependent gauge-fixing background. With twelve real scalar coordinates and six electroweak/new-abelian generators, put $\Gamma_{ia}=(T_a\phi)_i$. The bosonic determinant is

$$
\frac{1}{64\pi^2}\left\{
\operatorname{Tr}F_s(V_0''+\Gamma\Gamma^T)
+3\operatorname{Tr}F_v(\Gamma^T\Gamma)
-\operatorname{Tr}F_s(\Gamma^T\Gamma)
\right\},
$$

where $F_s(x)=x^2[\log(x/\mu^2)-3/2]$ and $F_v(x)=x^2[\log(x/\mu^2)-5/6]$. The last term combines the longitudinal-vector and ghost multiplicities. At the stationary tree point its value cancels the Goldstone part, but their derivatives cannot be dropped. The gauge convention follows [Martin and Patel](https://arxiv.org/abs/1808.07615).

At $M_F=w=10^5\,\mathrm{GeV}$, $f=10^4\,\mathrm{GeV}$, $u=22167.2690402\,\mathrm{GeV}$, common singlet quartics $0.5$, and the explicitly stated nonzero abelian kinetic mixing, five finite modulus-squared counterterms retain the five target magnitudes. One finite Higgs quartic condition fixes the Higgs-radial curvature entry. These are visible parameter choices, not predictions of the vevs or the measured Higgs pole mass.

The seven positive curvature roots are approximately

$$
125.000,\quad14377.096,\quad30940.586,\quad31318.417,
\quad41779.300,\quad41867.086,\quad142509.495\quad\mathrm{GeV}.
$$

Five gauge directions remain zero. Potential finite differences with step refinement agree with an independent spectral Fréchet-derivative calculation. Gauge-rotated spectra and the generalized-CP potential identity are also checked. This closes local one-loop curvature stability for the stated boundary conditions. It does not establish pole masses, the global vacuum, or high-scale running.

[ONE_LOOP_SPECTRUM.md](strong_cp_spectrum/ONE_LOOP_SPECTRUM.md) gives the finite conditions, sector contributions, eigenvectors and limitations.

## 4. Strong CP: the gauge shortcut fails exactly

Retain the two light states that mix with the new singlets and the three heavy states. For their five-state matrix $M$, let $H=MM^\dagger$, $U$ be the up-Yukawa-squared spurion on the light-left rows, and $Q_R=\operatorname{diag}(q,q,d,t,t)$. We obtain

$$
\operatorname{ImTr}\left[U(zI+H)^{-1}MQ_RM^{-1}\right]
=\frac{I_*z[(d-t)(z+f^2)+(d-q)M_F^2]}{\det(zI+H)},
$$

$$
I_*=f^2u^2(H_u)_{12}\left(\frac{m_2}{m_1}-\frac{m_1}{m_2}\right),\qquad z>0.
$$

The denominator is positive. For nonzero $I_*$, the whole momentum family vanishes if and only if $q=d=t$. No nontrivial linear combination of this model's two extra generators has those universal right-handed charges. Choosing $A-T$ removes the first nonzero polynomial moment but leaves the next one nonzero. A cancellation in one heavy-mass expansion coefficient therefore cannot prove a general kernel zero.

The invariant is covariant under independent left/right flavor-basis changes and odd under CP. Its exact expression is checked symbolically and by a second, separate rational-matrix calculation. The Goldstone charge-mismatch identity retains its negative rather than annihilating the algebraic structure. Actual vector and Goldstone amplitudes may still cancel after their coefficients are calculated; the invariant alone cannot decide that.

New-gauge two-loop danger is established prior work, including [Schwichtenberg, Tremper and Ziegler, section 4.2](https://link.springer.com/article/10.1140/epjc/s10052-018-6388-6). Our result is the model-specific formula and charge classification. No numerical strong angle is obtained by multiplying this invariant by a guessed loop factor.

See [CHARGE_RESOLVENT.md](strong_cp_gauge/CHARGE_RESOLVENT.md).

## 5. Strong CP: a constructive tradeoff survives the audit

Introduce $0<\delta\le1$. Divide every new singlet vev by $\delta$, multiply its Yukawas by $\delta$, hold $M_F$ and the Standard Model Yukawas fixed, and choose

$$
V_\delta(H,s)=V_H(H)+\delta^{-2}V_s(\delta s).
$$

Every colored mass entry stays fixed. The physical-direction tree scalar Hessian also stays fixed, while pure-singlet cubic and quartic vertices scale as $\delta$ and $\delta^2$. Scaling the new gauge couplings and hypercharge/new-gauge kinetic mixing consistently makes the first new-boson radiative terms start at order $\delta^2$. Holding hypercharge mixing fixed would spoil that decoupling; the notes and verifier explicitly avoid that shortcut.

The higher-dimensional quality operators grow as the vevs increase. We therefore rerun the complete certificate, retaining fixed inverse mass matrices and Higgs weights while dilating only the singlet monomial weights.

There is a stronger local-stability theorem at the separate renormalized boundary with zero hypercharge/new-gauge kinetic mixing at $\mu=M_F$. At that boundary every complete one-loop fluctuation matrix satisfies the same rescaling relation, giving

$$
V_{1,\delta}(H,s)=V_{1,1}(H,\delta s),\qquad
D_\delta=\operatorname{diag}(I_4,\delta I_8),
$$

$$
\mathcal H_{\rm curv}(\delta)
=D_\delta\mathcal H_{\rm curv}(1)D_\delta
+(1-\delta^2)\operatorname{diag}(0_H,\mathcal H_{0,s}).
$$

The same five finite tadpole conditions and Higgs-curvature condition obey this identity. A complete alternate baseline gives the normalized physical-subspace correction $r=0.1190040331$, checked with the two derivative methods. The exact matrix argument then yields

$$
\mathcal H_{\rm curv}(\delta)
\succeq(1-r)\mathcal H_{0,H}+(1-r\delta^2)\mathcal H_{0,s},
\qquad0<\delta\le1.
$$

Thus positivity of this computed one-loop local curvature extends throughout the family, including the tenfold deformation. The general continuation theorem is algebraic; its baseline premise is high-precision numerical verification, not interval arithmetic. Zero kinetic mixing is a finite boundary choice and is regenerated under running. The theorem uses tree masses inside loops and does not establish pole, global or higher-loop stability.

| $\delta$ | Vev enlargement | Conditional all-degree tree-quality bound |
| ---: | ---: | ---: |
| $1$ | $1$ | $1.125218293\times10^{-13}$ |
| $0.3$ | $3.333\ldots$ | $1.250242309\times10^{-12}$ |
| $0.1$ | $10$ | $1.125218305\times10^{-11}$ |
| $0.05$ | $20$ | $4.500872494\times10^{-11}$ |
| $0.03$ | $33.333\ldots$ | $1.250242310\times10^{-10}$ |

At $\delta=0.03$ an explicit allowed pair of cross-messenger coefficients gives a phase $1.159244537\times10^{-10}$. This is an actual counterexample to uniform safety of that coefficient box, not merely a loose upper bound. The successful points supply a finite window rather than permitting arbitrarily small new couplings.

The certificate assumes real coefficients bounded by one in the stated monomial basis, a cutoff $2.4\times10^{18}\,\mathrm{GeV}$, and fixed scalar magnitudes. It covers derivative-free colored mass, Yukawa and normalized topological terms to every degree, uniformly in the two scalar phases. It excludes radiative insertions, scalar-potential magnitude shifts and a derivation of the ultraviolet coefficient assumption.

The surviving Standard Model-boson/heavy-fermion theory is exactly a three-mediator down-type Nelson–Barr sector after a heavy-only biunitary rotation. Published work excludes its analytic nondecoupling two-loop terms but retains electroweak-vev-suppressed two-loop effects and mixed three-loop invariants [Valenti and Vecchi](https://arxiv.org/html/2105.09122v2). Our particular third-family heavy Yukawa row vanishes, and its pure down/heavy CP-odd invariants vanish by an explicit rephasing. The remaining mixed invariant is nonzero. These are structural diagnostics, not a substitute for its matching coefficient.

[DILATION_QUALITY_WINDOW.md](strong_cp_deformation/DILATION_QUALITY_WINDOW.md), [COUPLING_HOMOTHETY.md](strong_cp_spectrum/COUPLING_HOMOTHETY.md), and [SM_SECTOR_FLOOR.md](strong_cp_matching/SM_SECTOR_FLOOR.md) give the proof and exact surviving obligations.

## 6. Vacuum energy: test resummation, then integrate a new constraint

We first revisited the original nonlinear gradient source. The winding-only contractions have a negative normal component, so they cannot themselves be used as the covariance of a probability distribution to resum the square root. Adding the full positive proper-time-regulated covariance permits an exact one-dimensional integral for the Gaussian expectation of the norm. It agrees with independent noncentral-chi and folded-normal formulas and obeys a separate Lipschitz bound. However, the difference of those bare regulated expectations is not the matched renormalized composite source in the earlier dimensional-subtraction calculation. The required composite-operator prescription and Lorentzian foliation contour remain undetermined. This calculation therefore neither repairs nor disproves every renormalized version of the original action.

The new route deliberately changes the action: the scalar is an ordinary compact field with quadratic gradient energy. It does not inherit the previous foliation-domain restriction or leaf-localized matter couplings. Two global constraints fix total volume and integrated scalar gradient norm, with all matter in the bulk.

On a fixed product background of four-volume $v$ and circle length $L$, one unit of winding contributes $K_{\rm cl}=v/L$. With $J$ nonzero regulated real scalar modes, integrating the norm multiplier first gives

$$
Z_Y\propto e^{-Z\Phi_K/2}
\frac{(\Phi_K-v/L)^{J/2-1}}{\sqrt{\det'\Delta}},\qquad
E=\Phi_K-v/L>0.
$$

The exact metric source is

$$
N_{\rm eff}=\frac{J-2}{E},
$$

rather than the classical norm or the leading canonical saddle $J/E$. The finite-mode integral and its moments are exact. A continuum definition still requires operator mixing, regulator choices and counterterms; the finite formula is not a regulator-independent quantum-gravity construction.

After the volume condition $vL=\Phi_V$, an additive bulk vacuum shift multiplies the stipulated partition function by $e^{-\Delta B\Phi_V}$. Normalized observables in that same fixed ensemble are unchanged by this constant. Changing a particle mass also changes finite geometry-dependent determinants, so it is not equivalent to changing only $B$. Explicit reduced-action threshold examples do shift the geometry at fixed flux.

The reduced action can possess a locally stable positive-curvature stationary point, including a positive homogeneous Hessian after the multipliers are integrated. Those stationary calculations are retained as diagnostics. They do not address the consistency problem below.

[NONLINEAR_SOURCE_RESUMMATION.md](vacuum_gaussian/NONLINEAR_SOURCE_RESUMMATION.md) gives the regulated insertion and its independent limits. [GAUSSIAN_CONSTRAINT_MODEL.md](vacuum_gaussian/GAUSSIAN_CONSTRAINT_MODEL.md) specifies the changed action, finite-mode integral, source response, reduced Hessian and threshold examples.

## 7. Vacuum energy: a precise positivity obstruction

For a Euclidean theory to admit the usual unitary reconstruction, reflection positivity requires nonnegative reflection norms for positive-time observables. The hard norm constraint fails that test in a connected local example.

Take three interior real sites $q_-,q_0,q_+$ with fixed outer endpoints and

$$
K=q_-^2+(q_0-q_-)^2+(q_+-q_0)^2+q_+^2.
$$

Reflection exchanges $q_-$ and $q_+$. The ordinary canonical Gaussian $e^{-NK/2}$ is reflection positive: conditioning on the middle site expresses the reflection form as an integral of an absolute square.

Now impose the shell measure $\delta(K-\Phi)\,d^3q$, with $\Phi>0$. The strictly positive-time observable

$$
F=q_+^2-\frac\Phi4
$$

has exactly

$$
\boxed{\langle(\Theta F)F\rangle=-\frac{\Phi^2}{60}<0.}
$$

The connected quadratic form, inverse, second/fourth moments and negative Gram determinant are all checked exactly. The example uses the original positive-time field algebra; diagonalizing the quadratic form is used only to calculate moments.

A positive mixture of canonical reflection-positive measures preserves reflection positivity, but cannot impose the same sharp positive quadratic norm. In a radial test family, reflection positivity already requires a lower bound on the norm variance; making it a delta shell violates that bound. The tradeoff therefore cannot be dismissed as a regulator-rounding error.

The conclusion is scoped: the hard scalar-norm prescription does not automatically supply a unitary scalar sector. A fixed-background counterexample is not a theorem about every full gravitational integral or every fixed-volume construction. No Lorentzian completion overcoming this obstruction has been provided. Consequently the conditional gravitational saddle is not promoted to a solution of PC-109.

The exact moments, canonical positivity proof, radial variance bound and positive-mixture alternative are derived in [HARD_CONSTRAINT_POSITIVITY.md](vacuum_gaussian/HARD_CONSTRAINT_POSITIVITY.md).

## 8. Reproduction, publication and next mathematical target

The included programs preserve their generated outputs through `run_all.py`; the repository workflow executes the earlier rounds as well. Exact symbolic identities, rational certificates, high-precision spectra and numerical cross-checks establish the stated calculations under their assumptions. They do not provide a Lean certificate, a complete physical-angle bound, novelty certification or Physics Commons acceptance. The actual retrieved workflow result is recorded separately in `ci/` after publication.

All ten round006 programs passed the integrated local run. The [verification summary](verification_summary.json) records every exit code, source hash, captured stdout and generated-result hash. The full six-round workflow contains 44 calculation programs; its remote result is reported only after retrieval.

The next strongest target is now narrow enough to state concretely: match the new-vector/Higgs set, including Goldstone and direct topological contributions, along the mass-preserving deformation; combine that with the surviving Standard Model/heavy-fermion terms and quality insertions. The stable scalar family and the finite tree-quality window give that calculation an explicit parameter domain to test. The vacuum hard-constraint shortcut has a recorded obstruction and should not receive further physical claims without resolving it.

These are public research notes and reproducible calculations. No full-solution issue is submitted to Physics Commons from this round. The available work logs are partial records and are not represented as the full redacted autonomous trajectory required by its landmark-submission instructions.
