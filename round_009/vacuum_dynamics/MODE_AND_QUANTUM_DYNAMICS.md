# Matter dynamics in the volume-time model

## Result and status

This note closes a specific gap in round008: matter is allowed to change in time and to entangle with the volume, rather than being represented only by a static Casimir potential.

There are three completed results:

1. An exact time-dependent homogeneous-mode solution gives finite-mass particle production, including a uniform stable-regime bound.
2. The exact coupled differential operator identifies which vacuum-bundle packets permit Hamiltonian differentiation. It gives explicit admissible differentiable packets and shows why a divergent unweighted Born-Oppenheimer source need not imply a divergent inverse-gap correction.
3. A finite coupled geometry–oscillator model has unitary evolution, an exact constant-shift identity, and a proved all-time heavy-mode excitation bound. A second calculation retains the original mode ground energy, so the first calculation's calibration is not mistaken for a permissible field-theory counterterm.

The accompanying [kinetic-threshold note](KINETIC_THRESHOLD.md) obtains the first time-derivative correction of the full torus scalar and proves its state-tail asymptotics. These are scoped minisuperspace and effective-field results. They do not select a cosmological state or solve Physics Commons PC109.

A subsequent [raw-band extension](RAW_BAND_THEOREM.md) proves an all-time excitation theorem for the unsubtracted finite Hamiltonian itself, using ordered ground/excited bands. It removes the calibration assumption from that stronger finite-model statement.

## 1. Conventions and the exact shift identity

Take a unit-coordinate cubic three-torus with flat FLRW metric, scale factor \(a\), physical volume \(v=a^3>0\), lapse \(N\), proper time \(d\tau=Ndt\), and prescribed four-volume time \(dT=Nv\,dt\). A prime is \(d/dT\); a dot is \(d/d\tau\). Consequently

\[
v'=3H,\qquad H=\dot a/a.
\]

We retain round008's ordering and positive Hilbert-space norm. Write

\[
\alpha=\frac{3}{4M_{\rm Pl}^2},\qquad
H_g=-\alpha p_v^2+B=\alpha\partial_v^2+B.
\tag{1}
\]

The negative gravitational kinetic energy does not make the Hilbert-space norm indefinite. Its self-adjoint domain and its lower-boundedness are separate questions. The volume-time framework and the need for boundary prescriptions have established precedents; no novelty is claimed for them [Daughton–Louko–Sorkin 1993; Buchmüller–Dragon 2022, as documented in round008].

A real scalar Fourier oscillator with coordinate \(q\) and comoving magnitude \(k\) has

\[
L_{k,T}=\frac{v^2}{2}(q')^2-\frac{\omega_k(v)^2}{2}q^2,\qquad
\omega_k(v)^2=m^2+k^2v^{-2/3},
\]
\[
h_k(v)=\frac{p_q^2}{2v^2}+\frac{\omega_k(v)^2q^2}{2}.
\tag{2}
\]

Its volume-time oscillator frequency is \(\Omega_k=\omega_k/v\); its normalized ground-state Gaussian has width \(\gamma_k=v\omega_k\). Formula (2) follows directly from the proper-time scalar Lagrangian \(v(\dot q^2-\omega_k^2q^2)/2\), using \(dT=v\,d\tau\).

**Shift theorem.** Suppose a coupled Hamiltonian \(H_0\) has been given a self-adjoint realization on a specified positive Hilbert space, and the domain is held fixed under addition of a real constant \(B\). Then

\[
H_B=H_0+BI,\qquad
e^{-iH_BT}=e^{-iBT}e^{-iH_0T}.
\tag{3}
\]

This holds for every Hilbert-space initial vector, including vectors outside the operator domain. Thus all density matrices, volume probabilities, matter–volume entanglement measures, and fixed-operator expectation values are unchanged. The same identity applies to a well-defined time-dependent propagator when the added term is a scalar function of time, with the phase replaced by its integral.

Neither a time-dependent vacuum basis nor particle creation invalidates (3). Its hypotheses do not cover a \(B\)-dependent boundary condition, an altered initial state, or a mass-dependent nonconstant threshold potential. Equation (3) does not determine the curvature distribution of the initial state.

## 2. Exact time-dependent homogeneous oscillator

For \(k=0\), put \(x=\sqrt{mv}\,q\) and transform wavefunctions unitarily to \(L^2(dx)\). Let

\[
D=x\partial_x+\frac12=\frac{a^2-a^{\dagger2}}2,\qquad D^\dagger=-D.
\]

On a prescribed de Sitter trajectory \(v(\tau)=v_0e^{3H\tau}\), the moving instantaneous basis has the time-independent Hamiltonian

\[
h_{\rm move}=m\left(N+\frac12\right)-icD,\qquad c=\frac{3H}{2}.
\tag{4}
\]

The Heisenberg equations for the dimensionless quadratures are

\[
\frac d{d\tau}\binom{x}{p}
=A\binom{x}{p},\qquad
A=\begin{pmatrix}c&m\\-m&-c\end{pmatrix},\qquad
A^2=-(m^2-c^2)I.
\]

Start in the instantaneous oscillator vacuum at \(\tau=0\). Its final instantaneous occupation number is exactly

\[
n(\tau)=
\begin{cases}
\displaystyle\frac{c^2}{m^2-c^2}
\sin^2\!\left(\sqrt{m^2-c^2}\,\tau\right),&m>|c|,\\[6pt]
c^2\tau^2,&m=|c|,\\[4pt]
\displaystyle\frac{c^2}{c^2-m^2}
\sinh^2\!\left(\sqrt{c^2-m^2}\,\tau\right),&m<|c|.
\end{cases}
\tag{5}
\]

The stable regime has the **all-time** bound

\[
n(\tau)\le\frac{c^2}{m^2-c^2}.
\tag{6}
\]

The evolved state is a squeezed vacuum. Its probability to remain in the final instantaneous vacuum is \(1/\sqrt{1+n}\). This statement specifies its initial and final particle convention; it is not an observer-independent de Sitter spectrum or a complete field vacuum.

The stable Hamiltonian (4) has ground quasienergy

\[
E_{\rm move,0}=\frac12\sqrt{m^2-c^2}
=\frac m2-\frac{c^2}{4m}-\frac{c^4}{16m^3}+O(c^6/m^5).
\tag{7}
\]

The second term checks the local adiabatic kinetic coefficient \(C_0=1/(16mv)\) derived in the companion note. Equation (7) is a stationary moving-basis quasienergy; an arbitrarily prepared instantaneous vacuum also has boundary transients, and its entire persistence phase is not replaced by (7).

The verifier compares (5) with two independent computations: a 44-level oscillator matrix exponential and a numerical quadrature propagator. It checks oscillatory, critical, and hyperbolic cases, vacuum persistence, and negligible occupation of the highest retained Fock levels. Those floating-point regressions support the exact derivation; they are not a proof of infinite-cutoff convergence for arbitrary parameters.

## 3. Quantum geometry gives a different correction

The normalized ground state is

\[
\phi_{0,v}(q)=\left(\frac{\gamma(v)}{\pi}\right)^{1/4}
e^{-\gamma(v)q^2/2}.
\]

It is real and has zero Berry connection. Direct Gaussian integration gives the exact quantum metric

\[
g_{vv}=\langle\partial_v0|\partial_v0\rangle
-|\langle0|\partial_v0\rangle|^2
=\frac18(\partial_v\log\gamma)^2.
\tag{8}
\]

Projecting the quantum operator \(\alpha\partial_v^2\) into this bundle therefore gives

\[
PHP=\alpha\partial_v^2+E_0(v)-\alpha g_{vv}+B.
\tag{9}
\]

The sign in (9) is negative because the gravitational kinetic operator has the opposite sign from the usual molecular kinetic operator. The relation between the Born–Huang scalar and the fast-state quantum metric is established Born–Oppenheimer geometry [Samuel 2022, sections 3 and 6]. Here the sign and oscillator metric are derived explicitly. For the zero mode,

\[
-\alpha g_{vv}=-\frac{\alpha}{8v^2}.
\tag{10}
\]

Equation (10) is **not** the coefficient of \((v')^2\) obtained by integrating out fast excitations along a prescribed history. One is a diagonal quantum differential-operator projection; the other is a gap-weighted time-derivative term. Their different dimensions and mass dependence are appropriate.

For a full scalar field, the bare sum of (8) over ultraviolet modes diverges: each sufficiently high-momentum mode has \(\partial_v\log\gamma\to2/(3v)\). No renormalized full-field Born–Huang potential is claimed here.

## 4. A precise domain test and a constructive repair

For the massive homogeneous mode, the same moving basis converts the full differential expression to

\[
H=\alpha\left(\partial_v+\frac{D}{2v}\right)^2
+\frac m v\left(N+\frac12\right)+B.
\tag{11}
\]

This is an exact unitary coordinate change, not an adiabatic approximation. In the fixed oscillator basis,

\[
D|0\rangle=-\frac{|2\rangle}{\sqrt2},\qquad
D^2|0\rangle=-\frac{|0\rangle}{2}
+\sqrt{\frac32}|4\rangle.
\]

Let \(P\) denote the instantaneous ground bundle and \(Q=1-P\). The complete off-diagonal source for a scalar packet \(\psi(v)\) is

\[
(QHP\psi)_2=\frac{\alpha}{\sqrt2}
\left(-\frac{\psi'}v+\frac{\psi}{2v^2}\right),\qquad
(QHP\psi)_4=\frac{\alpha}{4}\sqrt{\frac32}\frac{\psi}{v^2}.
\tag{12}
\]

All other components vanish.

### 4.1 The round008 packet is an allowed vector, but fails this graph-domain test

For

\[
\psi_1(v)=C_1v e^{-bv^2/2},\qquad
C_1^2=\frac{4b^{3/2}}{\sqrt\pi},
\]

equation (12) gives

\[
|(QHP\psi_1)_2|^2+|(QHP\psi_1)_4|^2
\sim\frac{7\alpha^2C_1^2}{32v^2}.
\tag{13}
\]

Its integral diverges. The full distributional action of (11) is therefore not square integrable; orthogonal fast components prevent cancellation with its ground-channel matter energy. This vector is outside the operator domain of a self-adjoint realization of this differential expression.

It remains a normalized \(L^2(dv\,dq)\) vector. A specified self-adjoint group still evolves it. The failed premise is strong Hamiltonian differentiability and the unweighted source estimate often used in a Born–Oppenheimer proof; it is not Hilbert-space admissibility.

The fast local inverse gap is a weaker test. Since the gaps of the \(|2\rangle\) and \(|4\rangle\) channels are \(2m/v\) and \(4m/v\), respectively, direct integration gives

\[
\left\|(h-E_0)^{-1}QHP\psi_1\right\|^2
=\frac{35\alpha^2b}{256m^2}.
\tag{14}
\]

Thus failure of (13) does not prove that every gap-weighted first correction is large. This is the inverse of the *local fast Hamiltonian*, not a bound for the full \(QHQ-E\) resolvent, whose gravitational kinetic term has not disappeared.

There is a third, intermediate requirement. Write \(u=QHP\psi_1\) and \(\chi=(h-E_0)^{-1}u\). Its fast-excitation energy is the positive form

\[
\langle\chi,(h-E_0)\chi\rangle
=\int_0^\infty\left(\frac{v|u_2|^2}{2m}
+\frac{v|u_4|^2}{4m}\right)dv.
\]

The integrand is asymptotic to \(11\alpha^2C_1^2/(128mv)\), so this form diverges logarithmically. The first correction is in \(L^2\), but outside the *fast-excitation form domain*. In particular, its finite norm in (14) does not establish a finite second-order Born–Oppenheimer energy. This is a statement about the positive fast-gap form; the full gravitational Hamiltonian is not being assigned an unjustified positive quadratic form.

### 4.2 Explicit differentiable initial packets

Define

\[
\psi_p(v)=
\left[\frac{2b^{p+1/2}}{\Gamma(p+1/2)}\right]^{1/2}
v^p e^{-bv^2/2}.
\tag{15}
\]

For \(p>3/2\), the dressed packet \(\psi_p(v)\phi_{0,v}(q)\) lies in the minimal graph closure of the smooth compact-support differential operator on \((0,\infty)\times\mathbb R\).

**Proof.** Near zero, all second-derivative fast-bundle channels in (11) are \(O(v^{p-2})\); their squared integral converges exactly when \(p>3/2\). The ground matter energy is \(O(v^{p-1})\), which is already integrable for \(p>1/2\). Cut the packet off below \(v=\epsilon\) with a smooth cutoff varying on a region of width \(O(\epsilon)\). The commutator terms contain one cutoff derivative times \(\partial_v\Psi\), or two cutoff derivatives times \(\Psi\). Their graph-norm error is \(O(\epsilon^{p-3/2})\), and tends to zero. A large-volume cutoff is harmless because of Gaussian decay. After both volume cutoffs, \(v\) lies in a fixed compact subset of \((0,\infty)\); smooth \(q\) cutoffs then converge in graph norm because all oscillator derivatives have uniformly Gaussian tails there. This constructs a core approximation. \(\square\)

Every self-adjoint extension of that core contains its minimal closure. Existence of extensions is consistent with the real-coefficient conjugation symmetry, which gives equal deficiency indices; a unique massive extension is not selected by this argument.

For the particularly simple choice \(p=2\), exact norms are

\[
\|QHP\psi_2\|^2=\frac98\alpha^2b^2,\qquad
\|(h-E_0)^{-1}QHP\psi_2\|^2
=\frac{33\alpha^2b}{256m^2}.
\tag{16}
\]

The intermediate fast-excitation form is also finite:

\[
\langle QHP\psi_2,(h-E_0)^{-1}QHP\psi_2\rangle
=\frac{43\alpha^2b^{3/2}}{96\sqrt{\pi}\,m}.
\tag{16a}
\]

This is an explicit repair of the differentiable **initial** state. It is not a proof that a single vacuum-bundle ansatz is preserved dynamically. A first local inverse-gap correction lowers the leading endpoint power by one. Therefore \(p=2\) alone does not guarantee that the first dressed approximation also has a finite graph norm, much less that the full expansion is uniformly valid. If only a fixed finite number of formal local corrections is considered, stronger endpoint vanishing can meet the corresponding finite set of integrability requirements; a global evolution theorem requires more.

The distinction changes the interpretation of the state-tail calculation. The \(p=2\) density has \(s=4\), so its static Casimir average has leading power \(m^{-11}\) and its first kinetic-coefficient average has leading power \(m^{-13}\). This establishes explicit families with different decoupling powers; it does not select one family.

## 5. An exactly controlled finite coupled model

To supply a genuine coupled evolution with a theorem, impose the following explicit regulator:

- \(v\in[0.4,1.8]\), with a Dirichlet geometry grid of 40 interior points.
- Ten even oscillator levels \(0,2,\ldots,18\).
- \(\alpha=0.01\), evolution interval \(T=0.08\).
- A normalized ground-channel initial packet proportional to
  \(\sin[\pi(v-0.4)/1.4]\exp[-(v-1.05)^2/(2(0.16)^2)]\).

The derivative connection is discretized by exact finite-matrix links

\[
L_j=\exp\left[\frac{D_{\rm tr}}2\log\frac{v_{j+1}}{v_j}\right].
\tag{17}
\]

They are unitary. The covariant Dirichlet Laplacian has off-diagonal blocks \(\alpha L_j/h^2\) and their adjoints, and diagonal \(-2\alpha I/h^2\). The highest oscillator level also includes

\[
-\frac{\alpha W}{4v_j^2},\qquad
W=\frac{n_f(2n_f-1)}2,
\]

which restores the difference \(P_{\rm tr}D^2P_{\rm tr}-(P_{\rm tr}DP_{\rm tr})^2\). No continuum convergence is assumed by calling these links exact: they are exact finite matrices within the declared discretization.

### 5.1 A theorem for the calibrated model

First subtract the instantaneous mode ground energy \(m/(2v)\), explicitly as a definition of a calibrated model that isolates dynamical dressing. This is not a proposed local counterterm for the complete scalar field. The finite Hamiltonian is

\[
H=mK+G,\qquad K_{j,n}=n/v_j,\qquad KP=0,\quad K\ge dQ.
\]

**Finite-model decoupling theorem.** Let \(H=mK+G\) be a finite self-adjoint matrix, \(P\) an orthogonal projector, \(Q=1-P\), \(KP=0\), \(K\ge dQ\) with \(d>0\), and \(\|G\|\le g\). For any normalized initial vector \(\psi_0=P\psi_0\),

\[
\boxed{\|Qe^{-iHt}\psi_0\|^2
\le\min\left(1,\frac{4g^2}{m^2d^2}\right)}
\tag{18}
\]

for every real time, and

\[
\boxed{\|e^{-iHt}\psi_0-e^{-iPGPt}\psi_0\|
\le\min\left(2,\frac{2g(1+|t|g)}{md}\right).}
\tag{19}
\]

**Proof.** Since \(K\psi_0=0\), \(\|H\psi_0\|=\|G\psi_0\|\le g\). Unitary evolution conserves \(\|H\psi(t)\|\), so
\(m\|K\psi(t)\|\le\|H\psi(t)\|+\|G\psi(t)\|\le2g\).
The spectral inequality for \(K\) implies
\(\|K\psi(t)\|\ge d\|Q\psi(t)\|\), proving (18).
The projected equation has source \(PGQ\psi(t)\). Duhamel's formula bounds its departure from the \(PGP\) evolution by
\(|t|g\sup_{\tau\in[0,t]}\|Q\psi(\tau)\|\). Add the final \(Q\)-component, and use the trivial norm bound 2, to obtain (19). \(\square\)

The one-dimensional link Laplacian is unitarily gauge-equivalent to the free Dirichlet Laplacian. Therefore a conservative bound is

\[
g=\frac{4\alpha}{h^2}+\frac{\alpha W}{4v_{\min}^2},
\qquad d=\frac2{v_{\max}}.
\tag{20}
\]

For the primary grid these are the exact rationals \(g=112239/3136\) and \(d=10/9\). The theorem also allows any bounded matching potential to be added to \(G\), with its norm included. A large constant \(B\) can be removed using (3) before applying the bound.

### 5.2 Computed evolution and physical phases

| \(m\) | Excited probability | All-time bound (18) | State norm error against \(PHP\) |
|---:|---:|---:|---:|
| 5 | \(6.18316\,10^{-6}\) | 1 | \(2.48660\,10^{-3}\) |
| 20 | \(2.47677\,10^{-6}\) | 1 | \(1.57378\,10^{-3}\) |
| 80 | \(1.07088\,10^{-7}\) | 0.648486 | \(3.27244\,10^{-4}\) |
| 400 | \(3.35522\,10^{-9}\) | 0.0259394 | \(5.79249\,10^{-5}\) |

The conservative theorem is much weaker than the chosen packet's observed errors; the small observed errors are not used to strengthen its bound.

At \(m=400\), the pure-state trace distance to the compressed evolution is \(5.79245\,10^{-5}\). This distance is invariant under an overall phase. The trace distances to the static-only and continuum Born–Huang Hamiltonians are \(6.12257\,10^{-5}\) and \(5.79469\,10^{-5}\), respectively. Thus the geometric correction improves this comparison after common phases are removed, although the improvement is smaller than the raw vector-norm comparison would suggest.

The reduced geometric state has purity 0.99999999333027: the exact finite evolution includes entanglement. Independently evolving with \(B=17\) gives the phase-identity residual \(1.62\,10^{-15}\).

Changing the fast cutoff from 10 to 14 even levels changes the bounded observable \(\langle v/(1+v)\rangle\) by less than \(10^{-9}\); doubling the geometry grid changes it by approximately \(1.25\,10^{-7}\). These are targeted numerical regulator comparisons, not a proof that the full field or zero-volume limit exists.

### 5.3 Retaining the mode's original ground energy

A separate finite calculation uses

\[
H_{\rm raw}=G+\frac m v\left(N+\frac12\right)
\]

without the subtraction in section 5.1. The compressed Hamiltonian retains \(m/(2v)\) as well.

| \(m\) | Excited probability | Phase-invariant distance to raw \(PHP\) | \(\langle v\rangle\) |
|---:|---:|---:|---:|
| 5 | \(6.17531\,10^{-6}\) | \(2.48502\,10^{-3}\) | 1.055905 |
| 20 | \(2.43755\,10^{-6}\) | \(1.56127\,10^{-3}\) | 1.055467 |
| 80 | \(1.53222\,10^{-7}\) | \(3.91437\,10^{-4}\) | 1.053713 |
| 400 | \(1.89275\,10^{-8}\) | \(1.37578\,10^{-4}\) | 1.044602 |

The constant-shift residual is \(4.61\,10^{-14}\). The mode's nonconstant ground energy changes the volume evolution, as expected. The \(KP=0\) theorem is not asserted for this raw model. A separate [ordered-band argument](RAW_BAND_THEOREM.md) now establishes its all-time excitation bound when \(m[5/(2v_{\max})-1/(2v_{\min})]-g>0\), retaining the ground energy in full. At \(m=400\), the exact raw-model probability upper bound is approximately 0.00274426. Neither calculation is a radiative cancellation claim.

### 5.4 Why this theorem does not finish the continuum problem

The bound \(g\) diverges as \(h^{-2}\) in the geometry-continuum limit. Removing the positive lower-volume cutoff introduces the singular differential couplings identified in section 4. Removing the oscillator and field cutoffs requires separate control. In particular, the gravitational kinetic operator is unbounded, so the finite proof's estimate \(\|G\psi(t)\|\le g\) cannot be carried over by simply using the same symbol \(g\).

Equations (18)–(20) give a complete finite-model theorem with an explicit range of validity. They do not prove a global continuum Born–Oppenheimer theorem.

## 6. Exact massless boundary sector

For the exactly massless homogeneous scalar, Fourier-transforming in \(q\) gives a conserved scalar momentum \(k\) and the exact fiber expression

\[
H_k=\alpha\partial_v^2+\frac{k^2}{2v^2}+B.
\tag{21}
\]

After reversing the overall sign, this is the attractive inverse-square problem. When \(k^2>\alpha/2\), its local solutions have powers

\[
v^{1/2\pm i\sigma},\qquad
\sigma=\sqrt{\frac{k^2}{2\alpha}-\frac14}.
\tag{22}
\]

Both vanish at \(v=0\); a value-only condition \(\psi(0)=0\) does not choose a self-adjoint extension. A relative phase, equivalently a boundary scale, remains. The inverse-square extension phase and its spectral consequences are established results [Bawin–Coon 2003, equations (13)–(18)], not a new scale-generation mechanism.

A \(B\)-independent choice preserves (3). The arbitrary boundary scale is not a prediction of the observed curvature. This exact massless fiber analysis is not promoted to a classification of the full massive coupled operator, where scalar momentum is not conserved.

## 7. What has been completed and what remains

The shift identity survives actual particle production and coupled entanglement. Finite-mass dynamics supplies corrections beyond static vacuum energy. There are explicit differentiable initial states, a norm-finite inverse-gap correction even for the old packet, and a finite model with a proved all-time decoupling estimate.

The unresolved step is a physical continuum boundary/state prescription together with a controlled renormalized coupled evolution. No rule here picks the state, the boundary scale, the torus size, or the observed small positive curvature. Formal heavy-mass limits concern the stated effective model and are not unlimited trans-Planckian predictions.

## Verification and sources

The scripts and generated JSON are listed in [README.md](README.md). Equations (5), (8), (12), (14), and (16) have independent symbolic or numerical checks. The proof of the graph-closure statement and the all-time finite-matrix theorem are mathematical arguments, not claims certified merely by passing scripts.

Full primary-source metadata and the exact sections read are in [SOURCES.json](SOURCES.json). Main new inputs are:

- Ali Kaya and Emine Şeyma Kutluk, [Adiabatic regularization of functional determinants in cosmology and radiative corrections during inflation](https://arxiv.org/abs/1509.00489), equations (4)–(16): time-dependent determinant, vacuum and boundary data, canonical field rescaling.
- Luca D'Alessio and Anatoli Polkovnikov, [Emergent Newtonian dynamics and the geometric origin of mass](https://arxiv.org/abs/1309.6354), equations (20), (26), (27): gap-weighted adiabatic mass.
- Joseph Samuel, [Born-Oppenheimer and the Geometry of Ray Space: an application to cold atoms](https://arxiv.org/abs/2208.03001), sections 3 and 6: geometric scalar potential.
- M. Bawin and S. A. Coon, [The singular inverse square potential, limit cycles and self-adjoint extensions](https://arxiv.org/abs/quant-ph/0302199), equations (13)–(18): boundary phase and scale.

The exact formulas specialized to this minisuperspace, the domain calculation, and the finite regulator bounds are derived here. Their historical novelty has not been certified.
