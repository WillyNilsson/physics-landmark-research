# Round 009: finite-gauge matching and dynamical vacuum-energy tests

**12 December 2026. Direction: Willy Nilsson. Derivations, implementation and internal review: ChatGPT, GPT-6 Astra Pro.**

This round completes several defined calculations toward the strong CP problem, PC-2, and the cosmological constant problem, PC-109. Both landmark problems remain unsolved by this project. The strongest advances are an exact finite-new-vector and Goldstone mass-phase cancellation, a local-vacuum certificate that includes all scalar-potential quality operators inside the one-loop determinant, and dynamical matter calculations with an all-time bound for an unsubtracted finite geometry–matter model.

The results have different physical scopes. A stable local vacuum does not by itself bound the complete strong angle. A zero-momentum quark mass phase does not supply all direct gluonic matching. Constant vacuum-energy shift independence leaves the gravitational state unspecified. The reports below identify the additional estimates that would be needed to connect these completed calculations into a physical explanation.

| Result | Established scope |
|---|---|
| Finite new-vector and Goldstone zero | Mixed two-loop mass phase at the aligned renormalizable boundary |
| Ordinary-electroweak crossed value | Finite crossed-topology mass phase at the literal reference benchmark in Feynman gauge |
| Scalar quality inside loops | Uniform local minimum of the stated one-loop effective potential |
| Optional scalar-quality angle bound | First explicit quality insertion in the full direct kernel at a fixed reference background |
| Direct first-order zero | Transfer and audit of the result already proved in round005 |
| Dynamical matter and state tails | Exact single-mode results and the first finite topology kinetic coefficient |
| Unsubtracted coupled evolution | All-time excitation theorem for a declared finite regulator |

## 1. Finite gauge fields close a mass-phase calculation

Round008 proved a mixed scalar cancellation in a gaugeless model. Restoring the new gauge interactions changes the calculation: the two eaten scalar modes acquire unequal masses, and their directions rotate between the X and chi/eta sectors. The former global-mode vertices cannot simply be assigned new propagator masses.

The present calculation constructs the actual canonical gauge and Goldstone modes and checks their fermionic vertices independently against the charge Ward identity. For every physical eaten mode, its inverse-mass insertion becomes a projector multiplied by a polynomial of degree at most two in the real fermion matrix \(H=MM^T\). The existing support identities then make the required divided-difference traces vanish for each real kernel separately. Degeneracy between the two Goldstone masses is unnecessary.

The massive-vector calculation has a different insertion,

\[
J_V=M Q_RM^{-1}Q_L.
\]

Its exact projector decomposition makes the relevant resolvent traces vanish at every positive Euclidean momentum. An explicit calculation with noncommuting chiral blocks identifies these traces in the physical nested diagram. Longitudinal propagator factors preserve the same zero. The proof therefore retains finite vector masses and does not extrapolate a massless-vector self-energy formula.

The note also handles reverse nesting, forbidden crossed endpoints, logarithmic-determinant products, local subdivergences, the common-left weak counterterm, and tadpole conventions. The separate colored exotic is retained in the determinant argument. These ingredients complete the stated mixed two-loop mass-phase class with one new neutral exchange and one charged weak or Higgs exchange. [Finite-new-gauge derivation](strong_cp_finite_gauge/FINITE_NEW_GAUGE_ZERO.md)

The assumptions remain explicit: the selected aligned renormalizable texture, zero leading hypercharge/new mixing, and zero tree Higgs-singlet portals. Quality-deformed vertices and direct higher-order gluonic matching are outside this theorem. Ordinary electroweak crossed and bosonic-connector placements have additional allowed endpoints and require their own calculation.

## 2. Scalar quality now enters the complete one-loop matrix

The previous local-vacuum theorem included higher-dimensional scalar-potential operators as a classical perturbation. This round places their full canonical Hessian inside the twelve-real-scalar one-loop fluctuation matrix. For the normalized baseline matrix \(A\) and quality Hessian \(E\), the scalar contribution is evaluated through

\[
\Phi(A+E)=\operatorname{Tr}\!\left[(A+E)^2
\left(\log(A+E)-\frac32I\right)\right].
\]

The proof controls this complete matrix function. It retains all powers of the scalar quality coefficients within the one-loop determinant. There are 17 independent degree-five operators and 61 degree-six operators, together with a convergent all-degree tail. Their real coefficients vary independently within the declared unit box; preservation of the accidental CP-prime symmetry is not assumed.

The physical inputs remain the specified cutoff \(2.4\times10^{18}\) GeV, coherent parameter interval \(0.1\le\delta\le1\), subtraction scale \(M_F=100\) TeV, background \(R_\xi\) gauge with \(\xi=1\), and quality-zero finite renormalization conditions. The finite counterterms are not retuned for each quality-coefficient choice.

Two canonical derivatives are taken before restricting to the seven-coordinate gauge slice. This retains charged-Higgs fluctuations and Higgs-singlet mixing. Uniform potential derivatives through fourth order bound \(E\), its gradient, and its Hessian. Exact matrix inequalities then control the changed one-loop gradient and Hessian without a truncated quality expansion.

The re-certified box has Higgs radius \(3\times10^{-5}\) and six singlet radii \(10^{-7}\). Its contraction bound is 0.37345238088992533, and its self-mapping bound is 0.5253148832591935. Exact rational comparisons establish a unique nearby local minimum and positive curvature on the local gauge quotient. The Higgs displacement is bounded by \(1.485853\times10^{-5}\), with smaller bounds for the singlet coordinates. [Scalar-quality vacuum proof](strong_cp_quantum_quality/SCALAR_QUALITY_INSIDE_ONE_LOOP.md)

The all-degree tree mass/topological quality envelope over that quantum-vacuum enclosure remains

\[
|\Delta\bar\theta_{\rm tree,quality}|<1.125219\times10^{-11}.
\]

Its scope is a tree contribution evaluated over the specified one-loop vacuum. Higher-dimensional fermion operators inside fermionic loops, derivative operators, a two-loop potential, and the full physical angle remain separate obligations.

### A first direct scalar-quality insertion

A separate optional calculation bounds the first explicit scalar-potential quality insertion in the full direct-theta scalar kernel of Banno and collaborators. Its reference scalar matrix, fermion masses, and Yukawa vertices are held fixed at the aligned background. It includes all scalar-potential quality degrees and independent coefficient signs over the same delta interval.

The exact rational certificate gives

\[
|\Delta\bar\theta_{\rm scalar\ insertion}^{[1]}|
<4.35\times10^{-11}.
\]

The proof gives a positive integral for the derivative of the complete direct kernel and a uniform bound \(|sK'_{xy}(s)|\le2(1/x+1/y)\). Its matrix-function extension handles noncommuting scalar insertions. Exact spectral and congruence enclosures then bound the benchmark Yukawa sum and effective CP-odd insertion.

The result excludes quality-induced vacuum and fermion-vertex deformation, higher quality insertions, and fermionic quality operators. These exclusions prevent summing this number with the preceding tree envelope and calling the result a total-angle bound. [Reference-insertion proof](strong_cp_quantum_quality/optional_quality_theta/REFERENCE_SCALAR_THETA.md)

## 3. Direct matching: a transferred zero and a surviving algebraic possibility

The direct first-radiative-order zero was already established in round005. The present topological branch verifies its transfer to the changed neutral-SM gauging and audits the actual finite scalar, Goldstone, and vector modes. It is not a newly completed radiative order. [Earlier closure](../round_005/strong_cp_uv_loops/ONE_LOOP_CLOSURE.md) [Current transfer and audit](strong_cp_topological/FIRST_RADIATIVE_ORDER.md)

At this order there is one additional exchanged boson on the colored fermion loop. Neutral scalar endpoint products and neutral-vector chiral endpoint products have zero CP-odd part in the aligned basis. Charged endpoint products reduce to real mass factors times \(|V_{ia}|^2\). The direct diagram has two Feynman loops because it includes the anomalous colored loop. The mixed two-loop mass-phase calculations concern the next radiative order, whose direct gluonic matching involves three Feynman loops in this convention.

The distinction matters beyond the two-endpoint result. An exact algebraic test finds a nonzero interleaved word,

\[
\operatorname{Tr}(E H QH^2QH^2)
=B^2m_1m_2f^2u^2F^2(m_1^2-m_2^2),
\]

for the stated five-state texture and charge matrix. This refutes the proposed extension of the special mass-phase trace zero to every possible interleaved flavor structure. The word does not include a physical diagram's full numerator, denominators, momentum integrals, or sum over placements. It establishes an allowed algebraic structure, not a nonzero direct matching amplitude. [Higher-order obstruction](strong_cp_topological/HIGHER_ORDER_OBSTRUCTION.md)

The ordinary-electroweak branch now reports a finite crossed-topology mass-phase contribution of approximately \(-2.0151102\times10^{-26}\) in Feynman gauge. Its arbitrary-isometry projector proof removes the CP-odd poles, finite subtraction remnants and evanescent-times-pole terms. The calculation also checks dimensional Clifford numerators, precision, conjugation, rephasing, and subtraction-scale dependence. A separate exact fixture checks 160 independent bubble coefficients, arbitrary symbolic masses, and symbolic spacetime dimension for one dense complex isometry.

The value belongs to the crossed one-open-fermion-line topology with the declared tree masses and benchmark inputs. It does not establish a total mass phase or direct topological matching. An independent internal review checked the dimensional algebra, vector signs and subtraction argument. The fixture tests the general pole proof; complete gauge-amplitude coverage is not inferred from either. [Crossed derivation](strong_cp_finite_gauge/EW_CROSSED_MASS_PHASE.md) [Independent review](strong_cp_finite_gauge/EW_PEER_REVIEW.md) [Exact fixture](strong_cp_finite_gauge/crossed_uv_fixture_results.json)

## 4. Matter dynamics tests the vacuum-energy prescription

The gravitational work retains the positive Hilbert-space norm and the negative volume kinetic term of the declared volume-time minisuperspace. For any chosen self-adjoint realization whose domain is independent of \(B\),

\[
H_B=H_0+BI,\qquad
e^{-iH_BT}=e^{-iBT}e^{-iH_0T}.
\]

Particle production and matter-volume entanglement preserve this identity. The initial state and boundary prescription still determine the physical volume and curvature distributions.

For a homogeneous scalar on a prescribed de Sitter trajectory, the moving instantaneous basis gives an exactly solvable quadratic Hamiltonian. With \(c=3H/2\), the stable regime \(m>|c|\) has

\[
n(\tau)=\frac{c^2}{m^2-c^2}
\sin^2\!\left(\sqrt{m^2-c^2}\,\tau\right),
\qquad
n(\tau)\le\frac{c^2}{m^2-c^2}.
\]

This is particle number relative to the specified instantaneous vacua. It is not an observer-independent de Sitter spectrum. Independent oscillator and quadrature calculations check the exact solution. [Mode and quantum dynamics](vacuum_dynamics/MODE_AND_QUANTUM_DYNAMICS.md)

The full torus scalar also supplies a first local time-derivative correction. After matching its infinite-volume local gravitational term, the finite kinetic coefficient is a positive Bessel winding sum. At fixed positive volume it decays exponentially with mass. For a fixed density \(p(v)\sim cv^s\), \(s>0\), its mean scales as \(m^{-1-3s}\), with an explicit gamma-function and Epstein-sum coefficient. For \(s>1/3\), its ratio to the static threshold average is

\[
\frac{\langle\Delta C_m\rangle}{-\langle U_m\rangle}
\sim\frac{(3s-1)(3s^2+16s+9)}{72m^2}.
\]

The old Gaussian gives \(265/(72m^2)\). The algebraic average comes from the state's small-volume tail; support bounded away from zero restores uniform exponential suppression. [Kinetic-threshold theorem](vacuum_dynamics/KINETIC_THRESHOLD.md)

Quantum kinetic forms require stronger conditions. The old packet proportional to \(v e^{-bv^2/2}\) remains an allowed Hilbert-space vector, and its first local inverse-gap correction has finite norm. Its Hamiltonian source norm and that correction's fast-excitation energy form diverge. A packet proportional to \(v^2e^{-bv^2/2}\) repairs these initial-state tests. More generally, endpoint power \(p>3/2\) gives membership in the minimal differential graph closure.

This distinction also affects heavy-mass laws. For the diagnostic positive form \(\int\Delta C_m|\psi'|^2\,dv\), the old packet diverges logarithmically. The quadratic packet is finite and scales as \(m^{-7}\), although its coefficient average scales as \(m^{-13}\). A coefficient average therefore does not establish a quantum effective kinetic correction or a global Born–Oppenheimer approximation.

## 5. An all-time theorem with the mode ground energy retained

The coupled finite model uses a Dirichlet volume grid, even oscillator levels, exact matrix links for the changing vacuum basis, and the required highest-level correction. A simpler calibrated theorem is retained for comparison. A stronger extension controls the raw Hamiltonian

\[
H=m(N+\tfrac12)/v+G
\]

without subtracting its ground energy.

Let \(P\) project onto the ground channel, \(Q=1-P\), \(G\le0\), \(\|G\|\le g\), and \(\|QGP\|\le k\). If

\[
d=m\left(\frac5{2v_{\max}}-\frac1{2v_{\min}}\right)-g>0,
\]

the ground and excited bands are ordered. Minmax fixes the low spectral rank; a Sylvester integral bounds its angle to \(P\). The resulting theorem is

\[
\|Qe^{-itH}P\|^2\le\min(1,4k^2/d^2)
\]

for every real time and every ground-channel initial packet. A Duhamel estimate also bounds the error against the compressed evolution.

For the primary regulator at \(m=400\), the exact all-time probability upper bound is 0.00274426132. The numerical operator transition probability at \(T=0.08\) is about \(1.755\times10^{-7}\). The theorem supplies the all-time conclusion; numerical time samples provide independent regressions. [Raw-band proof](vacuum_dynamics/RAW_BAND_THEOREM.md)

The finite geometry interval and grid are material assumptions. Its bound \(g\) grows as the inverse grid spacing squared, so the certified gap is lost in the continuum limit at fixed mass. No state-selection principle or observed curvature follows from this finite theorem.

## 6. Verification and continuation

The scalar-quality acceptance gates use exact rational bounds, spectral residual enclosures, and analytic tails. Finite-gauge zeros have arbitrary-parameter matrix identities and independent high-precision mode checks. The vacuum-dynamics package has 179 passing checks and byte-reproducible scientific outputs in its tested environment. Analytical proofs, finite fixtures, numerical regressions, and exploratory amplitudes are identified separately in [claim_registry.json](claim_registry.json).

The coordinating and branch instances cross-reviewed the matrix derivatives, canonical normalizations, chiral contraction, graph-domain arguments, and raw-band proof. This is internal AI review. All fourteen included programs passed locally. The [actual local summary](verification_summary.json) records source, stdout and generated-result hashes for every run. Remote workflow outcomes are recorded separately at the repository root after testing the published research commit; this snapshot does not predeclare them.

The next decisive strong-CP task is consistent higher-order direct matching and quality-deformed amplitudes in the same model and scheme. The next gravitational task is a renormalized continuum coupled construction with a specified physical state and boundary prescription. These are the remaining scientific obligations behind the two landmark goals.
