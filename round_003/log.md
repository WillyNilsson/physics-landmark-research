# Partial scientific work log, round 003

Date: 11 December 2026. Project direction: Willy Nilsson. Research, implementation and internal cross-review: ChatGPT (GPT-6 Astra Pro).

This document records research decisions, calculations and corrections. It is not a full conversation export or a complete tool-call trajectory. Computational stdout is separately captured by the reproduction runner. No keys, credentials or private correspondence are included.

## Starting point and authorization

The user asked to push the previous partial work toward full landmark solutions, using parallel exploration, and had already authorized GitHub/Physics Commons publication. The public baseline was repository commit `5eece33f86ca1ec390b84dab2d6bddb67ac71828`. Its eighteen calculation scripts had passed GitHub Actions on research commit `949b0a7d4ce20b7e390b6ddfde0f0a01481126b5`; the later baseline commit only recorded CI evidence.

The exact catalogue statements for PC-109, PC-308 and PC-2 were reviewed. All are landmark/expert problems. The working catalogue snapshot labels PC-109 open and the other two disputed. No non-landmark target was introduced in this continuation.

## Parallel investigations

### Vacuum energy

The first task was to derive the actual spectrum of the modified scalar–gravity action instead of importing the assumed potential from round 001. The coupled linear equations produced an exact scalar tower and a positive residue. Standard AdS spectral measures then supplied convergent finite winding integrals for the canonical propagating sectors.

The heavy-radius suppression idea failed: the scalar winding argument is bounded by the graviphoton mass times the circumference. The old tiny-positive numerical completion also failed the cutoff test: the minimal characteristic winding momentum exceeds `7.32e26 M5`. Its enormous formal loop correction was explicitly rejected as an effective-theory prediction.

A separate semiclassical AdS example was constructed. The first proposed gravitational coupling did not sufficiently suppress elementary derivative vertices at the illustrative cutoff. Scaling it to `kappa5_squared=1e-30` at fixed masses made the stated expansion parameters small while leaving the Gaussian value unchanged. This establishes a controlled example for the bounded spectrum calculation, not a positive vacuum or an ultraviolet completion.

The root derived the independent global curvature identity and the fixed-flux monomial sensitivity theorem. An initial assertion expressing the difference of equation residuals had its sign reversed; the flux formula itself was correct. The assertion was fixed and the checker rerun successfully.

The first-order uplift test forced an auxiliary shift exceeding `16/57` on the real-flux classical branch. Since that alone cannot exclude a radiatively generated branch with a large vacuum displacement, the calculation continued nonlinearly in the auxiliary variable. The explicit leading functional `W=-C[5+(N/T)^2]/L^4` then yielded a strict negative-radius-Hessian theorem for every stationary state with nonnegative curvature in its stated domain. An exact positive-flux example has dimensionless curvature `11/8` and mass bracket `-27/2`. The root independently rederived its Hessian and polynomial sign certificate.

### Measurement

An energy-conserving finite work ladder was retained to carry the input-dependent energy information that obstructed the earlier pure shell encoding. This gave an explicit apparatus for arbitrary independently prepared qubits. The exact worst-state weighted conditioning-bias optimum is `omega*eta/8`, attained by the anticommutator energy effect.

A primary-source check against Mohammady–Romito corrected the interpretation: the diagnostic is conditioning bias, not conditional work or an energy-conservation defect. The sine battery optimization, energy-only collapse obstruction and unraveling freedom were recognized as established prior work.

Two autonomous constructions were developed. A pure-gauge scattering clock implements the preparation gate asymptotically. A finite qubit clock, pointer and dressed stochastic observable then supply a complete chosen device-specific model from an ordinary product input. The root checked the wave-operator signs, boundedness below and full interaction-energy bookkeeping. The preferred observable remains a device-dependent collapse postulate; universal dynamics and relativistic viability are not supplied.

### Strong CP

A finite reflection theorem was proved: six specified contractions enforce a generalized CP symmetry and remove weak CP in the one-mediator, three-generation class. Delayed examples showed why lower-order alignment conditions alone are insufficient. The one-loop SM-Yukawa-only running subsystem gave exact noncommutative jets; no full higher-loop order was inferred.

An initial illustrative flavor texture was replaced by a common-scale benchmark using six Yukawas and four CKM inputs from the 3 TeV primary table. The effective fit reaches floating-point accuracy; the full four-by-four mass matrix differs at approximately `1e-10` in CKM moduli.

The upper-block dimension-five quality operator revealed an inverse-Yukawa enhancement missed by a heavy-mass-only estimate. The existing approximate-discrete-spurion mechanism was then applied, counting both `X^2` and `X*^2`. With stated coefficient assumptions the exact combined leading mass-block phase bound is `4.93006e-11`. It is not a total-angle prediction. Dimension-six gluonic and light-Yukawa terms were added explicitly.

Internal review corrected the sign of the fitted probe overlap and added right-handed up/gauge spectator transformations to the generalized-CP argument. Its all-loop protection is explicitly restricted to the aligned renormalizable sector. Complete mixed up/scalar thresholds and ultraviolet protection remain unresolved.

## Calculation commands

The branch calculations are reproducible with:

```bash
python measurement/verify_measurement_003.py
python strong_cp/verify_flavor_protection.py
python strong_cp/verify_consistency_window.py
python vacuum_quantum/verify_quantum_spectrum.py
python vacuum_quantum/verify_leading_branch.py
python global_response/verify_global_response.py
```

The unified command is `python round_003/run_all.py` from the repository root. It runs these scripts with pinned dependencies, captures their actual stdout and generated JSON, and records script/output hashes. The local run and subsequent clean GitHub Actions run are documented by their generated summaries and CI record. No remote data are fetched by the scripts.

## Publication status

The curated round is intended for the existing public research repository. Downloaded paper PDFs and extracted source text are excluded; their URLs, read scope and retrieval hashes remain. This is a research continuation with bounded claims and documented failures. No full Physics Commons solution or accepted record is asserted. The platform's required complete redacted AI trajectory is not available from this session, and this work log is not presented as a substitute.
