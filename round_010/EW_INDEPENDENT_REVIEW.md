# Independent review of the ordinary-EW mass-phase closure

12 December 2026. A separate research agent reviewed
[`strong_cp_matching/EW_MASS_PHASE_CLOSURE.md`](strong_cp_matching/EW_MASS_PHASE_CLOSURE.md),
its verifier and saved outputs, the inherited crossed note and peer review,
the noncommuting nested numerator derivation, and the underlying gauge and
mass-texture assumptions. This is internal AI review, not external acceptance.
The crossed numerical integral was not repeated, and no matching files were
edited.

## Verdict

**No unresolved mathematical or scope defect was found in the stated
ordinary-electroweak, two-loop, zero-momentum mass-phase closure
at the aligned boundary and in Feynman gauge.** The conclusion can inherit
the previously reviewed crossed value, conditional on that calculation's
unchanged numerical inputs and subtraction convention. It remains a
mass-determinant result for the specified ordinary bosons, not direct
topological matching, a pole observable, or a full strong-angle bound.

The explicit exclusion of counterterm-induced Higgs–singlet and
hypercharge/new-vector attachments is essential. Such counterterms can
exist at zero renormalized mixing; their graphs with a new-sector fermion
endpoint belong to the separately unresolved mixed inventory. The current
note says this correctly.

## Counterterms and the determinant expansion

I independently expanded the bare functional rather than assuming that a
selected counterterm diagram vanishes. With \(L_1=M^{-1}\Sigma_1\), the
order-two phase contains the tree determinant's second variation, the
one-loop functional's parameter variation, and
\[
\operatorname{Im}\operatorname{Tr}
\left(M^{-1}\Sigma_2-\frac12L_1^2\right).
\]
The derivative of the one-loop term is precisely
\[
\delta\operatorname{Im}\operatorname{Tr}(M^{-1}\Sigma_1)
=\operatorname{Im}\operatorname{Tr}
\left(M^{-1}\delta\Sigma_1
-M^{-1}\delta M\,M^{-1}\Sigma_1\right).
\]
The second term is the required inverse-mass/log-determinant cross term.
Omitting it, or varying a propagator while freezing its gauge-related
vertex, would invalidate the conclusion. The current argument retains both.

The larger domain of the one-loop identity is sufficient: its phase is zero
for arbitrary positive masses and every complex rectangular isometry
\(V\), not only for a real aligned projector. Consequently its derivative
vanishes along an underlying gauge-invariant counterterm tangent that moves
away from alignment. Diagonalizing the perturbed Lagrangian preserves the
relations \(VV^\dagger=I\), \(Z=V^\dagger V\), and \(C_H=ZD/v\). An
independent prescription for varying mass-basis CKM entries is unnecessary.
This would not justify independently changing masses, currents and Higgs
vertices in violation of those relations.

The one-loop product proof also checks. Scalar left factors are Hermitian
and their down blocks are supported on \(Z\). The neutral-vector factor
\((\ell_0I+\ell_1Z)f\) need not be Hermitian; support nevertheless makes its
trace product with a scalar factor real. Two vector factors reduce to real
diagonal terms and \(\operatorname{Tr}(ZfZg)=\sum|Z_{ab}|^2f_bg_a\).
These arguments preserve independent loop weights and the full regulated
Laurent coefficients, so they do not discard an evanescent-times-pole
contribution.

For the local tree counterterms, the original CP-basis renormalizable
coefficients remain real and the gauge-forbidden upper-right links remain
absent. The complete colored determinant is proportional to
\(\det M_u\det m_d\det M_F\lambda_D\lambda_E|X|^2\). Its phase is constant
on the nonsingular perturbative branch even when accidental alignment
equalities are not preserved. This closes the tree counterterm products
and local two-loop mass counterterm in the same determinant expansion.

## Nested and cubic topology audit

The scalar-outer identity
\(C_A D^{-1}C_A=\pm\operatorname{diag}(U,Zd)/v^2\) includes charged outer
scalars. At zero external momentum the external flavor has no propagator
mass left in the kernel, so this sum does not identify unequal internal
masses. For a fixed charged inner flavor, the aligned real projector gives
\(E^T=-E\), \(ZE=EZ=E\). With \(R=(zI+H)^{-1}\), I rederived the required
trace zeros using \(HR=I-zR\), symmetry of \(HZH\), and antisymmetry of
\(RER\). The vector-outer versions follow from
\(J_V=q(\ell_0I+\ell_1Z)\); an outer charged W has no right endpoint for
the zero-momentum chirality-flip block. These reductions agree with the
inherited noncommuting inner-self-energy numerator, rather than replacing
its different chiral matrices by a universal flavor factor.

The two-loop inventory is complete for the declared renormalizable
vertices. Four open-line endpoints give crossed, nested, or the reducible
separated pairing; the last is excluded from \(\Sigma_2\) and is accounted
for algebraically in the determinant expansion. Three endpoints require
one tree bosonic cubic. Two endpoints allow the one-loop bosonic two-point
insertions, including a closed fermion loop, two cubic bosonic vertices,
or a quartic tadpole. One-point attachments are tadpole variations. There
is no tree fermion–two-boson seagull or direct ghost–fermion endpoint.

I checked the cubic catalogue against its construction from the ordinary
single-doublet potential, Higgs kinetic term and Yang–Mills action: it has
four SSS, seven SSV, seven SVV and two VVV real-component species triples.
Their zero/two-charged-species restriction is sufficient for the written
endpoint reductions. For each fixed pair of internal masses, the allowed
flavor products reduce to \(|V_{ia}|^2\), \(|Z_{ab}|^2\), or real diagonal
entries. Intrinsic Goldstone and real-vector phases are retained; they are
not mistaken for a flavor CP source. The finite exact fixture tests the
general argument and is not its only justification.

The bosonic insertion argument also retains scalar-vector and ordinary
vector mixing. Its one-loop fermion coefficients have only paired flavor
vertices, and its outer inverse-mass trace has only two endpoints. Ghost
and purely bosonic subloops have no independent CKM source. Treating every
boson two-point function as diagonal would have been an unjustified
shortcut, but the current proof does not do that.

## Tadpoles, normalization, and limits

Keeping the separate exotic is necessary for the \(|X|^2\) determinant
identity. The resulting tree phase is independent of neutral singlet
phases, while a tadpole shift of the one-loop ordinary-EW functional is a
derivative of its all-isometry zero. The relevant derivatives are taken
locally on the stipulated nonsingular positive-mass branch. Positive
Hermitian kinetic normalization matrices have real positive determinants,
so their aggregate phase vanishes exactly; inconsistent truncation of
their product terms would not be permitted.

No additional numerical rerun was needed to resolve a defect in this
review. The inherited crossed integration and source audit were not
independently recertified here. The accepted closure remains restricted to
the stated background, renormalizable parameter domain, finite conditions,
\(p=0\), and \(\xi=1\). It does not establish gauge independence, general
quality-deformed matching, mixed-sector completion, or the direct
three-loop topological coefficient. No amendment to the matching files is
required by this review.
