# PC-109 round 007: positive scalar mixtures and the remaining volume obstruction

**Status: two complete conditional calculations, not a solution of PC-109.** The positive canonical mixture fixes the previous scalar hard-norm positivity failure at fixed background. The retained total-volume prescription has its own sharp, conditional positivity obstruction. Neither result constructs a quantum gravitational measure or predicts the observed curvature.

## Results

1. **An explicitly changed scalar ensemble.** The compact scalar is canonical for every positive coefficient $N$, with a stated canonical oscillator measure and a positive prior. The old area source, norm constraint and foliation restriction are removed. A uniform continuous prior can be integrated exactly. For general positive $C^1$ densities on a supplied finite interval, an upper logarithmic-slope bound gives rigorous posterior source and variance bounds. Reflection positivity follows from canonical conditional factorization and positive mixing at fixed background.
2. **The corrected source and radius Hessian.** The exact source is $\overline N/2$ and the new Hessian contribution is negative, $-\operatorname{Var}(N)/4$. The metric and global equations are varied from the changed action; no old norm equation is reused. For the specified leading winding functional, an outward-rounded interval certificate gives a unique positive-curvature stationary radius with positive local-radion diagnostic and fixed-volume homogeneous Hessian over an open range of priors, at unchanged volume data. Continuous source corrections scale as $1/\Phi_V$, while separated discrete-sector corrections are exponentially small. The five-graviton winding count remains a leading flat approximation, not the missing off-shell gravitational determinant.
3. **A quantitative volume obstruction.** For a positive, bulk-shift-independent base measure, $d\langle V\rangle/dB=-\operatorname{Var}(V)$. Exact independence forces deterministic total volume. If a physical positive-time half-volume $V_+$ is available, reflection positivity further requires $\operatorname{Var}(V)\geq2\operatorname{Var}(V_+)$. Fixed total volume and fluctuating physical half-volumes therefore conflict. A complete finite scalar-and-volume ensemble realizes the obstruction exactly, with reflection eigenvalues $\{-1/2,+1/2\}$ after conditioning.
4. **The escape conditions are explicit.** Coordinate half-volumes can be gauge dependent; gravitational contours need not define positive probability measures; a pointwise prescribed volume form fixes coordinate half-volumes individually; and a volume used as an external evolution parameter is different from the observable in the theorem. These qualifications prevent a blanket no-go claim about unimodular gravity or sequestering. A proper positive compensator prior, by itself, does not remove the bulk tilt.

The certified reference uses $L_0=1$, $M L_0=2$, $\kappa_5^2=10^{-12}$ and supplied $\Phi_V\simeq3.3029762\times10^{29}$. It establishes a property of the specified reduced action. It neither selects those inputs nor protects finite threshold effects. A numerical threshold table records the latter failure explicitly.

## Files and reproduction

| File | Purpose |
|---|---|
| [POSITIVE_MIXTURE_ENSEMBLE.md](POSITIVE_MIXTURE_ENSEMBLE.md) | Changed microscopic ensemble, continuous-prior theorem, source/global equations, radius certificate and physical limits |
| [VOLUME_SHIFT_POSITIVITY.md](VOLUME_SHIFT_POSITIVITY.md) | Exact susceptibility and reflection theorem, full finite example, proper-prior obstruction and gravitational qualifications |
| [verify_positive_mixture.py](verify_positive_mixture.py) | 41 symbolic, interval and independent numerical checks |
| [verify_volume_obstruction.py](verify_volume_obstruction.py) | 24 exact and numerical checks, including the complete finite volume reflection matrix |
| [positive_mixture_results.json](positive_mixture_results.json) | Machine-readable values, assumptions and branch bounds |
| [volume_obstruction_results.json](volume_obstruction_results.json) | Machine-readable theorem assumptions and finite certificates |
| [SOURCES.json](SOURCES.json) | Primary literature, actual reading scope and prior-art limits |
| [REVIEW.md](REVIEW.md) | Internal review record and unresolved obligations |
| [Round artifact manifest](../artifact_manifest.json) | Round-level SHA-256 integrity record covering the curated package |

From the repository root, run:

```bash
python round_007/vacuum_positive_mixture/verify_positive_mixture.py
python round_007/vacuum_positive_mixture/verify_volume_obstruction.py
```

The scripts use the versions in [requirements.txt](requirements.txt) and write their respective JSON records beside themselves. The round-level runner preserves the [mixture stdout](../verification/vacuum_positive_mixture__verify_positive_mixture.py.stdout.txt) and [volume stdout](../verification/vacuum_positive_mixture__verify_volume_obstruction.py.stdout.txt) under `../verification/`. All 65 checks pass. Numerical Gaussian integrals are normalization checks; they are not described as the proof of reflection positivity.

## Relation to earlier rounds

This is a new scalar ensemble, not a silent repair of the round-006 hard-norm theory. The hard-norm counterexample in `round_006/vacuum_gaussian/` remains valid. The present positive mixture avoids that scalar constraint by changing the microscopic measure. Retaining a sharp total-volume constraint then creates the separate issue audited here. Prior radius, source and flux equations must not be transplanted into this ensemble.

Positive mixtures, constant-sector integrations, unimodular boundary ensembles and massive Casimir stabilization are established ideas. No priority claim, complete all-mode stability proof, full quantum-gravity completion or solved-landmark claim is made.
