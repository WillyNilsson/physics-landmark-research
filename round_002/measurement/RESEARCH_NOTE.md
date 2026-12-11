# PC-308, second pass: conserved energy distributions, preparation correlations, and an autonomous record model

11 December 2026. Direction: Willy Nilsson. Derivations, research and checks: ChatGPT / GPT-6 Astra Pro.

## Status and result

**The quantum measurement problem is not solved.** This pass advances a specific route substantially beyond a dephasing optimization: it gives an explicit autonomous apparatus Hamiltonian and a specified stochastic law that, on a clearly restricted preparation family, produce asymptotically definite records, Born probabilities, exact repeatability of a relational observable, and pathwise preservation of the complete total-energy distribution, including interaction energy. It also proves why this cannot be promoted to a universal product-input construction under the same conservation criterion.

The main mathematical result is a necessary-and-sufficient **energy-balanced-branch criterion** for the chosen commuting-observable collapse law. The exact model satisfies that criterion. A phase-only stochastic law satisfies the same energy constraints and has the same density-matrix dynamics, while producing no branch selection. Thus the missing choice of a fundamental outcome law remains explicit.

The accompanying `APPARATUS_FRONTIER.md` develops a second constructive route using established Ising strong zero modes: one coherent source gives exponentially small energy disturbance, while independent sources with the same string coefficients have a nonvanishing disturbance floor. The strong zero mode itself is prior art. No novelty or full-solution claim is made for either construction without further review.

PC-308 asks for precise physical rules applying to system, device and surroundings during measurement, explaining definite records and their statistics. It does **not** explicitly require equality of preselection and postselection energy expectations in every branch. That stronger criterion is a research constraint tested here, not an extra requirement imposed on the catalogue problem.

## 1. Which conservation question is being asked?

Three statements must be kept distinct:

1. A closed autonomous unitary evolution preserves its total Hamiltonian's spectral distribution.
2. An unread measurement preserves that distribution after averaging over outcomes.
3. Every selected output state has the same energy expectation, or distribution, as the initial unconditioned state.

The third is much stronger. Even an ideal measurement of an already conserved energy generally changes the conditional expectation because it supplies information. This need not represent an energy transfer, a source of extractable work, or an empirical violation of conservation. Mohammady–Romito explicitly compare conditional energies before and after the same outcome, using a retrodictive weak-value expression for the initial conditional energy; that is a different definition from statement 3. [1]

The distinction is active in the primary literature. Carroll–Lodman discuss changes of branch energy expectations even when the global energy is conserved. Collins–Popescu propose including the preparer and its reference frame to recover stronger outcome-by-outcome conservation. A recent critique by Okon–Sudarsky–Wiedemann questions the universality of the preparation assumptions and emphasizes including interaction energy. We read these sources rather than treating either interpretive position as settled. [2–4]

The results below use explicit mathematical definitions. They do not identify a conditional expectation with an independently established ontic energy.

## 2. A universal-product-input obstruction

Let the input system be finite dimensional. An apparatus starts in the same state \(\sigma_A\) independently of the input \(\rho\). Fold this preparation and all subsequent apparatus dynamics into a quantum instrument \(\{\mathcal J_k\}\) from the input system to the complete final system–apparatus space. Every \(\mathcal J_k\) is linear and completely positive, and their sum is trace preserving. The output Hamiltonian includes every energy term being claimed as conserved.

Let \(G\) be the Hermitian input operator giving the initial total mean energy:

\[
E_{\rm in}(\rho)=\operatorname{Tr}(G\rho).
\]

For an initially additive Hamiltonian, \(G=H_S+E_A I\). An initial interaction contribution can instead be included in \(G\); it must not be silently omitted. Suppose all relevant output energy expectations are finite. Define

\[
E_k=\mathcal J_k^*(I),\quad
A_k=\mathcal J_k^*(H_{\rm out}),\quad
p_k(\rho)=\operatorname{Tr}(E_k\rho),
\]

and the unnormalized conditional-mean defect

\[
F_k(\rho)=\operatorname{Tr}(A_k\rho)
-\operatorname{Tr}(E_k\rho)\operatorname{Tr}(G\rho).
\tag{1}
\]

When \(p_k>0\), the conditional change is \(\Delta_k=F_k/p_k\).

### Theorem 1

If \(G\) is not proportional to the identity and \(F_k(\rho)=0\) for every density operator \(\rho\), then

\[
E_k=p_k I,\qquad A_k=p_k G
\tag{2}
\]

for a constant \(p_k\). That outcome contains no information about the input. If every outcome satisfies the hypothesis, the complete classical outcome distribution is input independent.

**Proof.** Write \(e(\rho)=\operatorname{Tr}(E_k\rho)\), \(g(\rho)=\operatorname{Tr}(G\rho)\). The hypothesis says that the product of two affine functions, \(eg\), is affine. Evaluating it on the midpoint of any two states gives

\[
[e(\rho)-e(\sigma)][g(\rho)-g(\sigma)]=0.
\]

Choose states \(u,v\) with \(g(u)\ne g(v)\). Their \(e\)-values agree. Any third state's \(g\)-value differs from at least one of these two, so its \(e\)-value is the same. Therefore \(e\) is constant on all states, which implies (2). \(\square\)

The apparatus can be arbitrarily large, and its Hamiltonian can be unbounded, provided the displayed energy functionals are finite and affine on the entire finite-dimensional input state space. A diverging apparatus energy does not evade the algebra if a state-independent background can be subtracted and the remaining energy functionals still exist. Undefined infinite energies are outside the theorem.

This is not a no-go theorem for all interpretations, all collapse models, or all preparations. It assumes a fixed input family and the ordinary linear instrument description of accessible records. Correlated preparations can change the input-energy operator to a scalar; the construction in section 4 does exactly that.

### A quantitative four-state witness

For \(G=E_AI+\omega Z/2\) and a binary effect

\[
E_+=(I+\eta X)/2,\qquad 0\le\eta\le1,
\]

consider the four pure states

\[
\rho_{s,t}=\tfrac12[I+(sX+tZ)/\sqrt2],\quad s,t=\pm1.
\]

For **any** Hermitian output-energy operator \(A_+\), its affine contribution cancels in the signed sum, leaving

\[
\sum_{s,t}stF_+(\rho_{s,t})=-\frac{\omega\eta}{2}.
\]

Consequently,

\[
\sup_\rho |p_+(\rho)\Delta_+(\rho)|\ge\frac{|\omega|\eta}{8}.
\tag{3}
\]

Since the four probabilities sum to two, a uniform conditional bound also obeys

\[
\sup_{\rho:p_+>0}|\Delta_+(\rho)|\ge\frac{|\omega|\eta}{4}.
\tag{4}
\]

These are universal lower bounds under the hypotheses, not a claim of optimal constants for every physical instrument. For a rank-one sharp effect, complete positivity gives a stronger conclusion: the normalized full output is independent of the input whenever that outcome occurs. The two energy eigenstate inputs then force \(\sup|\Delta_+|\ge|\omega|/2\). The uniform-battery example below attains that stronger bound for its conclusive outcomes.

## 3. The finite battery's thermodynamic-limit trap

Revisit the round-001 battery. In its energy basis \(H_S=Z/2\), \(H_B|n\rangle=n|n\rangle\), \(0\le n\le M\), and the battery is uniform. The resonant exchange observable

\[
K=|1\rangle\langle0|\otimes R_+
+|0\rangle\langle1|\otimes R_+^\dagger
\]

commutes with \(H_S+H_B\). Its projectors are \(P_\pm=(K^2\pm K)/2\), \(P_0=I-K^2\). For an input with Bloch components \(x,z\), the exact outcome data are

| Outcome | Probability | Conditional final total mean energy | Change from initial \(M/2+z/2\) |
|---|---:|---:|---:|
| \(+\) | \(M(1+x)/[2(M+1)]\) | \(M/2\) | \(-z/2\) |
| \(-\) | \(M(1-x)/[2(M+1)]\) | \(M/2\) | \(-z/2\) |
| \(0\) | \(1/(M+1)\) | \(M/2+(M+1)z/2\) | \(Mz/2\) |

The projectors preserve the complete total-energy distribution when outcomes are averaged. The conditional changes have

\[
\mathbb E\Delta=0,\qquad
\mathbb E\Delta^2=Mz^2/4.
\tag{5}
\]

For \(z\ne0\), \(\Delta\) converges in distribution to \(-z/2\) as \(M\to\infty\), while its mean remains zero at every finite \(M\). Rare failures carry an \(O(M)\) compensating shift with \(O(1/M)\) probability. The family is not uniformly integrable. Exchanging the limit with the mean would give a false conservation conclusion.

This is especially relevant because the same limit removes the inconclusive probability and sends the conclusive system-state fidelity \(1-1/(2M)\) to one. Improving outcome accuracy and repeatability does not make the stronger branch-energy criterion converge uniformly over arbitrary product inputs. These are state-conditional expectation changes, not a demonstrated energy-transfer mechanism.

## 4. A constructive correlated-preparation escape

Use \(\omega>0\), the system Hamiltonian \(H_S=\omega|1\rangle\langle1|\) and a reservoir ladder \(H_R=\omega\sum_{n=0}^M n|n\rangle\langle n|\). Let \(c_n\) be real coefficients with \(\sum_{n=1}^M c_n^2=1\), and encode a **logical** qubit by the isometry

\[
V_c|0\rangle=\sum_{n=1}^M c_n|0,n\rangle,
\qquad
V_c|1\rangle=\sum_{n=1}^M c_n|1,n-1\rangle.
\tag{6}
\]

Both components in each resonant pair have total energy \(n\omega\). On their span define

\[
K=\sum_{n=1}^M\bigl(|0,n\rangle\langle1,n-1|+\text{h.c.}\bigr).
\tag{7}
\]

Then \([K,H_S+H_R]=0\), \(KV_c=V_cX\), and for every bounded Borel function \(f\),

\[
V_c^\dagger f(H_S+H_R)V_c
=\left[\sum_n c_n^2 f(n\omega)\right]I.
\tag{8}
\]

Thus all logical inputs have the same complete total-energy distribution. The projectors \(P_\pm=(K^2\pm K)/2\) give the exact logical effects \((I\pm X)/2\), no inconclusive branch on this preparation family, and exact repeatability of \(K\). Conditional branch energy distributions agree with (8).

This does not evade Theorem 1 for arbitrary physical-system inputs. Tracing out the reference gives

\[
\operatorname{Tr}_R(V_c\rho V_c^\dagger)
=\begin{pmatrix}\rho_{00}&r\rho_{01}\\r\rho_{10}&\rho_{11}\end{pmatrix},
\quad r=\sum_{n=1}^{M-1}c_nc_{n+1}<1.
\tag{9}
\]

Uniform coefficients give \(r=1-1/M\); optimizing the path quadratic form gives \(r_{\max}=\cos[\pi/(M+1)]\). The measured observable is relational \(K\), not an exact measurement of physical \(X_S\) on an unrestricted state \(\rho_S\) with an independent apparatus. In particular its probabilities depend on the encoded logical coherence, while \(\rho_S\) alone has smaller coherence.

This distinction cannot be hidden inside a universal input-preserving preparation channel. If a CPTP map \(\Xi\) obeys \(\operatorname{Tr}_A\Xi(\rho)=\rho\) for **every** system state, then \(\Xi(\rho)=\rho\otimes\sigma_A\) for a fixed \(\sigma_A\). A Stinespring isometry for such a map must take each pure input to that same pure system state tensored with a vector; preserving superpositions forces the auxiliary vector to be independent of the input. This is the familiar assignment/no-information obstruction, closely related to Pechukas's theorem. [5]

Preparation correlations and reference frames are therefore a real constructive resource, but they also restrict what the input state means. The broad preparer mechanism is established prior work, not a new resolution of the measurement problem. [3,5,6]

## 5. Autonomous pointer dynamics with interaction energy retained

The relational construction permits an explicit autonomous pointer. Give the pointer canonical position and momentum \(Q,P\), mass \(m>0\), and take the **time-independent complete Hamiltonian**

\[
H=H_S+H_R+\frac{P^2}{2m}+\kappa KP,
\qquad \kappa>0.
\tag{10}
\]

The interaction term is included. Since \(K\) commutes with \(H_S+H_R\), \([K,H]=0\). Since \(\|K\|\le1\), completing the square gives a lower bound \(H\ge-m\kappa^2/2\). The pointer starts with a normalized wavefunction whose momentum probability density is even.

Within the resonant sector, identify \(|0,n\rangle,|1,n-1\rangle\) with \(|n\rangle\otimes|0\rangle_L,|n\rangle\otimes|1\rangle_L\). The initial state is \(|c\rangle\otimes|\psi\rangle_L\otimes|\phi\rangle_P\). In the two \(K\)-sectors the Hamiltonians are

\[
H_\pm=n\omega+\frac{P^2}{2m}\pm\kappa P.
\]

Momentum reflection \(P\mapsto-P\) exchanges these two Hamiltonians. An even initial momentum distribution therefore gives the same complete total-energy distribution \(\mu\) in the two branches. Explicitly, for every bounded Borel \(f\),

\[
\mu(f)=\sum_n c_n^2\int dp\,|\phi(p)|^2
 f\left(n\omega+\frac{p^2}{2m}+\kappa p\right)
\]

is unchanged by replacing \(+\kappa p\) with \(-\kappa p\). Cross terms vanish because \(f(H)\) commutes with \(K\). Thus every encoded logical superposition has that same total-energy distribution. This check includes the interaction energy; it is not merely subsystem bookkeeping.

Under unitary dynamics the pointer packets translate in opposite directions:

\[
Q(t)=Q+t(P/m+\kappa K).
\tag{11}
\]

For a smooth momentum wavefunction supported in \([-p_0,p_0]\) with \(p_0<m\kappa\), the two asymptotic velocity supports are disjoint and have opposite signs. Hence

\[
\Pr(Q(t)>0\mid K=+1)\to1,
\qquad
\Pr(Q(t)<0\mid K=-1)\to1.
\tag{12}
\]

One justification is strong convergence of the characteristic functions of \(Q(t)/t\) to those of \(P/m+\kappa K\), using the Weyl relations. The limiting momentum-supported distribution stays a positive distance from zero, so the half-line probabilities converge. A Gaussian momentum packet instead has an asymptotic error from its momentum tails; it should not be claimed to give exact separation at fixed parameters.

Equation (12) is asymptotic record separation, not exact confinement at a finite time. This limitation is consistent with the positive-Hamiltonian analyticity obstruction of Hegerfeldt: under autonomous unitary evolution, a positive operator's expectation cannot vanish on a time interval unless it vanishes identically. [7]

## 6. The chosen stochastic law and its exact conservation criterion

Now **postulate**, rather than derive from the dilation, the normalized stochastic equation

\[
d|\Psi_t\rangle=
\left[-iHdt-\frac\gamma2(K-\langle K\rangle_t)^2dt
+\sqrt\gamma(K-\langle K\rangle_t)dW_t\right]|\Psi_t\rangle.
\tag{13}
\]

Here \(\gamma>0\) and \(W\) is a real Wiener process in the stated stochastic law. The initial states lie in the \(K^2=I\) resonant sector. The equation applies throughout the measurement; it does not call for a later projective pointer readout to generate its limiting branch. But the operator \(K\), rate \(\gamma\), and the physical reality of this particular stochastic law are new assumptions of the model.

### Theorem 2: energy-balanced branches

More generally, let \(K\) be a bounded Hermitian involution strongly commuting with a self-adjoint \(H\). For an initial pure state with nonzero weights in both eigenspaces of \(K\), let \(\mu_+\) and \(\mu_-\) be the Hamiltonian spectral distributions in its two normalized branch states. Under (13):

* The \(+\)-weight satisfies \(dp_t=4\sqrt\gamma p_t(1-p_t)dW_t\), converges almost surely to 0 or 1, and selects \(+\) with probability \(p_0\).
* The total-energy spectral distribution at time \(t\) is \(p_t\mu_++(1-p_t)\mu_-\).
* This distribution is constant along every stochastic trajectory if and only if \(\mu_+=\mu_-\), apart from the trivial initially single-branch case.

**Proof.** Commutation makes the stochastic factors scalar within each \(K\)-sector; the conditional branch state only undergoes the unitary generated by \(H\), so its energy distribution stays \(\mu_\pm\). This proves the second statement. The stochastic weight equation follows by Itô's rule. Its bounded-martingale convergence, together with finiteness of \(\int_0^\infty p_t^2(1-p_t)^2dt\), excludes an interior limiting weight. Its mean remains \(p_0\), giving the stated Born probability. Equal branch measures make every mixture identical, proving sufficiency. Necessity follows from the limiting measures: both branch limits have nonzero probability, and a common conserved initial measure must equal each of them. \(\square\)

All bounded functions of energy are covered. Unbounded moments are also conserved when they exist. This theorem concerns the quantum state's energy distribution along the specified trajectories; it does not assign a hidden exact energy to every realization.

The autonomous model (6)–(10) satisfies \(\mu_+=\mu_-\). It therefore provides exact pathwise energy-distribution conservation, Born selection of relational \(K\), and asymptotically separated pointer records **within that restricted model and preparation family**. Once a \(K\)-sector is reached, it is invariant under both the Hamiltonian and the stochastic terms. Collapse in this diffusion model is asymptotic; finite-time approximate records should not be confused with finite-time exact projection.

The same criterion extends to finitely many commuting record involutions driven by independent noises: all joint branch energy distributions must agree. Their joint weights are martingales and collapse to a joint spectral outcome with the initial joint Born probability. Independent copies of the encoded apparatus, including entangled logical inputs, satisfy the criterion because each local branch has the same energy distribution and the initial pointer/reference factors are independent. This is a compositional property of the specified nonrelativistic model, not a Lorentz-covariant collapse construction.

The averaged evolution is

\[
\dot\rho=-i[H,\rho]+\gamma(K\rho K-\rho),
\]

which is CPTP. When an apparatus acts on a local tensor factor, the nonselective operation cannot change the remote reduced state. The independent-apparatus generators compose in the usual tensor-product way. This establishes operational no-signalling in that setting; it does not derive relativistic locality for a fundamental noise field.

## 7. Why autonomy and conserved energy still do not select (13)

For the same \(H,K,\gamma\), the random-unitary equation

\[
d|\Psi_t\rangle=
[-iHdt-\gamma dt/2-i\sqrt\gamma KdW_t]|\Psi_t\rangle
\tag{14}
\]

has exactly the same averaged master equation. It preserves energy distributions along every trajectory because \([K,H]=0\), but its branch weights remain constant. It produces no stochastic selection of a record. In the energy-balanced model both (13) and (14) satisfy the same tested conservation requirements.

A finite collision makes the ambiguity concrete. Couple a qubit-like record involution to an auxiliary two-level system initially in \(|0\rangle\), with

\[
U_\theta=e^{-i\theta K\otimes Y}.
\]

Reading the auxiliary in its computational basis gives Kraus operators
\(\cos\theta I,\sin\theta K\): random unitary kicks with state-independent probabilities. Reading it in the \(X\)-basis gives

\[
M_\pm=(\cos\theta I\pm\sin\theta K)/\sqrt2,
\]

which are informative measurements, weak for small \(\theta\). Both give the same unread channel. A dilation alone is an entangled state, not either selected reading. The algebra does not license treating the auxiliary readout as a solved physical outcome mechanism. If its free Hamiltonian is degenerate and \([K,H_S]=0\), the collision unitary also preserves the corresponding bare energy. That observation does not replace the full interaction-energy check made for (10).

The problem persists in a thermodynamic limit. For example, \(\alpha|0\rangle|0\rangle^{\otimes N}+\beta|1\rangle|1\rangle^{\otimes N}\) and its incoherent mixture agree on any observable that leaves at least one orthogonal record factor unobserved. Their limiting local state has Born-weighted sectors. This fact does not specify which sector is actual in a single run without additional interpretive or dynamical rules. The unitary objectification obstruction is established prior literature, not a new theorem here. [8]

## 8. What would be required for a full claim

The construction demonstrates consistency of several requirements that can otherwise be conflated. It does not derive a universal physical selection of \(K\) and \(\gamma\), show that the noise in (13) exists, establish experimental viability across apparatus types, or provide a relativistic completion. It does not measure arbitrary noncommuting observables on all physical product inputs with exact branch-energy preservation. Its infinite-resource limit cannot be asserted to yield a normalized finite-energy reference state. Ordinary finite normalizable apparatuses only approximate the ideal system-only description.

Therefore this package is a **conditional apparatus construction plus exact obstructions and diagnostics**, not a PC-308 solution. The most useful next theoretical task is to determine whether a physically justified universal dynamics singles out an admissible record observable and the selecting unraveling. The current algebra cannot do that, and adding (13) by fiat would not be a new resolution beyond existing collapse approaches.

## Verification and novelty

`verify_energy_outcomes.py` passes exact SymPy checks for (3)–(4), the product-battery energy table, the correlated encoding, moments through degree four, and total pointer-plus-interaction energy moments through degree six in a finite symmetric momentum quadrature. The finite quadrature checks the parity identity, not canonical position dynamics; equation (12) is supported by the analytic argument. It also verifies the collision-channel identity and the three-site covariance-source decomposition in the appendix. Actual outputs are in `energy_outcome_results.json` and `energy_outcome_stdout.txt`.

The precise four-state constants, rare-event energy bookkeeping, and energy-balanced-branch formulation are candidate syntheses whose novelty is unestablished. They are not represented as the first discovery of conservation restrictions, relational measurement, autonomous premeasurement, stochastic reduction, or reference-frame preparation. The supporting primary literature accounts for those structures.

## Primary sources actually opened

1. M. Hamed Mohammady and Alessandro Romito, *Conditional work statistics of quantum measurements*, Quantum 3, 175 (2019): <https://quantum-journal.org/papers/q-2019-08-19-175/>. Full PDF downloaded; conditional-energy definitions and measurement-model sections read.
2. Sean M. Carroll and Jackie Lodman, *Energy Non-Conservation in Quantum Mechanics*, arXiv:2101.11052: <https://arxiv.org/abs/2101.11052>. Full PDF downloaded; introductory definition, apparatus discussion and explicit-model motivation read. Its interpretation is not adopted as an unqualified empirical claim.
3. Daniel Collins and Sandu Popescu, *Conservation Laws For Every Quantum Measurement Outcome*, Quantum 9, 1815 (2025): <https://quantum-journal.org/papers/q-2025-07-29-1815/>. Full paper was obtained in round 001 and reread here for preparer correlations and scope.
4. E. Okon, D. Sudarsky and M. Wiedemann, *Conservation in Every Quantum Measurement Outcome?*, arXiv:2610.29804 (21 October 2026): <https://arxiv.org/pdf/2610.29804>. The web abstract failed, but the primary PDF downloaded successfully. Introduction and conservation/interaction-energy discussion read. A critique, not an independently established resolution.
5. César A. Rodríguez-Rosario, Kavan Modi and Alán Aspuru-Guzik, *Linear Assignment Maps for Correlated System-Environment States*, arXiv:0910.5568: <https://arxiv.org/pdf/0910.5568>. Full primary PDF downloaded and its assignment theorem/proof section read; the result is established prior work.
6. Miguel Navascués and Sandu Popescu, *How energy conservation limits our measurements*, Phys. Rev. Lett. 112, 140502 (2014): <https://arxiv.org/abs/1211.2101>. Full paper and finite-battery formulas read in round 001. The path-spectrum optimization is known.
7. Gerhard C. Hegerfeldt, *Causality, particle localization and positivity of the energy*, arXiv:quant-ph/9806036: <https://arxiv.org/pdf/quant-ph/9806036>. Full PDF downloaded; its positive-operator theorem and proof read.
8. Angelo Bassi and GianCarlo Ghirardi, *A General Argument Against the Universal Validity of the Superposition Principle*, arXiv:quant-ph/0009020: <https://arxiv.org/abs/quant-ph/0009020>. Primary abstract opened and full PDF downloaded. Used only for the established unitary-objectification context, not as a claimed exclusion of all interpretations.
9. Nicolò Piccione et al., *Fundamental mechanisms of energy exchanges in autonomous measurements based on dispersive qubit-light interaction*, Phys. Rev. A 109, 063707 (2024): <https://arxiv.org/abs/2311.11870>. Primary abstract and HTML opened, PDF downloaded. Prior autonomous system–meter energy-exchange work; no claim that our model is the first autonomous measurement construction.
