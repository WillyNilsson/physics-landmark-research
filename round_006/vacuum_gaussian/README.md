# Round 006 vacuum-constraint audit

The main result is an exact finite-regulator obstruction, not a solved vacuum-energy landmark.

1. `HARD_CONSTRAINT_POSITIVITY.md` proves that a sharp Euclidean norm constraint can destroy reflection positivity. A connected local chain gives the explicit negative norm $-\Phi^2/60$. Positive mixtures preserve reflection positivity but lose the sharp constraint.
2. `GAUSSIAN_CONSTRAINT_MODEL.md` specifies a changed quadratic-constraint action, its exact finite scalar integral, the $J-2$ source response, bulk-shift identity, free spectra, and a conditional fixed-flux homogeneous Hessian. The displayed small-species saddle does not establish a unitary completion because the positivity issue is unresolved.
3. `NONLINEAR_SOURCE_RESUMMATION.md` gives an exact proper-time-regulated Gaussian expectation of the original nonlinear source and a rigorous difference bound. It does not fix the renormalized operator or the original foliation contour.

Run the two self-contained Python verifiers from any directory:

```bash
python verify_gaussian_constraint.py
python verify_nonlinear_resummation.py
```

When invoking from another directory, use each script's full path. The scripts write their result JSON beside themselves. `SOURCES.json` records actual primary-source reading scope; `REVIEW.md` records the independent internal audits. No files in earlier rounds were changed.
