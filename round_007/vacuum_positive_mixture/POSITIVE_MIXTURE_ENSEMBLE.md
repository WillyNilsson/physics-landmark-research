# Positive canonical mixtures: exact sources and a conditional stable radius

**Round 007 status.** A positive mixture of ordinary canonical scalar theories can replace the hard scalar-norm prescription completely at fixed background. Its source and fluctuations can be calculated exactly. A uniform continuous prior gives a closed expression, and a larger class of continuous densities admits rigorous bounds. With a specified leading free-field winding action, those bounds certify an open stable homogeneous radius branch at unchanged volume data.

This closes the scalar hard-norm positivity failure within the stated fixed-background construction. It does not complete the gravitational theory. The exact additive bulk-shift identity still depends on a volume prescription, whose separate positivity and physical-algebra issues are proved and audited in `VOLUME_SHIFT_POSITIVITY.md`. No observed-curvature selection or solution of PC-109 is claimed.

## 1. A changed microscopic scalar ensemble

Let $Y$ be an ordinary compact scalar of period one, with unit winding around a spatial circle. There is no foliation condition on its fluctuating gradient, no area source, no norm multiplier, and no fixed scalar norm $\Phi_K$.

For each fixed $N>0$, take the local Lorentzian action

$$
 S_N=\int\sqrt{-g}\left[
 \frac{R_5}{2\kappa_5^2}-B-\frac N2(\partial Y)^2+\mathcal L_D\right]
 +S_{\rm matched\ local},
 \tag{1}
$$

where $\mathcal L_D$ contains two free neutral periodic five-dimensional Dirac fields with signed masses $+M,-M$. Their parity-even free determinant is the specified massive spectrum used below. The local matching terms, gravitational measure and boundary conditions must still be defined for a gravitational quantum theory; they are not supplied by the scalar prior.

Instead of a Fourier integral fixing a norm, use a positive prior $\rho(N)$ on a prescribed interval $[n_-,n_+]$ with $0<n_-<n_+<\infty$. The primary explicit example is a uniform density. A finite two-sector prior is an independently checked specialization. The prior is unchanged when $B$ or the geometry is varied.

### The measure is part of the definition

At a fixed positive metric, decompose the scalar into its harmonic unit-winding representative and $J$ real nonzero fluctuation modes:

$$
 K[Y,g]=K_{\rm cl}[g]+\sum_{j=1}^J a_jq_j^2,
 \qquad a_j>0.
$$

Use the canonically normalized oscillator coordinates $\phi_j=\sqrt{N/N_{\rm ref}}\,q_j$, with fixed $N_{\rm ref}$, and a separately normalized compact zero-mode Haar factor. Then

$$
 \mathcal D_NY\ \propto\ (N/N_{\rm ref})^{J/2}\prod_jdq_j.
 \tag{2}
$$

The positive Jacobian cancels the oscillator factor $N^{-J/2}$. The finite fixed-background scalar partition function is therefore

$$
 Z_Y[g]\propto(\det{}'_J\Delta_g)^{-1/2}
 \int_{n_-}^{n_+}\rho(N)e^{-NK_{\rm cl}[g]/2}\,dN.
 \tag{3}
$$

On a round $S^4\times S^1$, with four-volume $v$ and circumference $L$, $K_{\rm cl}=v/L$.

Equation (2) is an explicit choice, not a normalization dropped after differentiation. If one instead uses an $N$-independent $q$-measure, the finite formula contains $\rho(N)N^{-J/2}$. That defines a different prior at finite regulator. In a continuum treatment the associated local normalization and counterterms require matching. The physical suppression from the winding action in (3) remains even when the oscillator normalization is removed as specified here.

## 2. Exact source, variance and positivity

Define the finite function

$$
 G(K)=-\log\int\rho(N)e^{-NK/2}\,dN,
 \qquad
 p_K(N)=\frac{\rho(N)e^{-NK/2}}{\int\rho(N')e^{-N'K/2}dN'}.
 \tag{4}
$$

All moments exist for the bounded positive support. Differentiating gives

$$
 \boxed{G'(K)=\frac{\overline N}{2},\qquad
 G''(K)=-\frac{\operatorname{Var}_K(N)}4,\qquad
 \frac{d\overline N}{dK}=-\frac{\operatorname{Var}_K(N)}2.}
 \tag{5}
$$

There is no equation fixing the fluctuating scalar norm. At finite $J$,

$$
 \langle K[Y,g]\rangle=K_{\rm cl}+J\langle N^{-1}\rangle_{p_K},
$$

$$
 \operatorname{Var}(K[Y,g])
 =2J\langle N^{-2}\rangle_{p_K}
 +J^2\operatorname{Var}_{p_K}(N^{-1}).
 \tag{6}
$$

The round-006 hard-shell equation and its $J-2$ coefficient do not survive this change of ensemble.

### Exact fixed-background reflection-positivity statement

Use a common reflection-compatible local regulator and the same positive-time observable algebra in every canonical sector. Each scalar sector with $N>0$ has the usual conditional-factorization proof: fixing the fields on the reflection plane leaves a reflection norm equal to an integral of an absolute square. Matching the spatial winding at that plane does not impose a new total-action constraint. Dirichlet fluctuation boundaries give an elementary finite implementation with no zero-mode ambiguity. Zero modes and winding sectors must be restored consistently in other implementations.

At a fixed background, the normalized mixture is a positive average of these normalized sector measures, with weights $p_K$. Reflection positivity is linear in the measure, so it is preserved. The same argument applies to a positive average of canonical free-field state functionals when the standard fermionic reflection algebra is used. It is not a claim that arbitrary spectral cutoffs are reflection positive, or that a subsequently integrated gravitational measure has already been constructed.

The verifier checks a connected Gaussian chain as a concrete moment example. For $u=\langle N^{-1}\rangle$ and $u_2=\langle N^{-2}\rangle$, the reflection Gram matrix of $1,q_+,q_+^2$ is

$$
 \begin{pmatrix}
 1&0&3u/4\\
 0&u/4&0\\
 3u/4&0&11u_2/16
 \end{pmatrix},
 \qquad
 \det=\frac{u(11u_2-9u^2)}{64}>0.
 \tag{7}
$$

Conditional factorization and positive averaging prove the full positivity statement; this finite matrix and numerical Gaussian integrals are checks, not substitutes for that proof.

## 3. Uniform continuous prior: a closed solution

For $\rho(N)=1/\Delta$ on $[n_-,n_-+\Delta]$, $\Delta>0$,

$$
 e^{-G(K)}=e^{-n_-K/2}\frac{2(1-e^{-\Delta K/2})}{\Delta K},
$$

$$
 \boxed{\overline N=n_-+\frac2K-
 \frac{\Delta}{e^{\Delta K/2}-1},}
 \tag{8}
$$

$$
 \boxed{\operatorname{Var}(N)=\frac4{K^2}
 -\frac{\Delta^2e^{\Delta K/2}}{(e^{\Delta K/2}-1)^2}.}
 \tag{9}
$$

The removable $K=0$ limits are $\overline N=n_-+\Delta/2$ and $\operatorname{Var}(N)=\Delta^2/12$. For $K>0$,

$$
 0<\overline N-n_-<\frac2K,
 \qquad
 0<\operatorname{Var}(N)<\frac4{K^2}.
 \tag{10}
$$

Positivity of the second expression follows by writing it as

$$
 \frac4{K^2}\left[1-
 \left(\frac{\Delta K/4}{\sinh(\Delta K/4)}\right)^2\right].
$$

Direct numerical density integrals independently reproduce (8)–(9). Large $K$ concentrates the mixture near the supplied endpoint $n_-$. It does not select the endpoint itself.

## 4. A rigorous theorem for continuous densities

Assume $\rho$ is positive and continuously differentiable on the specified finite interval $[n_-,n_+]$, with a one-sided endpoint interpretation, and

$$
 \frac{d\log\rho}{dN}\leq M.
 \tag{11}
$$

The support endpoint and this logarithmic-slope bound are inputs. For $a=K/2-M>0$, set $X=N-n_-$. The unnormalized posterior density $f$ satisfies, whenever both arguments lie in the interval,

$$
 f(t+x)\leq e^{-ax}f(t).
$$

Integrating and using the shorter numerator domain gives the exact tail bound

$$
 \boxed{\Pr(X>x)\leq e^{-ax}.}
 \tag{12}
$$

Integrating the tail once and twice yields

$$
 \boxed{0\leq\overline N-n_-\leq\frac1a,\qquad
 \operatorname{Var}(N)\leq\langle X^2\rangle\leq\frac2{a^2}.}
 \tag{13}
$$

This is a nonasymptotic result for an open class of continuous densities, not a fit to one prior. The uniform prior has $M=0$ and the sharper variance bound in (10). A density whose endpoint behavior or logarithmic slope violates (11) is outside the theorem.

A separated two-sector prior has a different rate:

$$
 \frac{p_2}{p_1}=\frac{\rho_2}{\rho_1}
 e^{-(N_2-N_1)K/2}.
 \tag{14}
$$

Its correction is exponentially suppressed. Continuous densities give power corrections of order $1/K$ in the source. These cases are kept distinct in the verifier and results.

## 5. Global and geometric equations of the changed ensemble

To audit the gravitational extension, first retain only a total-volume form constraint, with no scalar-norm form. A covariant formal implementation adds $\Sigma(V_5-\Phi_V)$ to the Lorentzian action, or uses a closed five-form of flux $\Phi_V$ and patchwise four-form potentials to make $\Sigma$ rigid. On a closed manifold the nonzero flux belongs to a prescribed nontrivial sector; it is not the integral of a globally exact field strength. The reduced ensemble treats $\Phi_V>0$ as supplied continuous data and imposes no flux-quantization rule. A quantized completion would have to provide an allowed sector separately. The Euclidean rigid integration is a Fourier integration enforcing $V_5=\Phi_V$. This contour is not the positive $N$ mixture.

After the scalar integral, and before eliminating $\Sigma$, use

$$
 I=-\frac{vLR}{2\kappa_5^2}
 +(B-\Sigma)vL+\Sigma\Phi_V+\Gamma(v,L)+G(v/L),
 \qquad R=\sqrt{\frac{384\pi^2}{v}}.
 \tag{15}
$$

Here $\Gamma$ contains the common regulated scalar oscillator determinant and the explicitly specified free massive determinant. A full gravitational determinant has not been silently added. The independent variations are

$$
 vL=\Phi_V,
 \tag{16}
$$

$$
 \frac{R}{2\kappa_5^2}
 =B-\Sigma-\frac{\overline N}{2L^2}+\frac{\Gamma_L}{v},
 \tag{17}
$$

$$
 \frac{R}{4\kappa_5^2}
 =B-\Sigma+\frac{\overline N}{2L^2}+\frac{\Gamma_v}{L}.
 \tag{18}
$$

Thus

$$
 \frac{R}{4\kappa_5^2}
 =-\frac{\overline N}{L^2}+\frac{\Gamma_L}{v}-\frac{\Gamma_v}{L}.
 \tag{19}
$$

For $\Gamma=vW(L,R)$, the last two terms equal $W_L-W/L+RW_R/(2L)$. All derivatives are taken off shell. No old norm equation or old hard-shell entropy term has been reused.

At unchanged volume data, a common additive shift $B\mapsto B+\delta B$ changes the constrained partition function only by $e^{-\delta B\Phi_V}$. The posterior over $N$ and the normalized observables are unchanged. This is a conditional ensemble identity, not a proof of gravitational positivity or a prediction of $\Phi_V$.

## 6. The actual fixed-volume Hessian

For a curvature-independent specified winding functional $W(L)$, eliminate the volume constraint and set

$$
 K(L)=\frac{\Phi_V}{L^2},\qquad
 R(L)=\sqrt{\frac{384\pi^2L}{\Phi_V}}.
$$

The reduced action is

$$
 I_{\rm red}=-\frac{\Phi_VR}{2\kappa_5^2}
 +\frac{\Phi_VW(L)}{L}+G(K(L))+B\Phi_V.
 \tag{20}
$$

Let

$$
 r=\frac{RL^2}{4\kappa_5^2},\qquad
 F=-\overline N+L^2W'-LW-r.
$$

Direct differentiation gives

$$
 I'_{\rm red}=\frac{\Phi_V}{L^3}F,
 \qquad
 \frac{d\overline N}{dL}=\frac{\Phi_V}{L^3}\operatorname{Var}(N).
 \tag{21}
$$

Define the fixed-coefficient local radion diagnostic

$$
 B_{\rm local}=\overline N+L^3W''-2r.
$$

At a stationary point,

$$
 \boxed{LF'=B_{\rm local}+\frac r2
 -\frac{\Phi_V}{L^2}\operatorname{Var}(N).}
 \tag{22}
$$

The mixture therefore **reduces** the homogeneous Hessian. This is the opposite sign from the extra hard-shell entropy term in round 006. Replacing the source by a fixed mean before differentiating would miss it.

More generally, if $I_s$ are sector actions, then

$$
 \partial_i\partial_j\left[-\log\sum_s\rho_se^{-I_s}\right]
 =\langle\partial_i\partial_jI_s\rangle
 -\operatorname{Cov}(\partial_iI_s,\partial_jI_s).
 \tag{23}
$$

For the present free scalar sectors their difference depends only on $NK_{\rm cl}/2$. The new nonlocal quadratic correction is consequently

$$
 -\frac{\operatorname{Var}(N)}4\,
 \delta K_{\rm cl}\,\delta K_{\rm cl}.
 \tag{24}
$$

On the product background,

$$
 \delta K_{\rm cl}=\frac{v}{2L}
 \left\langle h^\mu{}_{\mu}-h^5{}_{5}\right\rangle.
 \tag{25}
$$

The first variation of the harmonic scalar representative gives no additional term because it extremizes the classical norm in its winding class. Equation (24) has rank one in these metric variations and vanishes on perturbations whose indicated spacetime average is zero. This identifies the new mixture-specific quadratic effect. It does not compute the remaining coupled graviton, constraint and ghost spectrum.

## 7. A specified free spectrum and an open stable branch

For one real periodic scalar of mass $m$, the flat finite winding term can be written directly as

$$
 W_b(L,m)=\frac1{8\pi^2}\int_0^\infty dp\,p^3
 \log(1-e^{-L\sqrt{p^2+m^2}})
 =-\frac{C}{L^4}c(mL),
$$

$$
 C=\frac{3\zeta(5)}{4\pi^2},\qquad
 c(z)=\frac1{\zeta(5)}\sum_{w\geq1}
 \frac{e^{-wz}}{w^5}\left(1+wz+\frac{w^2z^2}{3}\right).
 \tag{26}
$$

The Dirac pair contributes $-8W_b$. Define $Q_m=5c-zc'$ and $P_m=20c-8zc'+z^2c''$. The verifier independently integrates (26), its first radius derivative and its second derivative to check $c,Q_m,P_m$; the numerical potential is not fitted to a desired minimum.

For the gravitational diagnostic, use the leading flat expression

$$
 W(L)=-\frac C{L^4}[6-8c(ML)],
 \quad Q=30-8Q_m,
 \quad P=120-8P_m.
 \tag{27}
$$

The six consists of one scalar and the usual five physical massless five-dimensional graviton polarizations. The free scalar and Dirac contributions have the specified determinants. The five-graviton term is a leading flat count, not the complete off-shell determinant of either a fixed-volume or a unimodular gravitational theory. Curvature terms, measure choices and matched gravitational operators remain separate obligations.

Choose units $L_0=1$, $M=2$, and $\kappa_5^2=10^{-12}$. At $ML=2$,

$$
 N_0=2.5C=0.196992651567597\ldots,
$$

$$
 Q_0=2.839854287646237\ldots,\qquad
 P_0=-7.528130635068738\ldots .
$$

Set once

$$
 r_0=CQ_0-N_0>0,\quad
 R_0=4\kappa_5^2r_0=1.0711807563\times10^{-13},
\qquad
 \Phi_V=\frac{384\pi^2}{R_0^2}=3.3029762107\times10^{29}.
 \tag{28}
$$

Keep this $\Phi_V$ and $\kappa_5^2$ unchanged. The following entire parameter box has a unique stationary radius in $0.99<L<1.01$ for (20):

- $n_-=N_0+\delta N$, with $|\delta N|<0.001$.
- $1.05<n_+/n_-<1.20$.
- A positive continuous $C^1$ density on this support with $d\log\rho/dN\leq100$.

For a two-sector specialization, replace the density condition by prior odds between $1/2$ and $2$.

### Why the open-box claim is certified

The canonical radius derivative, with $\overline N$ replaced by $n_-$, obeys an outward-rounded bound

$$
 F'_{\rm can}>0.6884461472
 \quad\text{throughout }[0.99,1.01].
 \tag{29}
$$

The proof uses the positive winding series for $P_m-Q_m$. Each summand is proportional to

$$
 e^{-t}(15+15t+7t^2+2t^3+t^4/3),
$$

whose derivative is $-e^{-t}(t+t^2+2t^3/3+t^4/3)<0$. Finite positive sums give lower bounds; the zeta tail is bounded by an elementary integral. Interval arithmetic encloses the arithmetic and elementary functions. This is not a grid scan.

For the continuous priors, (12)–(13) bound the source displacement by less than $10^{-28}$ and the radius-derivative correction by less than $10^{-27}$. Endpoint signs retain a margin above $0.0058$. Equation (22) then gives

$$
 B_{\rm local}>0.6678,
 \qquad I''_{\rm red}>0.
 \tag{30}
$$

At the uniform-prior reference endpoint $n_-=N_0$, the mixed root is slightly above one, with $0<L_*-1<10^{-28}$. Its leading displacement is $2/[\Phi_VF'_{\rm can}(1)]$. This is an $O(1/\Phi_V)$ effect. For separated discrete sectors the independently certified displacement is below $e^{-10^{25}}$ instead. Reporting either rounded value as an exactly unchanged mixed saddle would be incorrect.

The canonical reference has $B_{\rm local}=0.7366281798$ and $I''_{\rm red}/\Phi_V=0.7500179393$. The interval proof establishes a finite reduced-action subresult with an open range of prior parameters. The lower support endpoint and the large volume are still supplied data.

### Local EFT checks and remaining determinant limits

At fixed $N>0$ the scalar has ordinary-speed dispersion and a positive kinetic term. The canonical Kaluza–Klein zero-mode reduction has a positive radion kinetic term and $m_A^2=2\kappa_5^2N/L^2>0$. It contains none of the old square-root derivative vertices. The scalar-prior-specific nonlocal quadratic correction is precisely (24).

For a diagnostic cutoff $\Lambda L_0=100$, the leading species power-counting parameter is $14\kappa_5^2\Lambda^3=1.4\times10^{-5}$, while $R_0L_0^2\sim10^{-13}$ and $M/\Lambda=0.02$. These are favorable local scales. They do not bound arbitrary unmatched Wilson coefficients, prove all-mode stability of the constrained gravitational theory, or supply a gravitational reflection-positive measure. No such claim is made from the homogeneous certificate.

## 8. What the shift identity does not protect

The scalar prior is not an explanation for its own endpoint. With broad continuous support, the winding action concentrates the posterior at $n_-+O(1/K)$. A nontrivial positive mixture of clustering sectors can also fail to cluster: at large separation, the connected correlator of an observable whose sector mean differs approaches the variance of that mean across sectors. This is compatible with a mixed state or superselection sectors, but it does not define a unique clustering vacuum. Concentration restores a single-sector limit without predicting the selected prior input.

The exact common $B$ shift is different from changing the physical spectrum. At unchanged $\Phi_V$, adding a free real scalar contributes $-Cc(M_hL)/L^4$ and moves the canonical limiting root as follows; the mixture corrections remain separately bounded:

| Added mass $M_hL_0$ | Limiting $L/L_0$ | Limiting $R/R_0$ |
|---:|---:|---:|
| No added field | 1 | 1 |
| 0 | 0.59561042 | 0.77175801 |
| 1 | 0.61081600 | 0.78154718 |
| 5 | 0.90016243 | 0.94876890 |

These are leading-functional diagnostics, not precision predictions after full matching. They show explicitly that finite massive effects are not removed by factoring out $e^{-B\Phi_V}$. Shifts of the prior support, scalar kinetic matching or gravitational coefficients likewise require a new response calculation.

## 9. The volume prescription is still the decisive open issue

The positive mixture supplies a complete finite fixed-background scalar ensemble and an exact source function. The total-volume Fourier prescription supplies a conditional additive-shift identity. Those two facts do not together prove a unitary gravitational theory.

The companion note proves that, for a positive Euclidean measure with measurable physical half-volumes, exact shift independence and fluctuating half-volumes conflict with reflection positivity. It includes a complete scalar-and-volume counterexample and the quantitative bound $\operatorname{Var}(V)\geq2\operatorname{Var}(V_+)$. The theorem does not automatically apply to gauge coordinates or complex gravitational contours.

A separately prescribed pointwise volume form is a known unimodular alternative. On that configuration space, coordinate half-volumes are deterministic, so this particular test does not exclude it. In five dimensions its trace-free equations are

$$
 R_{AB}-\frac15Rg_{AB}
 =\kappa_5^2\left(T_{AB}-\frac15Tg_{AB}\right).
$$

With conserved matter stress they integrate to the Einstein equations with a constant satisfying $3R+2\kappa_5^2T=10\Lambda_{\rm int}$. Its boundary or state interpretation must be specified. Fixing a numerical $\Lambda_{\rm int}$ is different from fixing a volume form and allowing that constant to respond to a common vacuum shift. This is established unimodular physics, not a newly derived selection mechanism.

The missing obligation is consequently precise: construct the physical gravitational measure, boundary states and observable algebra for one selected prescription, and show that its quantum positivity, matching and vacuum response coexist. Neither the favorable radius Hessian nor the scalar mixture performs that construction. The present results close a scalar loophole and expose the next gravitational one; they do not finish the landmark.

## Verification and prior work

`verify_positive_mixture.py` checks the exact discrete and continuous source formulas, the covariance Hessian, direct massive momentum integrals, independent uniform-density moments, and the interval certificate. `verify_volume_obstruction.py` checks the separate volume theorem and its complete finite reflection matrices.

Constant-sector mixtures, unimodular volume prescriptions and massive Casimir stabilization are established directions. `SOURCES.json` records actual primary-source reading scope, and `VOLUME_SHIFT_POSITIVITY.md` explains the relevant boundary-condition and measure distinctions. No claim of priority or a new fully protected cosmological mechanism is made.
