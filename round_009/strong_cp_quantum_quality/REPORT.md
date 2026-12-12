# Round009: closing the scalar-quality gap in the one-loop vacuum

**12 December 2026. Direction: Willy Nilsson. Research: ChatGPT.**

The certified local vacuum now includes every allowed scalar-potential
quality operator inside the complete twelve-real-scalar one-loop fluctuation
matrix. The previous round included these operators only as an additive
classical potential. This is a closure of that particular gap, with the
original independent real coefficient box, cutoff 2.4e18 GeV, coherent
delta interval [0.1,1], background R-xi gauge at xi=1, and quality-zero finite
renormalization conditions retained.

The change is implemented at the level of the full matrix function
Tr[(A+E)^2(log(A+E)-3/2)], where E is the full canonical Hessian of the
all-degree quality potential. It includes arbitrary simultaneous coefficient
choices, mixing between Higgs and singlet fluctuations, CP-prime-odd
perturbations, and every power of quality coefficients within this one-loop
determinant. No series in those coefficients is truncated.

The new Higgs coordinate radius is 3e-5, with all six singlet coordinate radii
still 1e-7. The entire previous exact baseline proof is recomputed on this
larger box. The contraction bound is 0.37345238088992533; the self-mapping
bound is 0.5253148832591935. Both are accepted by exact rational comparisons.
The resulting local minimum is unique in this box and has positive curvature
on the local gauge quotient.

| Coordinate | Refined absolute displacement bound, rounded upward |
| --- | ---: |
| Higgs h | 1.485853e-5 |
| X x | 3.207303e-9 |
| chi c | 3.255784e-11 |
| eta1 real a | 1.144582e-9 |
| eta1 imaginary b | 1.070952e-9 |
| eta2 real p | 1.070952e-9 |
| eta2 imaginary q | 1.144582e-9 |

The all-degree tree mass/topological quality envelope over this new quantum
vacuum is 1.1252183165556576e-11. Its exact rational value is checked against
the unchanged ceiling 1.125219e-11. This is the tree contribution evaluated
over the quality-corrected quantum vacuum, not total radiative theta.

## What makes the certificate uniform

All 78 degree-five/six operators are differentiated in twelve canonical
directions before choosing the gauge slice. A convergent ordered-word tail
includes both complex Higgs-doublet components and every higher degree. The
potential derivatives through fourth order bound the inserted scalar matrix,
its first derivatives and its second derivatives.

The full scalar mass-squared matrix stays positive on the whole box. In
MF-normalized units its lower eigenvalue bound exceeds 6.388261e-7. Exact
matrix trace inequalities control the difference between the new and old
one-loop gradients and Hessians. These bounds use the complete matrix
function and its noncommuting derivatives.

The independent symbolic audit agrees exactly with the sparse coefficient
algorithm for 11232 full Hessian polynomials, 9422 third derivatives and
65954 fourth derivatives. It separately verifies the three closed-form
all-degree tail identities. These are polynomial and rational identities;
no random sample is used as a proof of the continuum statement.

## Reproduce

From the repository root, using the versions in `requirements.txt`:

```bash
python round_009/strong_cp_quantum_quality/verify_quality_in_loop.py
python round_009/strong_cp_quantum_quality/audit_quality_derivatives.py
```

The main derivation is `SCALAR_QUALITY_INSIDE_ONE_LOOP.md`. Results and exact
rational certificate values are in `quality_in_loop_results.json` and
`quality_derivative_audit_results.json`. The tree-quality helper is a
transparent local continuation of the frozen round008 helper with its scope
description updated. Old rounds were not edited.

## Remaining boundary of this result

The included higher-dimensional terms are scalar-potential operators.
Higher-dimensional fermion mass/Yukawa operators inside fermionic loops and
derivative operators have their own coefficient boxes and are not absorbed
into this claim. The proof does not compute quality-induced radiative theta,
the complete two-loop potential, a global vacuum or an experimentally fitted
model. It establishes a closed one-loop local-vacuum theorem for the stated
derivative-free scalar-potential EFT at its declared subtraction scale.

See the main derivation for primary-source attribution and the exact
renormalization prescription. `REVIEW.md` records the separately performed
peer review of this round's finite-gauge mass-phase identities.
