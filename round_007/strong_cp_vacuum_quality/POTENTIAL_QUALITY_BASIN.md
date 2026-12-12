# Scalar-potential quality: a uniform local vacuum and tree-angle envelope

**Result:** retaining the specified renormalizable boundary potential, every CP-even, gauge-invariant, derivative-free scalar-potential operator of dimension at least five can be included with an independent coefficient of magnitude at most one. For the coherent deformation interval **$0.1\le\delta\le1$** and cutoff $2.4\times10^{18}$ GeV, exact rational bounds prove a unique nearby local minimum. Recomputing the complete mass/topological quality certificate over its magnitude envelope gives

$$
|\Delta\bar\theta_{\rm tree}|\le1.125218308133\times10^{-11}.
$$

This closes a **classical potential-shift** version of the previously fixed-magnitude assumption. It does not certify the nonlinear full one-loop potential on the same neighborhood or include quality-operator loop insertions. The exact finite renormalizable boundary is an assumption and is discussed explicitly below.

## 1. What the gauge symmetry does and does not protect

The scalar charges are $X:(1,0)$, $\chi:(4,2)$, and $\eta_{1,2}:(2,1)$; the Higgs has zero new charges. The combination $A-2T$ sees only $X$. A pure-potential gauge invariant must therefore have equal powers of $X$ and $X^*$. This forbids an isolated $X$ phase in the scalar potential but does not distinguish the two eta fields.

In particular, ordinary CP with real coefficients permits

$$
m_{12}^2(\eta_1^*\eta_2+\mathrm{h.c.}),\qquad
\tau_{12}(\chi^*\eta_1\eta_2+\mathrm{h.c.}).
\tag{1}
$$

Both violate the restricted generalized transformation $\mathrm{CP}'$ under which $\eta_2\mapsto-\eta_2^*$. At dimension four, the five CP′-odd terms are $\eta_1^*\eta_2+\mathrm{h.c.}$ multiplied by $H^\dagger H,|X|^2,|\chi|^2,|\eta_1|^2,|\eta_2|^2$. The selected boundary sets these coefficients to zero. This condition is not a consequence of the gauge charges.

For example, with equal fixed eta radii $U$, $\chi$ real, $\eta_1=Ue^{i\alpha}$ and $\eta_2=-iUe^{-i\alpha}$, the first operator in (1) changes the angular stationary condition to

$$
\alpha=\frac12\arctan\frac{m_{12}^2}{2\kappa U^2}.
\tag{2}
$$

Already an infinitesimal nonzero $m_{12}^2$ gives a nonzero phase force at the previously aligned vacuum. Equation (2) is an angular fixed-radius statement; a finite large coefficient also changes the radii. It is not an estimate of the strong angle.

When $Y_u$ is omitted, the chosen down/scalar sector preserves CP′ and its counterterms can respect it. The physical real, nondiagonal $Y_u$ breaks that transformation. The companion TWO_LOOP_PHASE_FORCE.md computes one actual nonzero consequence instead of treating the complete theory as CP′ symmetric. Radiatively generated terms and generic ultraviolet boundary values must not be conflated.

The new neutral-SM gauge embedding in the parallel branch leaves **all scalar charges unchanged**. This entire potential catalogue and analysis therefore apply to both embeddings. Its changed fermion charges also leave the round006 zero-mixing one-loop constant-background determinant unchanged: that determinant uses unchanged fermion masses and unchanged scalar/gauge quadratic forms. This observation does not extend to higher-loop gauge vertices.

## 2. Potential, basis and local coordinates

Use the round006 renormalizable scalar potential and its coherent deformation. At $\delta=0.1$,

$$
f=10^5\ {\rm GeV},\quad w=10^6\ {\rm GeV},\quad
U=221672.690402\ {\rm GeV},\quad\lambda=\kappa=0.005.
$$

The Higgs quartic and vev remain fixed. On a local gauge slice choose $X,\chi,H^0$ real and positive and write

$$
H^0=h_0t_h,\quad X=ft_x,\quad\chi=wt_\chi,
\quad\eta_1=U(t_a+it_b),\quad\eta_2=U(t_p+it_q),
$$

with $h_0=246/\sqrt2$ GeV. The target is

$$
t_*=(1,1,1,1,0,0,-1).
\tag{3}
$$

These seven real coordinates describe the physical scalar directions locally. They are dimensionless coordinates on a gauge slice, not orthonormal canonical mass coordinates. Positivity of their Hessian at a stationary point establishes local potential stability on the quotient, not physical pole masses.

For each commuting gauge-invariant monomial $O$, use one real potential coefficient:

$$
\Delta V_O=\frac{c_O}{\Lambda^{d-4}}
\begin{cases}O,&O=O^*,\\O+O^*,&O\ne O^*,\end{cases}
\qquad |c_O|\le1,\quad d\ge5.
\tag{4}
$$

Only one representative of each conjugate pair is retained. Higgs powers are powers of $H^\dagger H$. Ordinary CP is imposed; independent imaginary coefficients multiplying $O-O^*$ are not part of this coefficient box. No unspecified factorial normalization is hidden in (4).

The exact catalogue counts, including the boundary operators for comparison, are:

| Canonical dimension | Real monomials/conjugate pairs | CP′-odd |
|---:|---:|---:|
| 2 | 6 | 1 |
| 3 | 3 | 1 |
| 4 | 21 | 5 |
| 5 | 17 | 7 |
| 6 | 61 | 18 |

Dimensions five and six are bounded explicitly. Every higher dimension is included through a convergent positive tail; there is no finite-degree truncation claim.

## 3. Exact rational contraction certificate

Let $K=V_0''(t_*)$ and $P=K^{-1}$. The code verifies positivity of $K$ by an exact rational LDL decomposition. All its entries are rational: although $h_0,U$ involve square roots, gauge invariance gives even total eta degree, and $h_0^2,U^2$ are rational benchmark inputs.

Consider the closed box

$$
\mathcal B=\{t:\|t-t_*\|_\infty\le R\},\qquad R=10^{-4},
$$

and the preconditioned gradient map

$$
T(t)=t-P\nabla(V_0+\Delta V)(t).
\tag{5}
$$

For each finite monomial, its Taylor polynomial in $t-t_*$ is constructed exactly. After multiplication by $P$, the absolute coefficient sum with weights $R^{\rm degree}$ bounds every derivative on the whole box. Multiplication by $P$ occurs before absolute values, retaining valid cancellations within each fixed operator while bounding independent operator coefficients separately.

For the infinite tail, let $S$ be an outward rational upper bound on

$$
\frac{2f+2w+4U+h_0}{\Lambda},\qquad B=1+2R.
$$

Ordered words in these nine formal field/conjugate variables overcount every commuting invariant, including both members of conjugate pairs and allowed Higgs powers. With the tail starting at $N=7$, uniform bounds on each first and second dimensionless-coordinate derivative are

$$
G_{\rm tail}=\Lambda^4S^N\left[\frac N{1-S}+\frac S{(1-S)^2}\right],
$$

$$
H_{\rm tail}=\Lambda^4S^NB^{N-2}
\left[\frac{N(N-1)}{1-SB}
 +\frac{2NSB}{(1-SB)^2}
 +\frac{2(SB)^2}{(1-SB)^3}\right].
\tag{6}
$$

The series and its derivatives converge uniformly because $SB<1$. Square roots use integer-square outward intervals. Subsequent rounding is rational and upward; floating-point arithmetic is not used to accept the basin inequalities.

The resulting componentwise bounds satisfy

$$
|T(t_*)-t_*|\le b,\qquad |T'(t)|\le A,
\quad\|A\|_\infty=0.00052526245805,
$$

$$
\|b\|_\infty+\|A\|_\infty R<R.
\tag{7}
$$

Banach's fixed-point theorem gives a unique stationary point in $\mathcal B$. The inequalities are strict and uniform over the entire coefficient box.

There is also a direct positive-curvature proof. At every point in the box,

$$
\|I-PV''(t)\|_\infty<1.
$$

The matrix $PV''$ is similar to the real symmetric matrix $P^{1/2}V''P^{1/2}$. Its eigenvalues are therefore real and lie in the positive interval $1\pm\|I-PV''\|_\infty$. Consequently $V''(t)>0$ on this chart throughout the box. In particular, the stationary point is a strict local minimum.

## 4. A whole deformation interval and refined envelopes

The tree preconditioned Hessian variation is unchanged by the coherent deformation. In the Higgs row a finite quality monomial with $n_s$ singlet fields scales as $\delta^{-n_s}$. In a singlet row the inverse tree Hessian contributes $\delta^2$, so the scaling is $\delta^{2-n_s}$. A nonzero singlet derivative of a gauge invariant requires $n_s\ge2$. Thus every finite bound is largest at $\delta=0.1$.

For the infinite tail, the code deliberately combines the largest field weights, at $\delta=0.1$, with the largest singlet inverse tree Hessian, at $\delta=1$. This overestimate makes the same certificate valid for **every $0.1\le\delta\le1$**. It is not an extrapolation from numerical samples.

Starting from the radius vector $R\mathbf1$, repeated positive iterations $e\mapsto b+Ae$, with rational outward rounding, give the sharper coordinate envelope:

| Coordinate variation | Uniform absolute fractional bound |
|---|---:|
| $t_h-1$ | $5.24307055\times10^{-6}$ |
| $t_x-1$ | $4.09612739\times10^{-10}$ |
| $t_\chi-1$ | $7.59746077\times10^{-12}$ |
| $t_a-1$, $t_q+1$ | $5.13664166\times10^{-10}$ |
| $t_b$, $t_p$ | $5.53450484\times10^{-10}$ |

Hence each eta modulus differs fractionally by less than $1.06711465\times10^{-9}$, using the conservative triangle bound. Each gauge-fixed eta phase displacement is below $5.535\times10^{-10}$ radians. The Higgs-vev envelope corresponds to at most $0.001290$ GeV in the conventional $246$ GeV normalization. No exact preservation of the flavor fit after these changes is claimed.

Strict inequalities also imply an open neighborhood of this selected renormalizable boundary: sufficiently small changes of its finitely many coefficients preserve the basin. This is a local potential statement, not an automatic ultraviolet mechanism setting all gauge-allowed CP′-odd coefficients small.

## 5. Recompute tree quality over the actual vacuum box

The round006 certificate was uniform in both eta phases but fixed the magnitudes. Here every mass/topological monomial uses the upper magnitude bounds above, while every inverse mass uses the corresponding lower denominator bounds.

The unperturbed inverse is treated with its actual texture. For example, the $D$-to-light inverse entry contains

$$
\frac{y_\eta\eta\,y_FX^*}{\lambda_DX M_Fm_i}.
$$

On the chosen real-$X$ gauge slice its modulus is independent of $X$. That cancellation is retained; the $D$-to-$F$ inverse still contains the lower $\lambda_D|X|$ bound. The exotic inverse mass uses the lower $\lambda_E|X|$, and the up/down Higgs masses use the lower Higgs magnitude. The zero-envelope implementation reproduces the published fixed-magnitude certificate exactly.

The resulting bound is

$$
\boxed{|\Delta\bar\theta_{\rm tree}|
\le1.125218308133\times10^{-11}},
\tag{8}
$$

compared with $1.125218304876\times10^{-11}$ at fixed magnitudes. The mass/topological coefficient box and scalar-potential coefficient box are independent.

Equation (8) is uniform over $0.1\le\delta\le1$. The inverse-matrix envelope is fixed in mass parameters throughout the deformation; all singlet monomial weights and their positive tails decrease as $\delta$ increases. The same positive rational similarity weights certified at $\delta=0.1$ therefore bound every other point. Both eta phases remain arbitrary in the mass certificate; the small phase envelope is not needed to obtain (8).

The real renormalizable colored determinant remains independent of eta phases and proportional to $|X|^2$. Phase motion by itself is not a tree strong-angle defect. The nonlinear determinant remainder and both colored sectors are included through the existing exact rational positive-weight method.

## 6. Limits and reproducibility

This certificate covers the classical renormalizable potential plus all specified derivative-free scalar-potential quality terms. The round006 complete one-loop local Hessian remains a separate result. Extending the present finite-radius certificate to the full nonlinear loop potential would require bounds on its variation throughout the box; positivity at one point alone is insufficient. Neither the two-loop force in the companion note nor the small numerical size of a correction is substituted for that missing uniform bound.

Also excluded are generic ultraviolet values of dimension-two through dimension-four CP′-odd terms, derivative quality operators, quality insertions in loops, global minima outside the local EFT neighborhood, all-scale running and the total physical strong angle. General Nelson–Barr quality and radiative issues are established prior work [1]; the result here is the explicit model's all-degree local vacuum/mass-quality calculation.

Run **python verify_potential_quality.py**. It writes potential_quality_results.json. It imports the published round006 mass-quality helper, records that source hash, and does not modify previous-round files.

[1] P. Asadi, S. Homiller, Q. Lu, M. Reece, *Chiral Nelson–Barr Models: Quality and Cosmology*, Phys. Rev. D 107 (2023) 115012, sections 3.2–3.3 and 5, https://arxiv.org/abs/2212.03882v3 .
