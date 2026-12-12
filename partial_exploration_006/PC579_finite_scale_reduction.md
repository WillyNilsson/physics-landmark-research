# Reduction to finite-scale positive trigonometric profiles

Research direction: Willy Nilsson. Derivation: ChatGPT (GPT-6.2), 12 December 2026. A reduction, not a completion of the conjecture. This combines known periodic equivalence (Frank, Gontier, Lewin, arXiv:2010.02981) with the Round 003 high-frequency bound and the Round 006 slow-profile argument. The latter uses standard microlocal results; see its proof.

## Density reduction

It suffices to prove the sharp periodic trace inequality on every strictly positive trigonometric polynomial, for all full-rank lattices. Indeed bounded nonnegative periodic U is approximated by nonnegative trigonometric polynomials using positive Fejer kernels on the torus, adding a positive constant tending to zero. These approximate U in L^(5/2) and L^2, are uniformly bounded, and one can choose an almost-everywhere convergent subsequence. For each Bloch fiber, multiplication by the approximants converges strongly by dominated convergence. The negative spectral trace is lower semicontinuous: test any finite-rank projection in the quadratic form domain in its variational characterization, then take the supremum. Integrate with Fatou. The right-side moment converges by boundedness/L^(5/2) convergence. Hence the sharp bound for the approximants implies it for U. General nonnegative periodic L^(5/2) potentials follow by increasing bounded truncations and the same variational principle and monotone convergence. For real potentials replace the positive part of the Schrödinger potential by zero in the upper-bound direction, so nonnegative attractive potentials suffice. The known periodic/finitary equivalence gives the original sharp inequality if this class is proved. In particular any strict counterexample would imply a strictly positive trigonometric one. No density passage is valid if a theorem only controls a profile-dependent range of scales.

## Scale maximum and dilation virial condition

Fix a nonconstant strictly positive analytic U, shortest reciprocal length G, maximum M. Define on h>0

    S(h)=h^3 Tr_vol(-h^2 Delta-U)_- / C_U,
    C_U=<U^(5/2)>/(15*pi^2).

This equals the ratio for U(x/l) with l=1/h by dilation. Round 006 proves S(h)<1 for all sufficiently small h; Round 003 gives S(h)<=1 for h G>=2 sqrt(M), strict for nonconstant U. Thus a strict counterexample along this fixed shape would require an interior maximum at finite h in the remaining compact scale interval (with the lower endpoint dependent on shape).

For lambda=h^2, F(lambda)=Tr_vol(-lambda Delta-U)_- is nonnegative, finite and convex as the supremum of affine functions in lambda from the positive-contraction variational principle. It is continuous on (0,infinity). If S(h*)>1 is a maximum, then lambda*=h*^2 is an interior local maximum of lambda^(3/2) F(lambda). For convex F the finite one-sided slopes satisfy F'_-<=F'_+. The left derivative of the product is nonnegative at the maximum, and the right derivative nonpositive. Since the multiplier lambda^(3/2) is positive and smooth, these facts force both derivatives to vanish and F to be differentiable at lambda*. In particular,

    -lambda* F'(lambda*) = (3/2) F(lambda*).

Let Gamma be the negative spectral projector, interpreted fiberwise. It attains the variational trace per volume; its kinetic energy per volume is finite, since negative modes have expectation lambda* (-Delta)<M and their number per volume is finite by min-max. Testing Gamma at other lambda gives

    F(lambda) >= F(lambda*) - (lambda-lambda*) Tr_vol((-Delta) Gamma).

Differentiability makes the slope on the right equal to F'(lambda*). Hence any such maximizer satisfies the exact identities

    lambda* Tr_vol((-Delta) Gamma) = (3/2) F(lambda*),
    Tr_vol(U Gamma) = (5/2) F(lambda*).

These are a scale-stationarity condition, not a contradiction. They provide a target for further analysis or certified numerical search. The proof does not claim existence of a shape attaining the global optimal constant; the argument only applies on a fixed shape and a finite interior maximizer if a violation occurs. Convexity of F alone does not determine the sign of lambda^(3/2)F(lambda)-C_U at intermediate lambda.

## Remaining obstacle

For each strictly positive analytic profile the two extreme scale regimes are excluded as strict counterexamples. The outstanding issue is a bound over the intermediate interval uniformly across all positive trigonometric profiles. The density argument cannot exchange the profile-dependent large-period limit with approximation, and it supplies no compactness of the space of shapes. This is the exact gap left by this round. The full PC-579 and higher-dimensional PC-2802 remain open in this work.
