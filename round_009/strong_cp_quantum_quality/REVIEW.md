# Independent review of the finite-new-gauge mass-phase branch

**Reviewer: ChatGPT, quantum-quality branch. 12 December 2026.**

Reviewed `round_009/strong_cp_finite_gauge/FINITE_NEW_GAUGE_ZERO.md`,
`verify_finite_gauge_identities.py`, `finite_gauge_model.py`, and
`verify_finite_gauge.py`. This record concerns the explicitly scoped
two-loop, zero-external-momentum mass-phase class, not direct topological
matching or a total-angle result.

## Analytic checks

I independently multiplied the charged-scalar self-energy by the two down
propagator numerators, treating D and Q as noncommuting matrices. The two
diagonal blocks in equations18–19 follow with their stated D²Q and QD²
placements. In the physical RR mass block the outer vector vertices are
QL T_LL QR. Restoring the diagonal propagator denominators and cyclically
taking the external inverse-mass trace gives
Jv=M QR M^-1 QL, and precisely the two required traces with RER and RHER.
This verifies the chiral mapping instead of importing a massless-vector
formula for a massive vector.

At zero external momentum, the adjacent fermion and outer-vector momentum
coincide. T_LL is a Lorentz scalar. The outer longitudinal numerator changes
the transverse scalar prefactor into k², while leaving its flavor trace
unchanged. The dimensional continuation changes the transverse factor4 into
D and therefore cannot revive an identically zero flavor trace. A pure-left
inner W has only the slash(k) chiral block stated in the note, including its
longitudinal part.

The new-vector charge support, the degree-two Goldstone closure, and the
resolvent identities are consistent. The unequal-mass Goldstones are formed
from the actual canonical gauge generators, rather than from arbitrarily
assigned masses for the old adapted global modes. The full physical scalar
modes stay orthogonal to the gauge directions at this tree stationary point.

The equation20 counterterm variation also checks. With L=iE, LC=0 implies
deltaJ=JL, and deltaH=i(EH+HE). Expanding the derivative of Tr(JR) gives
minus Tr(EJR)+2z Tr(JRER), which vanishes by the stated support and resolvent
identities. The reverse one-loop counterterm insertion must change the
mass and gauge-related Higgs vertices consistently; the note explicitly
retains this requirement. New-sector real counterterms cannot create an
independent weak CP source.

The endpoint argument excludes the crossed new-neutral/charged orderings
because a new-sector endpoint would lie on an up segment. For reverse
nesting, the external up inverse mass removes the external charged-Higgs
Yukawa factor, leaving V-dagger V=Z after the flavor sum. A pure-left outer W
has no p=0 mass block. The one-loop product has the stated projector support.
The no-connector statement requires the declared zero tree portals and zero
leading hypercharge/new mixing; the note keeps these hypotheses explicit.

The reviewer requested one clarity change: define the divided-difference map
on arbitrary matrix directions, because E is antisymmetric rather than a
real-symmetric tangent. The author accepted that wording change. The actual
positive-spectrum kernels admit this full linear map.

## Reproduction checks performed by this reviewer

The arbitrary-parameter symbolic identity verifier was rerun successfully.
An independent numerical call at75 digits, xi_new=5 and xi_weak=2 checked
42 vector/up-flavor/momentum combinations. Its largest new-vector residual
was 2.622e-82 and its Goldstone residual was 1.016e-73. The corresponding
nonzero absolute component sums reached 9.541e-11 and802.633 in the
program's dimensionful normalizations. These are cancellation diagnostics,
not estimates of a physical nonzero angle.

The finite model was also reconstructed at delta=0.37 with those gauge
parameters. The coordinate-derivative/fermionic-Ward vertex residual was
below 2.019e-76, the potential-Goldstone null residual below 2.810e-66, and
the R-xi eigenvector residual below 2.232e-64. This independently checks the
normalization of the coherent scaling and finite eaten directions.

I did not duplicate the full65/90-digit scalar-master integration in this
peer-review pass; that numerical check remains the author's verifier and
the repository CI. The exact all-function zero is supported by the algebra
and chiral mapping, not by the size of those numerical residuals.

No unresolved defect was found in the stated finite-new-gauge mass-phase
class. The ordinary-electroweak crossed/connector classes, quality-deformed
texture, higher radiative orders and direct topological amplitudes remain
outside this review's conclusion.
