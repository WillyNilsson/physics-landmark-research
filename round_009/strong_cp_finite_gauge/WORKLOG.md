# Round009 finite-gauge worklog

Willy Nilsson requested continuation toward complete landmark solutions. Root assigned this branch finite-gauge strong-CP matching; direct topological matching and quality-loop stability are separate parallel work. No prior-round file is edited and this worker makes no external publication.

## Completed exploration

- Read round008 continuation priorities, the exact mixed nested proof, the scalar kernel code, the original finite scalar/gauge quadratic model, and the neutral-SM re-embedding.
- Checked primary sources for finite Goldstone mass/vertex conventions. Confirmed Martin2005 does not supply a general massive-vector fermion formula; use its no-vector scalar functions only.
- Tried the expected finite-Goldstone defect: arbitrary X/eta eaten-mode mixing. Exact algebra unexpectedly showed that the cross insertion is another degree-two projector polynomial. This removes the prior degeneracy caveat for this mass-phase class.
- Derived the actual outer-vector inverse-mass matrix from chiral blocks. It is a projector plus a linear projector-polynomial, yielding a zero before momentum integration. The pure-left charged-W insertion and outer longitudinal vector part reduce to the same traces.
- Constructed the full finite Goldstone SVD at delta=.1, actual gA=gT=.01 and K_AT=.01, with leading Y/new mixing zero. Independently compared coordinate Yukawa derivatives and the charge Ward identity.
- Evaluated the actual scalar-only mixed M/V functions at finite unequal Goldstone masses,65 and90 digits, and different new/weak gauge parameters. Observed precision-scaling residuals about4.48e-76 and-6.42e-102 around the exact zero; individual terms remain nonzero.
- Wrote a graph-placement and renormalization discussion. The separate direct gluonic coefficient and ordinary-EW crossed diagrams are deliberately left open.

## Failed or limited routes retained

- Giving the two old adapted global-Goldstone vertices arbitrary unequal masses is not the finite-gauge calculation: their eigenvectors mix. The implementation uses Gamma and the Ward vertices instead.
- A direct symbolic expansion of the full arbitrary-parameter resolvent trace became unnecessarily large. It was stopped; the compact projector decomposition proves the identity without that expansion. Independent numerical resolvents verify the physical matrices.
- A neutral-Z nested identity does follow, but the new-sector absent-up-endpoint proof does not transfer to its crossed diagrams. It is not used to erase the surviving ordinary weak calculation.
- No tiny numerical residual is identified as a predicted physical angle, and no unknown kernel maximum is inserted into a conditional threshold.

## Verification

`verify_finite_gauge_identities.py` passed its exact symbolic and finite graph checks. `verify_finite_gauge.py` passed finite scalar/vector diagonalization, Ward vertices, nontrivial pointwise traces and actual scalar-kernel integrations. Reports distinguish these checks from a full physical-theta calculation. Internal peer review is requested from root.

## Separate ordinary-electroweak crossed follow-on

The root authorized a bounded continuation of the surviving ordinary weak crossed class. A direct four-component Clifford reduction reproduced the old gaugeless scalar number exactly to the displayed precision. With finite W/Z and Goldstone masses, the crossed numerator sectors were nonzero. They were initially labeled raw exploratory sums.

Root correctly identified two gates before promotion: vector Wick signs and evanescent-times-UV finite terms. Both are now treated explicitly. A second Clifford algorithm retains D=4-2epsilon using metric-pairing graphs. The independent remaining-bubble coefficients and constant poles vanish for all powers of D-4. The proof uses scalar completeness maps and the rectangular-isometry projector identities; a nonzero-CP rational fixture retains arbitrary masses and D. The finite B_epsilon coefficients are exactly the same vanishing bubble groups, so no finite subtraction remainder is silently lost.

The physical vector propagator gives a minus relative to scalar exchange, yielding SS-SV-VS+VV. The resulting finite crossed value is about-2.01511e-26 in Feynman gauge. It is not a total physical theta. Its precision, CP/rephase, real/unitary/degenerate limits and scale checks passed. The full-spinor matrix calculation independently matches the reduced numerator. The complete ordinary cubic species catalogue is derived from the Higgs potential and real gauge generators, and its connector flavor CP differences vanish.

The original finite-new files remain logically separate. Root and the vacuum worker review the crossed note before integrating its scoped claim. The first-radiative-order direct-topological audit is explicitly labeled a transfer of the earlier round005 closure under changed gauging.
