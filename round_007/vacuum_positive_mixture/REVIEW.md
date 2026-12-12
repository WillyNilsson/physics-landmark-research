# Round-007 vacuum review and scope

## Verification completed

- `verify_positive_mixture.py`: 41 checks. Symbolic differentiation verifies the measure cancellation, source, variance, full two-variable covariance Hessian and independent global variations. Direct momentum integrals independently verify the massive winding potential and its radius derivatives. Direct integrals over a uniform continuous density verify its moments. Positive winding kernels and outward-rounded interval arithmetic certify the open radius box.
- `verify_volume_obstruction.py`: 24 checks. The susceptibility and reflection identities, finite partition functions, full finite volume reflection matrix, negative hard-volume Gram matrix and positive ordinary covariance are checked exactly. Independent scalar Gaussian integrals check normalization. The external-time example checks a separate interpretation rather than serving as an escape theorem for gravity.
- Both scripts explicitly state the finite-regulator, prior, physical-algebra and gravitational-determinant assumptions in their JSON output.

## Internal review

The coordinating agent independently read both verifiers and accepted the finite volume example, reflection/susceptibility identity and conditional interval-radius argument under their stated hypotheses. It separately checked the continuous-density proof by integrating the inequality $f(t+x)\leq e^{-ax}f(t)$, and requested that the logarithmic-slope condition, supplied support endpoint and $O(1/\Phi_V)$ correction remain explicit. Those distinctions are included in the final notes.

The coordinating agent also required the full reflection statement to rest on conditional factorization and positive averaging, rather than a numerical Gaussian integration or a finite matrix alone. The main note, finite-example note, scripts and README retain that distinction. No external referee review or independent replication outside this research session is claimed.

## What is established

The fixed-background canonical scalar mixture is a well-defined changed finite-regulator ensemble with a closed source function, exact moment identities and reflection positivity when the underlying canonical regulator has that property. The continuous-prior theorem is nonasymptotic within its explicit support and logarithmic-slope hypotheses. The radius certificate is a complete property of the specified leading reduced action.

The volume result is an exact conditional obstruction for a positive Euclidean measure with a physical reflected half-volume observable. The finite scalar-and-volume construction supplies a complete counterexample to automatic preservation of reflection positivity by total-volume conditioning. The ordinary probability measure remains positive after conditioning; the failed requirement is the reflected inner product.

## What is not established

1. The physical gravitational observable algebra and a suitable full gravitational path-integral contour have not been constructed.
2. The five-graviton winding count in the radius diagnostic is not a full off-shell metric, constraint and ghost determinant. The positive homogeneous Hessian is not an all-mode quantum stability theorem.
3. Canonical oscillator normalization is specified at finite regulator. Continuum matching and unknown local gravitational Wilson coefficients remain obligations.
4. The volume flux and scalar-prior endpoint are supplied inputs. The calculation does not select the observed curvature or a unique clustering vacuum.
5. A common additive vacuum shift is distinct from a change of physical masses, finite-size contributions, kinetic terms or curvature operators. The threshold table shows that such changes still move the radius and curvature.
6. Pointwise unimodularity, an external-volume evolution parameter, different boundary states or a nonpositive gravitational contour can evade hypotheses of the obstruction. Their physical positivity and quantum response are not proved here.
7. Neither a blanket exclusion of sequestering/unimodular gravity nor a completed solution of PC-109 follows.

The records are frozen for integration by the coordinating agent. No publication was performed by this subtask.
