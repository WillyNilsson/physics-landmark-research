# PC-308, third pass: ordinary inputs, exact tradeoffs, and an autonomous preparation gate

**Status, 11 December 2026: PC-308 is not solved.** This note exactly solves a weighted **energy-conditioning bias** optimization, gives a finite apparatus attaining it for arbitrary independently prepared qubits, and constructs autonomous preparation and device-specific stochastic record models. The optimal energy effect is the Jordan product \(A^*=\{E,G\}/2\). The optimized bias compares a conditional final mean with an unconditional initial mean; it is not conditional work or an energy-conservation defect. None of these improvements supplies a universal physical outcome law. The remaining requirement is substantive: preferred physical record dynamics applying to arbitrary systems, devices, and environments, with justified microscopic rules and experimentally viable predictions.

This work continues `round_002/measurement/RESEARCH_NOTE.md` and `APPARATUS_FRONTIER.md`. Authoring and calculations are AI-assisted research under the user's direction. The calculations below are exploratory work; no independent expert endorsement, formal proof-assistant verification, or novelty certification is claimed.

## 1. What has changed

The previous correlated-input apparatus could measure a relational observable while preserving each trajectory's entire energy distribution on a specially balanced preparation family. That did not directly accept an ordinary unknown qubit independently prepared beside a fixed apparatus. Here an energy-conserving finite gate accepts precisely such ordinary inputs. Its two outcomes have effects

\[
E_\pm=\frac{I\pm\eta X}{2},\qquad 0\leq\eta<1.
\tag{1}
\]

The complete apparatus preserves total energy spectral probabilities when outcomes are ignored. It attains the optimal worst-case weighted difference between initial mean energy and conditional final mean energy. A pure-gauge scattering clock implements the gate under a bounded-below, time-independent total Hamiltonian.

These are physical apparatus statements within quantum mechanics. They do not explain why a particular quantum instrument corresponds to one actual outcome. Choosing a selecting stochastic equation remains an additional law. Existing collapse theories already make that kind of postulate; reproducing their general strategy does not establish a new solution. [R3–R7]

The quantity optimized here is a **conditional-energy diagnostic**, not a requirement added to PC-308. Conditional energy expectations can differ because conditioning changes which energy sectors are represented. That fact alone is not an energy transfer, a violation of energy conservation, or evidence against standard quantum mechanics.

## 2. Exact minimax theorem for weighted energy-conditioning bias

### 2.1 Definitions and scope

Let the input qubit's initial total mean energy, including a fixed independently prepared apparatus, be

\[
g(\rho)=\operatorname{tr}(G\rho),\qquad
G=g_0I-\frac{\omega}{2}Z,\quad \omega>0.
\tag{2}
\]

For a completely positive outcome map \(\mathcal J_+\), define

\[
E_+=\mathcal J_+^*(I),\qquad
A_+=\mathcal J_+^*(H_{\rm out}).
\]

The output includes all finite apparatus degrees of freedom whose energy is being counted. If \(p_+=\operatorname{tr}(E_+\rho)>0\), the conditional final mean energy is \(\operatorname{tr}(A_+\rho)/p_+\). Set

\[
F_+(\rho)=\operatorname{tr}(A_+\rho)
-\operatorname{tr}(E_+\rho)\operatorname{tr}(G\rho)
=p_+\Delta_+(\rho).
\tag{3}
\]

Fix \(E_+\) as in (1). The infimum below allows arbitrary finite output Hilbert spaces, finite output Hamiltonians, and instruments realizing this effect. No fixed output energy range is imposed. Section 3 supplies a stronger attainment result: an instrument with a common physical Hamiltonian and full nonselective spectral conservation.

**Theorem 1.** For \(0\leq\eta<1\),

\[
\boxed{\inf_{A_+}\sup_\rho |F_+(\rho)|=\frac{\omega\eta}{8}.}
\tag{4}
\]

The unique optimal Hermitian energy effect is

\[
\boxed{A_+^*=g_0E_+-\frac{\omega}{4}Z=\frac12\{E_+,G\}.}
\tag{5}
\]

The corresponding minus effect can simultaneously attain the same optimum with

\[
A_-^*=g_0E_--\frac{\omega}{4}Z,
\qquad A_+^*+A_-^*=G.
\tag{6}
\]

This interpretation connects to established measurement thermodynamics. Mohammady–Romito define conditional initial energy using a real weak value and distinguish it explicitly from an unconditional initial mean. They show that a fully energy-conserving measurement has zero full conditional work. [R8] For our conserving dilation, if \(Q_a=U^\dagger P_aU\) and \(\sigma\) is the complete initial state, \([Q_a,H_0]=0\) implies that both conditional initial energy and conditional final energy equal \(\operatorname{tr}(Q_aH_0\sigma)/p_a\). Their difference is zero. In contrast, (3) subtracts the unconditional mean. At the optimum, it is the symmetrized covariance \(\operatorname{tr}(\rho\{E_+,G\}/2)-\operatorname{tr}(\rho E_+)\operatorname{tr}(\rho G)\). Equation (4) quantifies that conditioning bias, not physical work.

### 2.2 Proof

Write \(\rho=(I+xX+yY+zZ)/2\), with \(x^2+y^2+z^2\leq1\). For (5), direct substitution gives

\[
F_+^*(\rho)=\frac{\omega\eta}{4}xz.
\tag{7}
\]

Since \(|xz|\leq1/2\), this achieves the upper bound in (4). The four pure states

\[
\rho_{s,t}=\frac12\left[I+\frac{sX+tZ}{\sqrt2}\right],
\qquad s,t\in\{-1,1\},
\tag{8}
\]

give \(F_+^*(\rho_{s,t})=st\omega\eta/8\).

For a general Hermitian \(A_+\), the difference from (7) is affine in the Bloch coordinates. Its alternating sum over (8) vanishes. Therefore

\[
\sum_{s,t}stF_+(\rho_{s,t})=\frac{\omega\eta}{2},
\]

which forces \(\max_{s,t}|F_+(\rho_{s,t})|\geq\omega\eta/8\). This proves the lower bound without any positivity relaxation that could invalidate it.

For uniqueness when \(\eta>0\), write \(A_+-A_+^*=\beta_0I+\beta_xX+\beta_yY+\beta_zZ\). Attaining the lower bound forces every one of the four inequalities in the alternating sum to saturate. Thus the affine correction vanishes at all four states, giving \(\beta_0=\beta_x=\beta_z=0\). If \(\beta_y\neq0\), take a small \(y\) with its sign and \(x=z=\sqrt{(1-y^2)/2}\). The new value is \((\omega\eta/8)(1-y^2)+|\beta_y||y|\), strictly above the optimum for sufficiently small nonzero \(y\). Hence \(\beta_y=0\). At \(\eta=0\), zero bias for all states directly forces \(A_+=G/2\). The minus outcome follows by changing the sign of \(\eta\). \(\square\)

### 2.3 Necessary output energy range

If the output Hamiltonian has spectrum in \([a,b]\), complete positivity gives

\[
aE_+\leq A_+\leq bE_+.
\]

For \(\eta<1\), the eigenvalues of the optimal conditional compression are

\[
\operatorname{spec}\left(E_+^{-1/2}A_+^*E_+^{-1/2}\right)
=\left\{g_0\pm\frac{\omega}{2\sqrt{1-\eta^2}}\right\}.
\tag{9}
\]

Consequently every optimum-attaining apparatus obeys

\[
\boxed{b-a\geq\frac{\omega}{\sqrt{1-\eta^2}}.}
\tag{10}
\]

One way to verify (9) is to calculate \(\det(A_+^*-\lambda E_+)=[(1-\eta^2)(g_0-\lambda)^2-\omega^2/4]/4\). This is a necessary range bound. It is not asserted to be the optimum apparatus-resource bound once all dilation and conservation constraints are added.

For any full-rank effect, abstract complete positivity alone permits arbitrary Hermitian \(A\): take the outcome map with Kraus operator \(\sqrt E\) and output Hamiltonian \(E^{-1/2}AE^{-1/2}\). Both binary outcomes can be placed in orthogonal output sectors. Section 3 removes the concern that this abstract construction merely assigns a convenient output Hamiltonian by providing an actual finite conserved-energy apparatus.

### 2.4 The sharp endpoint is singular

At \(\eta=1\), \(E_+\) is rank one. Every Kraus operator of this outcome vanishes on the orthogonal input ray. Therefore the normalized complete output is independent of the input whenever this outcome occurs, and \(A_+=aE_+\) for a scalar \(a\).

Without imposing ensemble energy conservation, the best scalar is \(a=g_0\). Symmetry under \(z\mapsto-z\) proves this: for fixed \(x,|z|\), the larger absolute bias for the two signs is \(p_+(|a-g_0|+\omega|z|/2)\). The remaining maximization gives

\[
\inf_a\sup_\rho |F_+(\rho)|
=\frac{\omega}{4}\max_{x^2+z^2\leq1}|(1+x)z|
=\frac{3\sqrt3}{16}\omega.
\tag{11}
\]

The maximum is attained at \(x=1/2\), \(z=\pm\sqrt3/2\).

With complete-output **ensemble mean-energy conservation**, a binary exact sharp \(X\) instrument is impossible in this model: both \(A_\pm\) must be scalar multiples of their rank-one effects, so \(A_++A_-\) lies in \(\operatorname{span}\{I,X\}\), whereas \(G\) has a nonzero \(Z\) component. Equation (11) is therefore an unrestricted-instrument comparison, not the value of an optimization over conserving sharp instruments. That latter feasible set is empty. The diverging range (10) prevents a finite-resource limit from evading this distinction.

## 3. Finite apparatus for an ordinary arbitrary input

### 3.1 Preparation and gate

Take a system qubit \(S\), a reference qubit \(R\), and a finite work ladder \(W\), with

\[
H_S=\omega|1\rangle\langle1|,
\quad H_R=\omega|1\rangle\langle1|,
\quad H_W=\omega\sum_{n=0}^{N}n|n\rangle\langle n|,
\quad H_0=H_S+H_R+H_W.
\tag{12}
\]

The ordinary input is \(\rho_S\otimes|1\rangle\langle1|_R\otimes|w\rangle\langle w|_W\), where

\[
|w\rangle=\sum_{n=0}^{N-1}c_n|n\rangle,
\quad c_n\in\mathbb R,
\quad \sum_nc_n^2=1,
\quad c_n=c_{N-1-n}.
\tag{13}
\]

Define \(|w^+\rangle=\sum_{n=0}^{N-1}c_n|n+1\rangle\) and

\[
\eta=\langle w|w^+\rangle=\sum_{n=0}^{N-2}c_nc_{n+1}.
\]

Let \(U\) act trivially when \(S=0\). When \(S=1\), swap the disjoint pairs \(|1\rangle_R|n\rangle_W\) and \(|0\rangle_R|n+1\rangle_W\), for \(0\leq n<N\); leave the two remaining endpoint states fixed. This is a genuine unitary on the entire finite Hilbert space, and each swapped pair has equal energy. Thus \([U,H_0]=0\).

For an unknown pure input,

\[
U(\alpha|0\rangle+\beta|1\rangle)|1\rangle|w\rangle
=\alpha|0,1\rangle|w\rangle
+\beta|1,0\rangle|w^+\rangle.
\tag{14}
\]

The formula extends linearly to every mixed input, including a system entangled with an untouched ancilla. It does not presume access to, or knowledge of, \(\alpha\) and \(\beta\).

### 3.2 Relational readout and exact energy effects

On \(SR\), define

\[
P=|01\rangle\langle01|+|10\rangle\langle10|,
\quad K=|01\rangle\langle10|+|10\rangle\langle01|,
\quad P_\pm=\frac{P\pm K}{2}.
\tag{15}
\]

The complement \(I-P\) is never occupied after (14); it can be included as a zero-probability third outcome to define the full projector-valued instrument. Both \(P_\pm\) commute with \(H_0\). Applying these projectors gives precisely the ordinary-input effects (1).

By reflection symmetry of the real coefficients,

\[
\mu_W=\langle w|H_W|w\rangle=\frac{N-1}{2}\omega,
\qquad
\langle w|H_W|w^+\rangle
=\left(\mu_W+\frac{\omega}{2}\right)\eta.
\tag{16}
\]

The second identity pairs overlap terms at ladder indices \(n\) and \(N-n\). The input energy operator is

\[
G=(\mu_W+\omega)I+H_S
=g_0I-\frac{\omega}{2}Z,
\qquad g_0=\mu_W+\frac32\omega.
\]

The instrument energy effects are exactly (5)–(6). For every input,

\[
p_\pm=\frac{1\pm\eta x}{2},\qquad
\langle H_0\rangle_\pm
=g_0-\frac{\omega z}{2(1\pm\eta x)},
\tag{17}
\]

\[
\Delta_\pm=\pm\frac{\omega\eta xz}{2(1\pm\eta x)},
\qquad p_\pm\Delta_\pm=\pm\frac{\omega\eta xz}{4}.
\tag{18}
\]

For \(\eta<1\), both probabilities are strictly positive. There is no inconclusive branch. The relational projectors are exactly repeatable. This is not a claim that the physical system observable \(X_S\) is sharply or exactly repeatably measured.

More strongly, let \(\Pi_E\) denote any energy spectral projector of \(H_0\). Since both the gate and the readout projectors commute with \(H_0\),

\[
\sum_{a=\pm}\operatorname{tr}[\Pi_E\mathcal J_a(\rho)]
=\operatorname{tr}[\Pi_E(\rho\otimes|1,w\rangle\langle1,w|)].
\tag{19}
\]

Thus ignoring outcomes preserves the entire energy distribution, not just its mean. Nevertheless (18) is generally nonzero. This explicitly demonstrates the distinction between conserved energy statistics and a conditional update of their mean.

### 3.3 Accuracy and resources

The standard finite-ladder sine state

\[
c_n=\sqrt{\frac{2}{N+1}}\sin\frac{\pi(n+1)}{N+1}
\tag{20}
\]

gives \(\eta=\cos[\pi/(N+1)]\). This sine optimization is established prior work, specifically Navascués–Popescu, Section 5.3 and Appendix E; it is not a discovery of this project. [R1]

All \(0\leq\eta<1\) are realizable with finite symmetric real coefficients. Choose \(N\geq3\) with the sine overlap at least the desired value. The normalized symmetric endpoint vector \((|0\rangle+|N-1\rangle)/\sqrt2\) has overlap zero. A continuous normalized interpolation to the positive sine vector has continuous overlap and reaches every intervening value by the intermediate value theorem.

The reachable output spectrum lies in \([\omega,(N+1)\omega]\), so its span is \(N\omega\). For (20), the necessary span from (10) is \(\omega\csc[\pi/(N+1)]\). The explicit construction is within an asymptotic factor \(\pi\) of that necessary bound. This comparison does not establish globally optimal ladder dimension or mean work energy.

## 4. Autonomous implementation of the preparation gate

The finite gate above can be implemented without a prescribed external gate time. Equation (21) first provides a complete Hamiltonian for the preparation stage. Sections 4.1 and 4.2 then add explicitly chosen stochastic dynamics, with the last construction also including the pointer.

Let \(A=A^\dagger\) satisfy \(e^{-iA}=U\) and \([A,H_0]=0\). Such a logarithm exists by simultaneous block diagonalization. Here \(U=U^\dagger\) and \(U^2=I\), so one can take \(A=\pi(I-U)/2\).

Add a clock coordinate \(Q\in\mathbb R\) with momentum \(P_c\), mass \(m>0\), and free Hamiltonian \(P_c^2/(2m)\). Choose a smooth real function \(F(q)\) equal to zero sufficiently far left and one sufficiently far right. Its derivative has compact support. Define the multiplication unitary

\[
C(q)=e^{-iAF(q)},\qquad
H_{\rm free}=H_0+\frac{P_c^2}{2m},
\]

\[
\boxed{
H=C H_{\rm free}C^\dagger
=H_0+\frac{[P_c+\hbar A F'(Q)]^2}{2m}.
}
\tag{21}
\]

This Hamiltonian is self-adjoint on the unitarily transformed free domain and bounded below. The square includes the derivative terms and the \(A^2(F')^2\) term; omitting either would change the model. The Hamiltonian is constant in time and equals the free Hamiltonian outside the clock interaction region.

For incoming clock wave packets with strictly positive momentum, the wave operators are

\[
\Omega_-=C,\qquad \Omega_+=CU^\dagger,
\]

on that scattering sector. To see this, insert \(e^{iHt}=Ce^{iH_{\rm free}t}C^\dagger\) in the wave-operator definition. Under free motion a positive-momentum packet goes to the left as \(t\to-\infty\) and to the right as \(t\to+\infty\). The conjugated multiplication operator therefore approaches respectively \(I\) and \(U^\dagger\), strongly on the positive-momentum subspace. Hence

\[
S=\Omega_+^\dagger\Omega_-=U.
\tag{22}
\]

The outgoing clock momentum distribution is unchanged, there is no reflected component in this sector, and the internal gate is exact in the scattering limit. A rigorous dense class can be taken as smooth momentum wave packets supported on compact intervals strictly inside \((0,\infty)\), with extension by continuity. No finite-time packet can simultaneously have compact support in position and momentum; exact finite-time switching is not claimed.

Equation (21) closes the classical-clock energy-accounting gap for this gate. It uses a deliberately engineered matrix-valued coupling involving the whole internal operator \(A\). A microscopic local implementation for a large device is not supplied. Equation (21) alone contains no irreversible record law. The following constructions impose particular stochastic laws; appending a projective readout at a chosen time would not meet that requirement.

### 4.1 Conjugated collapse operator through the scattering region

A specified stochastic law can be made consistent with the complete preparation Hamiltonian. Set \(K_0=U^\dagger K U\), where \(K\) is the outgoing relational operator from (15), and define

\[
L=C K_0 C^\dagger.
\tag{22a}
\]

Since \([K_0,H_0]=0\) and \(K_0\) acts only on internal variables, \([L,H]=C[K_0,H_{\rm free}]C^\dagger=0\). The informative equation (27), with \(K\) replaced by \(L\), is a well-defined bounded-noise model. Its ensemble generator preserves every spectral projector of the full Hamiltonian (21): \(\mathcal L^*f(H)=0\). The operator approaches \(K_0\) upstream and \(K\) downstream. It is already active upstream, depends on the engineered device, and generally acts jointly across its internal degrees of freedom. Neither it nor its rate is derived from universal physics. The construction provides a consistent chosen collapse law through the gate, not a way to infer collapse from unitary dynamics.

### 4.2 Finite clock and autonomous pointer with an ordinary product input

The scattering construction assumes asymptotic incoming states. A finite clock variant closes a different gap: it gives an exact independent initial preparation at a finite time, and includes the pointer interaction in the total Hamiltonian.

Let \(c\) be a qubit clock, \(\Omega>0\), and let \(Q_p,P_p\) be a pointer pair. Define the fixed controlled unitary

\[
\mathcal C=|0\rangle\langle0|_c\otimes I
+|1\rangle\langle1|_c\otimes U,
\]

\[
H_b=H_0+\hbar\Omega X_c+\frac{P_p^2}{2m}+\kappa K_0P_p,
\qquad
H_{\rm all}=\mathcal C H_b\mathcal C^\dagger,
\qquad L_{\rm all}=\mathcal C K_0\mathcal C^\dagger.
\tag{22b}
\]

Here \(K_0\) is independent of the clock. All unspecified tensor identities are understood. The preparation is exactly

\[
\rho_S\otimes|1,w\rangle\langle1,w|_{RW}
\otimes|0\rangle\langle0|_c\otimes|\chi\rangle\langle\chi|_p.
\tag{22c}
\]

Because \(\mathcal C\) is identity on the initial clock sector, this is a genuine product preparation for arbitrary \(\rho_S\), not a disguised correlated input. Let the pointer momentum distribution be even, with support \(|p|<p_{\max}<m\kappa\), and finite kinetic energy.

The bounded-below property follows from

\[
\frac{P_p^2}{2m}+\kappa K_0P_p
=\frac{(P_p+m\kappa K_0)^2}{2m}-\frac{m\kappa^2}{2}K_0^2,
\]

with \(\|K_0\|\leq1\). Thus \(H_b\geq\min H_0-\hbar\Omega-m\kappa^2/2\), and conjugation preserves this lower bound. On its free-domain realization it is self-adjoint. Also \([H_b,K_0]=0\), hence \([H_{\rm all},L_{\rm all}]=0\) strongly. Under the informative SSE (27) for this pair, the ensemble preserves the entire spectral distribution of **\(H_{\rm all}\)**, including the clock hopping and pointer coupling. This is stronger than preserving the bare \(H_0\) during a prescribed sequence.

In the \(\mathcal C^\dagger\) frame the clock evolves independently, the noise measures \(K_0\), and the pointer velocities in its two occupied sectors are \(p/m\pm\kappa\). These sectors have initial probabilities \((1\pm\eta x)/2\). The plus-sector population obeys the bounded martingale equation \(dp_+=4\sqrt\gamma p_+(1-p_+)dW\); its almost-sure limit lies in \(\{0,1\}\), with Born probabilities. The pointer velocity supports have opposite signs, so its coarse position records become disjoint asymptotically. At times \(t_n=(\pi/2+n\pi)/\Omega\), the clock is exactly in sector one, where the selected internal observable is \(UK_0U^\dagger=K\). The clock later recurs; permanent halting or finite-time exact collapse is not claimed. The globally conserved branch label and the separating pointer remain the specified records.

For completeness, boundedness makes the population martingale converge. Its quadratic variation has finite expectation, whereas any limiting value strictly between zero and one would force infinite quadratic variation. Its mean therefore gives the stated Born probabilities. The ontic state in this specified model is the stochastic joint quantum state; the record is the limiting occupied coarse pointer sector, equivalently \(R_\infty=\lim\langle L_{\rm all}\rangle\in\{-1,1\}\). This is a declared collapse ontology, not an inference from the average channel. Mixed inputs obey the equivalent normalized equation

\[
d\rho=-\frac{i}{\hbar}[H_{\rm all},\rho]dt
+\gamma\left(L_{\rm all}\rho L_{\rm all}-\tfrac12\{L_{\rm all}^2,\rho\}\right)dt
+\sqrt\gamma\left(\{L_{\rm all},\rho\}-2\operatorname{tr}(L_{\rm all}\rho)\rho\right)dW.
\tag{22d}
\]

It can also be obtained by purifying the input and leaving the purifier untouched. No input-dependent choice of Hamiltonian, collapse operator, or rate is made.

All interaction energies are included from the beginning. On (22c), the clock hopping and pointer interaction have zero mean, because \(\langle X_c\rangle=\langle P_p\rangle=0\). The initial mean operator is therefore \(G+\langle P_p^2/(2m)\rangle I\). Conditional means after selection have the same additional constant; the conditioning bias remains (18). The spectral ensemble conservation statement follows from commutation with \(H_{\rm all}\), not from these vanishing mean terms. Individual conditional energy distributions generally change because the ordinary input is not energy-balanced across outcomes.

This is a complete **device-specific stochastic model** for the listed preparation, dynamics, asymptotic records, and probabilities. Its collapse operator acts immediately on the chosen internal system, may be nonlocal, and is explicitly postulated. It has no universal rule deciding which laboratory degrees of freedom define \(U\), \(K_0\), or \(\gamma\). It therefore closes a preparation-and-bookkeeping gap while leaving the central PC-308 problem open.

## 5. Extension to finite-dimensional logical systems

The energy-shell encoding itself is not restricted to qubits or equally spaced physical levels. Let \(H_S=\sum_{j=0}^{d-1}E_j|j\rangle\langle j|\), with \(E_0=0\). Add \(d-1\) finite reference ladders with energies \(E_jr_j\), \(r_j=0,\ldots,M\). For labels \(\mathbf n\in\{1,\ldots,M\}^{d-1}\), let \(\mathbf e_0=0\) and \(\mathbf e_j\) be the unit vector in reference coordinate \(j\). Define

\[
V|j\rangle=\sum_{\mathbf n}c_{\mathbf n}
|j\rangle|\mathbf n-\mathbf e_j\rangle.
\tag{23}
\]

For fixed \(\mathbf n\), every displayed logical basis vector has total energy \(\sum_{k=1}^{d-1}E_kn_k\). Distinct labels have orthogonal code subspaces, even if accidental energy degeneracies occur. Thus

\[
V^\dagger f(H_S+H_R)V
=\left(\sum_{\mathbf n}|c_{\mathbf n}|^2 f\left[\sum_kE_kn_k\right]\right)I
\tag{24}
\]

for every function on the finite spectrum. Every logical operator can be copied into every label block, giving a corresponding energy-commuting relational operator. Rational commensurability of the gaps is unnecessary.

This construction does not say that the physical reduced state of \(S\) is the original logical state. For product sine coefficients with single-coordinate neighbor overlap \(r=\cos[\pi/(M+1)]\), its coherences are multiplied by \(r\) between level zero and a nonzero level, and by \(r^2\) between two distinct nonzero levels. The energy-shell code is an approximate physical-state encoding with exact logical observables. General reference-frame encodings and conservation restrictions have established literature; (23) is an explicit construction for this note, not a claim of a new general reference-frame theory. [R1]

There is a simple preparation obstruction if one demands exact pure encoding with a fixed uncorrelated complement and an unchanged additive endpoint energy. Any isometric channel with pure output \(V|\psi\rangle\) has a constant complementary state: linearity applied to superpositions forces the environment vectors associated with distinct basis vectors to agree. Equation (24) then makes final mean energy independent of \(|\psi\rangle\). The initial independently prepared input has mean \(\langle\psi|H_S|\psi\rangle+\text{constant}\), which varies. Such a preparation cannot conserve endpoint mean energy for every input unless \(H_S\) is scalar. The work state retained in (14) is a constructive escape: it keeps input-dependent energy correlations instead of discarding them into a fixed complement.

## 6. Can a universal collapse law now be selected?

### 6.1 Energy alone cannot select the relational record

An operator of the form \(f(H)\) acts as a scalar within each exact energy eigenspace. The logical alternatives in (23) occupy the same such blocks. A stochastic collapse driven only by functions of energy therefore cannot distinguish them. Pearle's 2003 analysis directly established the analogous failure of energy-driven collapse for macroscopic outcome branches sharing energy spectra. It is prior art, not a new exclusion principle. [R2]

A symmetry formulation makes the missing structure explicit. On a degenerate energy block of dimension \(d\), assume that a finite collection of preferred record effects is selected solely from \(H\), covariantly under all basis rotations in that block. The connected group \(U(d)\) cannot continuously permute a finite set nontrivially. Each effect must therefore commute with all \(U(d)\), hence be scalar. A nontrivial selector needs extra physical structure, such as spatial density, a distinguished configuration, or an independently specified record ontology. This restricted argument does not exclude continuous families of outcomes or theories with additional physical variables.

### 6.2 Strict locality and exact mean-energy preservation

The prior round already proved the following obstruction; it is retained here only as a regression check. In finite dimension, for Hermitian Markovian noise operators,

\[
\mathcal L^*(H)=i[B,H]-\frac12\sum_\alpha[L_\alpha,[L_\alpha,H]]=0
\]

implies

\[
0=\operatorname{tr}[H\mathcal L^*(H)]
=-\frac12\sum_\alpha\|[L_\alpha,H]\|_2^2.
\tag{25}
\]

Every \(L_\alpha\) must commute with \(H\), and then \(B\) must as well. This requires only ensemble mean-energy preservation for all states; it does not demand branchwise equality of energy expectations.

For an open transverse-field Ising chain with all transverse fields and neighbor couplings nonzero, every operator supported within a proper contiguous interval and commuting with \(H\) is scalar. The outside boundary operator first forces commutation with the endpoint \(Z\); the nonzero transverse field then forces commutation with endpoint \(Y\), making that endpoint trivial. Repeating strips the whole support. Arbitrary longitudinal fields do not change this argument. Thus strictly local Hermitian collapse sources cannot be simultaneously nontrivial and exactly mean-energy-preserving in that model. The proof and coherent edge-mode escape were already given in `round_002/measurement/APPARATUS_FRONTIER.md`.

The limitation matters. With non-Hermitian jumps on a three-level system, it fails: take \(H=\operatorname{diag}(0,1,2)\), \(L_0=|0\rangle\langle1|\), and \(L_2=|2\rangle\langle1|\). Their Lindblad generator has \(\mathcal L^*H=0\) but \(\mathcal L^*H^2=2|1\rangle\langle1|\). It preserves the mean through balanced upward and downward transfers, while changing energy fluctuations. This is a concrete escape from the Hermitian-noise theorem, not an exactly energy-conserving trajectory model or a universal record dynamics.

For arbitrary jumps, preservation of both \(H\) and \(H^2\) again forces energy commutation through

\[
\mathcal L^*(H^2)-\mathcal L^*(H)H-H\mathcal L^*(H)
=\sum_\alpha[L_\alpha,H]^\dagger[L_\alpha,H].
\tag{26}
\]

Accordingly a successful physical extension must make an explicit choice: admit energy exchange with included extra degrees of freedom; allow quantified violations of the reduced-system conservation criterion; use nonlocal or non-Markovian rules; or supply a different ontology. The present construction does not choose and validate one of these at universal scope.

### 6.3 A master equation does not specify the physical outcome record

For a Hermitian observable \(K\), the informative nonlinear equation

\[
d|\psi\rangle=\left[-\frac{iH}{\hbar}dt
-\frac{\gamma}{2}(K-\langle K\rangle)^2dt
+\sqrt\gamma(K-\langle K\rangle)dW\right]|\psi\rangle
\tag{27}
\]

has the same averaged dephasing generator as phase-only random-unitary noise,

\[
d|\psi\rangle=\left[-\frac{iH}{\hbar}dt
-\frac{\gamma}{2}K^2dt-i\sqrt\gamma KdW\right]|\psi\rangle.
\tag{28}
\]

The first can select \(K\) branches when the relevant conditions hold. The second preserves their weights and randomizes phases. Therefore the average channel does not settle which trajectory is physically real. Diffusive-unraveling freedom is established, and the recent Gaona-Reyes–Altamura–Bassi paper directly studies why nonlinear trajectory quantities do not provide a free operational discriminator. [R3,R4]

For clarity, the elementary operational statement used here is narrower than equality of single-time density matrices. Suppose two models induce the **same completely positive step maps for every allowed intervention**, with the same fresh-environment Markov assumption, and the putative underlying record is inaccessible. Any finite adaptive system-and-ancilla protocol then has identical outcome probabilities: compose the same step maps with the same intervention instruments and take the final trace. This follows by induction. It need not hold for different multi-time process tensors merely sharing one-time marginals, for accessible environmental records, or for feedback on different records.

Declaring the signal \(dY=2\sqrt\gamma\langle K\rangle dt+dW\) fundamental would supply additional ontology and an instrument. It would also require rules selecting \(K\), \(\gamma\), its spatial organization, its backreaction and energy accounting, and how ordinary material records couple to that signal. Equation (27) alone does not derive these. Adding them by hand is the established type of move made in collapse models. GRW and CSL explicitly supplied universal stochastic dynamics; Bohm supplied additional configuration variables and their law. Those are existing frameworks with their own assumptions and tests, not new results of this work. [R5–R7]

## 7. Composability, observable predictions, and remaining obligations

The finite instrument is completely positive, extends to entangled spectators by the identity map, and has a trace-preserving sum. It therefore cannot be used for signalling to an isolated remote system when local outcomes are ignored. Conditional remote states may change, but communicating which condition occurred requires an ordinary classical message. This is an operational non-signalling statement for the finite quantum instrument, not a relativistic completion of a collapse theory.

Independent fresh devices compose in the usual quantum-instrument way. Reusing the same work ladder requires retaining its changed joint state and correlations. A repeated-use stationary accuracy claim is not made. Nor does an arbitrary number of approximate reference-frame encodings imply a fixed-resource universal device.

The explicit testable apparatus relations are (1), (17), and (19). Tomography of the effective effects gives \(\eta\); the four tilted inputs (8) saturate the weighted bias; conditioning an energy readout of the complete finite output tests (17); ignoring the record tests preservation of every energy population. Initial mean energy can be calibrated on separately prepared runs. These are standard-quantum-mechanical predictions and can be tested without interpreting the conditional difference as a literal trajectory energy transfer. Measuring initial energy in the same run generally disturbs the phase reference and changes the protocol.

The physically central obligations still open are:

1. A universal choice of record variables and dynamics, including their rate and spatial organization, with no external readout postulate inserted at the decisive step.
2. One universally applicable dynamics that covers preparation, amplification, record formation, and environmental interactions. Section 4.2 supplies a complete specified apparatus model, but its engineered choice of noise observable does not supply that universal extension.
3. Microscopic implementation of the engineered scattering coupling and its extension beyond specially controlled finite apparatuses.
4. Quantified experimentally viable deviations if objective collapse is adopted, and a relativistic formulation with appropriate locality and causality properties.
5. A novelty review of the exact minimax formulation, endpoint statement, and their explicit attaining dilation. Related finite-reference constructions are already well developed.

The smallest constructive change made here is to retain a finite work system carrying the input-dependent energy information. It removes the ordinary-input obstruction to the approximate relational instrument. The next missing ingredient is a physical law for records, not another adjustment of the ladder overlap.

## 8. Verification and provenance

Run `python verify_measurement_003.py` with NumPy and SymPy. The script writes `RESULTS.json` and checks:

- The symbolic weighted bias, generalized-eigenvalue equation, and sharp-endpoint maximum.
- Six finite ladders, with support sizes 1, 2, 3, 5, 8, and 12: unitary gate, commuting energy operators, trace-preserving instrument, exact effects and energy effects, relational repeatability, and every energy spectral projector.
- Four saturating inputs and 200 deterministic random Bloch states per outcome and ladder.
- Proper-prefix commutants of an interacting five-site chain, as a regression check of the prior-round local theorem.
- The non-Hermitian three-level counterexample distinguishing mean-energy preservation from spectral preservation.
- The finite-clock dressed collapse construction at several pointer momentum values, including commutation with the full interaction Hamiltonian, its full energy spectral projectors, input factorization, and Born effects.

All checks passed; the largest recorded finite-construction error was approximately \(1.95\times10^{-14}\). The continuum scattering identity is proved analytically above; it is not certified by these finite-matrix tests. Likewise the general \(d\)-level encoding proof is algebraic, not established by the qubit test suite.

The downloaded source PDFs and extracted text are working copies, not intended publication artifacts. `sources/retrieval_manifest.json` records URL, byte length, and SHA-256 for reproducibility. This note paraphrases prior sources and does not reproduce their text or figures.

## References and read scope

**[R1]** Miguel Navascués and Sandu Popescu, *How energy conservation limits our measurements*, Phys. Rev. Lett. **112**, 140502 (2014), [arXiv:1211.2101v3](https://arxiv.org/abs/1211.2101). Full primary preprint retrieved. Sections 3 and 5.3 and Appendix A inspected in this round; Appendix E finite-path optimization is directly pertinent. Energy-conserving POVMs, finite coherent batteries, and sine-optimal states are established here.

**[R2]** Philip Pearle, *Problems and Aspects of Energy-Driven Wavefunction Collapse Models*, Phys. Rev. A **69**, 042106 (2004), [arXiv:quant-ph/0310086](https://arxiv.org/abs/quant-ph/0310086). Full primary PDF retrieved; the common-spectrum and permanent-record arguments in Section IV inspected. This directly overlaps the attempted energy-only route.

**[R3]** H. M. Wiseman and L. Diósi, *Complete parameterization, and invariance, of diffusive quantum trajectories for Markovian open systems*, [arXiv:quant-ph/0012016](https://arxiv.org/abs/quant-ph/0012016), [DOI:10.1016/S0301-0104(01)00296-8](https://doi.org/10.1016/S0301-0104(01)00296-8). Primary PDF retrieved; introduction and unraveling interpretation inspected. The master-equation/trajectory distinction is established prior work.

**[R4]** J. L. Gaona-Reyes, D. G. A. Altamura and A. Bassi, *Theoretical limits of protocols for distinguishing different unravelings*, Phys. Rev. Research **7**, 043295 (2025), [DOI:10.1103/6qnt-t3wl](https://doi.org/10.1103/6qnt-t3wl). Publisher abstract, references, and correction notice read. Published 15 December 2025; the publisher lists a correction dated 30 January 2026. The full corrected derivation was not independently audited here. Its conclusions overlap the operational distinction above.

**[R5]** G. C. Ghirardi, A. Rimini and T. Weber, *Unified dynamics for microscopic and macroscopic systems*, Phys. Rev. D **34**, 470 (1986), [publisher](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.34.470). Primary publisher abstract read for the scope of the existing universal stochastic model.

**[R6]** G. C. Ghirardi, P. Pearle and A. Rimini, *Markov processes in Hilbert space and continuous spontaneous localization of systems of identical particles*, Phys. Rev. A **42**, 78 (1990), [publisher](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.42.78). Primary publisher abstract read for the existing CSL construction. No new empirical status claim is inferred from this historical paper.

**[R7]** David Bohm, *A Suggested Interpretation of the Quantum Theory in Terms of “Hidden” Variables. I*, Phys. Rev. **85**, 166 (1952), [publisher](https://journals.aps.org/pr/abstract/10.1103/PhysRev.85.166). Primary publisher abstract read. Cited to acknowledge the established alternative of additional physical variables, not as evidence that the present proposal has solved its own universal-law gap.

**[R8]** M. Hamed Mohammady and Alessandro Romito, *Conditional work statistics of quantum measurements*, Quantum **3**, 175 (2019), [publisher](https://quantum-journal.org/papers/q-2019-08-19-175/), [arXiv:1809.09010v6](https://arxiv.org/abs/1809.09010). Primary PDF retrieved; the definitions around Eqs. (14)–(15) and full-work conservation discussion inspected. This is the direct prior source for distinguishing conditional energy on both sides from a conditional final mean minus an unconditional initial mean.
