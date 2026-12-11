# Internal audit and final scope

Date: 11 December 2026.

The root research agent independently read `verify_gaussian_constraint.py` and its result file in full. It confirmed the finite-shell moments, negative reflection Gram matrix, exact $J-2$ norm-source coefficient, reduced-action stationarity and Hessian, and the limited scope of the threshold test. It required the final notes to distinguish failure of a fixed-background hard-norm prescription from any assertion about every full gravitational integral; that qualification is explicit throughout.

A separate research agent independently derived and then reviewed the connected-chain certificate in `HARD_CONSTRAINT_POSITIVITY.md` and the relevant verifier section. It confirmed:

- The inverse of the connected nearest-neighbor quadratic form.
- The delta-shell moments $\langle q_+^2\rangle=\Phi/4$ and $\langle q_+^2q_-^2\rangle=11\Phi^2/240$.
- The strict-positive-time test $F=q_+^2-\Phi/4$, its norm $-\Phi^2/60$, and the Gram determinant $-\Phi^3/720$.
- The ordinary canonical measure's reflection positivity by conditioning on the central lattice site.
- The positivity of mixtures of normalized canonical reflection-positive measures and their inability to equal a sharp action shell.

An initial two-half illustration required a boundary-condition qualification. The final main certificate uses a connected three-interior-site chain with only the outer endpoints fixed, and its test function depends on the strict positive-time site. The review also required “delta-shell measure” rather than unqualified “uniform surface measure on an ellipsoid.” Both refinements are included. No change of coordinates is used to redefine the observable algebra.

`verify_nonlinear_resummation.py` checks the exact norm integral against independent noncentral-chi and folded-normal formulas, proves a separate coupling bound for its compact-minus-uncompact difference, and verifies positive total covariances. Its result is a bare regulated insertion, not a renormalized completion. No external peer review of either note is claimed.

## Accepted conclusions

The fixed-background hard quadratic norm prescription has an explicit local reflection-positivity obstruction. A positive mixture of canonical theories preserves that positivity under the stated assumptions, but removes the exact sharp norm constraint. The finite-mode integral, source response, and reduced Hessian are complete for their stated finite functional. The original nonlinear source has an exact regulated one-dimensional integral, but its matching and foliation contour remain unspecified.

## Conclusions not established

No complete gravitational measure, ultraviolet completion, positive-mixture stabilization mechanism, observed-curvature selection, universal no-go theorem for sequestering, or full landmark solution is established. The small-species homogeneous saddle in the note remains a diagnostic and is not promoted to a physical vacuum solution.
