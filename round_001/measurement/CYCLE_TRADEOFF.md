# Exact tradeoff between selected and worst-pair dephasing on a ring

This supplements the PC-308 investigation. It completes a restricted finite-
dimensional optimization problem and does not resolve the measurement problem.
The graph invariant, sparse covariance decomposition and general positive-
matrix methods have established prior art. Novelty of this specific physical
application and tradeoff formula has not been established.

## Set-up

Use the Hamiltonian and dephasing generator in REPORT.md, with equal nonzero
transverse-field magnitude h. Fix tr(C)=1 and allow off-diagonal C entries only
on the edges of a cycle with n vertices. The worst-state energy disturbance is
then 2h for every feasible C.

Write g=2*1^T C 1 for the noise-only coefficient of the opposite all-up/all-down
coherence. Define

\[
 d(C)=\min_{z\ne z',\ z,z'\in\{-1,1\}^n}
 \tfrac12(z-z')^TC(z-z').
\]

We characterize the largest attainable d(C) at a prescribed g>=2. Values below
g=2 cannot improve the unrestricted worst-pair optimum and are not needed for
the comparison here. These are dissipator coefficients; Hamiltonian evolution
and actual outcome selection are outside this optimization.

## Theorem

For odd n>=3, the admissible range is

\[
 2\leq g\leq 2[1+\sec(\pi/n)],
\]

and the exact upper envelope is

\[
 \boxed{\max_{C:\,\Gamma(C)=g}d(C)
 =\min\left\{\frac2n,\frac{4n-6-(n-2)g}{n}\right\}.}
\]

For even n>=4, the admissible range is 2<=g<=4 and

\[
 \boxed{\max_{C:\,\Gamma(C)=g}d(C)
 =\min\left\{\frac2n,4-g\right\}.}
\]

## Proof

Average any feasible covariance over the dihedral symmetries of the cycle.
This preserves positive semidefiniteness, trace, the zero pattern, and g.
For each fixed pair of binary records, its dephasing coefficient is linear
in C. The minimum over record pairs is therefore concave in C. It is also
invariant under relabeling the vertices. Consequently averaging cannot
decrease d(C). It is enough to optimize the symmetric covariance

\[
 C_b=\frac1n I+bA_n,\qquad g=2+4nb,
\]

where A_n is the adjacency matrix of the cycle. Since g>=2, b>=0. The adjacency
eigenvalues are 2*cos(2*pi*k/n). Their minimum is -2*cos(pi/n) for odd n and -2
for even n. Thus C_b is positive semidefinite exactly for

\[
 0\leq b\leq\frac1{2n\cos(\pi/n)}\quad(n\text{ odd}),
 \qquad
 0\leq b\leq\frac1{2n}\quad(n\text{ even}).
\]

Put z-z'=2s, so every s in {-1,0,1}^n except zero is possible. Let r count
the nonzero entries and t=sum_i s_i*s_(i+1). The rate equals

\[
 \tfrac12(z-z')^TC_b(z-z')=\frac{2r}{n}+4bt.
\]

When 1<=r<n, the occupied vertices induce disjoint paths. There are at most
r-1 occupied edges, so t>=-(r-1). A contiguous block of r alternating signs
attains this value. Hence the minimum at fixed r is

\[
 \frac{2r}{n}-4b(r-1).
\]

For odd n and full support, the product of adjacent sign products equals one,
so an odd cycle cannot have every edge negative. At least one edge is positive,
giving t>=-(n-2), achieved by an alternating pattern with one frustrated edge.
The full-support rate is exactly 2/n above the r=n-1 rate and cannot minimize.
Over r=1,...,n-1 the expression is linear in r, so its minimum is attained at
r=1 or r=n-1. Substitute b=(g-2)/(4n) to obtain the odd-cycle formula.

For even n, a full alternating configuration has t=-n. Partial supports have
rate at least 2/n throughout the PSD range b<=1/(2n), and full support gives
2-4nb=4-g. This gives the even-cycle formula. The symmetric feasible C_b
attains each bound, completing the proof.

## Five-qubit consequences

On the five-cycle, uniform independent site noise C=I/5 gives g=2 and d=0.4.
Uniform independent edge sources give

\[
 C=I/5+A_5/10
 =\frac1{10}\sum_{i=1}^{5}(e_i+e_{i+1})(e_i+e_{i+1})^T,
\]

with g=4 and d=0.4. Thus that implementation doubles the chosen cat coefficient
while retaining the best possible worst-pair coefficient in this model.

Pushing the covariance to the selected-cat optimum g=2sqrt(5) instead reduces
the best possible worst-pair coefficient to

\[
 d=\frac{14-6\sqrt5}{5}=0.1167184270\ldots.
\]

Relative to independent site noise this is 7-3sqrt(5)=0.2917960675..., while
the selected cat coefficient is increased by sqrt(5). Relative to independent
edge sources, the selected coefficient improves by sqrt(5)/2, about 11.8%.

The improvement is task-dependent. A maximum for one macroscopic coherence
does not guarantee fast elimination of every other coherence.

## Verification

`verify_cycle_tradeoff.py` enumerates every nonzero ternary difference pattern
on cycles of size 3 through 9, using integer arithmetic to verify the exact
minimal edge product sum at each support size. `audit_record_rates.py` checks
all 496 unordered pairs of five-bit records in exact algebraic arithmetic.
The analytic argument above proves the result for every cycle size in the
stated ranges; the finite enumerations are independent checks of its
combinatorial ingredient, not the proof of the unbounded family.

Sources and interpretation of the underlying noise model are in REPORT.md
and NOVELTY_ADDENDUM.md. All derivations and code in this supplement were
produced by ChatGPT, directed by Willy Nilsson, on 11 December 2026.
