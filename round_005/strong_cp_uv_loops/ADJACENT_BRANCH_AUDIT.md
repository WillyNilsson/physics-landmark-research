# Independent read-only checks of the adjacent round-005 calculations

Reviewed on 11 December 2026. No files outside this directory were modified. These checks support the stated scoped results; they do not certify a complete physical strong-angle calculation.

## 1. Positive-Higgs-mass portal kernel

Reviewed the electroweak branch's MASSIVE_KERNEL.md. This review rederived its central reductions rather than only rerunning its checker.

For $P=p^2,K=k^2,Q=(p-k)^2,C=k\cdot p$, its numerator is
$$
N=C(P+Q)-PK=\frac12(P^2-PK+KQ-Q^2).
$$
With $z=P/h$, partial fractions of $1/[K(K+h)Q(Q+h)]$ give the inner combination
$$
n(z)=\frac12\left[
z^2b_{00}+(1-z-2z^2)b_{0h}+z(z+1)b_{hh}-t_h
\right].
$$
The radial outer measure supplies the remaining factor $1/(1+z)$, reproducing the stated $f(z)=n(z)/(1+z)$. The bubble UV constant cancels against the tadpole constant, as required.

There is an independent Gaussian check of the negative parameter representation. Introduce Schwinger parameters $s,t$ for the two paired propagators, set $S=s+t$, and symmetrize the fraction $t/S\leftrightarrow1-t/S$. After shifting the Gaussian momentum, the four-dimensional numerator average is
$$
\frac32P\left[P\,t(1-t)-\frac1S\right],
$$
where $t$ now denotes the normalized fraction in $(0,1)$. Using the two finite-interval parameters in the electroweak note converts the remaining $S$ integral to
$$
-\frac{3z}{2(z+1)}
\int_0^1dt\int_0^t da\int_0^{1-t}db\,
\frac{a+b}{[zt(1-t)+a+b]^2}.
$$
This reproduces the sign and factor $3/2$ without the bubble algebra.

The hard expansion is also consistent. For $d=4-2e$, the massless bubble recurrences give
$$
PB_{12}=-(1-2e)B_{11},\qquad
P^2B_{22}=-2(1+e)(1-2e)B_{11}.
$$
Therefore the specified inner mass insertion is $2e^2hB_{11}/P^2$. The radial outer factor contains
$$
\int_0^\infty\frac{P^{-1-2e}\,dP}{(P+A)(P+B)}
=-\frac1{2eAB}+O(1).
$$
Since $B_{11}$ has its usual $1/e$ factor, the product gives the finite coefficient $-h/[(16\pi^2)^2AB]$. The inner combination is evanescent, not an uncanceled inner UV pole.

In the all-soft contribution, the change $y\mapsto-x-y$ exchanges $Y=y^2$ and $Z=(x+y)^2$ in the second term while preserving $(x+y)\cdot y$. The two terms sum to $-T_hJ_h$, canceled by the specified factorized subtraction. This works in $d$ dimensions. A soft $k$, with hard $p$, begins at $h^{2-e}$ after angular averaging; it does not change the leading hard coefficient.

No sign, routing, or region error was found. The common **positive** Higgs mass, unbroken doublet propagators, zero external momentum, and omitted EOM/broken-electroweak/topological classes remain essential qualifications. The result is a scoped hard Green-function coefficient, not a physical angle.

## 2. Five-Yukawa topology without a portal

The threshold agent additionally considered one external Higgs, two up Yukawas $U,U^\dagger$, one down-Higgs Yukawa $Y$, and two neutral $X/\eta$ Yukawas $S,S$, with no portals, gauge links, or Higgs-background vevs.

Fermion species force the open chain $U,U^\dagger,Y,S,S$: a neutral $X/\eta$ vertex cannot attach to $Q_L$ or $u_R$. Putting the external Higgs on $U^\dagger$, rather than $Y$, only moves the Higgs chord to the $U-Y$ pair. In either case, cutting the fermion bridge after $Y$ separates the neutral-scalar correction.

The up correction is a common left action on the three $Q$ rows. The complete down mass block must be kept, including any heavy-light mixing, before its determinant is factored. That common-left-factor/logarithmic-determinant treatment removes the mixed phase. A closed up loop contributes the real flavor trace $\operatorname{Tr}H_u$.

This supports the stated five-Yukawa zero. Reducibility by itself would not justify dropping a heavy-light mass correction. Extra Higgs Yukawas, portals, gauge connections and vev insertions are separate classes and are not ruled out.

## 3. All-degree tree-quality certificate

Reviewed the parent branch's ALL_DEGREE_QUALITY.md and verify_quality.py. The following points are consistent:

- The inverse of the six-state triangular block has the listed signs and $\eta$-phase pattern. In particular, $X\eta_a^*\bar F_L^iD_R/\Lambda$ is allowed, and its cross-flavor perturbation gives the stated exact arctangent.
- The exact leading denominator is the bare $M_D=\lambda_Df=\widehat M\sqrt{K_D}$, not $\widehat M$. The parent verifier uses the correct denominator.
- With a single commuting Higgs doublet and a constant neutral background, the Higgs covariants reduce to the ordinary Yukawa doublet times powers of $H^\dagger H$. Electric charge and color forbid missing mass blocks involving the exotic $E$.
- The nine-variable positive majorant covers the entire tail: a Higgs-pair power $k$ appears with formal ninth-variable exponent $2k$, and each commuting monomial has multinomial coefficient at least one.
- Zero net $\eta$ phase makes the first-order trace term real for every allowed vacuum. All other terms are bounded in magnitude, and the unenumerated tail is bounded absolutely.
- The positive diagonal-similarity certificate controls the full nonlinear logarithm. Floating-point proposed weights are harmless because positivity and the accepted inequalities are checked with exact rational arithmetic.
- The literal rounded up matrix is inverted rationally, avoiding a false assertion of exact orthogonality. The coefficient box is defined in that stated flavor basis.
- The direct topological coefficient normalization and one representative per conjugate pair are explicit. The exotic estimate correctly now states $\lambda_E=1$.

No additional omitted derivative-free mass block or faulty majorant was found within the stated scope. The certificate remains conditional on its coefficient box, fixed scalar magnitudes, convergence assumption, renormalizable boundary parameters, and constant-background operator class. It does not bound quality-operator loops or shifted scalar magnitudes.
