# Round010 ordinary electroweak matching

## Completed scoped result

The ordinary-electroweak two-loop, zero-momentum mass-phase calculation is
closed at the aligned renormalizable reference boundary in Feynman gauge.
All non-crossed classes vanish, so the complete ordinary-EW contribution
equals the inherited crossed result:

\[
\Delta\theta^{(2)}_{\rm mass,EW}(p=0,\xi=1)
=-2.01511020238841767020041096575236096564235\ldots\,10^{-26}.
\]

The numerical integral is unchanged from round009. The new work is the
general proof and common inventory in
[EW_MASS_PHASE_CLOSURE.md](EW_MASS_PHASE_CLOSURE.md).

The proof uses four facts. All four scalar outer endpoints collapse to
\(\pm\operatorname{diag}(U,Zd)/v^2\), closing nested traces at every
Euclidean momentum. Every ordinary cubic connector reduces its charged
flavor factors to \(|V_{ia}|^2\) or its neutral factors to \(|Z_{ab}|^2\).
The one-loop determinant product has real trace even though the neutral
vector mass factor need not be Hermitian. Finally the one-loop phase
vanishes for every isometry, including complex projectors: its full bare-
parameter derivative jointly cancels mass/vertex/propagator counterterms
and the required inverse-mass/log-determinant term. The real full colored
tree determinant handles local counterterms and tadpoles, and positive
Hermitian kinetic determinants handle canonical normalization.

The ordinary-EW claim keeps all finite tree masses, scalar/vector/mixed
crossed terms, the unchanged subtraction and finite tadpole convention,
and the separate exotic in the colored determinant. CTs that create a
Higgs–singlet or hypercharge/new-vector mixing and attach a new-sector
fermion vertex belong to mixed classes, outside this claim. Nonzero
quality vertices and general off-shell or direct-topological matching
remain outside it as well.

## Exact checks

`verify_ew_closure.py` passes with:

- Four symbolic scalar endpoint collapses and four symbolic resolvent
  numerator zeros.
- Forty independent real one-loop kernel weights, eight one-loop traces
  and all thirty-six unordered pair-product traces.
- A nonzero exact tangent of a complex rectangular isometry, preserving
  the gauge-related vertices and testing the one-loop CT identity.
- 4,850 exact cubic-connector component checks across all twenty ordinary
  species triples, with arbitrary positive fermion mass symbols.

The fixture has a nonzero CP invariant \(-17280/634933\). The one-loop and
connector checks additionally use a genuinely complex projector, so their
zero is not an artifact of making every coupling real. The all-parameter
and all-size arguments are in the proof; these finite fixtures test them.

## A second route toward direct matching

[DIRECT_TWO_BOSON_ROUTE.md](DIRECT_TWO_BOSON_ROUTE.md) gives an explicit
background-field representation for a colored loop with two extra boson
propagators. It has three Feynman loops. The Gaussian two-chord functional
has adjacent and crossed coefficients \(1/2\) and \(1/4\). Two field-strength
insertions have ten quadratic distributions, or twenty ordered placements
for distinct sources. Coordinate-dependent background terms are retained.

`verify_direct_representation.py` checks this insertion algebra and a
nonzero exact CP-odd coefficient from the actual crossed
\((h,G^1,h,G^1)\) spin-curvature numerator at routed Euclidean momenta.
The coefficient changes sign under CP and is invariant under a separate
fermion rephasing. It is an individual numerator component at an algebra
fixture; it is neither an integrated direct coefficient nor a bound.

The subsequent calculation in
[SCALAR_PROPER_TIME_AND_FOREST.md](SCALAR_PROPER_TIME_AND_FOREST.md)
does retain all spin, covariant endpoint and closed-loop phase terms for
one scalar crossed graph. Its exact Gaussian proper-time integrand differs
from the spin-only integrand. The verifier derives the positive graph
polynomial and finds a nonzero logarithmic vertex-corner residue, with a
rational positive-tail certificate. Continuity extends that residue to an
open cone, proving the standalone bare absolute integral diverges. Four
overlapping local Yukawa-vertex subtraction functions are identified.
The displayed triangle/overall expression is explicitly a partial forest:
four larger candidate two-loop fermion self-energy subgraphs and their
nested mass/kinetic subtraction terms still need to be tested.

The full anomalous prescription, other graph classes, renormalized
three-loop kernels and common forest subtractions remain open. A complete
graph sum could cancel the demonstrated subgraph divergence; no divergent
physical matching coefficient is claimed. No mass-phase number is
substituted for the missing direct result. The direct JSON files explicitly
record that matching and the finite renormalized majorant are incomplete.

## Review and reproducibility

The coordinating instance independently reviewed the nested, determinant-
product and joint counterterm proof and requested the explicit mixed-CT
scope clarification now present. This is internal AI review, not external
acceptance. The branch also independently reviewed the root finite weighted
resolvent bound and its improved scalar constant; that separate result is
owned and documented by the coordinating branch.

All three verifiers emit deterministic JSON. No preceding-round source or
result is modified. Full-landmark and novelty claims are not made.
