# Finite-gauge strong-CP matching: an exact new-sector zero

The round008 mixed-scalar zero survives the actual finite-gauge Goldstone mixing, and the corresponding massive-new-vector/charged-weak nested mass phase vanishes before momentum integration. This closes the missing finite-new-multiplet mass-phase class at the aligned neutral-SM renormalizable point, with all electroweak-vev insertions retained. A separate calculation now evaluates the finite ordinary-electroweak crossed mass-phase contribution, including massive W/Z propagators and its dimensional/UV audit. These results do not complete the physical strong angle.

## What changed

Round008 used two massless global Goldstones. A finite new gauge coupling gives two unequal eaten-mode masses and rotates the X and chi/eta directions. The new cross insertion is

\[
J_{X\eta}=P\left[\frac{H^2-(c+2F^2)H}{F^2}+2d^2I\right].
\]

It is a degree-two projector polynomial, so the exact scalar Frechet trace proof applies separately to either physical Goldstone, for any of its real kernels. No degeneracy or cancellation between unequal propagators is needed.

The vector calculation requires a different inverse-mass matrix:

\[
J_V=M Q_RM^{-1}Q_L
=a^2P_F+P\left[\frac{a(a+b)}{F^2}H+b(a+b)-\frac{a(a+b)c}{F^2}\right].
\]

Together with PE=PHE=0 and JVE=EJV=0, it gives

\[
\operatorname{Tr}(J_VRER)=\operatorname{Tr}(J_VRHER)=0
\]

at every positive Euclidean momentum. An explicit noncommuting chiral-block calculation shows that these are exactly the flavor traces for an inner charged-Higgs or W loop. The outer longitudinal numerator multiplies the same scalar chiral block. The finite vector mass and gauge parameter therefore never need to be approximated.

The remaining new-sector crossed placement has a forbidden up endpoint. Reverse nesting has a real V-dagger-V trace or no chirality-flip block. The one-loop determinant product vanishes by row support. Local subdivergence subtractions and the associated common-left weak counterterm preserve the identities. The full renormalizable colored determinant, including E, has no singlet-vacuum phase from tadpoles. Full hypotheses and derivations are in [FINITE_NEW_GAUGE_ZERO.md](FINITE_NEW_GAUGE_ZERO.md).

## Actual finite-gauge calculation

The numerical implementation uses delta=.1, gA=gT=.01, K_AT=.01, and zero leading hypercharge/new mixing. Its new vector masses are634.8759538718 and63776.9163974696 GeV. The Goldstone vertices are computed twice: from normalized canonical scalar eigenvectors and from the fermionic charge Ward identity. Both agree to the working precision.

The actual scalar M/V integrals, with these unequal Goldstone masses, give residuals around an exact zero:

| Check | Result |
| --- | ---: |
| Mixed scalar residual at65 digits | 4.48e-76 |
| Mixed scalar residual at90 digits | -6.42e-102 |
| Sum of absolute V2 scalar contributions | 1.18e-16 |
| Largest vector resolvent trace residual at90 digits | below3.6e-97 |
| Largest nonzero vector component sum in the declared dimensionful resolvent normalization | 9.54e-11 |

The test also changes xi_new to3 and xi_weak to7. The cancellation remains while the scalar functions change. Residuals are precision diagnostics, not predicted nonzero angles. No massless-vector formula is used for the massive vector.

## Reproduce

```bash
python verify_finite_gauge_identities.py
python verify_finite_gauge.py
```

The first outputs `finite_gauge_identity_results.json` and checks exact arbitrary-parameter texture, Ward and chiral identities. The second outputs `finite_gauge_results.json` and checks finite Goldstone diagonalization, independent Yukawa constructions, nonzero component contractions and actual scalar kernels. Both pass. Numerical dependencies are pinned in `requirements.txt`; the benchmark and previously audited scalar functions are imported read-only from earlier rounds.

Primary sources and their precise scope are recorded in `sources.json`. The separate [TOPOLOGICAL_PEER_REVIEW.md](TOPOLOGICAL_PEER_REVIEW.md) documents this worker's independent inspection and successful rerun of root's first-radiative-order direct-topological verifier. That result transfers and audits the earlier round005 one-loop closure under the changed gauging; it is not presented as a newly completed radiative order.

## Explicit ordinary-electroweak crossed contribution

The further calculation, kept separate from the finite-new proof, gives

\[
\Delta\theta^{(2)}_{\rm mass,crossed}(p=0,\xi=1)
=-2.01511020238841767020041096575236096564235\ldots\times10^{-26}.
\]

This is the actual crossed one-open-fermion-line topology contribution of the four real Higgs components and ordinary W,Z,photon fields in Feynman gauge. It includes finite Goldstone masses and must not be added to the earlier gaugeless scalar number. Setting the scalar masses back to the gaugeless point reproduces the old scalar result through an independent four-component calculation.

The vector numerator is derived in arbitrary spacetime dimension. Every CP-odd UV pole coefficient, including each independent remaining bubble function and the O(epsilon) numerator terms, vanishes by a projector/Hermiticity argument. The same coefficient cancellation removes finite B_epsilon remnants. A dense complex rational isometry with arbitrary mass symbols and arbitrary dimension independently checks the algebra; its CP quartet is nonzero. The physical vector-propagator sign is derived explicitly from Minkowski and Wick conventions.

The result passes 65/85/110-digit calculations, CP conjugation, mass-eigenstate rephasing, real and unitary reference limits, degenerate up masses, and subtraction-scale changes. A full spinor calculation checks the reduced numerator. The scalar/gauge generators independently generate all20 ordinary SM cubic species; a 15714-component CP-conjugation audit finds zero for their connector flavor coefficients. Those connector and adjacent mass-topology reductions are documented as supporting closure arguments, while the numerical result retains its exact crossed scope.

Read [EW_CROSSED_MASS_PHASE.md](EW_CROSSED_MASS_PHASE.md). Run `python verify_ew_crossed.py` and `python verify_crossed_uv_fixture.py`; their outputs are `ew_crossed_results.json` and `crossed_uv_fixture_results.json`. Both pass. Direct topological matching is not inferred from this number.

## Remaining physical obligations

The finite-new proof uses the selected aligned renormalizable texture and zero leading hypercharge/new mixing. It does not cover quality-induced vertex/mass shifts or the higher radiative order at which kinetic mixing restores an upstream new-vector endpoint. The ordinary crossed value is defined in a particular zero-momentum Feynman-gauge mass-matching prescription; it is not asserted to be an independently gauge-invariant observable. Direct gluonic matching with two additional boson exchanges remains independent of these mass-phase calculations. No full landmark solution or total theta bound follows from the present result alone.
