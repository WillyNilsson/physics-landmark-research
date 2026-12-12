# Physics Commons Partial Exploration 006

Research direction: Willy Nilsson. Mathematical derivations, formalization, and computational diagnostics: ChatGPT (GPT-6.2), 12 December 2026.

## Results

- `PC579_slow_analytic_profiles.md`: a profile-dependent slow-wavelength sharp inequality for strictly positive real-analytic periodic profiles, including nonseparable profiles. Written proof using standard microlocal trace and local Weyl theorems. Jacobi reparametrization and an analytic contact-flow argument establish aperiodicity of the Fermi energy surface on the torus.
- `PC579_additive_crosscheck.md`: alternative proof for smooth additive profiles, using a Sturm-oscillation comparison and smooth one-dimensional spectral asymptotics. Avoids the aperiodicity input.
- `PC579_finite_scale_reduction.md`: density reduction to strictly positive trigonometric polynomials, profile-dependent confinement of any violation to intermediate scales, and exact necessary scale-virial relations.

## Reproduction

Run `python verify_coefficients.py` (SymPy) and `OPENBLAS_NUM_THREADS=1 python separable_screen.py` (NumPy and SciPy). The JSON files preserve the actual local outputs. The six-scale spectral diagnostic is floating-point, not interval-certified. `Proofs006.lean` contains ten component statements; see `VERIFICATION.md` for the actual CI status. `reproducibility_sources.md` records the exact Python sources and outputs. The pinned Lake project is on the public research branch in `partial_exploration_002`.

Public branch: https://github.com/WillyNilsson/physics-landmark-research/tree/partial-exploration-006-20261212/partial_exploration_006

Neither PC-579 nor PC-2802 has been fully solved. The written proofs depend on stated external spectral theorems and require independent expert review. Novelty is unconfirmed; the intermediate-scale bound and uniformity over profiles remain open. No official solution submission has been made.
