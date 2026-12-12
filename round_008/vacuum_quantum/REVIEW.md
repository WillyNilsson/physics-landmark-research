# Internal review and precise claim boundaries

## Vacuum branch self-audit

- Re-derived the fixed-volume-form action from the FLRW Einstein kinetic term, retaining the negative volume kinetic sign and the distinction between volume time and proper time.
- Specified L2(dv), the Dirichlet half-line domain, the sine transform and the self-adjoint group. The result is a Lorentzian positive Hilbert norm; the Hamiltonian is unbounded below, and no conventional positive Euclidean measure is asserted.
- Checked that the energy-density integration parameter shifts with B at unchanged geometry state. Holding its numerical spectral distribution fixed is explicitly a different prescription.
- Proved the sharp Dirichlet inequality by a completed square and exhibited its saturating family. Included Robin and Neumann qualifications, conserved spectral weight, the absence of a normal dilation-invariant state and the nonnormalizable zero-curvature filtering endpoint.
- Re-derived the cubic-torus scalar determinant by Poisson resummation, checked its normalization against an independent proper-time product sum, and proved strict monotonicity and a Dirichlet form bound.
- Derived the volume-time double-commutator identity, with compact support removing boundary terms. The finite-grid example is supplementary and is not called continuum gravity.
- Proved the Gaussian average's m^-5 coefficient and global m^-11 remainder using positive Bessel moments. Expanded the proof to a normalized density with p(v)~c v^s, s>1/3, by splitting at a fixed positive volume and using dominated convergence. The density exponent alone does not establish a kinetic form domain.
- Included the exponential bound for states supported at v>=v_min>0. A nonzero response refutes universal exact threshold independence at fixed state; it does not establish failure of approximate small-curvature stability.
- The determinant's use in the Hamiltonian is explicitly the zero-derivative adiabatic truncation. No full time-dependent determinant, matter-geometry entanglement treatment, inhomogeneous gravity, observational fit or trans-Planckian prediction is inferred.
- Checked written Markdown for carriage returns and other control bytes. No external paper text is copied into this branch.

The code uses exact SymPy identities, mpmath quadratures and fixed float64 SciPy calculations. Analytic positive-tail inequalities are proved in the notes. Decimal quadratures are not directed-rounding interval certificates. This internal audit is not external expert verification or a historical-priority verdict.

## Independent review of the root resolvent certificate

Reviewed `../strong_cp_resolvent/POSITIVE_RESOLVENT_CERTIFICATE.md` and `verify_resolvent_certificate.py`, then independently reran the verifier successfully.

Re-derived the endpoint cofactor sign, the zero lower moments, the logarithm resolvent integral, the Schur-complement determinant sandwich, and the dominated chiral limit. Checked the heavy-block eigenvalues, rational interval elementary integration and comparisons, and the uniform vacuum-box bound using a matrix operator-norm perturbation. Checked that the path numerator includes the Higgs, X and both eta magnitude envelopes with the correct powers, and that the beta insertion has fixed Yukawa couplings in the uniform-box calculation. No mathematical gap was identified within its stated radiative-potential scope. It is not a computed physical theta amplitude.

## Independent review of the quantum vacuum basin certificate

Reviewed `../strong_cp_quantum_vacuum/ONE_LOOP_QUALITY_BASIN.md` and `verify_quantum_basin.py`. Identified the same exact-input issue independently noticed by root: the printed up-mixing matrix is not exactly orthogonal, so the up determinant must use the literal rational Yu Yu^T rather than its intended printed eigenvalues. The author corrected this with a full 3x3 up-sector matrix.

Independently reran the corrected verifier successfully. It returned contraction `0.37149602122328423`, self-map `0.5244345654631849`, Higgs-coordinate displacement bound `5.242217867904262e-6`, and tree-quality envelope `1.1252183087652681e-11`.

Re-derived the key third-derivative trace inequality: the second derivative of the gradient function is positive for repeated Hermitian directions, the trace against A is exactly twice the Hilbert-Schmidt norm squared, and polarization retains the coefficient two. Checked the polar-basis/residual center errors, certified logarithm/square-root/pi construction, exact LDL acceptance of relative bounds, finite-radius chain rule, scalar/vector/ghost multiplicities and complex down-matrix realification. Checked the finite tadpole and Higgs-quartic cancellations, the anisotropic contraction proof and the separate worst cases in the coherent delta family. No further mathematical gap was identified in the declared potential truncation. Quality insertions inside loops, total physical theta, full running and global vacuum selection remain outside it.
