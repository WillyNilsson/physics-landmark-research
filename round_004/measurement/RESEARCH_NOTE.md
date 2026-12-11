# PC-308, round 004: a universal finite-family completion using established Bell dynamics

## Result and status

**The device-dependent record-law gap can be closed for arbitrary finite interacting quantum systems by adopting an existing theory: Bell's configuration jump ontology. This is a complete specified completion within that finite family, not a new solution of the Physics Commons landmark.** The configuration variables are fixed spatial occupations; the same dynamical rule applies to the system, clock, apparatus, and environment. Measurement interactions determine what a device measures. No measurement-specific collapse operator, selecting noise, or outcome instrument is inserted into the fundamental dynamics.

The substantive advance over round 003 is a change in scope and physical assumptions. That round postulated a specially engineered selecting stochastic equation. Here the joint wavefunction always evolves unitarily, while one actual occupation configuration follows Bell's established jump law. Records are functions of that actual configuration. Born statistics follow from the assumed initial quantum-equilibrium distribution and its dynamical preservation. They are not derived without a statistical postulate.

We implement an autonomous apparatus with **one fixed Hamiltonian** and an initial program bit selecting either an \(X\) or a \(Z\) measurement. The same occupation dynamics works for all twelve tested program/input combinations. A second calculation excludes a concrete proposed extension: noninvasively reading an actual configuration and feeding it back into the wavefunction permits signalling in an explicit two-qubit protocol. Ordinary quantum copying and feedback do not have that defect.

Bell's ontology, minimal rates, equivariance, and existence results are established prior work. [1,2] This package is an explicit application, proof audit, and executable completion of our finite-apparatus architecture. It supplies neither a new fundamental law nor an independent relativistic continuum theory.

## 1. Fixed ontology and universal finite dynamics

Choose a finite spatial lattice with a finite local occupation cutoff. Let \(\mathcal Q\) be its allowed occupation configurations and \(\{|q\rangle:q\in\mathcal Q\}\) the corresponding basis. Particle-number constraints can be included. A bit can be represented by one particle occupying one of two cells; the preferred variables are then spatial occupations, rather than a device's chosen spin observable.

The fixed configuration basis is an additional physical postulate. It is not selected anew by diagonalizing the Hamiltonian or by deciding which experiment will be performed. Every apparatus and environmental particle represented in the model belongs to the same configuration space. Spin or other internal labels can instead be retained within higher-rank configuration projectors; the rank-one presentation below is sufficient for the implementation.

Let \(H=H^\dagger\) be **any finite matrix** on this space. It may contain arbitrary many-body interactions. A physically local subfamily consists of Hamiltonians whose nonzero configuration matrix elements alter occupations only within a bounded spatial region. The complete ontic state is

\[
(\Psi_t,Q_t),\qquad
i\hbar\partial_t\Psi_t=H\Psi_t,
\tag{1}
\]

where \(Q_t\) is one actual configuration. Define

\[
p_q(t)=|\Psi_t(q)|^2,
\qquad
J_{q'q}(t)=\frac{2}{\hbar}
\operatorname{Im}\!\left[\Psi_t(q')^* H_{q'q}\Psi_t(q)\right].
\tag{2}
\]

Bell's minimal transition rate from \(q\) to \(q'\neq q\) is

\[
\boxed{\sigma_t(q'|q)=\frac{[J_{q'q}(t)]_+}{p_q(t)}.}
\tag{3}
\]

The initial statistical postulate is

\[
\Pr(Q_0=q)=p_q(0).
\tag{4}
\]

No apparatus label occurs in (1)–(4). The same equations apply before, during, and after any measurement. The minimal-rate choice itself is a postulate: probabilities alone permit additional symmetric probability traffic. That known freedom does not generate an experimentally distinguishable prediction while quantum equilibrium and ordinary quantum interactions are retained. [1]

### Zero amplitudes and existence

If \(p_q(t)=0\), all currents into and out of that configuration vanish at that instant. Equation (3) is used only on the support of \(p(t)\). For a formal extension of the table, one may set its entries at zero-denominator states to zero; these states are not admissibly occupied. Some existence treatments use infinite-rate bookkeeping instead. Neither convention changes the equilibrium process, because it almost surely avoids wavefunction nodes. [2]

For completeness, the finite-case argument is explicit. Write the total outgoing rate at \(q\) as \(\lambda_q\), and incoming probability flux as \(I_q\geq0\). Then

\[
\dot p_q=I_q-p_q\lambda_q.
\]

Before a future zero of \(p_q\),

\[
\int_s^t\lambda_q(u)du
=\log\frac{p_q(s)}{p_q(t)}
+\int_s^t\frac{I_q(u)}{p_q(u)}du.
\tag{5}
\]

If \(p_q(t)\to0\), the integrated exit hazard diverges. A trajectory cannot remain there until the node with positive probability. Initially absent configurations have zero initial probability. The rigorous existence result covers the construction and extension across these nodes; finite \(H\) satisfies its hypotheses. [2]

There is also a simple finite non-explosion bound. In quantum equilibrium, the expected jump intensity is

\[
\sum_{q\neq q'}p_q\sigma(q'|q)
=\frac12\sum_{q\neq q'}|J_{q'q}|
\leq\frac{\|H_{\rm off}\|_{\rm F}}{\hbar}.
\tag{6}
\]

The last step is Cauchy–Schwarz and \(\sum_{q,q'}p_qp_{q'}=1\). Thus on an interval of duration \(T\), the expected number of jumps is at most \(T\|H_{\rm off}\|_{\rm F}/\hbar\). There is no accumulation of infinitely many jumps in finite time with positive probability. This is a finite-dimensional specialization of established existence theory, not a new theorem about continuum quantum fields.

### Born equivariance and its limitation

Hermiticity makes \(J_{q'q}=-J_{qq'}\). Hence

\[
\sum_{q'}[\sigma(q|q')p_{q'}-\sigma(q'|q)p_q]
=\sum_{q'}J_{qq'}=\partial_t|\Psi_t(q)|^2.
\tag{7}
\]

Therefore (4) is preserved. This is equivariance. It holds for arbitrary finite interacting \(H\), not only the apparatus constructed below.

Equivariance does not establish a universal attraction toward the Born distribution. For example, a real eigenvector of a real Hamiltonian has zero currents and zero minimal rates. A nonequilibrium distribution over its supported configurations then remains unchanged. This completion assumes quantum equilibrium; it does not derive it from mixing or from a new collapse mechanism.

## 2. How definite records and ordinary quantum predictions follow

A record is a function \(R(Q)\) of actual apparatus occupations, for example which spatial memory cells are occupied. Its value exists at every time. Suppose a Hamiltonian interaction produces

\[
\Psi_T(q_S,q_E)=\sum_a c_a\psi_a(q_S)\Phi_a(q_E),
\tag{8}
\]

where environmental record states \(\Phi_a\) have disjoint support in configuration space. The actual \(Q_E(T)\) lies in one support, so precisely one record occurs. Its probability is \(|c_a|^2\) when the displayed states are normalized and orthogonal as appropriate.

The normalized conditional wavefunction

\[
\psi_{\rm cond}(q_S)
\propto\Psi_T(q_S,Q_E(T))
\tag{9}
\]

is the corresponding \(\psi_a\), up to a phase. This is effective collapse. The other components of the universal wavefunction have not been deleted. If the Hamiltonian subsequently preserves the record sectors, no configuration jump crosses between them and the effective branch remains autonomous. Approximate separation and finite memory lifetimes require the ordinary dynamical estimates appropriate to that apparatus; they are not made exact by changing vocabulary.

For any unitary device evolution \(U\), ready apparatus state \(|A_0\rangle\), and diagonal configuration-record projector \(P_a\), the law yields

\[
\Pr(R(Q_T)=a)
=\|P_aU(|\psi\rangle\otimes|A_0\rangle)\|^2.
\tag{10}
\]

This familiar instrument expression is a consequence of the microscopic laws and the chosen physical record, rather than a separate outcome-selection rule. Mixed preparations are handled by including their preparer or a purification in the universal state. Because the complete evolution is unitary and probabilities are Born-equivalent, the resulting record statistics depend affinely on the prepared density matrix.

Sequential and adaptive experiments are included by treating their memories and control registers as part of the apparatus. Their entire history can be recorded in final spatial occupations. Applying (10) to that final memory gives the standard joint history probabilities, not merely one-time density-matrix agreement. Ordinary feedback uses a quantum operator controlled by a physical memory register. It does not replace the operator Hamiltonian by a Hamiltonian conditioned on an unmeasured actual configuration.

The latter distinction is essential and is tested in Section 6.

## 3. One autonomous Hamiltonian measures either \(X\) or \(Z\)

The explicit implementation has a program bit \(P\), an input qubit \(S\), a pointer bit \(M\), and two redundant memory bits \(R_1,R_2\). Each is a fixed occupation coordinate. A clock particle occupies one of six cells \(c=0,\ldots,5\). The total Hilbert-space dimension is \(6\times2^5=192\).

Let \(h=(X+Z)/\sqrt2\) be the Hadamard gate and define five register gates:

\[
U_0=U_2=|0\rangle\langle0|_P\otimes I_S
+|1\rangle\langle1|_P\otimes h_S,
\]

\[
U_1=\operatorname{CNOT}_{S\to M},\quad
U_3=\operatorname{CNOT}_{M\to R_1},\quad
U_4=\operatorname{CNOT}_{M\to R_2}.
\]

All omitted tensor factors are identities. With \(K=5\), take

\[
H=\frac{\hbar\Omega}{2}\sum_{c=0}^{K-1}
\sqrt{(c+1)(K-c)}
\left[|c+1\rangle\langle c|\otimes U_c+
|c\rangle\langle c+1|\otimes U_c^\dagger\right].
\tag{11}
\]

The Hamiltonian is fixed and time independent. Its internal clock performs the sequence. This construction combines the established Hamiltonian-computer strategy with an engineered perfect-transfer clock. [3,4] It is an ideal finite implementation, not a new clock technology or an experimentally optimized detector.

Set \(V_0=I\), \(V_c=U_{c-1}\cdots U_0\), and \(W=\sum_c|c\rangle\langle c|\otimes V_c\). Then

\[
H=W(H_c\otimes I)W^\dagger,
\]

where \(H_c\) is the spin-\(K/2\) \(x\)-rotation matrix with the same clock couplings. Starting at clock zero, the exact wavefunction is

\[
\Psi_t=
\sum_{c=0}^{K}\sqrt{\binom Kc}
\cos^{K-c}\!\frac{\Omega t}{2}
\left(-i\sin\frac{\Omega t}{2}\right)^c
|c\rangle\otimes V_c|\psi_{\rm reg}\rangle.
\tag{12}
\]

At \(T=\pi/\Omega\), the clock is certainly in cell \(K\), and all five gates have acted. The independent preparation is

\[
|0\rangle_c\otimes|p\rangle_P
\otimes(\alpha|0\rangle+\beta|1\rangle)_S
\otimes|000\rangle_{MR_1R_2}.
\]

For program zero, the final register is

\[
|0\rangle_P\otimes
\left(\alpha|0\rangle_S|000\rangle
+\beta|1\rangle_S|111\rangle\right).
\tag{13}
\]

For program one it is

\[
|1\rangle_P\otimes
\left(\frac{\alpha+\beta}{\sqrt2}|+\rangle_S|000\rangle
+\frac{\alpha-\beta}{\sqrt2}|-\rangle_S|111\rangle\right).
\tag{14}
\]

One actual configuration occupies one of the two record sectors. The same microscopic law therefore gives

\[
\Pr(M=0|p=0)=|\alpha|^2,
\qquad
\Pr(M=0|p=1)=\frac{|\alpha+\beta|^2}{2}.
\tag{15}
\]

The setting is implemented by the program particle's preparation. Neither the ontology nor the transition-rate rule changes with it. The model does not assign an apparatus-independent actual \(X\) value to the input qubit; the \(X\) record emerges from its physical interaction.

### Numerical test and event sampling

The checker uses the six input states \(|0\rangle,|1\rangle,|+\rangle,|-\rangle\), \(\sqrt{0.8}|0\rangle+\sqrt{0.2}|1\rangle\), and \(\cos(0.61)|0\rangle+e^{1.13i}\sin(0.61)|1\rangle\). Both programs use the same matrix (11).

For this exact clock solution, each configuration's outgoing rate has the form

\[
\lambda_q(t)=a_q\tan(\Omega t/2)+b_q\cot(\Omega t/2),
\qquad a_q,b_q\geq0.
\]

The coefficients follow directly from the currents (2). The sampler inverts the analytic integrated hazard

\[
\int_s^t\lambda_q(u)du
=-\frac{2a_q}{\Omega}\log\frac{\cos(\Omega t/2)}{\cos(\Omega s/2)}
+\frac{2b_q}{\Omega}\log\frac{\sin(\Omega t/2)}{\sin(\Omega s/2)}.
\tag{16}
\]

Thus it does not freeze rates over a time step near a node. Across 14,400 trajectories, all twelve final record frequencies were within 1.25 sampling standard deviations of (15), with no disagreement among the three record bits. There were 132 backward clock jumps. These are allowed by the actual interference currents even while the clock's total probability distribution moves toward its endpoint. The implementation also checks the Schrödinger equation, probability continuity, and the complete total-energy spectral weights.

The finite clock later recurs. The test establishes records at the protocol's completion and their correlations, not a permanently halted machine or an infinite memory lifetime. Registers in this example have degenerate bare logical energies; nondegenerate Hamiltonians are covered by the general law and separately tested interacting chains, but a realistic measurement protocol for them still needs appropriate physical energy resources. The round-003 conserved-energy apparatus is one such supplied Hamiltonian after its fundamental collapse term is removed.

## 4. Energy, locality, and what replaces the earlier trajectory criterion

For time-independent \(H\), the universal wavefunction preserves

\[
\langle\Psi_t|f(H)|\Psi_t\rangle
=\langle\Psi_0|f(H)|\Psi_0\rangle
\tag{17}
\]

for every function on the finite spectrum. This includes all interaction energies, not only the input system's bare energy. The stochastic configuration does not feed back into (1), so jumps do not inject collapse heating into the wavefunction.

This is not a proof of pathwise constancy of a classical energy function of \(Q_t\). In general there is no justification for identifying total energy with \(H_{Q_tQ_t}\). For example, under \(H=X+0.7Z\) and initial \(|0\rangle\), the total quantum mean remains \(0.7\), while the mean diagonal configuration energy changes and is compensated by the off-diagonal contribution. The verifier exhibits this explicitly.

The model replaces round 003's selected-wavefunction trajectories with a unitarily evolving wavefunction and an actual configuration trajectory. It consequently does not establish the old optional condition that every selected branch retain the initial unconditional energy distribution. That condition was never a catalogue requirement for PC-308. Standard operational energy-measurement probabilities remain those of unitary quantum mechanics; no separately postulated mechanical energy ledger for individual configuration jumps is supplied.

Local Hamiltonian matrix elements permit only corresponding local occupation changes. Nevertheless rates depend on the complete wavefunction, including entanglement, so this is not a locally causal hidden-variable theory. Under quantum equilibrium, ordinary local interactions and recorded observations have the same no-signalling statistics as quantum mechanics. A continuum relativistic formulation, preferred-foliation questions, and removal of regulators are outside this finite construction. Established Bell-type field-theory literature goes beyond finite matrices, but its results are not silently assumed to settle those issues here. [1,2]

## 5. This completion changes the collapse hypothesis and has a controlled comparison

Adopting Bell's ontology does not derive the previous selecting SSE. It replaces that fundamental stochastic-wavefunction law. This distinction is experimentally meaningful in principle.

Prepare \(|+\rangle_S|0\rangle_M\), use a CNOT to create \((|00\rangle+|11\rangle)/\sqrt2\), and later coherently reverse the complete recording interaction. If all records and environmental correlations are erased, the unitary completion predicts

\[
\Pr(X_S=+1)=1.
\]

If a fundamental dephasing term \(\gamma(Z\rho Z-\rho)\) acts across those branches for duration \(\tau\), the visibility is \(e^{-2\gamma\tau}\), and the same reversal gives

\[
\Pr(X_S=+1)=\frac{1+e^{-2\gamma\tau}}2.
\tag{18}
\]

The symbolic checker verifies the visibility dependence. This is the established type of coherent-reversal distinction between unitary theory and genuine collapse, not a new observable difference between empirically equivalent hidden trajectories. Erasing only one pointer while leaving another observer or memory correlated with the outcome does not implement this test.

Thermodynamic or infinite-apparatus limits do not remove the need to say what is actual. For a finite GHZ record, every observable missing at least one record component has identical expectations in the coherent state and its incoherent mixture, while the full product of \(X\) operators distinguishes them. Taking a local-observable limit can retain only the mixture and its Born weights. That statement does not itself select one realized sector. Thermodynamic measurement models provide useful amplification and relaxation dynamics; their interpretation must be stated separately. [6] Here the additional actual configuration supplies the selection.

## 6. A concrete obstruction to making configurations directly available for classical feedback

The following tempting modification is **not** part of Bell's theory. Suppose a classical controller can latch the actual Bob occupation \(c=Q_B(0)\) without changing the quantum wavefunction, then apply \(H_B=c\hbar gX_B\) for a chosen duration. The controller's latch is held fixed during the pulse. This is an explicit noninvasive beable-to-wavefunction feedback rule.

Start with two separated qubits in

\[
\Psi_Z=(|00\rangle+|11\rangle)/\sqrt2.
\]

Alice chooses either the identity or a local Hadamard on her qubit. The latter produces

\[
\Psi_X=(|0+\rangle+|1-\rangle)/\sqrt2.
\]

Bob's reduced quantum state is \(I/2\) in both cases. Initial configurations have their usual Born distribution. Alice's configuration is unchanged during Bob's subsequent pulse because the pulse acts only on Bob.

For Alice's identity choice, half the runs start at \((Q_A,Q_B)=(0,0)\). Their latch is zero and nothing happens. The other half start at \((1,1)\). Their conditional Bob wavefunction starts at \(|1\rangle\), and for \(0\leq gt<\pi/2\), the Bell rate from one to zero is

\[
\sigma(0|1)=2g\tan(gt).
\]

Its no-jump probability is \(\cos^2(gt)\). Therefore

\[
\Pr(Q_B(t)=0\mid\text{Alice }I)
=\frac12+\frac12\sin^2(gt).
\tag{19}
\]

For Alice's Hadamard choice, Bob's conditional wavefunction is \(|+\rangle\) or \(|-\rangle\). When the latch is one, the pulse changes only its phase, and every Bob current is zero. When the latch is zero, nothing happens. Hence

\[
\Pr(Q_B(t)=0\mid\text{Alice }h)=\frac12.
\tag{20}
\]

At \(gt=\pi/2\), Bob can distinguish Alice's local choice statistically: his zero frequency is one versus one half. This calculation uses actual configuration probabilities, not an unjustified application of the Born rule after feedback has destroyed equilibrium. A sufficiently large separation makes the protocol an operational signalling violation.

The control calculation identifies the extra assumption. Let Bob instead copy his bit into a **quantum** controller by a CNOT, then apply a controlled \(e^{-igtX}\). The copying interaction changes the joint wavefunction. Direct unitary calculation gives \(\Pr(Q_B=0)=(1+\sin^2gt)/2\) for both Alice choices. At the full pulse both give one. Thus ordinary quantum measurement and feedback remain consistent; the noninvasive configuration latch is the additional forbidden rule in this example.

This is a scoped counterexample, not a theorem that every classical-quantum or gravitational feedback model signals. Consistent measurement-feedback proposals include a noisy classical signal together with its quantum backaction. Tilloy–Diósi explicitly construct such Newtonian models. [5] General connections between preparation equivalence, nonlinear dynamics and signalling also have substantial prior literature. [7] The present protocol is an explicit diagnostic for the particular shortcut tested here.

## 7. What has been completed, and what remains

Within finite occupation kinematics, equations (1)–(4) specify one microscopic law for every finite interacting Hamiltonian. Nodes and non-explosion have an established mathematical treatment. A fixed programmed Hamiltonian demonstrates ordinary independent inputs, two noncommuting measurement settings, redundant records, and Born frequencies. Composite environments and control devices belong to the same law. This closes the special-apparatus outcome-law gap by adopting a known additional ontology.

The remaining limitations are consequential:

- The ontology and initial quantum-equilibrium measure are postulated, and the Born distribution is preserved rather than universally attracted.
- The completion is established Bell-type theory. Its use here is not an original solution to an unsolved landmark, and it has no new prediction within quantum equilibrium and ordinary unitary interactions.
- Fundamental collapse has been replaced, not derived. Coherent recombination follows unitary quantum mechanics and can differ from the earlier chosen SSE.
- The finite construction is nonrelativistic and regulated. Its configuration law is nonlocal in the Bell sense. No regulator-independent Standard Model or gravity completion is established.
- Exact total quantum energy statistics are conserved; a classical constant energy value attached to every configuration trajectory is not established.
- The explicit finite clock recurs. Realistic irreversible amplification, long-lived memories, and finite-temperature apparatuses require their actual Hamiltonians and environmental resources to be modeled.
- Adding a directly accessible classical source from actual configurations is additional physics. The explicit noninvasive feedback rule fails, while consistent noisy/backreacting alternatives require their own dynamics and tests.

There is therefore a defensible complete answer for the stated finite model class, with clear prior attribution. There is no defensible claim here that a new universal physical measurement theory has been discovered or that PC-308 is newly solved.

## 8. Reproducibility and read scope

Run `python verify_bell_completion.py` and `python verify_feedback.py`. The first requires NumPy and SciPy; the second requires SymPy. Outputs are `BELL_RESULTS.json` and `FEEDBACK_RESULTS.json`. No network is needed for either calculation.

`verify_bell_completion.py` checks four interacting chain sizes, probability-current continuity, quantum energy spectral conservation, permitted local configuration changes, a stationary non-attractor example, and the 192-dimensional programmed apparatus. The trajectory samples are synthetic results of the stated mathematical model, not experimental data. A numerical threshold removes roundoff remnants of exactly vanishing amplitudes; the mathematical node convention is given above.

`verify_feedback.py` checks the same reduced Bob state, both exact current calculations, the integrated survival law, the distinguishing probabilities, ordinary quantum copying and feedback, and the coherent-erasure visibility formula.

Primary PDFs used for research are recorded by URL and SHA-256 in `sources/retrieval_manifest.json`. They and their extracted text are working copies, not intended publication artifacts.

### Primary references

**[1]** D. Dürr, S. Goldstein, R. Tumulka, N. Zanghì, *Bell-Type Quantum Field Theories*, J. Phys. A **38**, R1–R43 (2005), [arXiv:quant-ph/0407116](https://arxiv.org/abs/quant-ph/0407116). Full primary paper retrieved; Sections 2.6–2.7 and the minimal-rate discussion inspected. This is the source of the established general jump framework and its attribution to Bell's 1986 construction. The original Bell chapter is also available through [Cambridge](https://www.cambridge.org/core/books/abs/speakable-and-unspeakable-in-quantum-mechanics/beables-for-quantum-field-theory/C99F91E12460652F29018A3918F8F96C); its publisher summary was read, not the complete chapter.

**[2]** H.-O. Georgii and R. Tumulka, *Global Existence of Bell's Time-Inhomogeneous Jump Process for Lattice Quantum Field Theory*, Markov Processes Relat. Fields **11**, 1–18 (2005), [arXiv:math/0312294](https://arxiv.org/abs/math/0312294). Full primary paper retrieved; Assumption A, Proposition 1, Theorem 1, and node/non-explosion arguments inspected. The general existence claim here is prior work; the finite bound (6) is supplied for transparent specialization.

**[3]** R. P. Feynman, *Quantum Mechanical Computers*, Optics News **11**(2), 11–20 (1985), [publisher](https://opg.optica.org/on/abstract.cfm?URI=on-11-2-11), [primary article copy](https://www.cs.princeton.edu/courses/archive/fall05/frs119/papers/feynman85_optics_letters.pdf). The Hamiltonian-computer discussion was read through the primary-paper extraction. No novelty is claimed for a gate sequence implemented by a quantum clock.

**[4]** M. Christandl, N. Datta, A. Ekert, A. J. Landahl, *Perfect State Transfer in Quantum Spin Networks*, Phys. Rev. Lett. **92**, 187902 (2004), [arXiv:quant-ph/0309131](https://arxiv.org/abs/quant-ph/0309131). Full primary PDF retrieved; the engineered couplings and fictitious-spin rotation construction inspected. The perfect-transfer spectrum used here is established.

**[5]** A. Tilloy and L. Diósi, *Sourcing semiclassical gravity from spontaneously localized quantum matter*, Phys. Rev. D **93**, 024026 (2016), [arXiv:1509.08705v2](https://arxiv.org/abs/1509.08705). Full primary PDF retrieved; classical signal, backaction, and monitoring/feedback discussion inspected. Cited to distinguish consistent noisy feedback from the noninvasive shortcut in Section 6, not as a claimed relativistic completion.

**[6]** A. E. Allahverdyan, R. Balian, Th. M. Nieuwenhuizen, *Curie-Weiss model of the quantum measurement process*, Europhys. Lett. **61**, 452–458 (2003), [arXiv:cond-mat/0203460](https://arxiv.org/abs/cond-mat/0203460). Primary paper retrieved and its model/abstract inspected as a prior thermodynamic amplification route. The broader interpretive claim is not adopted as a new proof of individual-outcome selection here.

**[7]** C. Simon, V. Bužek and N. Gisin, *No-Signaling Condition and Quantum Dynamics*, Phys. Rev. Lett. **87**, 170405 (2001), [publisher](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.87.170405). Primary publisher abstract and stated assumptions read. The explicit feedback counterexample above is self-contained and does not rely on extending this general result beyond its assumptions.

Research direction: Willy Nilsson. Analysis and implementation: ChatGPT. Date: 2026-12-11. No novelty or full-landmark completion is asserted.
