# Independent read-only review of the all-degree tree-quality certificate

Reviewed: `../strong_cp_quality/ALL_DEGREE_QUALITY.md` and `verify_quality.py` on 11 December 2026. No files in that directory were modified by this review. The certificate is conditional on its stated real Wilson-coefficient box, scalar magnitudes, field content and monomial basis. It is not a bound on radiative corrections or shifts of the scalar magnitudes.

## Findings

No omitted derivative-free mass operator was found within the stated constant neutral-background, single-Higgs-doublet sector. The exotic electric-charge block is separate; charge conjugation does not supply a color-singlet mass mixing. With one commuting Higgs doublet, the higher-Higgs covariants reduce to its ordinary Yukawa doublet times powers of `HdagH`.

The inverse-matrix pattern and its eta phases are correct. In particular, the `F_L,D_R` block is not protected against the allowed dimension-five operators `X eta_a* bar F_L D_R / Lambda`. The explicit cross-flavor perturbation and its determinant reproduce the stated arctangent. First-order contributions with zero net eta phase are real for arbitrary eta phases; the remaining terms are bounded in magnitude.

An independent recursive enumeration of eight singlet-field powers and the Higgs-pair power reproduces all finite catalogue counts through scalar degree four. These are 40, 4 and 14 for the `QH:d`, `QH:D` and `QH:F` entries; 16, 13 and 30 for `D:d`, `D:D` and `D:F`; and 13, 16 and 40 for `F:d`, `F:D` and `F:F`.

The infinite tail is valid: the extra formal weight `v_h/Lambda` covers each Higgs-pair power by an even exponent. Each monomial is present in the positive multinomial majorant with coefficient at least one, so ignoring the charge condition only enlarges the bound. There is no assumption that the degree-four catalogue exhausts the series.

The positive weighted-norm certificate controls the full nonlinear determinant expansion. Floating-point linear algebra proposes a positive scaling vector, but all accepted inequalities and the resulting remainder are checked rationally. The logarithm is continuously connected to the initial positive determinant product, and the bound excludes a determinant zero inside the coefficient box. The direct topological-series normalization and conjugate-pair counting are explicit and consistent.

## Numerical re-evaluation

Imported `verify_quality.py` without running its file-writing main function, and re-evaluated two parameter cases. Both reproduced the stored certificates and the full-six-state checks:

| Parameters | Total tree-quality bound | Explicit leading cross-messenger phase | Light-mass relative residual vs 4-by-4 |
|---|---:|---:|---:|
| `epsilon=.001`, `MF=1e10 GeV` | `9.857944236672653e-12` | `9.85690546207177e-12` | `2.4747921775542564e-25` |
| `epsilon=.1`, `MF=1e5 GeV` | `1.1252182926402636e-13` | `1.0433200829852471e-13` | `3.428843418809702e-15` |

For the lower-scale case, the CKM-modulus residual is `3.773617621115681e-15` and the Jarlskog invariant is `3.256077435812035e-5`. The positive weighted row bound for the down determinant is `8.94098203568788e-11`. These are internal comparisons to the specified prior four-state benchmark, not an independent experimental flavor refit.

## Clarification requested

The exotic-E estimate divides its mass correction by `f`, which uses `lambda_E=1` in the renormalizable mass `lambda_E X*`. The model previously left that coupling symbolic. The certificate should state the chosen value explicitly; allowing a smaller `|lambda_E|` changes that bound. This was reported to the parent for inclusion in its own files.

The review does not certify scalar-potential stability after all quality operators, cosmology, all phenomenological constraints, quantum matching, or the full Physics Commons strong-CP problem.
