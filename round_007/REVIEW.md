# Round 007 internal review

This record describes independent-agent and lead-agent review within ChatGPT. It is not external peer review, a Physics Commons verdict, a Lean certificate, or a novelty certification.

## 1. Gauge-model change and 1PI bookkeeping

The new charge assignment was checked against every perturbative anomaly coefficient and the allowed colored renormalizable mass links. The all-degree operator transfer follows from identical bilinear charge differences and identical scalar charges. It is not inferred from a finite operator scan. The optional right-handed neutrino Majorana permission changes; the full lepton and multi-fermion catalogue is not claimed unchanged.

The first gauge proof draft emphasized an arbitrary common-left determinant identity. The lead agent required a distinction between a 1PI mass matrix and reducible external-leg matching. The revised proof uses the actual support of the new-sector one-loop correction: its original Q rows vanish, so `Lu Sigma_new=0`. The sole mixed open-chain topology has a fermion bridge and supplies no independent mixed 1PI vertex. The determinant product vanishes separately. The arbitrary common-left identity is explicitly auxiliary and is not used to insert a reducible term into a 1PI coefficient.

The lead agent read the corrected proof and topology/Goldstone verifier. Real gauge/Goldstone mixing preserves the endpoint restriction, while an unsuppressed leading hypercharge-mixing boundary would invalidate it. Direct hard topological matching is addressed only at the separately stated analytic flavor monomial.

The one-loop kinetic threshold retains the massless right-handed projector in the full correlator and subtracts it only in local heavy matching. This is necessary to recover the full charge traces and running. The local zero-momentum value is not used at arbitrary momentum. The calculation is CP even; no theta value is inferred from it. Anomaly/Wess-Zumino bookkeeping for a lower EFT remains outside a two-point calculation.

## 2. Classical potential basin and enlarged quality bound

The lead agent read the complete rational verifier. The seven-dimensional slice fixes the electroweak orientation and two independent singlet gauge phases. The tree Hessian is positive by exact LDL decomposition. Finite potential monomials through degree six are explicitly enumerated in a conjugate-pair basis; an ordered-word bound controls every higher degree and its first two derivatives.

For `T(z)=z-K_tree^(-1) grad V(z)`, the row-norm contraction and mapping conditions are rational inequalities. Positivity follows because `K_tree^(-1) Hess V` is similar to a symmetric matrix and lies within unit spectral distance of the identity. The componentwise enclosure is produced by monotone outward-rounded positive iteration. A floating-point stationary point is not used to accept the basin.

The delta-uniform bound uses the known scaling of each finite term; the small infinite tail conservatively combines the largest field magnitudes with the largest inverse tree Hessian. The all-degree mass/topological calculation enlarges its inverse over the entire enclosure. Exact cancellation of X in the relevant inverse entries is retained. The nonnegative monomial weights decrease with increasing delta, so the endpoint certificate at `.1` bounds the declared interval `[.1,1]`.

The fixed renormalizable scalar boundary is essential. Gauge invariance allows lower-degree CP-prime-odd terms. The all-degree claim starts at dimension five, uses real coefficients bounded by one in a declared basis and cutoff, and is a classical local-vacuum/tree-angle statement. It does not certify the full nonlinear loop-corrected potential or radiative quality insertions.

## 3. Two-loop phase force

The gauge researcher independently checked the two-real-Goldstone Weyl counting against Martin's two-loop potential formulas. The coefficients are `yu^2+yd^2` and `-2 yu yd mu md`; they give the displayed kernel `(x+y)J(x)J(y)+(x-y)^2 I(0,x,y)` after including the squared masses. The lead agent read the implementation, its exact polynomial kernel and scale-derivative checks, and its independent complex-matrix phase evaluation.

The down-sector GIM moments vanish through degree three because the shortest mass-square path between the first two weak rows has length four. The explicit two-loop scale derivative cancels the one-loop up-Yukawa insertion into the one-loop potential. This is a useful independent normalization check, not an all-scale RG evolution. A separate numerical audit uses the weak-flavor branch's physical-GeV masses, a complementary dilogarithm formula and noninfinitesimal complex phase points. It independently reproduces both the phase amplitude and its finite scale variation; the runner sequences this audit after its comparison result is regenerated.

The calculation is the CP-prime-odd gaugeless two-loop potential at zero tree Higgs portals. Gauge/W vacuum graphs are excluded. The resulting phase displacement is not the physical strong angle. The separate dimension-five example shifts the common eta phase while preserving its relative phase; it is not misidentified as a tree determinant phase.

## 4. Weak-flavor reduction and exact mixing inequality

The gauge researcher read the complete root proof and verifier. The bound diagonalizes C and bounds each resolvent denominator componentwise before summing. It does not assume that squaring preserves the order of noncommuting matrices. Interlacing, `sum x x^T <= I`, and the positive principal minors give the exact rational heavy-mixing bound.

The polar-reference inequality holds in both operator and Frobenius norms. Each heavy-column half of the quartet index union is at most `3p`, and each of the four telescoping light terms is at most `3 sqrt(3)||E||F`. The coefficient `12 sqrt(3)` can safely be replaced by 21 in a rational bound. No gap was found in these inequalities.

The full six-state neutral projector is rank three. A single-mediator rank-one formula was not imported. The bottom spectator disappears from the stated mixed-neutral tensors but remains in the four-charged-current tensor. Higgs indices and complex conjugates were checked under independent mass-state rephasings. All remaining physical kernel coefficients, chirality classes and direct topological terms are left explicitly uncomputed.

## 5. Vacuum mixture, stability and positivity

The lead agent checked the canonical-measure normalization, `G'=mean(N)/2`, `G''=-Var(N)/4`, and the changed fixed-volume Hessian. A determinant normalization based on a different finite regulator is not silently made a physical prior. Positive mixing preserves reflection positivity at a fixed reflected background and common physical algebra.

The massive winding determinant, pressure and second derivative are checked against direct momentum integrals. The stable radius family uses outward-rounded interval bounds over a whole parameter box. It remains a leading homogeneous compactification calculation with supplied volume and prior data, not a full off-shell gravitational determinant or a prediction of observed curvature.

The volume response and reflection identities are exact elementary measure statements. The complete finite two-cell model is reflection positive before total-volume conditioning and has reflection norm `-1/4` afterwards. Conditional factorization proves the former; a covariance-matrix or Gaussian-integral check alone would not prove it. The physical positive-time observable assumption is indispensable. Pointwise unimodular volume forms, external evolution parameters and nonpositive gravitational contours are explicitly separate cases.

## Review outcome

The package supports the scoped claims in [claim_registry.json](claim_registry.json). The strong-CP branch still lacks a complete physical-angle bound. The vacuum branch still lacks the physical gravitational measure/algebra and curvature-selection mechanism required for PC-109. Historical checks remain reproducible without restoring interpretations explicitly corrected in previous rounds.
