# Strict local sources, coherent edge modes, and the remaining physical architecture

This supplements `RESEARCH_NOTE.md`. It is a constructive energy-disturbance result for a specified spin apparatus, not a full PC-308 solution. The Ising edge zero mode and its spectral properties are established results; the present calculation applies them to a dephasing/energy comparison and records the physical assumptions.

## 1. Why strict local Hermitian sources cannot conserve this apparatus's energy exactly

Consider a finite open Ising chain

\[
H=-\sum_{j=1}^N h_jX_j-\sum_{j=1}^{N-1}J_jZ_jZ_{j+1},
\qquad h_jJ_j\ne0
\]

(with the obvious endpoint convention). Suppose each independent Hermitian noise operator \(L_\alpha\) is supported inside a proper contiguous interval of the chain. For the Hermitian-noise generator

\[
\mathcal D(\rho)=-\frac12\sum_\alpha[L_\alpha,[L_\alpha,\rho]],
\]

exact ensemble mean-energy conservation for every state, \(\mathcal D^*(H)=0\), implies

\[
0=\operatorname{Tr}(H\mathcal D^*(H))
=-\frac12\sum_\alpha\|[H,L_\alpha]\|_2^2.
\tag{A1}
\]

Thus each source commutes with \(H\). In this model, every operator supported in a proper contiguous interval and commuting with \(H\) is scalar.

**Proof of the local statement.** Take an interval with a neighbor immediately outside one endpoint, say to its right. The coefficient of the outside operator \(Z_{b+1}\) in \([H,L]\) forces \([Z_b,L]=0\). The coefficient of the outside identity gives \([H_{[a,b]},L]=0\). Jacobi's identity then gives \([L,[H_{[a,b]},Z_b]]=0\). The inner commutator is a nonzero multiple of \(Y_b\), since \(h_b\ne0\). Commutation with both \(Z_b\) and \(Y_b\) forces \(L\) to be identity on site \(b\). The remaining boundary-bond coefficient forces commutation with \(Z_{b-1}\), and the argument repeats. The left-endpoint version is identical. Hence \(L\) is scalar throughout the interval. \(\square\)

Combining this with (A1), every such exactly energy-conserving Hermitian source is dynamically trivial. The result is explicitly about individual operators of strictly bounded interval support. It does **not** exclude extensive sums of local conserved densities, operators spanning the entire chain, non-Hermitian jump models, a bath that exchanges energy, non-Markovian dynamics, or quasi-local operators with infinite tails. Local Lindblad conservation restrictions have substantial prior literature. [A1]

## 2. A constructive escape: the established Ising edge mode

Take uniform \(J>0\), \(0<h<J\), and \(q=h/J\). Define Majorana-like spin strings

\[
\Gamma_j=X_1\cdots X_{j-1}Z_j,
\quad
\widetilde\Gamma_j=X_1\cdots X_{j-1}Y_j,
\]

and

\[
\Psi_N=a_N\sum_{j=1}^Nq^{j-1}\Gamma_j,
\qquad
a_N=\sqrt{\frac{1-q^2}{1-q^{2N}}}.
\tag{A2}
\]

The strings mutually anticommute and square to the identity, so \(\Psi_N^2=I\). Neighboring terms cancel in the commutator, leaving

\[
[H,\Psi_N]=2iJ a_Nq^N\widetilde\Gamma_N.
\tag{A3}
\]

This is the standard Ising strong-zero-mode construction, reviewed explicitly by Fendley. It is not a new conserved mode. [A2,A3]

Use the **single coherent Hermitian source** \(L=\sqrt\gamma\Psi_N\), giving

\[
\mathcal D(\rho)=\gamma(\Psi_N\rho\Psi_N-\rho).
\]

The dissipator coefficient of a coherence between its \(+1\) and \(-1\) sectors is \(2\gamma\). Its exact worst-state mean-energy disturbance is

\[
\boxed{\epsilon_N=\|\mathcal D^*(H)\|_{\rm op}
=2\gamma J a_Nq^N.}
\tag{A4}
\]

To see this, \(\mathcal D^*(H)=\gamma\Psi_N[H,\Psi_N]\). The operator \(i\Psi_N\widetilde\Gamma_N\) is a Hermitian involution, so its norm is one. Therefore the noise-only coherence coefficient can stay fixed while this worst-state energy rate decreases exponentially with the source's support length.

As in round 001, \(2\gamma\) is a dissipator coefficient. At finite \(N\), the Hamiltonian does not exactly preserve \(\Psi_N\)'s sectors; it is not automatically the full physical record lifetime.

### Why independent sources do not give the same escape

Replace the coherent sum by independent sources with the same individual string coefficients:

\[
L_j=\sqrt\gamma\,a_Nq^{j-1}\Gamma_j.
\]

The cross terms responsible for (A3) are now absent from the dissipator. In the product state with every \(X_j=+1\), direct Pauli algebra gives

\[
\langle\mathcal D_{\rm independent}^*(H)\rangle
=2\gamma h a_N^2\sum_{j=1}^Nq^{2j-2}
=2\gamma h.
\tag{A5}
\]

Thus its worst-state disturbance is at least \(2\gamma h\), uniformly in \(N\). Both constructions use the same coefficient-square normalization \(a_N^2\sum q^{2j-2}=1\). Coherent coupling to a common source is essential to the exponential benefit; independent noise acting on the strings is physically different.

For \(q=1/2\), \(J=\gamma=1\), exact checks give the coherent disturbance about \(0.05415\) at \(N=5\), while the independent-source lower bound is 1. This is a finite-dimensional algebraic comparison, not a realized experimental architecture.

## 3. What the thermodynamic limit does and does not provide

For \(|q|<1\), the string series has an operator-norm-convergent quasi-local limit on the semi-infinite spin chain, because the norms of its coefficients are summable. Its tail beyond site \(R\) is exponentially bounded. The Hamiltonian commutator vanishes in the limit in the usual local-dynamics derivation sense. This evades the proper-finite-interval theorem by keeping arbitrarily long strings, not by finding an exactly conserving finite local source.

That limit is promising for energy-preserving **dephasing of a known edge observable**. It does not by itself provide:

* A microscopic local bath that implements one coherent coupling to all the strings. Replacing it by independent spatially supported sources loses (A4).
* A macroscopic apparatus record. \(\Psi_N\) is an edge-mode qubit observable, not an arbitrary pointer order parameter.
* Universal stability against perturbations of the Hamiltonian. The calculation uses a particular integrable spin chain; it does not prove that generic apparatus interactions preserve the mode.
* Pathwise energy conservation under an informative collapse law for arbitrary input states. Even exact \([H,\Psi]=0\) only gives ensemble conservation. The energy-balanced-branch criterion in the main note is still required for the stronger trajectory statement.
* A physical reason for choosing a selecting stochastic unraveling over phase noise.

The last point is decisive for PC-308. A clever energy-conserving noise operator can remove a dynamical obstruction without explaining why the noise is physically a collapse process.

There is also a local-readout tradeoff. Since \(\{\Psi_N,Z_1\}=2a_NI\),

\[
P_\pm Z_1P_\pm=\pm a_NP_\pm,
\qquad P_\pm=(I\pm\Psi_N)/2.
\]

Any state in a definite mode sector therefore gives the corresponding sign in a projective \(Z_1\) readout with probability \((1+a_N)/2\). The error \((1-a_N)/2\) approaches a positive constant at fixed nonzero \(q\), even though (A4) tends to zero. A more accurate readout needs a less local observable or a smaller \(h/J\). The spin implementation is intended here; treating the same odd Majorana operator as an observable in a fermionic system would additionally encounter fermion-parity superselection.

## 4. A finite source realization of the round-001 five-cycle covariance

The root agent proposed an exact source decomposition, independently checked in `verify_energy_outcomes.py`. Let \(\varphi=(1+\sqrt5)/2\), let \(S\) cyclically shift five components, and set

\[
u=(1,\varphi,1,0,0)^T,
\qquad v=(1,1,0,-1/\varphi,0)^T,
\]

\[
\alpha=(3-\sqrt5)/25,
\qquad\beta=(\sqrt5-1)/50.
\]

Then the covariance in round 001 is exactly

\[
\frac I5+\frac{\sqrt5-1}{10}A_{C_5}
=\sum_{k=0}^4\left[\alpha S^kuu^T(S^k)^T
+\beta S^kvv^T(S^k)^T\right].
\tag{A6}
\]

Thus independent sources each touching at most three sites suffice, while the established factor-width bound excludes two-site independent sources. Some supports are disconnected on the original cycle. A source-size statement is not a nearest-neighbor physical implementation claim. The root agent's separate `SOURCE_SPAN.md` addresses the sharper spatial-span question.

An independent Brownian Hamiltonian for each of the vectors in (A6) realizes the dephasing covariance at the effective-noise level. Along each such random-unitary trajectory, computational-basis populations stay fixed. Consequently this architecture repair still does not select outcomes. The difference between source realizability and a physical collapse law remains essential.

## Checks and sources

`verify_zero_mode.py` checks (A2)–(A5) and the local-readout identity exactly at \(q=1/2\), \(N=1,\ldots,5\), as well as local-commutant dimensions for proper intervals in a nonuniform three-spin chain. Its actual outputs are `zero_mode_results.json` and `zero_mode_stdout.txt`. The analytic proofs establish the stated general formulas; the finite checks do not prove a thermodynamic or experimental claim.

A1. Marko Žnidarič, Giuliano Benenti and Giulio Casati, *Translationally invariant conservation laws of local Lindblad equations*, J. Math. Phys. 55, 021903 (2014): <https://arxiv.org/abs/1311.4985>. Full paper read in round 001. Closely related prior local-conservation obstructions; no new general conservation theorem is claimed here.

A2. Paul Fendley, *Parafermionic edge zero modes in Z_n-invariant spin chains*, J. Stat. Mech. P11020 (2012): <https://arxiv.org/abs/1209.0472>. Full PDF downloaded; section 2 and the Ising edge-mode construction read.

A3. Paul Fendley, *Strong zero modes and eigenstate phase transitions in the XYZ/interacting Majorana chain* (2016): <https://arxiv.org/abs/1512.03441>. Primary abstract opened and full PDF downloaded. Used for established strong-zero-mode context, not as the source of a new collapse mechanism.

A4. *Quantum Ising chain with boundary dephasing*, PTEP 2020, 12A108: <https://academic.oup.com/ptep/article/2020/12/12A108/5898638>. Primary model equations opened. Its boundary \(Z\)-dephasing operators differ from the coherent string source in (A2); this bounded comparison does not establish novelty of the present application.
