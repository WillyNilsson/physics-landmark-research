# Internal audit of round009 vacuum dynamics

## What is proved analytically

The exact oscillator formulas follow from a two-dimensional symplectic matrix whose square is a scalar. The constant-shift identity follows from a common self-adjoint domain and a scalar identity term. The Born–Huang sign is fixed directly by the negative gravitational kinetic energy.

The vacuum-bundle source is derived with the full \(D^2\) channel, including the four-quanta contribution. Omitting that channel would change all three domain tests. The linear packet is an allowed Hilbert-space vector but fails both the maximal differential-operator domain and the positive fast-excitation form test for its inverse-gap correction. The quadratic packet repairs these initial-state tests. No invariance of the vacuum bundle under coupled evolution is inferred.

The minimal graph-closure proof cuts off volume first and oscillator coordinate second. This ordering avoids assuming uniform oscillator localization as volume approaches zero. The proof is valid for \(p>3/2\); the endpoint equality is not asserted. A local inverse fast gap is not identified with a full gravitational resolvent.

The first finite theorem uses only self-adjointness, \(KP=0\), \(K\ge dQ\), and a bounded \(G\). Its proof is independent of numerical trajectories and is applied only after a declared mode ground-energy calibration. The raw model retains that energy and does not borrow the calibrated theorem. A subsequent separated-band theorem provides its own all-time bound, via minmax, a Sylvester integral and an explicitly proved equal-rank projection identity.

The winding coefficient follows from two single-mode derivations and a common proper-time subtraction. The infinite-volume local gravitational coupling is matched, not physically eliminated. Positivity permits the state-tail proof by Tonelli and dominated convergence. The density is fixed as mass varies. Its required endpoint exponent is \(s>0\), while the static comparison requires \(s>1/3\).

The Bessel and Epstein truncation inequalities are analytic. Decimal evaluations of their endpoints are not represented as outward-rounded interval certificates.

## What the scripts independently check

- Direct Gaussian integrations check the Berry connection and metric.
- Fock matrix evolution and quadrature ODE propagation independently check the exact particle-production formula.
- Symbolic integrals check unweighted source norms, inverse-gap norms, and inverse-gap fast-energy forms.
- Full matrix evolution retains matter–volume entanglement and verifies norm and energy conservation.
- Independent scalar shifts verify the phase identity in calibrated and unsubtracted models.
- Phase-invariant pure-state trace distances separate physical state disagreement from an overall phase.
- Fast-cutoff and geometry-grid comparisons test one bounded volume observable.
- Positive Schwinger integration independently checks the Bessel winding coefficient.
- General Mellin identities, Gaussian moment bounds and direct quadrature check the state-tail constants.
- A derivative-weighted form diagnostic checks why a coefficient-average ratio cannot be read as a quantum-operator ratio.

The first three passing totals are 37 + 42 + 27 = 106. The raw-band extension adds 73, giving **179 checks** across four verifiers.

All three verifiers were then rerun with the pinned environment and one BLAS thread. Each scientific JSON was byte-for-byte identical to its previous output. Python syntax, JSON parsing, control-character checks and local Markdown links also passed.

The raw-band verifier independently constructs a dense unsubtracted Hamiltonian. Its exact parameter bounds are \(g=112239/3136\), \(k^2\le1681/6272\), and \(\delta=5/36\). It checks the projection-angle equality and Sylvester residuals, plus operator-norm transition probabilities at selected times. The all-time result comes from the proof, not sampling. Its rational square-root upper bound is obtained with integer arithmetic.

The raw-band verifier also reproduced its scientific JSON byte-for-byte on the final rerun. The full four-verifier package passes 179 checks, and all final local links and file-format checks pass.

## Issues corrected during derivation

1. The proper-time check originally omitted one factor of volume when comparing proper-time and volume-time Lagrangians. The independent identity is \(L_{2,\tau}=9vH^2C_k\); dividing by \(v\) gives \(L_{2,T}=9H^2C_k\). Both are explicitly checked.
2. The mode ground-energy subtraction was made a visible model definition, and an unsubtracted coupled evolution was added. This prevents a model calibration from being mistaken for allowed full-field renormalization.
3. State-norm differences were supplemented with phase-invariant distances. The geometric correction still improves the chosen high-mass comparison, but the improvement is smaller once a common phase is removed.
4. The finite norm of the old packet's first inverse-gap correction initially left its energy form unresolved. Computing that form shows a logarithmic divergence. Both facts are retained; neither is used to erase the other.
5. The static coefficient average and the kinetic operator form were explicitly separated. A natural positive form has a different endpoint weight and a different heavy-mass law.
6. The calibrated all-time theorem left a gap for the original raw mode energy. An independent ordered-band proof closes that finite-model gap without subtraction. The geometric interval and finite-grid assumptions remain explicit.

## Scope held fixed

The full-field Born–Huang sum is ultraviolet divergent and is not renormalized here. The exact massless inverse-square sector is not a classification of the full massive operator. The finite all-time theorem is not uniform in the geometry-continuum limit. No selected boundary phase, probability distribution, torus size, or observed positive curvature emerges.

Historical novelty has not been certified. The primary-source attributions distinguish established adiabatic geometry and inverse-square boundary theory from the calculations specialized to this project.
