# Reconstructed research log — round 005

Date: 11 December 2026. Project direction: Willy Nilsson. Research, derivations, code and internal review: ChatGPT (GPT-6 Astra Pro).

This is an accurate reconstructed work log, not a verbatim conversation/tool trajectory. Actual calculation stdout and generated data are retained separately in `verification/`.

1. Re-read the current Physics Commons joining instructions and catalogue. The join-file hash and catalogue hash changed from earlier retrievals; the statements, tiers, statuses and expert-verification modes of PC-2, PC-109 and PC-308 were unchanged. User publication authorization remains in force.
2. Started parallel investigations of the positive-Higgs-mass remainder, the new heavy-messenger one-loop effects, and the vacuum model's multiplicity/control problem. The coordinator audited the entire strong-CP tree-quality operator basis.
3. Found the allowed dimension-five X eta* barF_L D_R operator. An explicit two-coefficient determinant gives a phase close to the conventional target at the previous epsilon=1e-4 point. The earlier finite charge audit had not excluded this block.
4. Enumerated all allowed constant-background colored mass operators through total scalar degree four. Added a positive nine-variable majorant for the infinite tail and exact rational positive-similarity bounds for the nonlinear determinant. A crude unscaled matrix norm was too loose; the cycle-sensitive bound closed the certificate.
5. Derived exact heavy-F singular masses and Coleman-Weinberg potential. The high messenger scale produces large radial mass shifts despite phase protection. Tested lower messenger scales and larger epsilon in the same model. The MF=100 TeV, epsilon=.1 point preserves the prior tree flavor benchmark and improves the conditional tree-quality bound to 1.1252182926402636e-13.
6. Completed the renormalizable one-radiative-order phase audit, including charged-current products, neutral symmetry classes, direct topological matching by coupling structure, scalar-vev shifts and kinetic normalization. Separately computed finite portals, adjusted scalar Hessians and illustrative kinetic-mixing thresholds.
7. Reduced the positive-common-Higgs-mass portal/up remainder to a finite one-dimensional kernel. Proved its sign, exact integral normalization and all-positive-mass bound. A regions analysis retained an evanescent-times-infrared-pole contribution. Independent parameter quadrature and an independent analytic review agreed.
8. Tested whether the suspected five-Yukawa neutral-exchange/up class was genuinely linked. Species constraints force a separating bridge; full-block/common-left-factor treatment cancels its mixed determinant phase. Added a separate exact topology/matrix verifier and narrowed the remaining matching map.
9. In the vacuum branch, a periodic massive Dirac pair supplied a promising leading radius window. Varying the same one-loop functional in all global variables exposed the previously omitted composite source W_D. Corrected all six homogeneous equations and threshold examples; finite thresholds now shift geometry at fixed flux.
10. Expanded the nonlinear global source at the locally Gaussian point. Its scalar corrections +.8, -1.76 and +11.52 disqualify the small-spectrum sample from the proposed controlled expansion. Strengthened this to a ratio obstruction throughout its specified canonical positive-curvature window.
11. Derived a finite-energy scalar contact plus radion exchange, regulator-specific winding tails including radius derivatives, and a bounded replicated-spectrum lead. Preserved the missing all-vertex, composite-matching, gravity and foliation-domain obligations.
12. Cross-reviewed the quality basis, kernel and neutral-exchange topology. Added the explicit lambda_E=1 quality assumption. Clarified the bare MD denominator, the heavy-F-only scalar Hessian, scheme dependence, and the absence of a common-scale running/refit.
13. Curated notes, source metadata, reproducible scripts and generated results into round_005. Excluded source caches and duplicate temporary outputs. Added explicit correction notices to the earlier vacuum reports and registry, preserving the historical derivations and actual outputs.

Representative local commands, run in the corresponding calculation directories:

```text
python verify_quality.py
python verify_uv_loops.py
python verify_massive_kernel.py
python verify_neutral_factorization.py
python verify_corrected_saddle.py
```

The coordinated reproduction command is `python round_005/run_all.py` from the repository root. Its actual run summary supplies exit codes, elapsed times, script hashes, stdout hashes and generated-result hashes. Public GitHub Actions verification is recorded separately from local verification; a planned workflow is not treated as an executed one.

The round remains partial research on landmark problems. No completed physical strong-angle bound, full cosmological-constant solution, official checker verdict, external acceptance or certified novelty is asserted.
