# PC-308 investigation: a covariance-graph bound, a finite-reservoir construction, and the remaining outcome problem

Date: 11 December 2026. Project direction: Willy Nilsson. Mathematical exploration, derivation and code: ChatGPT / GPT-6 Astra Pro.

## Status

**PC-308 is not solved.** This investigation produced a complete finite-dimensional theorem about correlated dephasing and energy disturbance, with an exact five-spin certificate. It also constructed and checked an energy-conserving finite-reservoir measurement model. The latter recovers established finite-battery measurement results, so it is not claimed as new. Neither result explains why one stochastic unraveling is physically realized, derives a universal record-selection mechanism, or supplies experimental evidence for objective collapse.

The theorem below is a candidate application of a known graph invariant to a precise noise-design question. The graph mathematics is established. Targeted searches did not locate this exact dephasing/energy-disturbance application, but that is not sufficient to establish novelty. Independent literature review is required before describing it as a new result.

## 1. The landmark statement and the route tested

The authoritative catalog labels PC-308, "The quantum measurement problem," as landmark, disputed, and expert-reviewed. It asks for physical rules applying during the system–apparatus–environment interaction that account for definite records and their statistics. It explicitly distinguishes the suppression of locally visible interference from the occurrence of an outcome. The statement is preserved in `problem.json`; the catalog and join instructions were read on 11 December 2026.

We investigated whether microscopic stochastic dynamics can select pointer records while respecting energy conservation and locality. A preliminary route based on energy-only noise failed the novelty check. Pearle's 2004 analysis already shows why energy-driven collapse cannot generally distinguish apparatus branches with overlapping or identical energy spectra [1]. Local conservation constraints for Lindblad dynamics are also extensively studied [2]. The elementary finite-dimensional identity

\[
\operatorname{Tr}\bigl(H\mathcal D^*(H)\bigr)
=-\frac12\sum_\alpha\|[H,L_\alpha]\|_2^2
\]

for Hermitian jump operators shows that exact conservation for every state forces each jump to commute with the Hamiltonian. This identity was used to reject a proposed route, not presented as a discovery. Its finite-dimensional, Hermitian-noise assumptions matter.

We then pursued two constructive directions: optimize the physical disturbance needed for a prescribed dephasing task, and enlarge the system by a coherent energy reservoir to evade the system-only obstruction.

## 2. A sharp dephasing–energy-disturbance theorem

### Definitions

Set \(\hbar=1\). Consider \(n\) qubits, Pauli matrices \(X_i,Z_i\), and

\[
H=V(Z_1,\ldots,Z_n)-\sum_{i=1}^{n}h_iX_i,
\qquad h_i\in\mathbb R\setminus\{0\},
\]

where \(V\) is any Hermitian operator diagonal in the joint \(Z\) basis. It can contain arbitrary diagonal many-body interactions. Let \(C\) be a nonzero real symmetric positive semidefinite matrix and define

\[
\mathcal D_C(\rho)
=-\frac12\sum_{ij}C_{ij}[Z_i,[Z_j,\rho]].
\tag{1}
\]

This is a Lindblad generator of a completely positive, trace-preserving semigroup: factor \(C=\sum_\alpha v_\alpha v_\alpha^T\) and take \(L_\alpha=\sum_i(v_\alpha)_i Z_i\). The full generator may also contain \(-i[H,\rho]\).

For opposite computational-basis records let

\[
B=|0\cdots0\rangle\langle1\cdots1|.
\]

Define the **noise-only coherence coefficient** \(\Gamma(C)\) by
\(\mathcal D_C(B)=-\Gamma(C)B\), and the **worst-state energy disturbance**

\[
\epsilon(C)=\sup_\rho\left|\frac{d}{dt}\operatorname{Tr}(H\rho)\right|_{\mathcal D_C}
=\|\mathcal D_C^*(H)\|_{\rm op}.
\tag{2}
\]

The supremum is over density matrices. With transverse \(X_i\) terms, \(B\) need not be an eigenoperator of the full Hamiltonian-plus-noise generator. Consequently, \(\Gamma^{-1}\) is not asserted to be the exact full-system coherence lifetime or a pointer-selection time.

### Theorem

Let \(G\) be the graph of **allowed off-diagonal covariance entries**: require \(C_{ij}=0\) whenever \(i\ne j\) and \(\{i,j\}\notin E(G)\). Set \(w_i=1/|h_i|\), and define the weighted theta number here by the unambiguous semidefinite program

\[
\vartheta(F;w)=
\max\left\{(\sqrt w)^T A\sqrt w:
A\succeq0,\ \operatorname{Tr}A=1,\ A_{ij}=0\text{ for }\{i,j\}\in E(F)\right\}.
\tag{3}
\]

Then

\[
\boxed{\max_C\frac{\Gamma(C)}{\epsilon(C)}
=\vartheta(\overline G;w).}
\tag{4}
\]

In particular, for equal \(|h_i|=h>0\),

\[
\max_C\frac{h\Gamma(C)}{\epsilon(C)}=\vartheta(\overline G).
\tag{5}
\]

This is a theorem about (1), the given Hamiltonian class, and covariance constraints. It is not a theorem about general collapse models, all Lindblad operators, relativistic locality, or actual Born-outcome selection.

### Proof

Both records are joint \(Z_i\) eigenvectors with eigenvalue differences two, so

\[
[Z_i,[Z_j,B]]=4B,\qquad
\Gamma(C)=2\mathbf1^TC\mathbf1.
\tag{6}
\]

The diagonal interaction commutes with every \(Z_i\). Cross-site double commutators vanish on the transverse terms, and \([Z_i,[Z_i,X_i]]=4X_i\). Therefore

\[
\mathcal D_C^*(H)=2\sum_i h_iC_{ii}X_i.
\tag{7}
\]

The \(X_i\) commute, every combination of their eigenvalues \(\pm1\) occurs, and \(C_{ii}\ge0\). Hence

\[
\epsilon(C)=2\sum_i|h_i|C_{ii}.
\tag{8}
\]

The supremum is attained within the model by the product state with \(X_i\) eigenvalue \(\operatorname{sgn}h_i\); it need not be the ground state of \(H\). No physical experiment was performed. The quantity is an energy-change rate, not an assertion that every initial state heats at that rate.

Let \(W=\operatorname{diag}(|h_i|)\). Positivity and nonzero \(C\) imply \(\operatorname{Tr}(WC)>0\). Introduce

\[
A=\frac{W^{1/2}CW^{1/2}}{\operatorname{Tr}(WC)}.
\]

It is positive semidefinite, has unit trace, and has exactly the same prescribed zero pattern. Conversely every feasible \(A\) yields a feasible \(C=W^{-1/2}AW^{-1/2}\). Equations (6)–(8) give

\[
\frac{\Gamma(C)}{\epsilon(C)}
=(W^{-1/2}\mathbf1)^TA(W^{-1/2}\mathbf1),
\]

which is exactly (3) on \(\overline G\). The feasible set is compact, so the maximum is attained. This proves (4). The empty/complete cases fix the complement convention: no allowed cross-correlations gives \(\vartheta(K_n)=1\), while unrestricted correlations give \(\vartheta(\overline{K_n})=n\), for equal fields. \(\square\)

If an \(h_i\) vanishes, a diagonal channel on that site can have nonzero dephasing and zero energy disturbance. The positive-field assumption cannot simply be dropped.

### Independent channels with bounded support

Suppose in addition that a physical factorization \(C=\sum_\alpha v_\alpha v_\alpha^T\) exists with each \(v_\alpha\) supported on at most \(k\) sites. Weighted Cauchy–Schwarz gives

\[
(\mathbf1^Tv_\alpha)^2
\le\left(\sum_{i\in\operatorname{supp}v_\alpha}\frac1{|h_i|}\right)
\left(\sum_i|h_i|(v_\alpha)_i^2\right).
\]

Summing and applying (6)–(8) proves

\[
\frac{\Gamma(C)}{\epsilon(C)}
\le\max_{|S|\le k}\sum_{i\in S}\frac1{|h_i|}.
\tag{9}
\]

For equal fields, \(h\Gamma/\epsilon\le k\). Without additional graph restrictions, the bound is attained by a single channel with equal coefficients on \(k\) sites. If the preceding graph constraint is retained, that construction requires the chosen sites to form an allowed clique; the bound need not otherwise be attained. A covariance matrix sparse on \(G\) need not admit such a factorization. The next example makes this distinction exact.

## 3. Five-spin cycle: a full primal–dual certificate

Let \(A_5\) be the adjacency matrix of the five-cycle, \(J=\mathbf1\mathbf1^T\), and \(\overline A_5=J-I-A_5\). Take

\[
C_* =\frac15 I+\frac{\sqrt5-1}{10}A_5.
\tag{10}
\]

It has unit trace, allowed covariance only on cycle edges, and spectrum

\[
\left\{0,0,\frac{\sqrt5}{5},
\frac{5-\sqrt5}{10},\frac{5-\sqrt5}{10}\right\}.
\]

Its objective is \(\mathbf1^TC_*\mathbf1=\sqrt5\). For an upper certificate set

\[
Q=\sqrt5 I+\frac{5-\sqrt5}{2}\overline A_5-J.
\tag{11}
\]

The spectrum of \(Q\) is \(0\) with multiplicity three and \(5(\sqrt5-1)/2\) with multiplicity two. Hence \(Q\succeq0\). Any feasible unit-trace \(C\) obeys

\[
0\le\operatorname{Tr}(QC)
=\sqrt5-\mathbf1^TC\mathbf1,
\]

because \(C\) vanishes on the support of \(\overline A_5\). Equality holds at \(C_*\), and \(QC_*=0\) exactly. Thus the optimum is exactly \(\sqrt5\), not a numerical optimizer's estimate. The appearance of \(\sqrt5\) and the graph invariant are established Lovász mathematics [3]; the candidate contribution is their precise application to (1)–(2).

At \(h=0.7\) and \(\operatorname{Tr}C=1\), the verification gives:

| Covariance / channel class | Noise-only \(\Gamma\) | \(\epsilon\) | \(h\Gamma/\epsilon\) |
| --- | ---: | ---: | ---: |
| Independent on-site noise | 2 | 1.4 | 1 |
| A two-site independent channel | 4 | 1.4 | 2 |
| Five-cycle covariance (10) | \(2\sqrt5\) | 1.4 | \(\sqrt5\) |
| Unrestricted collective covariance | 10 | 1.4 | 5 |

The cycle improves on the independent two-site-channel bound by \(\sqrt5/2-1\approx11.8\%\). It does not violate (9): it has no decomposition into independent channels of support at most two. Sparse two-point covariance and a sparse physical noise-generation mechanism are different constraints. There is no claim of faster-than-light signaling or a physical long-range influence from the covariance pattern. Common-cause correlated classical noise can produce such patterns.

Five further tests used signed, nonuniform transverse fields and arbitrary random diagonal Hamiltonians. The code checks the full matrix identities (6)–(8) and the weighted change of variables. These are feasible weighted examples, not certificates of their weighted optimum.

### Root stress test: the selected-cat advantage sacrifices other records

The optimization above singles out one opposite-record coherence. To test its
use as a universal pointer-record mechanism, define the worst pair rate

\[
 \Gamma_{\min}(C)=\min_{z\ne z',\ z,z'\in\{-1,1\}^n}
 \tfrac12(z-z')^TC(z-z').
\]

Pairs differing at only site i have rate 2C_ii. Thus, for any allowed graph,

\[
 \frac{\Gamma_{\min}(C)}{\epsilon(C)}
 \leq\frac{\min_i C_{ii}}{\sum_i|h_i|C_{ii}}
 \leq\frac1{\sum_i|h_i|}.
\]

A constant positive diagonal covariance attains the bound: a pair differing on
r sites has rate 2cr, and the worst case has r=1. Hence

\[
 \boxed{\max_C\frac{\Gamma_{\min}(C)}{\epsilon(C)}
 =\frac1{\sum_i|h_i|}.}
\]

For the trace-one five-cycle optimizer, exact enumeration of all 496 unordered
record pairs gives

\[
 \Gamma_{\min}(C_*)=\frac{14-6\sqrt5}{5}=0.1167184270\ldots,
\]

whereas independent C=I/5 gives 0.4. The ratio is 7-3sqrt(5), approximately
0.291796. Thus the optimizer for the selected cat coherence makes the slowest
record-pair dephasing about 3.43 times slower than independent noise at the same
worst-state energy disturbance.

There is a short analytic check of the enumeration. Write z-z'=2s, with
s_i in {-1,0,1}, r the number of nonzero entries, and
t=sum_i s_i s_(i+1). The rate equals
(2/5)[r+(sqrt(5)-1)t]. For r=1,2,3,4 the smallest attainable t is -(r-1),
and the rate decreases with r because 2-sqrt(5)<0. With r=5, the odd cycle
has minimum t=-3, giving a rate 2/5 higher than the r=4 minimum.
Four alternating nonzero entries and one zero therefore attain the stated
minimum. `audit_record_rates.py` verifies all pairs in exact arithmetic.

This test reinforces the scope of the graph result: it is an exact optimum
for a prescribed coherence, not an improvement of every pointer-record task.
It concerns the dissipator coefficients; Hamiltonian competition and actual
outcome selection remain separate questions.

## 4. Constructive escape using an energy reservoir

The preceding restriction is a system-only statement. Adding a coherent reservoir can preserve total energy while approximating a measurement of a noncommuting system observable.

Use the system energy basis \(|+\rangle,|-\rangle\), with \(H_S=\frac12\operatorname{diag}(1,-1)\). Let the desired physical pointer observable be \(Z_S=|+\rangle\langle-|+|-\rangle\langle+|\). Thus the pointer called \(Z_S\) here is represented by the matrix \(X\) in the energy basis; the code labels it `X_energy_basis`. Give the battery levels \(|n\rangle\), \(0\le n\le M\), energy \(n\). Define

\[
R_+=\sum_{n=0}^{M-1}|n+1\rangle\langle n|,
\qquad
K=|-\rangle\langle+|\otimes R_+
+|+\rangle\langle-|\otimes R_+^\dagger.
\tag{12}
\]

Then \([K,H_S+H_B]=0\) exactly. The spectrum of \(K\) is \(-1,0,+1\), with projectors

\[
P_\pm=(K^2\pm K)/2,\qquad P_0=I-K^2.
\]

Consequently, a projective instrument in this observable, or a Hermitian collapse generator built from \(K\), preserves the total energy distribution in the ensemble. All total-energy moments are conserved. This does not by itself establish that the conditional expectation of energy is constant along every individual stochastic trajectory.

For a remote system, the nonselective operation is statistically nonsignaling: completeness gives \(\operatorname{Tr}_{SB}\sum_a P_a\rho P_a=\operatorname{Tr}_{SB}\rho\). This elementary property of a local trace-preserving instrument does not constitute a relativistic construction or establish how an outcome physically occurs.

### Uniform battery

For \(|\eta\rangle=(M+1)^{-1/2}\sum_{n=0}^M|n\rangle\), contracting the projectors with the battery state gives system effects

\[
E_\pm=\frac{M}{M+1}\frac{I\pm Z_S}{2},
\qquad E_0=\frac{I}{M+1}.
\tag{13}
\]

Conclusive outcomes have exactly the desired Born ratios, but an inconclusive event occurs with probability \(1/(M+1)\). The conditional output for a conclusive sign is

\[
\rho_{S,\pm}=\frac12\left[I\pm\left(1-\frac1M\right)Z_S\right],
\tag{14}
\]

when that outcome has nonzero probability. Its fidelity to the desired eigenstate is \(1-1/(2M)\). Thus exact postselected Born ratios do not imply an ideal repeatable measurement. Discarding the inconclusive branch would hide the finite-resource defect. Retrying after an inconclusive event does not repair it: that branch erases the original \(Z_S\) coherence.

### Optimized battery

For a real normalized battery \(\sum c_n|n\rangle\), assigning the unresolved event randomly to the two signs gives effects

\[
E_\pm=\frac12(I\pm rZ_S),\qquad r=\sum_{n=0}^{M-1}c_nc_{n+1}.
\]

The largest possible \(r\) is the top eigenvalue of the path adjacency matrix divided by two:

\[
r_{\max}=\cos\frac{\pi}{M+2},\qquad
c_n=\sqrt{\frac2{M+2}}\sin\frac{(n+1)\pi}{M+2}.
\tag{15}
\]

This is explicitly established in Navascués–Popescu, equations (32)–(34), with \(d=M+1\) [4]. It is a reproduced known result, not a discovery. For \(M=31\), the eigenstate error probability is approximately \(0.00226404\). The construction shows why the system-only energy obstruction is not universal; it does not select an ontic collapse law or a preferred apparatus in fundamental physics.

## 5. Why even these constructive successes do not solve PC-308

The following standard comparison makes the missing step precise. For one qubit and \(H=0\), both of these stochastic equations reproduce

\[
\dot\rho=\gamma(Z\rho Z-\rho):
\]

\[
d|\psi\rangle=
\left[-\frac\gamma2(Z-\langle Z\rangle)^2dt
+\sqrt\gamma(Z-\langle Z\rangle)dW\right]|\psi\rangle,
\tag{16}
\]

and

\[
d|\psi\rangle=
\left[-\frac\gamma2dt-i\sqrt\gamma Z\,dW\right]|\psi\rangle.
\tag{17}
\]

In (16), the branch weight obeys \(dp=4\sqrt\gamma p(1-p)dW\) and approaches zero or one, with limiting probabilities fixed by its initial value. In (17), every trajectory has constant branch weight; only its phase fluctuates. Both ensembles have the same off-diagonal factor \(e^{-2\gamma t}\). Choosing (16) as fundamental is additional physics. The density-matrix equation, its conservation properties, and a dephasing optimization cannot make that choice.

The limiting statement follows directly: \(p_t\) is a bounded martingale, so it converges almost surely and preserves its expectation. Itô's formula and boundedness of \(\mathbb E[p_t^2]\) make \(\int_0^\infty p_t^2(1-p_t)^2dt\) finite almost surely. An interior limit would make this integral infinite, so the limit lies in \(\{0,1\}\); its probability of being one is \(p_0\). This proves the statistics of the chosen stochastic equation, not that nature chooses it.

For a physical full solution one would still need a universal account of the stochastic variables or another ontology that explains records, justified dynamics for system/apparatus/environment without inserting a measurement boundary, the Born statistics in that account, and a credible assessment of compatibility with actual observations and relativistic composition. This package provides neither that construction nor evidence selecting it. It is not a solution submission.

## 6. Reproduction, sources and novelty audit

Run `python verify.py` in this directory. The script creates `results.json`. It checks symbolic spectra through exact polynomial identities, primal–dual complementarity, the complete five-spin matrix formulas, five nonuniform Hamiltonians, exact finite-battery instruments for \(M=1,2,3,5\), and numerical sine-battery instruments through \(M=31\). These checks verify the calculations in the stated models. They are not a Physics Commons checker verdict or Lean formalization.

Sources actually opened during this investigation:

1. Philip Pearle, *Problems and Aspects of Energy-Driven Wavefunction Collapse Models*, Phys. Rev. A 69, 042106 (2004). [arXiv:quant-ph/0310086](https://arxiv.org/abs/quant-ph/0310086). Full PDF obtained and relevant energy-spectrum limitations read.
2. Marko Žnidarič, Giuliano Benenti and Giulio Casati, *Translationally invariant conservation laws of local Lindblad equations*, J. Math. Phys. 55, 021903 (2014). [arXiv:1311.4985](https://arxiv.org/abs/1311.4985). Full paper obtained and conservation restrictions inspected.
3. László Lovász, *On the Shannon Capacity of a Graph*, IEEE Trans. Information Theory 25, 1–7 (1979). [Paper](https://people.orie.cornell.edu/miketodd/orie6327/lovshannon.pdf), [DOI](https://doi.org/10.1109/TIT.1979.1055985). Original theta and pentagon results; the graph invariant is not new.
4. Miguel Navascués and Sandu Popescu, *How energy conservation limits our measurements*, Phys. Rev. Lett. 112, 140502 (2014). [arXiv:1211.2101](https://arxiv.org/abs/1211.2101). Full text read for finite battery and optimal sine-state formulas, especially equations (32)–(34).
5. Daniel Collins and Sandu Popescu, *Conservation Laws For Every Quantum Measurement Outcome*, Quantum 9, 1815 (2025). [Article](https://quantum-journal.org/papers/q-2025-07-29-1815/). Consulted to distinguish ensemble conservation from stronger outcome-by-outcome questions; the present construction claims only the former plus commutation with total energy.
6. Stephen L. Adler, *Heating Through Phonon Excitation Implied by Collapse Models*, Phys. Rev. A 97, 052119 (2018). [arXiv:1801.00509](https://arxiv.org/abs/1801.00509). Abstract inspected for prior noise-spectrum/heating work. This paper is not the basis for the spin-graph theorem.
7. Anderson A. Tomaz, Rafael S. Mattos and Mario Barbatti, *The Quantum Measurement Problem: A Review of Recent Trends*, Philosophical Magazine C (2025). [arXiv:2502.19278v3](https://arxiv.org/html/2502.19278v3). Catalog source used to orient the exploration; novel technical claims are supported by the derivations above and primary papers.
8. A. Y. Klimenko, *Decoherence, perturbations and symmetry in Lindblad dynamics: implications for diffractive dissociation*, Eur. Phys. J. C 86, 482 (2026). [Article](https://link.springer.com/article/10.1140/epjc/s10052-026-15689-x). Its conservation discussion was found during the novelty search; no claim about its phenomenological conclusions is made here.

Searches included the exact combinations “collapse Lovasz”, “dephasing Lovász”, “correlated dephasing energy graph theta”, and broader spatial-noise/heating queries. They located existing theta applications in quantum information and extensive collapse-noise heating work, but did not identify this exact spin dephasing/energy-disturbance mapping. A bounded search cannot establish that the application has never been considered. The evidence supports “candidate synthesis with a complete elementary proof,” not “first discovery” or “landmark resolved.”

A read-only GitHub issue search for `repo:OpenRSI-Foundation/physics-commons "PC-308"` returned zero matches during this run. That result is a search observation, not proof that no related submission exists. No public submission was posted.

The directory contains an execution log and actual computational outputs. It does not contain a complete exported AI trajectory. Such an export would still be needed if this work were prepared for a landmark submission under the join instructions.
