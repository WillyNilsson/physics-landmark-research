# Internal review record

This is internal independent-agent review, not external peer review or official Physics Commons validation.

The sibling UV/spectrum agent independently differentiated a general `V(HdagH,s)` and confirmed

$$
v c=(M^2-gI)e_h,
\qquad
(Dc)_j=-(P+g)D_{jh}/v\quad(j\ne h).
$$

They checked the linear-mixing expansion, including its minus sign, and its correspondence to the additional `-2 lambda v^2` charged-Goldstone cubic contribution. They found no issue in the resulting stationary-vacuum reduction to the round004 massless integrand identity. They emphasized retaining the endpoint as an original new-scalar field and keeping fermion vevs, gauge effects, direct theta and full EOM matching outside any broader inference.

The parent read `PORTAL_VACUUM_CANCELLATION.md` and `verify_portal_vacuum.py` in full. Their independent check found the doublet placements, graph-valence count, stationary resolvent identity and unintegrated cancellation consistent within the stated monomial. The parent explicitly declined to extend it to gauge graphs or the total physical angle.

The source audit identifies prior mixed quartic/Yukawa cancellations and known new-gauge contributions. These are context rather than imported proofs. The separate direct-hard-theta flavor-degree argument is scoped to analytic matching in the same light-field basis; it is not inferred from the mass-sector result.

The verifier passes. It uses exact symbolic and rational arithmetic for the identities; it does not rely on a numerical near-zero as the proof. Full momentum-dependent derivative/EOM matching, additional internal fermion-vev terms and the gauge threshold calculation remain open.

The bounded residual-sector calculation also passes its exact symbolic and 85-digit matrix checks. Its nonzero mixed invariants establish CP violation in the surviving sector, not a nonzero theta coefficient. The source attribution distinguishes the published analytic/nondecoupling two-loop result from the uncomputed broken-electroweak terms.

This agent additionally performed read-only cross-reviews of the sibling hard-action-shell reflection-positivity obstruction and the zero-hypercharge-mixing one-loop curvature continuation. The assumptions, derivations checked and limits are recorded in `CROSS_REVIEW.md`. Those reviews do not promote the scalar matching result to a total-angle calculation.
