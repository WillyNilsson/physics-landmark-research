# PC-2: strong CP exploration, 11 December 2026

## Status and scope

**PC-2 is not solved by this work.** This package contains one exact finite-volume error bound, numerical counterexamples to a tempting truncation strategy, and a constructive flavor-matrix example with an explicit radiative-stability obstacle. None is a calculation of the neutron electric dipole moment in full QCD. No result has been submitted to Physics Commons. The catalogue marks PC-2 as a landmark, disputed, and expert-reviewed; no official executable checker is provided for this entry.

The full target is to explain why the rephasing-invariant strong angle is tiny while weak interactions violate CP. Merely making a determinant real in one chosen matrix, discarding topology, or assuming a CP-symmetric ultraviolet state does not explain the observed physical theory. The results below distinguish those constructions from the missing physical mechanism.

## 1. Primary-literature audit

The proposed infinite-volume-first construction of Ai, Cruz, Garbrecht and Tamarit changes the treatment of topological sectors and claims that strong-interaction CP violation disappears [1]. Benabou and collaborators argue that ordinary QCD retains CP-odd observables and that gauged parity/CP can provide a separate symmetry-based route [2]. Ai, Garbrecht and Tamarit reply that the topological susceptibility must be defined through local correlators rather than naively identified with an improperly limited global-charge variance [3]. Aghaie and Sato subsequently test the limiting prescription against solvable rotor/pendulum spectra and find that it does not recover the conventional spectrum [4]. The 2026 review still describes the issue as contested [5].

These positions cannot be resolved by quoting only one abstract. Our test below is deliberately narrower: it asks whether finite topological cutoffs reliably recover a known, positive, exactly soluble partition function. It neither derives confinement in QCD nor establishes that every possible alternative boundary-condition prescription is inconsistent.

There is also established work on the exponential numerical sensitivity of theta-dependent sector sums [6]. The basic sign-problem insight is therefore not a new discovery here. The finite-cutoff bound and examples below are independently derived diagnostic material; their originality as publishable results is not established.

## 2. First exploratory route: select CP by excluding rare topological sectors

### Exact model

Let the instanton and anti-instanton counts be independent Poisson variables of mean x/2, where x>0 is proportional to volume in a dilute-instanton gas. Their difference Q has the Skellam distribution

\[
 p_x(q)=e^{-x} I_{|q|}(x),\qquad q\in\mathbb Z.
\]

Its characteristic function, normalized at theta=0, is

\[
 F_x(\theta)=\sum_q p_x(q)e^{iq\theta}
 =\exp[x(\cos\theta-1)]>0.
\]

The normalized CP-odd response is

\[
 -x^{-1}\partial_\theta\log F_x(\theta)=\sin\theta.
\]

Define a hard-cutoff approximation

\[
 F_{x,K}(\theta)=\sum_{|q|\le K}p_x(q)e^{iq\theta}.
\]

Normalizing this further by its value at zero changes neither its sign nor its logarithmic theta derivative. Thus normalization cannot repair a negative result.

### Proposition 1: a finite-cutoff error certificate

For every x>0, integer K>=0 and real theta, write

\[
 \mathcal I(c)=c\operatorname{arsinh}c-\sqrt{1+c^2}+1.
\]

Then

\[
 \left|\frac{F_{x,K}(\theta)}{F_x(\theta)}-1\right|
 \le 2\exp\left\{-x\left[
 \mathcal I\!\left(\frac{K+1}{x}\right)-(1-\cos\theta)
 \right]\right\}.
\]

**Proof.** The triangle inequality bounds the omitted Fourier sum by P(|Q|>=K+1). The moment-generating function is E exp(tQ)=exp[x(cosh t-1)]. Markov's inequality gives P(Q>=a)<=exp[-ta+x(cosh t-1)] for t>0. Minimizing at t=arsinh(a/x), with a=K+1, gives exp[-x I(a/x)]. Symmetry gives the same bound for the negative tail. Divide by the strictly positive exact characteristic function. This proves the claim without relying on numerical Bessel-function evaluation.

Consequently a sufficient uniform-in-theta certificate at relative tolerance epsilon is

\[
 x\mathcal I((K+1)/x)\ge 2x+\log(2/\epsilon).
\]

The positive solution of I(c)=2 is approximately 2.2334230637464416. A cutoff K~cx with c above that value is a sufficient asymptotic condition for exponentially accurate reconstruction at every real theta. This is a sufficient condition, not a proof of the optimal cutoff or a necessary condition in every regime. For a restricted angle range one replaces 2 by the maximum of 1-cos(theta) over that range.

### Proposition 2: a strictly exact positivity failure

At x=2, K=1 and theta=pi,

\[
 F_{2,1}(\pi)=e^{-2}[I_0(2)-2I_1(2)]<0.
\]

The Bessel series give

\[
 I_0(2)-2I_1(2)=
 -1+\sum_{k=2}^\infty\frac{k-1}{(k+1)(k!)^2}.
\]

Since each positive coefficient is smaller than 1/(k!)^2 and the ratio of successive terms 1/(k!)^2 is at most 1/9 from k=2 onward, the positive tail is smaller than (1/4)/(1-1/9)=9/32. The bracket is therefore smaller than -23/32. The exact full partition function is e^-4>0. This counterexample uses rational inequalities only.

### Numerical stress test

The script uses 160 decimal digits and checks 36 combinations of volume, cutoff, and theta. Every numerical error lies below Proposition 1's bound. These are diagnostics supporting the proof, not an official Physics Commons verdict and not certified interval arithmetic.

A particularly misleading case is x=100, K=60:

| Quantity | Value |
|---|---:|
| Probability retained at theta=0 | 0.9999999976928299677 |
| Normalized susceptibility at zero | 0.9999999129689298 |
| Exact F(1) | 1.0853824862e-20 |
| Truncated F(1) | -3.9996405638e-10 |
| Relative error at theta=1 | 3.6850056223e10 |
| Exact F(pi) | 1.3838965267e-87 |
| Truncated F(pi) | 6.62657412796e-10 |
| Relative error at theta=pi | 4.7883450821e77 |

Keeping virtually all of the theta=0 probability and accurately reproducing its second moment can still destroy the finite-theta physics. The discarded rare sectors participate in exponentially accurate cancellations. This rules out the tested numerical inference that an apparently negligible topological tail may be removed to explain CP conservation. It does not settle the complete physical debate about QCD boundary conditions.

## 3. Constructive escape: keep weak CP in Hermitian flavor transport

A separate route is to arrange that CP-breaking flavor mixing changes eigenvectors while preserving the phase of the quark mass determinant. Positive Hermitian kinetic matrices can do that. This route is established in the Hiller-Schmaltz mechanism [7,8], with related extra-dimensional constructions [9] and detailed spurion constraints [10]. We do not present it as a new mechanism.

### Exact constructive example

Set

\[
 A=\begin{pmatrix}3&i&1\\-i&4&1\\1&1&5\end{pmatrix},\quad
 M_u=\operatorname{diag}(1,2,5),\quad
 M_d=\operatorname{diag}(1,3,7)A.
\]

The leading principal minors of A are 3, 11, and 48, so A is positive Hermitian. It can act as a canonical-normalization matrix associated with the positive kinetic matrix Z=A^-2. Exact symbolic arithmetic gives

\[
 \det M_u=10,\qquad \det M_d=1008,
\]

while for H_u=M_u M_u^\dagger and H_d=M_d M_d^\dagger,

\[
 \operatorname{Im}\det[H_u,H_d]=640120320\ne0.
\]

Thus zero determinant phase and physical weak-sector CP violation coexist in the same example. These are dimensionless illustrative matrices, not a fit to measured quark masses or CKM parameters. Setting bare theta=0 is an additional ultraviolet assumption, not a prediction of these matrices.

### Proposition 3: determinant phase under noncommuting transport

Suppose an invertible matrix M(t) obeys

\[
 \dot M=G_L(t)M+M G_R(t),
\]

with Hermitian G_L and G_R. Jacobi's determinant identity and cyclicity of trace give

\[
 \frac{d}{dt}\log\det M
 =\operatorname{tr}(M^{-1}\dot M)
 =\operatorname{tr}G_L+\operatorname{tr}G_R\in\mathbb R.
\]

Therefore arg det M is constant, even when generators at distinct times fail to commute. Equivalently, det M(t)=det M(0) exp[integral tr(G_L+G_R) dt], with a positive real multiplicative factor. The physical burden is to show that all relevant renormalization and finite matching corrections have this form. We have not shown that.

### Active falsification: a finite threshold immediately leaks CP

Take the admissible algebraic perturbation delta M_d=i epsilon E_11. Exact evaluation gives

\[
 \det(M_d+i\epsilon E_{11})=1008+399i\epsilon,
\]

and hence

\[
 \arg\det(M_d+i\epsilon E_{11})
 =\arctan(19\epsilon/48)
 =19\epsilon/48+O(\epsilon^3).
\]

A generic small complex matching correction is therefore sufficient to spoil determinant protection. This does not claim that such a correction is present in any particular protected ultraviolet model; it demonstrates why the matrix construction alone cannot solve PC-2. A symmetry or a complete matching calculation must exclude or sufficiently suppress it.

### A precise candidate-design criterion: count independent flavor sources

For Hermitian matrices, complex conjugation of the trace of a word reverses the word. Cyclic rotations leave its trace unchanged. Every word in two letters of length at most five is cyclically equivalent to its reversal. This finite combinatorial statement is exhaustively checked in the script and provides a dimension-independent proof that all those traces are real. The first exceptions occur at length six, for example AABABB and its reversal. Our two explicit matrices H_u,H_d give non-real traces for the twelve length-six exceptional words.

With three independent Hermitian matrices the algebraic protection can fail at degree three: ABC is not cyclically equivalent to CBA. Care is required about flavor spaces. A acts in the right-handed down-quark space, while H_u and H_d act in the common left-handed space. The number Im tr(A H_u H_d)=282 is therefore only an algebraic example, not automatically a physical flavor singlet. Indeed, keeping A fixed and applying the allowed left rephasing U=diag(i,1,1) changes that number to -966.

A source in the common left-handed space can instead be defined as T=Y_d A Y_d^dagger, with Y_d=diag(1,3,7). When Y_d and A receive their proper left/right transformation laws, T transforms like H_u and H_d. The corrected example gives

\[
 \operatorname{Im}\operatorname{tr}(T H_u H_d)=8112.
\]

The code verifies that 8112 remains unchanged under the same left rephasing. This is a legitimate common-space invariant if the ultraviolet theory supplies T as a separately transforming source. It does not show that a particular threshold generates it.

This identifies a concrete design requirement for a possible future model: heavy thresholds must close on a controlled pair of flavor sources, or have a selection rule that suppresses extra CP-odd singlets. The physical protection argument also requires real CP-even coefficients; a complex coefficient can inject an additional CP phase even when the matrix-word trace is real. Word degree is not loop order, and this result does not by itself establish the size of any radiative correction. Appropriate coefficient bounds and a valid decoupling limit would also have to be proved. The relevant physical selection-rule approach is already part of Vecchi's analysis [10].

## 4. What would be required for a full solution

The strongest surviving constructive direction is a symmetry-protected ultraviolet realization of flavor transport, with calculable finite thresholds, realistic quark masses/mixing, and experimental signatures. This package supplies tests that such a candidate should pass. It does not supply that realization. The limiting-prescription route is not promoted, because even a controlled toy setting exposes severe reconstruction failures and substantial prior critical literature exists.

A full PC-2 claim would require explaining the ultraviolet boundary condition, spontaneous breaking, every relevant threshold contribution, and why the resulting theory describes the observed strong and weak sectors. A known viable model or a newly selected parameter point would still need its novelty and explanatory claims assessed carefully. No claim that these leads have never been tested is supported by this search.

## Reproduction

Run in this directory:

```
python explore_sector_cutoffs.py
python explore_flavor_transport.py
```

The first writes `sector_cutoff_results.json` and `NUMERICAL_RESULTS.md`. The second writes `flavor_transport_results.json`. Python, mpmath and SymPy versions are recorded in `environment.json`. The proofs above are written derivations; no Lean compilation was attempted.

## Sources actually opened

1. Ai, Cruz, Garbrecht, Tamarit, *Absence of CP violation in the strong interactions*: https://arxiv.org/html/2001.07152v5 (full relevant text).
2. Benabou et al., *Clearing up the Strong CP problem*: https://arxiv.org/html/2510.18951v1 (relevant sections).
3. Ai, Garbrecht, Tamarit, *Reply to “Clearing up the Strong CP problem”*: https://arxiv.org/html/2511.04216v1 (relevant text).
4. Aghaie and Sato, *A particle on a ring or: how I learned to stop worrying and love theta-vacua*: https://arxiv.org/html/2601.18248v2 (relevant text).
5. Ai, *Status of the strong CP problem*: https://arxiv.org/html/2609.00620v1 (relevant sections; review written by a participant in the dispute).
6. Cai, Cohen, Goldbloom-Helzner and McPeak, *Interplay of the sign problem and the infinite volume limit*: https://journals.aps.org/prd/abstract/10.1103/PhysRevD.93.114510 (abstract opened; full text not accessed through this page).
7. Hiller and Schmaltz, *Solving the strong CP problem with supersymmetry*: https://arxiv.org/html/hep-ph/0105254v2 (full relevant text).
8. Hiller and Schmaltz, *Strong-weak CP hierarchy from non-renormalization theorems*: https://arxiv.org/abs/hep-ph/0201251 (abstract opened).
9. Harnik, Perez, Schwartz and Shirman, *Strong CP, Flavor, and Twisted Split Fermions*: https://arxiv.org/abs/hep-ph/0411132 (abstract opened).
10. Vecchi, *Spontaneous CP violation and the strong CP problem*: https://arxiv.org/html/1412.3805v1 (model-independent analysis and source content opened).

Research execution: ChatGPT / GPT-6 Astra Pro. Project direction: Willy Nilsson. Mathematical and scientific responsibility remains subject to independent review.
