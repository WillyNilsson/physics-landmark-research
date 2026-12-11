# Physics Commons landmarks: exploratory research and verified limits

**11 December 2026**

**Project direction:** Willy Nilsson. **Research, derivations, code and internal review:** ChatGPT (GPT-6 Astra Pro), using parallel research agents.

## Result

No Physics Commons landmark was fully solved in this investigation. Five actual landmark entries were investigated, producing exact restricted theorems, reproducible counterexamples, a reanalysis of published simulation data, and a conditional positive vacuum-energy construction. Ten reproduction scripts completed with passing assertions. None of these results has received external expert review, established novelty, or official Physics Commons acceptance.

The strongest completed mathematical result is an exact tradeoff between suppressing one selected quantum coherence and suppressing the slowest pair of classical records in a family of ring-shaped noise models. The strongest constructive physical lead is a positive strict local minimum of a specified vacuum-energy potential, certified by an independent interval calculation. The potential's derivation from a complete healthy gravitational theory remains missing.

This distinction determines the research priorities. The measurement calculation is ready for more precise comparison with existing mathematical and open-system literature. The vacuum-energy lead first needs a derivation of the assumed effective action and its stability conditions. Neither is ready to be represented as a solution of its landmark.

## 1. Scope and method

The [participation instructions](https://openrsi.foundation/openrsi-physics/join.txt) were read in full. The live [founding catalogue](https://openrsi.foundation/openrsi-physics/data/commons_founding.json) contained 1,950 entries, of which 13 had the exact tier value “landmark.” The source URL, retrieval time and SHA-256 are recorded in catalogue_selection.json. Non-landmark problems were excluded from the research selection.

Four branches were investigated concurrently: strong CP, the cosmological constant, measurement, and the glass transition. A fifth, Yang–Mills, received a later bounded investigation focused on the missing mass-gap estimate in the latest linked assessment.

| Landmark | Work completed | Status relative to the full problem |
| --- | --- | --- |
| PC-2: Strong CP | Exact topological-cutoff error bound; a severe cancellation failure; explicit flavor matrices and threshold sensitivity | No protected realistic mechanism for a small strong-CP phase |
| PC-109: Cosmological constant | Spectral-filter bound; finite-winding calculations; twist rigidity; positive local minimum with an interval certificate | The assumed potential lacks a complete stable gravitational derivation and radiative protection |
| PC-141: Yang–Mills | Exact finite-correlator obstruction; conditional transfer-operator certificate; latest assessment audit | No uniform estimate on all omitted states, hence no mass-gap proof |
| PC-308: Measurement | Exact graph optimization, cycle tradeoff and finite-reservoir construction | Does not establish why a unique outcome occurs |
| PC-911: Glass transition | Exact reversible-generator identities, intervention examples and published-data reanalysis | Does not establish the nature of the three-dimensional glass transition |

Exploration included actively trying to break promising constructions. Separate agents reviewed work they had not authored; these are internal AI cross-checks, not external peer review. The logs preserve material failures and corrections. Literature searches were used to identify close precedents, and absence of an exact match was never treated as proof of originality.

## 2. Measurement: a completed optimization problem

### The physical question

Suppose noise suppresses the coherence between two macroscopically distinct records. Can correlations in that noise increase the suppression rate without increasing its worst possible disturbance of energy? If so, does the improvement also apply to every other possible pair of records?

We answered those questions exactly for a finite spin model. They concern the performance of a specified dephasing dynamics. They do not establish that dephasing selects a single experienced outcome.

Let

\[
H=V(Z_1,\ldots,Z_n)-\sum_i h_iX_i,
\qquad
\mathcal D_C(\rho)=-\frac12\sum_{ij}C_{ij}[Z_i,[Z_j,\rho]],
\]

where V is any diagonal Hermitian operator, each \(h_i\ne0\), and C is a real positive semidefinite matrix. For the all-up/all-down coherence, its dissipator coefficient is

\[
\Gamma(C)=2\mathbf1^TC\mathbf1.
\]

The maximum absolute instantaneous energy-change rate over states is

\[
\epsilon(C)=\|\mathcal D_C^*(H)\|
=2\sum_i|h_i|C_{ii}.
\]

Both equalities are proved in measurement/REPORT.md and checked directly. The coherence need not be an eigenoperator of the full Hamiltonian-plus-noise evolution; Gamma is explicitly a noise-only coefficient.

If allowed covariance entries follow a graph G, maximizing Gamma/epsilon is a weighted Lovász-theta optimization on its complement. For equal transverse fields, \(h\Gamma/\epsilon=\vartheta(\overline G)\) at the optimum. The graph mathematics is established prior art. The proposed application is the exact identification of its objective with these two physical rates.

### What the five-spin example actually shows

For five spins on a ring, fix trace C = 1. Every model below then has energy-disturbance rate \(2h\).

| Covariance | Selected opposite-record rate | Slowest rate among all record pairs |
| --- | ---: | ---: |
| Independent site noise, \(C=I/5\) | 2 | 0.4 |
| Uniform independent edge sources, \(C=I/5+A_5/10\) | 4 | 0.4 |
| Covariance maximizing the selected coherence | \(2\sqrt5=4.47213595\ldots\) | \((14-6\sqrt5)/5=0.1167184270\ldots\) |

Here \(A_5\) is the ring adjacency matrix. The selected-coherence optimum is

\[
C_*=\frac15I+\frac{\sqrt5-1}{10}A_5.
\]

An exact primal–dual certificate proves its optimality. It improves the selected rate by about 11.8% over independent edge sources, but the slowest other record pair dephases about 3.43 times more slowly than under independent site noise.

The edge-source construction is a useful intermediate point: it doubles the selected rate while retaining the best possible worst-pair rate. The stronger selected-coherence optimum requires a broader source architecture. A sparse covariance matrix does not automatically decompose into independent edge-supported sources. This distinction has direct prior art in covariance-network theory [M2].

### Exact result for every cycle size

Define

\[
d(C)=\min_{z\ne z'}\frac12(z-z')^TC(z-z'),
\qquad z,z'\in\{-1,1\}^n,
\]

and prescribe \(g=\Gamma(C)\ge2\), with trace C = 1 and ring-supported covariance.

For odd \(n\ge3\),

\[
2\le g\le2[1+\sec(\pi/n)],\qquad
\max d(C)=
\min\left\{\frac2n,\frac{4n-6-(n-2)g}{n}\right\}.
\]

For even \(n\ge4\),

\[
2\le g\le4,\qquad
\max d(C)=\min\left\{\frac2n,4-g\right\}.
\]

The proof averages over ring symmetries. Because the minimum of the linear record-pair rates is concave, averaging cannot worsen the objective. This reduces the problem to \(C=I/n+bA_n\). Its spectrum gives the permitted interval for b, and a count of alternating signs on occupied paths gives the exact worst-pair rate.

This is an analytic proof for the complete stated family. Exhaustive checks of 29,504 nonzero ternary difference patterns on cycles of sizes 3 through 9 independently verify the combinatorial ingredient. They are supporting checks, not the proof for arbitrary n.

### Energy reservoirs and the unresolved outcome question

A separate construction uses a finite energy reservoir with levels 0 through M. Its measurement effects are

\[
E_\pm=\frac{M}{M+1}\frac{I\pm Z}{2},
\qquad
E_0=\frac1{M+1}I.
\]

Conclusive results have exact Born ratios. The inconclusive probability remains \(1/(M+1)\), and a conclusive output is not exactly repeatable: its target-eigenstate fidelity is \(1-1/(2M)\). An optimized reservoir's visibility is \(\cos[\pi/(M+2)]\), consistent with established energy-constrained measurement results [M1]. The joint ensemble energy distribution is conserved; that statement must not be changed into conservation of each conditional trajectory's energy expectation.

Finally, the same dephasing master equation admits both collapse-like and random-phase descriptions of its trajectories. The latter preserves branch populations. An ensemble dephasing equation alone therefore does not choose the extra physical account needed for outcomes.

**Research value:** a fully proved model-specific tradeoff and a practical way to expose misleading “one coherence” performance claims. **Missing for PC-308:** an adequate physical account of outcomes, its full consistency, and agreement with experiment. **Novelty:** unestablished; the underlying graph, covariance and reservoir mathematics has substantial prior art.

## 3. Vacuum energy: a conditional positive local minimum

### Why this direction was tested

The catalogue's cosmological-constant target requires the small gravitating vacuum-energy sum to remain small under quantum corrections and heavy-particle thresholds. A chosen subtraction, or a zero at one parameter value, cannot establish that.

The investigation read both the April projectable-lapse proposal and its August follow-up with bulk dynamics [V1–V2]. The latter retains finite winding contributions and leaves parts of the quantum gravity/constraint analysis unfinished. This motivated testing whether finite compactification spectra could supply a stable small positive residual.

### Three useful restrictions

First, a normalized positive scalar spectral filter

\[
F(x)=\int\frac{x}{x+t}\,d\mu(t)
\]

obeys the sharp two-scale inequality

\[
F(b)\le
\frac{(b/a)F(a)}{1+[(b/a)-1]F(a)},\qquad b>a>0.
\]

Jensen's inequality proves it, and one spectral mass saturates it. This restricts how sharply this response class can separate scales. It is not a no-go theorem for arbitrary gravitational theories or cosmologies.

Second, the finite massive winding kernel is

\[
C(x,\theta)=\sum_{n\ge1}
\frac{e^{-nx}\cos(n\theta)}{n^5}
\left(1+nx+\frac{n^2x^2}{3}\right).
\]

At a twist cancelling its massless term, the leading mass correction cannot also vanish. The proof uses explicit rational bounds on the relevant zeta sums. A massless cancellation is therefore threshold-sensitive within this one-twist model.

Third, finitely many fixed twists with one common variable mass cannot cancel the gravitating winding source over an open mass interval unless the signed spectra match in each twist class modulo reflection. This is a restricted rigidity result. It does not cover arbitrary unequal mass trajectories, infinite spectra or interactions.

### The constructive trial

After the correct Einstein-frame transformation at fixed five-dimensional Planck scale, we studied the dimensionless potential

\[
v(x)=\frac a{x^9}
+\frac{2C(rx,0)-C(x,0)}{x^6},
\qquad x=mL.
\]

Its dimensional interpretation is

\[
V_E=BL_{\rm ref}^2m^6v(x),\qquad
a=\frac{Am^3}{B},
\]

starting from the assumed Jordan-frame potential
\(A/L^7+B[2C(rmL,0)-C(mL,0)]/L^4\).
The coefficient signs and the effective field content have not been derived from a complete underlying theory.

For the exact input values

\[
a=10^{-40},\qquad
r=1.00649800458406713214808965898563177187581488,
\]

the high-precision stationary point is

\[
x_{\min}=109.696609295072356\ldots,
\quad
v(x_{\min})=6.36012434948224\ldots\times10^{-60},
\quad
v''(x_{\min})=3.30355845209330\ldots\times10^{-59}.
\]

These are dimensionless model values. The small parameter a is an input, and the energy is not a prediction of the observed cosmological constant.

A separate checker uses analytic derivatives, actual interval arithmetic and geometric bounds on every omitted winding. It does not reuse the original polylogarithm evaluation or numerical differentiation.

| Quantity | Certified enclosure |
| --- | --- |
| \(v'(109.69660)\) | \([-3.071,-3.070]\times10^{-64}\) |
| \(v'(109.69662)\) | \([3.536,3.537]\times10^{-64}\) |
| v throughout that bracket | \([6.249,6.471]\times10^{-60}\) |
| \(v''\) throughout that bracket | \([3.291,3.316]\times10^{-59}\) |

The derivative changes sign and curvature remains positive. There is therefore one stationary point within that bracket, and it is a positive strict local minimum of the assumed potential. The omitted-winding bounds are below \(4.4\times10^{-92}\), enclosed by the deliberately wider budget \(10^{-80}\).

The minimum is local. At large x, the exponential terms vanish and \(v(x)\to0^+\), giving a lower-energy runaway direction. Its decay rate has not been computed. Other field directions and the sign of the physical radion kinetic term remain untested.

**Research value:** a numerically certified positive local existence result for a concrete conditional potential. **Missing for PC-109:** derivation of the positive coefficient and full spectrum, compatible constraints, absence of ghosts and other instabilities, protection of mass relations, control of local counterterms and thresholds, and cosmological viability. **Novelty:** no priority claim; compactification stabilization and Casimir mechanisms have extensive predecessors.

## 4. Strong CP: accurate-looking truncations can fail catastrophically

### A route that failed

We tested whether eliminating rare topological sectors could suppress the theta dependence while preserving ordinary diagnostics. An exact dilute-instanton-gas generating function makes the issue checkable:

\[
p_x(q)=e^{-x}I_{|q|}(x),\qquad
F_x(\theta)=\sum_qp_x(q)e^{iq\theta}
=e^{x(\cos\theta-1)}.
\]

The topological-sector debate has current primary arguments and replies [S1–S2]. Our calculation is a diagnostic in this exact model, not an adjudication of all their QCD claims.

At x = 100, keeping only \(|q|\le60\) retains

\[
0.9999999976928299677\ldots
\]

of the probability and nearly reproduces the second-moment susceptibility. Nevertheless, at theta = 1, the exact generating function is about \(1.08538\times10^{-20}\), while the truncated sum is about \(-3.99964\times10^{-10}\). At theta = pi, the relative error reaches about \(4.79\times10^{77}\).

The error comes from cancellations among many sectors. Near-perfect probability retention cannot certify relative accuracy of an exponentially small Fourier sum.

We proved the bound

\[
\left|\frac{F_{x,K}}{F_x}-1\right|
\le2\exp\left[-x\left\{
I\left(\frac{K+1}{x}\right)-(1-\cos\theta)
\right\}\right],
\]

where \(I(c)=c\,\operatorname{asinh}c-\sqrt{1+c^2}+1\).
The uniform sufficient asymptotic cutoff slope solving I(c) = 2 is about 2.233423. It is sufficient, not a necessary threshold.

### A constructive flavor route, and its failure mode

Explicit three-flavor matrices have real positive determinants while retaining a nonzero weak-CP commutator invariant. Noncommuting evolution
\(\dot M=G_LM+MG_R\) with Hermitian \(G_L,G_R\) preserves the determinant phase, since the logarithmic determinant derivative is real.

That attractive algebraic property does not protect arbitrary threshold matching. In the example, a small allowed test correction \(\delta M_d=i\varepsilon E_{11}\) changes the determinant to

\[
\det M_d=1008+399i\varepsilon,
\qquad
\arg\det M_d=\frac{19}{48}\varepsilon+O(\varepsilon^3).
\]

The construction needs a physical symmetry that forbids or suppresses such terms. It has not supplied one, fitted quark data, or removed the assumed bare theta value. Hermitian flavor transmission also has established predecessors [S3].

An internal audit found an additional issue: one candidate “invariant” multiplied matrices belonging to different flavor spaces. A permitted basis change moved its value from 282 to -966. The corrected common-left-space construction gives the invariant 8112. Both the failed expression and the corrected conditional construction are documented.

**Research value:** exact cutoff certificates and concrete stress tests for candidate mechanisms. **Missing for PC-2:** a realistic protected theory with quantitatively controlled induced strong CP. **Novelty:** the general mechanisms and algebraic ingredients are established; no full or unprecedented solution is claimed.

## 5. Glass transition: what a dynamics intervention can reveal

For a finite irreducible reversible Markov generator L, add another reversible generator K sharing its equilibrium measure. On the mean-zero space set \(A=-L>0\), \(B=-K\ge0\). A centered unit-variance observable f has integrated autocorrelation

\[
\tau_f(\varepsilon)
=\langle f,(A+\varepsilon B)^{-1}f\rangle
=\sum_j\frac{w_j}{1+\varepsilon\lambda_j},
\qquad w_j\ge0,\quad\lambda_j\ge0.
\]

A and B need not commute. Congruence by \(A^{-1/2}\) proves the representation. It gives alternating derivative signs, Jensen bounds, and a measure of relaxation-channel heterogeneity. This is established spectral mathematics used as a model-specific diagnostic.

The first derivative is

\[
\tau_f'(\varepsilon)=-\langle u_\varepsilon,Bu_\varepsilon\rangle,
\qquad u_\varepsilon=(A+\varepsilon B)^{-1}f.
\]

Consequently, \(Kf=0\) does not imply the observable's relaxation is unaffected. An intervention can leave f unchanged at each jump while altering the configurations through which it relaxes.

An exact two-site constrained model illustrates this. An eight-site example reduces the integrated relaxation time from 898.3468 to 14.6830, about a 61.18-fold acceleration, even though the exchange move preserves the chosen observable. These are finite one-dimensional model calculations.

We also downloaded and reanalyzed 21 numerical data files underlying a published three-dimensional hard-sphere study [G1–G2], pinned to a Git commit with individual hashes. This was an actual reanalysis of existing simulation means, not a new molecular simulation.

For each overlap threshold, a monotone interpolation determines the baseline time corresponding to the same overlap value under accelerated dynamics. At swap probability 0.1, over a specified 81-point window, the median ratio of the largest to smallest inferred clock across three thresholds is about 1.1914. The median baseline-time acceleration is about 608.2. Linear interpolation gives a similar qualitative result.

Those are descriptive results in reported simulation time. The files do not provide independent trajectories or error bars, so the calculation does not establish a statistically significant violation of a universal physical law. It also does not refute an asymptotic slow-sector hypothesis. Related probe-dependent clocks have already been discussed in another three-dimensional model [G3].

An applicability check matters here: the collective top-hat overlap used in the published data is not automatically a positive-autocorrelation kernel. The finite-state Stieltjes representation must not be asserted for those overlap curves without proving the necessary positivity.

**Research value:** a precise test for hidden relaxation channels and a reproducible descriptive benchmark. **Missing for PC-911:** controlled thermodynamic-limit and low-temperature conclusions for realistic glass-forming systems. **Novelty:** unestablished; no discovery of the glass transition's mechanism is claimed.

## 6. Yang–Mills: finite correlators leave an unavoidable blind spot

The latest catalogue-linked assessment, dated 25 November 2026, explicitly leaves the mass gap and uniqueness of the infinite-volume limit unproved. It also records remaining perturbative-identification work. Its review provenance and the distinction between the October group assessment and later AI-assisted analyses are preserved in our note [Y1–Y2]. We did not rebuild the submitted Lean project.

The attempted route was to certify contraction of the transfer operator over one fixed physical time step. In a phase with a unique zero-energy vacuum, let \(T=e^{-\tau H}\) on the vacuum-orthogonal Hilbert space. A bound \(\|T\|<1\) supplies a positive mass gap.

A finite set of field vectors splits T into

\[
T=\begin{pmatrix}A&B\\B^*&D\end{pmatrix}.
\]

Three Euclidean Gram matrices determine A and \(BB^*\). If
\(\|A\|\le a<1\), \(\|B\|\le b\), \(\|D\|\le d<1\), then

\[
\|T\|\le q=
\frac{a+d+\sqrt{(a-d)^2+4b^2}}2.
\]

The strict inequality \(b^2<(1-a)(1-d)\) would establish a gap of at least \(-\log q/\tau\). The problem is obtaining d uniformly over all omitted states, lattice cutoffs and volumes.

We proved that finite correlator data cannot supply that missing estimate by themselves. Define \(C_\mu(t)=\int_0^1x^{t/\tau}d\mu(x)\). Two explicitly positive measures give exactly

\[
(C(0),C(\tau),C(2\tau))=(1,\tfrac12,\tfrac7{24}).
\]

One measure is the equal mixture of atoms at \(1/4,1/2,3/4\). It has a gap \(\log(4/3)/\tau\). The other adjusts the atomic weights and adds positive continuous mass on \([3/4,1]\), with no atom at 1. It is gapless and has \(C(t)\sim\tau/(4t)\).

Both kernels are reflection positive. At \(100\tau\), their correlators differ by approximately \(1.07\times10^{-13}\) versus 0.00247525. Lagrange interpolation extends this construction to any finite number of exact time moments.

This is a spectral-model counterexample to a proof shortcut. It is not a counterexample to Yang–Mills, nor does it contradict the existing construction. For these matching moments the conditional certificate needs an independent \(d<11/12\); the gapless model has d = 1.

**Research value:** an exact obstruction and a concrete sufficient estimate to target. **Missing for PC-141:** that all-state estimate, its uniform physical-scale limit and the other unresolved identification requirements. **Novelty:** the finite-moment obstruction and elementary block bound are not claimed as new general operator theory.

## 7. Verification, corrections and next research decisions

Ten bundled programs passed:

1. Strong-CP sector-cutoff checks.
2. Strong-CP flavor transport and basis checks.
3. Measurement model, covariance and reservoir checks.
4. Exact enumeration of all five-spin record pairs.
5. General-cycle combinatorial checks.
6. Finite reversible-generator checks.
7. Published glass-clock reanalysis.
8. Original vacuum-energy exploration.
9. Independent vacuum interval audit.
10. Exact Yang–Mills transfer/moment example.

The verification summary records the script hashes, captured output hashes, exit codes and durations. Reproduction uses Python with the exact dependency versions in requirements.txt; the supplied runner downloads nothing. This is computational verification of the stated calculations. No Lean certificate or official checker verdict was obtained.

The audits caused real changes: the selected-coherence optimum was checked against every other record pair; an erroneous expectation for its worst rate was corrected; a flavor-space mismatch was exposed and fixed; the vacuum minimum was explicitly classified as local with a runaway; and the transfer-operator equivalence was qualified by uniqueness of the zero-energy vacuum within the chosen phase.

The next work should be selected by the size of the remaining physical gap:

| Priority | Concrete next task | What would count as progress |
| --- | --- | --- |
| Vacuum physical lead | Derive the assumed coefficients and full constrained radion action in a specified field theory | Correct signs, positive kinetic terms, full mode stability and controlled threshold corrections without retuning |
| Measurement exact result | Compare the cycle envelope and energy normalization against the closest noise-control literature; extend to a physically specified source architecture | A genuinely additional theorem or implementable construction with clear measurement relevance |
| Glass intervention test | Test positive autocorrelation kernels with replicated three-dimensional trajectories and uncertainty estimates | A robust diagnostic that discriminates physical explanations, with controlled asymptotic scope |
| Strong CP | Supply an actual protecting symmetry and compute leading symmetry-allowed threshold terms | A quantitative small strong-CP phase together with realistic weak CP |
| Yang–Mills | Prove a complement contraction at fixed physical scale | Constants uniform through cutoff and volume limits, rather than only finite correlator estimates |

No publication or landmark submission was made. The work has no demonstrated complete solution to submit. In addition, the participation instructions request a redacted AI trajectory for landmark submissions, and no complete conversation/tool export was obtained here. The work logs and computational stdout are accurately identified as partial provenance.

## 8. Package contents and reproduction

The five subject directories contain full notes, proofs, scripts, results and audits. The measurement and glass directories also contain plots. The glass numeric inputs are included with attribution and hashes. Downloaded third-party papers, full catalogue text and private account data are excluded.

From the extracted package directory:

    python -m pip install -r requirements.txt
    python run_all.py

The runner executes the ten local programs and rewrites verification_summary.json and captured stdout. The separate glass download utility can refresh only the pinned public inputs; it is not called by the runner.

The claim registry records exact scope and unresolved obligations. A separate provenance note explains why the logs are not a complete trajectory.

## Selected primary sources

The subject notes contain the full source lists and descriptions of what was actually read.

- **M1:** Navascués and Popescu, [How energy conservation limits our measurements](https://arxiv.org/abs/1211.2101), Physical Review Letters 112, 140502 (2014).
- **M2:** Beigi and Renou, [Covariance Decomposition as a Universal Limit on Correlations in Networks](https://arxiv.org/html/2103.14840v2), IEEE Transactions on Information Theory 68, 384–394 (2022).
- **M3:** Johnston et al., [Absolutely k-Incoherent Quantum States and Spectral Inequalities for Factor Width of a Matrix](https://arxiv.org/html/2205.05110v2), Physical Review A 106, 052417 (2022).
- **M4:** Lovász, [On the Shannon Capacity of a Graph](https://people.orie.cornell.edu/miketodd/orie6327/lovshannon.pdf) (1979).
- **V1:** Khoury, Muntz and Padilla, [April projectable-lapse proposal](https://arxiv.org/abs/2604.08659).
- **V2:** Khoury, Muntz and Padilla, [A Lapse in the Cosmological Constant Problem with Bulk Dynamics](https://arxiv.org/abs/2608.12460).
- **S1:** [Topological-sector analysis, arXiv:2510.18951](https://arxiv.org/html/2510.18951v1).
- **S2:** [Reply, arXiv:2511.04216](https://arxiv.org/html/2511.04216v1).
- **S3:** Hiller and Schmaltz, [Solving the Strong CP Problem with Supersymmetry](https://arxiv.org/html/hep-ph/0105254v2).
- **G1:** Ghimenti et al., [Time-reparametrization study](https://arxiv.org/html/2409.17121v2), published as [PNAS 2520818123](https://doi.org/10.1073/pnas.2520818123).
- **G2:** Authors' [numeric figure data](https://github.com/FedericoGhimenti/CleverAlgorithmsTimeReparametrization), pinned commit 20430a5bde665468c95e8aea38977a72a68d523a.
- **G3:** [Pica Ciamarra, arXiv:2610.16168](https://arxiv.org/abs/2610.16168).
- **Y1:** Yang–Mills group, [25 November assessment](https://raw.githubusercontent.com/yang-mills-group/submissions/main/docs/assessments/november-4-assessment.pdf).
- **Y2:** [Submission and assessment index](https://github.com/yang-mills-group/submissions).

**Final status: exploratory research with completed restricted results; all five full landmark problems remain unresolved by this work.**
