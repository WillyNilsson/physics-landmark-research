# Independent audit of the PC-308 measurement branch

Reviewer: separate ChatGPT / GPT-6 Astra Pro agent, 11 December 2026.

## Verdict

**The covariance-to-theta optimization, exact five-cycle certificate, and finite-reservoir instrument formulas pass the targeted audit.** I found no missing factor of two, wrong graph complement, false positivity claim in the certificates, or hidden arbitrary-input failure of the uniform-battery output formula. The result remains a restricted dephasing optimization and a reproduction of known finite-battery measurements. It is not a solution of PC-308.

One genuine quantifier qualification was identified in the attainability wording of the bounded-support bound. The author was notified and reports that it will be corrected. The inequality is valid; attaining it under an additional graph zero-pattern requires a compatible support. No reviewer changes were made to the derivation or verification files.

## 1. General theorem and normalization

For opposite computational-basis records, each Z eigenvalue difference equals 2. Thus D_C(B)=-2*(1^T C 1)*B. The diagonal part of H commutes with all noise operators. The transverse part yields D_C^*(H)=2 sum_i h_i C_ii X_i. All X_i commute and their joint eigenvalues can be chosen independently, so the operator norm is exactly 2 sum_i |h_i| C_ii. The sign of individual h_i therefore enters only through absolute values in the disturbance cost. This confirms both numerical factors and the worst-state interpretation.

The weighted congruence A=W^(1/2) C W^(1/2)/Tr(WC) preserves positivity and the zero pattern, has trace one, and has the stated inverse construction. Its objective becomes (W^(-1/2)1)^T A (W^(-1/2)1), exactly the expressly defined weighted theta program on the complement of the allowed-covariance graph. No reliance on a possibly different convention for weighted theta is needed.

The denominator is positive because h_i is nonzero for every site and C is nonzero positive semidefinite. If a transverse field vanishes, a dephasing channel at that site can have zero energy cost, so the report is right not to extend the finite ratio theorem to that case.

The bound concerns a noise-only eigenoperator coefficient. The transverse Hamiltonian generally mixes that coherence with other matrix entries. The report explicitly prevents interpreting Gamma^-1 as the complete dynamical lifetime or an outcome-selection time. The disturbance is a supremum of absolute energy-change rates, not a uniform heating rate in every state.

### Bounded-support qualification

The weighted Cauchy-Schwarz bound for channels supported on at most k sites is correct. Its stated equality construction, a single equal-coefficient channel on k sites for equal fields, is attainable without additional zero-pattern restrictions, or if those sites form an allowed clique in G. It is not guaranteed for arbitrary G. For example, an empty graph permits only diagonal covariance, whose optimum is 1 even if the allowed maximum channel support is k=2. This was reported to the author; adding the support-compatibility condition repairs the claim.

The Lindblad wording should also say that D_C **generates a CPTP semigroup**. The generator itself has trace-zero output and is not literally a trace-preserving quantum channel. This is a terminology correction rather than a failure of the Lindblad construction.

## 2. Independent five-cycle certificate

Instead of reproducing the supplied annihilating-polynomial calculation, I used the Fourier eigenmodes of the cycle. The adjacency eigenvalues are 2 cos(2*pi*j/5); the complement adjacency eigenvalues are 2 cos(4*pi*j/5). Substitution into the primal and dual matrices gives:

| Fourier mode | Primal eigenvalue | Dual eigenvalue |
|---:|---|---|
| 0 | sqrt(5)/5 | 0 |
| 1 | (5-sqrt(5))/10 | 0 |
| 2 | 0 | 5*(sqrt(5)-1)/2 |
| 3 | 0 | 5*(sqrt(5)-1)/2 |
| 4 | (5-sqrt(5))/10 | 0 |

Every eigenvalue is nonnegative, all paired eigenvalue products vanish, and the primal has trace one. Since the uniform vector is mode zero, its objective is sqrt(5). The dual trace inequality supplies the matching upper bound. This is a complete exact optimality certificate, independently verified from a different representation.

The code's arbitrary-diagonal-interaction and signed-field checks are correctly described as feasible weighted examples. They do not purport to certify the weighted optima. The improvement over two-site independent factors is consistent with the distinction between covariance sparsity and a physical factorization into independently supported noise channels.

The optimization is selective: it enhances the specified opposite-record coherence coefficient. It must not be described as an improvement of the worst dephasing rate across every pair of computational records. The author is independently stress-testing that stronger objective; those additional results were not part of this audit.

## 3. Arbitrary-input finite-battery check

The joint operator K exchanges the equal-total-energy pairs |+,n> and |-,n+1>. Its two unmatched states are |-,0> and |+,M>. This verifies [K,H_S+H_B]=0 without matrix multiplication. The projectors in the report are therefore spectral projectors, are complete, and commute with every function of total energy.

The supplied script explicitly tests the conclusive output using a pointer eigenstate input. To test the stronger statement in the prose, I separately used a generic symbolic qubit density matrix

\[
 \rho=\begin{pmatrix}p&x+iy\\x-iy&1-p\end{pmatrix}
\]

and uniform coherent batteries for M=1,2,3. I assembled each projector directly in the energy doublets rather than calling the supplied reservoir function. Both conclusive reduced outputs agree exactly with

\[
 \mathcal I_\pm(\rho)=
 \frac{M}{M+1}\left(\frac12\pm x\right)
 \frac12\left[I\pm\frac{M-1}{M}Z_S\right].
\]

Thus the claimed normalized conditional output is independent of the input whenever that outcome has nonzero probability. The conclusive probabilities have the stated Born ratio; their total probability is M/(M+1). The repeated-measurement defect is real: fidelity to the intended eigenstate is only 1-1/(2M).

The same symbolic calculation gives the abort branch

\[
 \mathcal I_0(\rho)=\frac1{M+1}
 \begin{pmatrix}p&0\\0&1-p\end{pmatrix}.
\]

It therefore destroys the input coherence in the energy basis, which carries the intended pointer's expectation value. Retrying after abort cannot restore the original pointer statistics by merely pretending the first event did not occur.

For arbitrary real unequal battery amplitudes c0,c1,c2, I also independently checked that random assignment of the abort outcome gives a plus effect whose diagonal is (c0^2+c1^2+c2^2)/2 and whose off-diagonal is (c0*c1+c1*c2)/2. This confirms the general expression E_+=(I+r Z_S)/2 after normalization. The path-adjacency Rayleigh quotient has maximum cos(pi/(M+2)), with the stated normalized sine eigenvector; there is no dimension/index error.

## 4. Energy, locality, and outcome interpretation

Commutation of every projector with H_total proves preservation of the full energy distribution by the nonselective instrument, and hence conservation of every total-energy moment in the ensemble. It does not generally preserve a conditional energy expectation for every outcome. A simple example is M=1 with the system initially in |+> and a uniform battery. Initial mean total energy is 1; each conclusive outcome has total energy 1/2, while the abort branch has total energy 3/2. Their weighted mean remains 1. The report correctly limits its claim.

The nonsignaling identity follows from a local trace-preserving nonselective instrument on system plus battery. It does not prove a relativistic collapse law. Likewise, a sparse covariance matrix is not a proof of independently generated local noise. The report now distinguishes these restrictions explicitly.

The two unravelings given for a qubit have the same averaged dephasing generator. The random-phase trajectories preserve branch weights, whereas the real-noise trajectories have dp=4 sqrt(gamma) p(1-p) dW. For gamma>0, the bounded-martingale and quadratic-variation argument establishes the stated binary limit and Born probabilities for that chosen stochastic law. It does not establish that this law is physically selected. The report's outcome caveat is therefore substantive and correct.

## 5. Novelty and audit scope

The report expressly attributes the graph invariant and pentagon optimum to established work and the finite-battery sine state to the relevant known construction. The spin-energy mapping may be a useful application, but a bounded search cannot establish priority; the wording appropriately retains that uncertainty. No physical landmark completion follows from the application.

This review covers algebra, normalization, exact optimality, arbitrary-input reservoir behavior, and the stated interpretation. It is not a new exhaustive literature search, independent experimental validation, formal Lean verification, or an official Physics Commons decision. Only this review file was added by the reviewer.
