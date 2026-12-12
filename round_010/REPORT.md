# Round 010: finite scalar matching and continuous-volume dynamics

12 December 2026. Willy Nilsson directed the research. ChatGPT (GPT-6 Astra Pro)
performed the derivations, computations, literature comparison and internal
cross-review.

**PC-2 and PC-109 remain open.** This round completes several previously missing
arguments within explicitly stated models. Its strongest quantitative result is
a bound below 4.07e-11 for the full one-scalar-exchange direct matching functional
at the certified displaced one-loop vacuum. The gravity branch constructs the
continuous-volume operator and proves both a regular-state comparison theorem
and an obstruction to unrestricted heavy-mass decoupling.

The claim registry, proofs, exact certificates, preserved failed estimates and
captured program outputs accompany this report. Internal mathematical review
and reproducible computations do not constitute external scientific acceptance.

## 1. What is complete in this round

| Workstream | Completed result | Remaining boundary |
| --- | --- | --- |
| Strong CP: finite kernel | A weighted finite-matrix bound for the full scalar direct kernel, without assuming that the deformed scalar matrix commutes with the endpoint weights | A theorem for the stated one-exchange kernel, not arbitrary higher-loop kernels |
| Strong CP: scalar quality | A uniform direct scalar bound below 4.07e-11 including finite potential insertions, the certified displaced vacuum, and renormalizable fermion mass and vertex transport | Fermionic higher-dimension vertices inside loops, derivative operators and higher matching orders |
| Strong CP: ordinary electroweak mass phase | The remaining ordinary-EW two-loop zero-momentum mass-phase classes vanish under the stated boundary, leaving the previously evaluated crossed contribution | Direct gluonic matching and mixed new-sector counterterm endpoints remain separate |
| Gravity: continuous volume | A self-adjoint finite-channel Dirichlet operator, propagated form and operator domains, and quantitative geometry-cutoff convergence | Finite channel number and a fixed positive volume interval remain |
| Gravity: dynamics | Exact compressed-spectrum crossings, a high-momentum counterexample to unrestricted mass decoupling, and controlled regular-state evolution | No regular-state heavy-mass theorem or physical state-selection rule is supplied |

## 2. Completing the finite scalar-quality calculation

### The missing connection from the reference calculation

Round009 bounded the first explicit scalar-potential quality insertion while
holding the reference scalar matrix, fermion masses and Yukawa vertices fixed.
That left three linked effects: finite repeated insertions, the movement of the
vacuum, and the change in the fermion mass basis. This round includes all three
within the one-scalar-exchange matching functional.

The result is uniform over the frozen independent real scalar-potential
coefficient box and the coherent interval 0.1 <= delta <= 1:

| Parameter region | Computed rational upper bound, displayed as a decimal | Certified ceiling |
| --- | ---: | ---: |
| 0.1 <= delta <= 1 | 4.064928835308836e-11 | 4.07e-11 |
| 0.5 <= delta <= 1 | 1.04779261983332e-11 | 1.05e-11 |
| delta = 1 | 6.723199968513932e-12 | 6.73e-12 |

The main interval already passes. The narrower intervals provide additional
benchmarks. The coefficient box includes every stated ordinary-CP-even,
gauge-invariant, derivative-free scalar-potential operator of dimension at
least five, including terms that break the reference CP-prime parity. The
dimension-five and dimension-six terms are explicitly enumerated; the
remaining degrees have a convergent analytic tail bound. The cutoff is
2.4e18 GeV, the messenger/subtraction scale is 100 TeV, and the background
R-xi gauge has xi=1. The selected renormalizable boundary is inherited.

The displaced vacuum is the local minimum certified for the stated one-loop
constant-background potential. It obeys both the previous coordinate enclosure
and a newly proved enclosure of delta squared times the coordinate displacement.
The theorem does not assign that sharper enclosure to arbitrary points of the
old Cartesian box.

### A finite noncommuting matrix bound

The calculation retains the complete scalar direct-matching kernel from Banno
et al., including its scalar-independent subtraction convention. Their work
shows why a radiative quark mass phase alone need not account for the complete
direct QCD theta matching coefficient [1].

For positive squared fermion masses x and y, the new derivative estimate is

    0 < -s K'_(x,y)(s) <= (1/2)(1/sqrt(x) + 1/sqrt(y))^2.

This improves the previous general constant by a factor between two and four.
It follows from a positive integral representation and an optimized split of
its integration region. The proof does not claim that the constant is optimal.

Let A be the reference positive scalar matrix, J its real parity involution,
S the positive endpoint scaling, and E an arbitrary real symmetric finite
perturbation. Assume A, J and S commute. Define

    eta = ||S A^(-1/2) E A^(-1/2) S^(-1)|| < 1,
    r_o = ||S A^(-1/2) ((E - J E J)/2) A^(-1/2) S||.

The odd part of the full deformed kernel satisfies

    ||S odd_J K(A+E) S|| <= C_(x,y) r_o / (1-eta)^2.

The deformed matrix A+E need not commute with S. Positive resolvent differences
retain the weights on the two external scalar legs, and two convergent
insertion chains give the factor (1-eta)^(-2). An explicit bound on the
nonlinear remainder is also proved.

See [the full kernel theorem](strong_cp_kernel/FINITE_WEIGHTED_KERNEL.md).
Its checks include exact noncommuting matrix identities, finite high-precision
fixtures and an independent scalar-integral evaluation against the previously
implemented analytic sunset derivatives.

### Transporting the vacuum and fermions

At every enclosed vacuum, vectorial colored-fermion rephasings and constant
rotations of the two eta fluctuation planes restore the real/pure-imaginary
parity of all seven nonzero neutral Yukawa vertices. These transformations
introduce no anomalous axial mass phase.

The shifted real fermion matrix factors exactly as M(t)=D_L M_0 D_R, with
positive diagonal factors. Paired singular-vector equations give a positive
affine enclosure for the left and right overlaps. This retains the small
light-to-heavy entries and controls the actual shifted masses and vertices.
The resulting dimensionless Yukawa/mass-ratio sum is below 338.505.

The vacuum enclosure preserves its delta dependence before estimating the
matrix norms. The final broad-interval bounds are

    rho < 0.000139470,
    eta < 0.00139470,
    r_o <= 3.778207408049910...e-11.

The reference displacement and phase rotation contribute materially to the
odd norm. Their separate bound is about 3.429e-11; explicit scalar quality has
a separate bound about 7.271e-12. The combined certificate first adds entrywise
enclosures and then takes a norm, so its value need not equal the sum of those
two norm bounds.

The certificate uses exact fractions for the acceptance comparisons. Numerical
eigenvectors are enclosed by rational orthogonality, residual and spectral-gap
bounds before entering it. A separate symbolic program audits all seven
canonical vertex transformations, the real determinant, the two-sided
factorization, both paired singular-vector equations and the odd-block norm.

See [the complete scalar-quality proof](strong_cp_quality/FINITE_SCALAR_QUALITY_AT_QUANTUM_VACUUM.md)
and [its result file](strong_cp_quality/shifted_scalar_quality_results.json).

### Scope of the number

The number is an upper bound on the specified finite scalar-exchange direct
functional at the specified one-loop vacuum. One exchanged scalar corresponds
to two Feynman loops when the anomalous colored loop is counted. Summing finite
quality insertions in that propagator does not sum all Feynman-loop orders.

Higher-dimensional fermionic operators inside loops, derivative operators,
the next matching order, a two-loop vacuum, running and a common-scale
phenomenological fit remain open. The earlier tree-quality bound is not added
to this number as a total-angle certificate.

## 3. Closing the ordinary-electroweak mass-phase inventory

The ordinary-EW two-loop p=0 mass phase at the aligned renormalizable boundary
and xi=1 equals the inherited crossed result,

    -2.01511020238841767020041096575236096564235...e-26.

This numerical integral was already evaluated in round009. The new result is
the closure of the remaining topology and renormalization inventory. Scalar
outer endpoints collapse to a common projector form; nested resolvent traces
vanish; ordinary cubic connectors reduce to real flavor combinations; and the
one-loop determinant-product traces are real. The one-loop phase vanishes for
the larger domain of arbitrary complex isometries, so its full bare-parameter
derivative jointly controls the counterterm insertions and inverse-mass/log-
determinant term. The real tree determinant and positive Hermitian kinetic
determinants control the remaining specified local and normalization pieces.

The exact verifier checks 4,850 cubic components, 36 one-loop pair products,
the projector/resolvent identities and a nonzero complex-isometry tangent.
The proof, rather than a finite fixture alone, supplies the general argument.
The inherited numerical integral is high-precision and cross-checked; it is
not a directed-rounding interval certificate.

Counterterms that attach a new-sector fermion vertex through generated
Higgs-singlet or hypercharge/new-vector mixing belong to mixed classes and
are explicitly excluded from the ordinary-EW statement. Direct gluonic
matching is a separate calculation. See [the closure proof](strong_cp_matching/EW_MASS_PHASE_CLOSURE.md)
and [the matching branch report](strong_cp_matching/REPORT.md).

A parallel exploratory route writes the two-extra-boson direct amplitude as
a background-field two-chord functional. The complete four-dimensional
mixed-field numerator of one scalar crossed graph has now been computed,
including spin, covariant endpoint and closed-loop phase terms. Its exact
proper-time graph polynomial has sixteen monomials. Orbital terms change the
result relative to a spin-only calculation.

On the stated rational flavor fixture, an exact positive residue on a
triangle boundary, extended by continuity to an open cone, proves that this
standalone bare graph has a divergent absolute integral. The residue has not
been evaluated at the 100 TeV physical benchmark. Its leading simultaneous-ultraviolet term cancels at the fixture,
but that cancellation does not control the subdivergence. Local subtraction
or an explicitly demonstrated complete-sum cancellation is required before
taking a finite absolute majorant. The physical summed coefficient is not
claimed divergent, and the unintegrated residue is not promoted to an
integrated dimensional pole. The four triangle subtractions are only part
of the forest inventory; larger self-energy subgraphs remain to be treated.

See [the direct-matching route](strong_cp_matching/DIRECT_TWO_BOSON_ROUTE.md)
and [the full scalar proper-time calculation](strong_cp_matching/SCALAR_PROPER_TIME_AND_FOREST.md).
Neither its unrenormalized numerator nor the mass-phase number is promoted
to the complete direct coefficient.

## 4. Taking the geometry grid to continuous volume

### Operator and domain construction

The gravity branch keeps finitely many even oscillator channels and a positive
volume interval I=(a,b), with Dirichlet endpoints. It retains the full raw
channel energy mJ/v and the finite-channel compression correction. The
covariant derivative is partial_v + D/(2v), where D is anti-Hermitian.

An explicit unitary dilation gauge reduces the Hamiltonian to a Dirichlet
Laplacian with negative kinetic sign plus a bounded Hermitian matrix potential.
This proves self-adjointness on H^2 intersect H_0^1, propagation of the H_0^1
form domain and the operator domain, and explicit graph-norm bounds.

The sine-Galerkin geometry approximation converges at an explicit O(M^-1)
finite-time rate for initial data in H^2 intersect H_0^1. Density and unitarity
then give strong convergence, uniform on bounded time intervals, for every
L^2 initial state. The estimate fixes the mass, positive interval and channel
number; it supplies no simultaneous ultraviolet or zero-volume limit.

### Why an unrestricted mass-decoupling theorem fails

The negative kinetic operator makes both compressed channel spectra unbounded
below. In the two-channel problem, if b<5a, every descending excited branch
crosses the top ground-compression eigenvalue at a unique mass m_j of order
j squared. Thus the relevant compressed inverse can become singular at
unbounded masses despite the growing local oscillator gap.

A separate dynamical construction makes the failure explicit. Take a smooth
compact ground-channel packet with carrier exp(i p v) and observe it at
t=s/(2 alpha p). Up to a controlled residual, the fast vector undergoes the
finite rotation exp[(D/2) log(w/(w-s))]. This has a strictly positive excited
component. Choosing p=m squared makes the residual O(1/m), while the
excitation persists at times inside every fixed positive observation interval.
Consequently unrestricted operator-norm decoupling cannot follow from large
mass alone.

The constructed states have unbounded derivative norms and increasingly
negative kinetic energies. They do not refute a theorem for uniformly regular
or suitably energy-restricted initial states. Energy and momentum restrictions
also play a central role in established adiabatic theory [2,3]; those molecular
theorems are not imported automatically into this different operator.

### What survives for regular states

For a normalized Dirichlet H^1 ground-channel packet f, an exact source
identity gives

    ||Q H P f|| <= alpha ||f'|| / (sqrt(2) a).

For at least three even channels, its squared source is exactly

    alpha^2 [ (1/2) integral |f'|^2/v^2 - (17/32) integral |f|^2/v^4 ].

Conservation of compressed energy gives a grid-independent state comparison.
A second bound is

    ||exp(-itH)P f - P exp(-itA) f||
      <= alpha/(sqrt(2) a) [ |t| ||f'||
           + (t^2/2)(m/(2a^2) + alpha/(4a^3)) ].

It is O(alpha) for fixed mass, fixed H^1 packet and bounded time. It does not
decay as the mass grows at fixed alpha. A lower-energy-cutoff estimate is also
proved; the direction of that cutoff matters because the kinetic sign is
negative.

The usual local inverse-gap derivative dressing has nonzero endpoint traces
and therefore generally leaves the Dirichlet domain. The proof identifies
that boundary obstruction explicitly, including an initially compatible
packet whose derivative trace immediately ceases to vanish.

### Computational diagnostics

The gravity verifier passes 126 checks. A high-momentum fixture has limiting
excitation probability about 0.0114596844; at p=256 its computed value is about
0.0114644481. The branch-32 compressed crossing is near m=33.5260850480. For a
regular packet at m=400 and T=0.08, the computed state error is about 0.000140,
below the analytic bound 0.074971. These examples test the constructions;
the proofs establish the stated continuum claims.

See [the continuum theorems](vacuum_continuum/CONTINUUM_THEOREMS.md),
[numerical results](vacuum_continuum/continuum_results.json), and
[review](vacuum_continuum/REVIEW.md).

## 5. Failed approaches retained

The kernel work rejected an overly small proposed constant: the equal-mass
test already violates it. A direct unsplit quadrature was inaccurate for a
hierarchical fermion pair and was replaced by an analytic radial integration
with an independent high-precision check. Both observations are in the log.

The first displaced-vacuum majorant was valid but too loose, about 3.5523e-8.
It discarded delta correlations, used the older kernel constant and used a
full Frobenius odd norm. The final program reproduces that estimate in a
separate diagnostic file. It was an upper bound, not a measured amplitude.

The gravity branch retains its initially coarse high-branch resonance result
and refinement history. Its unrestricted decoupling and naive boundary
dressing routes are marked as failed under the stated hypotheses.

## 6. Completion priorities

The leading strong-CP task is now the next direct topological matching order,
including its complete background-field insertions, common subtractions and
mixed sectors. Fermionic higher-dimension operators require their own finite
mass/vertex and loop treatment. The selected renormalizable boundary, higher
vacuum corrections, running, observational fit and cosmology remain physical
obligations even if the remaining matching contributions prove small.

The gravity target should use a stated regularity or energy class from the
start. A useful next theorem must preserve boundary conditions and control
the relevant large-mass limit for that class. Removing the fast-channel cutoff
and positive-volume wall, deriving a physical state prescription, and relating
the theory to observed curvature remain separate substantial steps.

## References and evidence

1. T. Banno et al., *Closer look at the matching condition for radiative QCD
   theta parameter*, arXiv:2311.07817v2,
   https://arxiv.org/html/2311.07817v2 . The kernel is prior art; the present
   weighted inequalities and application are derived in the linked proofs.
2. G. Panati, H. Spohn and S. Teufel, *Space-Adiabatic Perturbation Theory*,
   https://arxiv.org/abs/math-ph/0201055 .
3. G. Panati, H. Spohn and S. Teufel, *The time-dependent Born-Oppenheimer
   approximation*, https://arxiv.org/pdf/0712.4369 .

Branch source records distinguish consulted literature from this project's
derivations. Historical novelty is not certified. Full conversation/tool
provenance is not available; the work logs and computational stdout are
partial provenance. No official Commons full-solution issue or Lean certificate
is claimed. Actual local reproduction records are in verification_summary.json;
retrieved remote workflow evidence is recorded separately in the repository
README and ci directory when available.
