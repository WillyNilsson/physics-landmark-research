# PC-911: interventions that expose hidden relaxation channels

**Status:** exact finite-state results and a descriptive reanalysis of published
simulation means. This does not resolve the nature of the glass transition in
three-dimensional bulk liquids. Mathematical identities below are applications
of standard reversible-generator and spectral theory; priority is not claimed.

Project direction: Willy Nilsson. Derivations, research and code: ChatGPT,
GPT-6 Astra Pro. Date: 11 December 2026.

## 1. The attempted route to the landmark

The physical question is whether slow relaxation is controlled primarily by
static amorphous order, kinetic constraints, elastic barriers, or frustration,
and how measurable length scales set relaxation times. A useful intervention
changes allowed motions while retaining exactly the same equilibrium ensemble.
It can reveal which relaxation routes are causally important without confusing
a change of the equilibrium distribution with a change of dynamics.

This strategy is already central to the debate over swap Monte Carlo. Ghimenti
et al. report approximate common-clock behavior for collective correlations,
and explicitly limit their finite-dimensional evidence to a slow relaxation
sector. Pica Ciamarra subsequently reports probe-dependent clocks in another
three-dimensional model. Neither the idea of swap intervention nor the general
possibility of a clock mismatch is new [1,2].

The lead explored here is a **rate-response spectrum**: measure how an
autocorrelation's integral changes when a specified reversible transition
channel is turned on. This gives exact consistency conditions and reveals
indirect influence that a local instantaneous derivative can miss. It is a
candidate diagnostic for the landmark, not a microscopic explanation of all
glass-forming liquids.

## 2. A finite-state theorem with explicit assumptions

Let a finite, irreducible continuous-time Markov chain have generator L,
reversible with respect to a strictly positive distribution pi. Let K be another
Markov generator reversible with respect to the same pi. K need not be
irreducible. Introduce the additive intervention

\[
 L_\epsilon=L+\epsilon K,\qquad \epsilon\geq0.
\]

Work on the mean-zero subspace of L2(pi), and set A=-L>0 and B=-K>=0.
For a real centered observable f with norm one, define

\[
 \tau_f(\epsilon)=\int_0^\infty
 \langle f,e^{-(A+\epsilon B)t}f\rangle_\pi\,dt
 =\langle f,(A+\epsilon B)^{-1}f\rangle_\pi.
\]

This is an integrated autocorrelation time, not automatically the conventional
alpha-relaxation time defined by a threshold crossing.

### Theorem 1: nonnegative spectral representation

There are numbers w_j>=0 and lambda_j>=0 such that

\[
 \boxed{\tau_f(\epsilon)=\sum_j\frac{w_j}{1+\epsilon\lambda_j}.}
\]

**Proof.** Define M=A^(-1/2) B A^(-1/2), which is self-adjoint and nonnegative.
Then

\[
 (A+\epsilon B)^{-1}=A^{-1/2}(I+\epsilon M)^{-1}A^{-1/2}.
\]

Diagonalize M in an orthonormal basis v_j and put
w_j=|<v_j,A^(-1/2)f>|^2. Substitution proves the formula. Neither A and B
nor L and K are required to commute. All inverses are on the mean-zero
subspace, avoiding the stationary zero mode. QED.

The usual connection between reversible generators, integrated correlation,
and asymptotic variance underlies this proof. Continuous-time ordering results
are established in Leisen and Mira [3]. This elementary spectral representation
is not advertised as a newly discovered mathematical theorem.

### Consequences that an experiment can test

Differentiation gives

\[
 (-1)^n\tau_f^{(n)}(\epsilon)
 =n!\sum_j\frac{w_j\lambda_j^n}{(1+\epsilon\lambda_j)^{n+1}}\geq0.
\]

Thus the response is decreasing and convex and all higher derivatives
alternate in sign. Cauchy-Schwarz also gives

\[
 \tau_f\tau_f''\geq2(\tau_f')^2.
\]

To see this, apply Cauchy-Schwarz to the vectors with components
sqrt(w_j)/(1+epsilon lambda_j)^(1/2) and
sqrt(w_j) lambda_j/(1+epsilon lambda_j)^(3/2).

Define the probability weights p_j=w_j/tau_f(0) and
mu=sum_j p_j lambda_j. Jensen's inequality implies

\[
 \tau_f(\epsilon)\geq\frac{\tau_f(0)}{1+\epsilon\mu}.
\]

When tau_f'(0) is nonzero, the dimensionless response heterogeneity

\[
 \mathcal H_f=
 \frac{\tau_f(0)\tau_f''(0)}{2[\tau_f'(0)]^2}-1
 =\frac{\operatorname{Var}_{p}(\lambda)}{[\mathbb E_p\lambda]^2}\geq0
\]

measures the spread of generalized intervention rates sampled by that observable.
It vanishes exactly when all lambda_j with nonzero weight coincide. A violation
of these conditions rejects at least one of the model assumptions; it does not
by itself select an alternative glass theory.

### Theorem 2: instantaneous insensitivity is insufficient

The resolvent derivative is

\[
 \tau_f'(\epsilon)=-\langle u_\epsilon,Bu_\epsilon\rangle_\pi,
 \qquad u_\epsilon=(A+\epsilon B)^{-1}f.
\]

Therefore Bf=0 does not imply tau_f'(epsilon)=0. The intervention can act on
states reached during relaxation even if it leaves f unchanged at each jump.

For a chain with edge rates k_xy, the quadratic form is

\[
 \langle u,Bu\rangle_\pi
 =\tfrac12\sum_{x,y}\pi_x k_{xy}(u_y-u_x)^2.
\]

This is a nonnegative, channel-resolved measure of causal influence on the
integrated observable. It is a Dirichlet-form sensitivity, not a new inference
that the underlying equilibrium barriers have vanished.

## 3. Exact constructive example

Take a two-site East chain with independent Bernoulli(c) equilibrium spins
n1,n2 and an excited fixed boundary to the left. Site 1 flips 0->1 at rate c
and 1->0 at rate 1-c. Site 2 has those rates only when n1=1. Add exchanges
10<->01 at rate epsilon. Exchanges conserve total excitation, and all dynamics
retain the same product equilibrium measure.

For f=n1+n2-2c, normalized by its equilibrium variance, direct exact solution
of the Poisson equation gives

\[
 \boxed{\tau_f(\epsilon)=\frac{1+(4-2c)\epsilon}{c+2\epsilon}},
 \qquad
 \boxed{\frac{d\tau_f}{d\epsilon}
 =-\frac{2(1-c)^2}{(c+2\epsilon)^2}}.
\]

Yet Kf=0 exactly. For 0<c<1 the relaxation strictly accelerates, from
tau_f(0)=1/c to tau_f(infinity)=2-c, although every added exchange leaves
the measured total excitation unchanged. `verify_resolvent.py` derives these
expressions symbolically from the full four-state generator and verifies
stationarity exactly.

This is a controlled example of an indirect relaxation channel. East models
and swap-like acceleration are established constructions [1,4]; no physical
novelty is claimed for the model class.

## 4. Larger exact-generator experiments

The same script uses 4- and 8-site East chains with an excited left boundary,
three observables, two intervention types, and nine intervention strengths.
It compares direct Poisson solves with an independently evaluated generalized
spectral representation. These are finite one-dimensional stochastic models,
not simulations of molecular glass formation in three dimensions.

In the 8-site case with c=0.1, the total-excitation autocorrelation integral
is 898.346834868 at zero exchange, 75.365840853 at exchange rate 0.1, and
14.682969248 at exchange rate 1. The latter is a factor 61.1829 reduction.
The numerical norm of Bf is below 1e-15, consistent with the exact conservation
of total excitation by the exchange moves. The response heterogeneity is
2.917850760. Across the tested cases, the largest relative disagreement between
the spectral evaluation and direct solve is 6.70e-12.

The complete numerical values, stationarity and detailed-balance residuals,
and derivative checks are in `resolvent_results.json`. Double precision is
used for the larger chains. Only the two-site calculation is exact rational
symbolic arithmetic.

## 5. Reanalysis of published three-dimensional simulation means

Downloaded all 21 public numerical Figure 3 files from the authors' data
repository [5], pinned at commit
`20430a5bde665468c95e8aea38977a72a68d523a`. `data_manifest.json` records every
URL and SHA-256 hash. The curves describe mean collective overlaps at three
probe radii, 0.15, 0.20 and 0.30 in mean-diameter units, for seven swap
probabilities. These are the authors' simulations, not new simulations run here.

For each nonzero swap probability p and each radius a, define the inferred
reference clock by

\[
 h_a(t)=[Q_{a,0}]^{-1}(Q_{a,p}(t)).
\]

All three clocks are compared at the same reported simulation time t. Swap
time is an algorithmic time coordinate, not physical molecular time. We use 81 points
where the accelerated radius-0.30 overlap lies between 0.20 and 0.60, a declared
late-relaxation window. Small non-monotone fluctuations are regularized with
equal-weight decreasing isotonic regression. Inversion is performed in log10
time, using monotone cubic interpolation, then repeated with linear
interpolation as a sensitivity check.

| Swap probability | Median largest/smallest inferred clock | Median acceleration at radius 0.30 | RMS overlap residual using the 0.30 clock |
|---|---:|---:|---:|
| 0.00005 | 1.0843 | 3.2476 | 0.00966 |
| 0.0001 | 1.0876 | 4.9920 | 0.01097 |
| 0.0005 | 1.1180 | 13.8101 | 0.01281 |
| 0.001 | 1.1270 | 23.0941 | 0.01482 |
| 0.01 | 1.1539 | 133.0461 | 0.01939 |
| 0.1 | 1.1914 | 608.1781 | 0.02012 |

At p=0.1, linear interpolation gives median clock ratio 1.1935 and median
acceleration 604.52, so the descriptive mismatch is not sensitive to this
interpolation choice. The largest clock ratio in the chosen window is 1.3838
with cubic interpolation. Full outputs and regularization sizes are supplied.

**Inference limit:** these files contain figure means, without independent
trajectories or standard errors. We do not assign a confidence interval or
significance level. The result is a descriptive reanalysis, consistent with
the already published probe-dependence concern [2]. It neither refutes an
asymptotic slow-sector conjecture nor identifies the microscopic cause of
glass formation.

## 6. Two important applicability traps

First, a threshold-overlap correlation is not automatically a positive-weight
autocorrelation of one observable. For a three-dimensional ball indicator,
the radial Fourier transform is proportional to

\[
 \frac{\sin(ka)-ka\cos(ka)}{k^3},
\]

which changes sign. It is therefore unjustified to apply Theorem 1 directly
to the published top-hat overlaps merely because the measured curves are
positive. A density mode's autocorrelation, or an appropriate Gaussian spatial
kernel with nonnegative Fourier weights, provides a cleaner test. We have
not applied the resolvent inequalities to the public top-hat data.

Second, L+epsilon K assumes a fixed baseline rate. If the code chooses a
translation with probability 1-p and an intervention with probability p per
attempt, its generator instead has the form (1-p)L+pK. Use
epsilon=p/(1-p), and account for the overall factor (1-p), before testing the
rate-response identities. CPU cost, attempt count, physical time, and
translation-normalized time are distinct quantities.

## 7. A strict common-clock theorem and its limits

Suppose A and C are the positive operators associated with two finite,
irreducible reversible chains sharing the same stationary measure. Assume
their centered subspace is nontrivial. If, for every centered observable f
and every t>=0,

\[
 \langle f,e^{-tC}f\rangle
 =\langle f,e^{-h(t)A}f\rangle,
\]

with a common differentiable h, h(0)=0. Polarization identifies the two
self-adjoint operators. Differentiating at zero yields C=h'(0)A. Unless the
centered space is trivial, comparison on any positive eigenvalue then gives
h(t)=h'(0)t. Thus a universal exact equilibrium clock on the full observable
space is just uniform rate scaling.

This does not dispose of a restricted late-time emergent clock: the latter
does not quantify over every observable and every time. Applying the theorem
to that weaker claim would be an invalid change of the question.

## 8. What would actually advance PC-911 from here

The full problem needs a quantitative bridge from molecular interactions in
three-dimensional liquids to observed relaxation, temperature dependence,
heterogeneity and length scales. This run provides no such bridge.

The concrete next experiment is to measure positive-kernel autocorrelations
under several independently tunable reversible moves in a realistic,
well-equilibrated three-dimensional model. Estimate the first two rate
derivatives with independent trajectory errors, obtain the response
heterogeneity, and compare it across wave number and cooling. The intervention
must be normalized to a fixed baseline physical rate. A rate spectrum that
changes across spatial probes would quantify how the intervention acts on
different relaxation channels. It would still require theory-specific
predictions to discriminate amorphous order, facilitation and elasticity.

## Sources actually opened

1. F. Ghimenti, L. Berthier, J. Kurchan, F. van Wijland, *Clever algorithms for
   glasses work by time reparameterization*, PNAS 123 (2026), e2520818123.
   https://arxiv.org/html/2409.17121v2 ;
   https://doi.org/10.1073/pnas.2520818123
2. M. Pica Ciamarra, *Length-scale dependence of collective time reparameterization
   in swap dynamics*, arXiv:2610.16168 (2026).
   https://arxiv.org/html/2610.16168v1
3. F. Leisen and A. Mira, *An extension of Peskun and Tierney orderings to
   continuous time Markov chains*, Statistica Sinica 18 (2008), 1641–1651.
   https://www3.stat.sinica.edu.tw/statistica/J18N4/J18N422/J18N422.html
   (Abstract accessed; the proof above is supplied independently.)
4. G. Biroli and J.-P. Bouchaud, *The RFOT Theory of Glasses: Recent Progress
   and Open Issues*, arXiv:2208.05866.
   https://arxiv.org/html/2208.05866v1
5. Authors' numerical data repository:
   https://github.com/FedericoGhimenti/CleverAlgorithmsTimeReparametrization
6. L. Berthier and G. Biroli, *Theoretical perspective on the glass transition
   and amorphous materials*, RMP 83 (2011), 587.
   https://arxiv.org/html/1011.2578v2

## Reproduce

From the package root, run:

```bash
OPENBLAS_NUM_THREADS=1 python glass/verify_resolvent.py
OPENBLAS_NUM_THREADS=1 python glass/analyze_published_clocks.py
```

Numerical figure data are included. `glass/download_data.py` can redownload
the current authors' dataset and writes a new manifest; the bundled manifest
pins the data actually used for these results.
