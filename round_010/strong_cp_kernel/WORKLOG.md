# Kernel worklog, round010

1. Reused the complete direct-kernel derivative representation proved and
   independently audited in round009. Kept its scalar-independent subtraction
   and ordered-flavor normalization explicit.
2. Derived a finite insertion bound from the exact odd resolvent difference.
   The endpoint weights commute with the reference matrix; they need not
   commute with the deformed one. A double Neumann expansion and integrated
   Cauchy-Schwarz give the factor (1-eta)^-2.
3. Explored a stronger derivative constant. A numerical scan rejected the
   tempting constant (1/x+1/y)/2: at x=y=1 and s=100, the computed
   -s K'(s) is about1.01600457. No optimal-constant claim is made.
4. A changed positive-integral parameterization and optimized domain split
   instead proved the safe constant (1/sqrt(x)+1/sqrt(y))^2/2.
5. A first unsplit tensor quadrature was inadequate for the hierarchical
   fixture x=.001,y=2: 768 nodes per axis still gave about0.6% error.
   Replaced it with an elementary radial integral and high-precision
   remaining quadrature. Explicitly cancelled the common endpoint term and
   handled isolated improper endpoints without assigning a physical cutoff.
6. The completed audit passes exact rational noncommuting resolvent and
   endpoint-weight identities, both finite and remainder bounds, independent
   positive-integral comparisons, and 55/85-digit sunset evaluations.
7. Two separate research instances checked the main finite-matrix estimate
   and improved mass-dependent constant. Their scope is recorded in REVIEW.

This is a research log, not a complete conversation/tool trajectory.
