# A finite massive-Higgs remainder and its hard-region coefficient

**Round006 continuation:** the common-positive-mass integral below is unchanged.
Its specified gaugeless stationary-Higgs-potential completion is now calculated:
the required charged-Goldstone cubic graphs cancel the corresponding mass-sector
phase, including arbitrary tree neutral-scalar mixing. See
[the completed derivation](../../round_006/strong_cp_matching/PORTAL_VACUUM_CANCELLATION.md).
That result still excludes gauge graphs, extra fermion-vev/Yukawa orders and a
general direct-topological matching theorem.

**Scope:** the three mixed portal/up open-chain graphs of round004, their factorized one-loop subtraction, zero external momenta, massless light fermions, and one common **positive** Higgs mass-squared `h`. This is a completed scalar integral calculation for a specified renormalized Green-function sector. It is not a gauge-complete broken-electroweak matching calculation or a prediction of the physical strong angle.

Let `A=M²>0` and `B=m_s²>0` be the vectorlike and scalar mass squares. Use Euclidean measures `integral_k = integral d^4 k/(2 pi)^4` after the finite graph combination has been formed. Write

$$
 P=p^2,\quad K=k^2,\quad Q=(p-k)^2,\quad C=k\cdot p.
$$

The exact remainder recorded in round004 was

$$
 \mathcal R(h;A,B)=\int_{p,k}
 \frac{h\,[C(P+Q)-PK]}
 {P(P+h)K(K+h)Q(Q+h)(P+A)(P+B)}.
\tag{1}
$$

The sign convention is that `R` is the weighted Euclidean vertex sum **plus** the factorized scalar/up product. With the Yukawa convention of round004, the corresponding unfactorized Yukawa correction is `-R H_u Y_B M F gamma'`. The physical angle is not identified with this isolated correction.

## 1. Exact one-dimensional representation

The finite inner integral can be reduced using the bubbles with mass pairs `(0,0)`, `(0,h)`, and `(h,h)`. In units of `1/(16 pi²)`, with their common UV constant temporarily retained, their finite parts at `mu²=h` are

$$
 b_{00}=2-\log z,\qquad
 b_{0h}=2-\frac{1+z}{z}\log(1+z),
$$

$$
 b_{hh}=2-2\sqrt{1+4/z}\operatorname{arsinh}(\sqrt z/2),
 \qquad t_h=1,\qquad z=P/h.
$$

The common UV constant cancels from

$$
 f(z)=\frac{z^2b_{00}+(1-z-2z^2)b_{0h}+z(z+1)b_{hh}-t_h}
 {2(z+1)}.
\tag{2}
$$

A useful elementary form is

$$
\begin{split}
 f(z)={}&\frac1{2(1+z)}-\frac{z^2\log z}{2(1+z)}
 +\left(z+\frac12-\frac1{2z}\right)\log(1+z)\\
 &-\sqrt{z(z+4)}\operatorname{arsinh}(\sqrt z/2).
\end{split}
\tag{3}
$$

The full two-loop integral is therefore

$$
 \boxed{\displaystyle
 \mathcal R(h;A,B)=\frac1{(16\pi^2)^2h}
 \int_0^\infty\frac{f(z)}{(z+A/h)(z+B/h)}\,dz .}
\tag{4}
$$

No expansion in `A/B` was made. This representation handles equal heavy masses continuously.

## 2. Sign, normalization, and a rigorous kernel bound

There is an independent parameter representation. For `0<t<1`, put `c=z t(1-t)`. Then

$$
 \boxed{\displaystyle f(z)=-\frac{3z}{2(z+1)}
 \int_0^1dt\int_0^t da\int_0^{1-t}db\,
 \frac{a+b}{[c+a+b]^2}.}
\tag{5}
$$

The integrand is positive almost everywhere, so `f(z)<0` for every `z>0`. One derivation uses Schwinger parameters for `1/[K(K+h)]` and `1/[Q(Q+h)]`, performs the Gaussian tensor integral, symmetrizes `k` and `p-k`, and uses

$$
 \frac{(1-e^{-tS})(1-e^{-(1-t)S})}{S^2}
 =\int_0^t da\int_0^{1-t}db\,e^{-(a+b)S}.
$$

Equation (5) is also suited to a numerical check independent of the bubble reduction. Integrating `a,b` analytically gives `c L-F`, where

$$
 L=\log\frac{(c+t)(c+1-t)}{c(c+1)},
$$

$$
 F=c\log c-(c+t)\log(c+t)-(c+1-t)\log(c+1-t)
 +(c+1)\log(c+1).
$$

Thus `f=3z/[2(z+1)] integral_0^1(c L-F)dt`.

An elementary primitive makes the normalization exact. Let `u=arsinh(sqrt(z)/2)` and

$$
\begin{split}
 G(z)={}&\frac{z^2+z+1}{2}\log(1+z)
 -\left(\frac{z^2}{4}-\frac z2\right)\log z
 -\frac12\log z\log(1+z)\\
 &-\frac{z+2}{2}\sqrt{z(z+4)}\,u+2u^2.
\end{split}
\tag{6}
$$

Direct differentiation gives `G'=f`; its endpoints are `G(0)=0` and `G(infinity)=-1`. Hence

$$
 \int_0^\infty f(z)\,dz=-1.
\tag{7}
$$

For example,

$$
 f(z)=-\frac34z+z^2\left(1-\frac12\log z\right)+O(z^3\log z)
 \quad(z\to0),
$$

$$
 f(z)=\frac{3/4-(3/2)\log z}{z^2}
 +\frac{(9/2)\log z-17/4}{z^3}+O(z^{-4}\log z)
 \quad(z\to\infty).
$$

The integrability of `f`, its sign, and (7) prove

$$
 \boxed{\displaystyle
 -\frac{h}{(16\pi^2)^2AB}<\mathcal R(h;A,B)<0,}
\tag{8}
$$

and, by dominated convergence at fixed positive `A,B`,

$$
 \boxed{\displaystyle
 \mathcal R(h;A,B)=-\frac{h}{(16\pi^2)^2AB}\,[1+o(1)]
 \quad(h\to0^+).}
\tag{9}
$$

This is a rigorous bound on the **specified positive-mass kernel only**. It is not a bound on all diagrams or on the physical QCD angle. In particular, it cannot be applied without qualification to the negative unbroken-SM Higgs potential parameter.

## 3. Why the leading term is a hard matching contribution

The finite coefficient in (9) is easy to miss if dimensional regularization is expanded in the wrong order. The regions calculation below retains `d=4-2e` until the end. The general method follows the usual expansion-by-regions prescriptions [1,2]; the identities specific to this integral are our calculation.

### All-soft region

Replace the heavy kernel by `1/(AB)` and retain `h` in both light scalar lines. With loop momenta `x,y` and `X=x²,Y=y²,Z=(x+y)²`, the two nonfactorized terms may be written

$$
 \int_{x,y}\frac{x\cdot y}{X(X+h)Y(Z+h)},\qquad
 -\int_{x,y}\frac{(x+y)\cdot y}{Z X(X+h)(Y+h)}.
$$

In the second term, the change `y -> -x-y` exchanges `Y` and `Z` and leaves its scalar-product numerator invariant. Their sum becomes

$$
 -\int_{x,y}\frac1{X(X+h)(Z+h)}=-T_h J_h,
$$

where `T_h=integral_x 1/[X(X+h)]` and `J_h=integral_y 1/(Y+h)`. This is precisely canceled by the factorized subtraction `+T_h J_h`. The all-soft EFT combination is therefore **zero in d dimensions**, including evanescent terms. Individual pieces are not separately finite.

### Hard-hard region

Expand (1) to first order in `h`. The inner integral is

$$
 \frac h{P^2}
 \left[\frac{P^2}{2}B_{22}(P)+(1-e)B_{11}(P)\right]
 =\frac{2e^2 h}{P^2}B_{11}(P),
\tag{10}
$$

using

$$
 P^2B_{22}=-2(1+e)(1-2e)B_{11}.
$$

Here `B_ab=integral_k (K^-a Q^-b)`. Its massless master is

$$
 B_{11}(P)=\frac{\mu^{2e}}{(4\pi)^{2-e}}
 g_{11}(e)P^{-e},\qquad
 g_{11}(e)=\frac{\Gamma(e)\Gamma(1-e)^2}{\Gamma(2-2e)}.
$$

The combination in (10) is `O(e)`; the inner mass-insertion integral is not being assigned an uncanceled UV divergence. The outer radial integral is

$$
 J_e(A,B)=\frac1{\Gamma(2-e)}
 \frac{\pi}{\sin(-2\pi e)}
 \frac{A^{-1-2e}-B^{-1-2e}}{B-A}.
\tag{11}
$$

It has an infrared pole from the artificial small-`P` region introduced by the hard expansion. Therefore

$$
 \lim_{e\to0}2e^2g_{11}(e)J_e(A,B)=-\frac1{AB}.
\tag{12}
$$

Together with the common loop normalization, (12) gives exactly (9). Setting the `O(e)` inner result to zero before the outer integration would discard this finite contribution. The other mixed regions begin at higher powers of `h` (or are scaleless at this order): after angular averaging, a soft `k` or soft `p-k` yields `h` times a massive tadpole proportional to `h^(1-e)`.

This separates the claims: the all-soft EFT contribution vanishes in dimensional regularization; the nonzero leading term arises from the hard expansion after the evanescent-times-pole product is retained. The four-dimensional primitive (6) independently checks the finite coefficient. Extending the heavy-kernel-constant approximation to an unregulated four-dimensional integral would not reproduce the d-dimensional EFT subtraction; the individual integrals are not absolutely convergent in that approximation.

## 4. What still prevents a physical-angle interpretation

1. A common positive Higgs mass preserves the unbroken doublet propagator structure, but is not the broken SM. In `V=m²H†H+lambda(H†H)²`, the charged/Goldstone and radial masses differ after a vev is inserted. Simply replacing `h` by the physical Higgs mass misses anomalous neutral propagators and other background-field graphs.
2. The same two-loop order includes a Higgs quartic vertex with two vevs (mass insertion), with one vev and additional vevs on the original vertices (cubic graphs), and tadpole-related distributions. These correspond to the three-Higgs Yukawa operator as well as shifts of dimension-four parameters. They have not been evaluated here.
3. EOM-related derivative operators can move a term proportional to `m² bar Q H d` between the dimension-four Yukawa and `Q_dH=(H†H)bar Q H d`, plus fermionic operators. A complete matching basis and Higgs-vev/tadpole convention are required [3].
4. The mass combination after breaking, anomalous matching into `Q_HtildeG`, direct topological matching, chromodipoles and gauge/Goldstone contributions must be included. The Nelson--Barr EFT analysis explicitly exhibits the mass-operator/topological compensation [4]; a mass-phase calculation is not generically exhaustive [5].
5. New scalar, gauge and fermion thresholds in the gauged UV embedding are independent of this integral.

Consequently, (9) is a definite nonzero **hard contribution to the specified zero-momentum Green-function sector**, not a completed Warsaw-basis Wilson coefficient, gauge-complete broken-EW result, or total strong angle.

## Primary sources

[1] M. Beneke, V. A. Smirnov, *Asymptotic expansion of Feynman integrals near threshold*, hep-ph/9711391, Nucl. Phys. B 522 (1998) 321--344. https://arxiv.org/abs/hep-ph/9711391 .

[2] V. A. Smirnov, *Expansion by regions: an overview*, arXiv:2406.11475v1. https://arxiv.org/html/2406.11475v1 .

[3] E. E. Jenkins, A. V. Manohar, M. Trott, *Renormalization Group Evolution of the Standard Model Dimension Six Operators I: Formalism and lambda Dependence*, arXiv:1308.2627v4, JHEP 10 (2013) 087. https://arxiv.org/html/1308.2627v4 .

[4] G. H. S. Alves, C. C. Nishi, *Effective description of Nelson--Barr models and the theta parameter*, arXiv:2506.03257v2, JHEP 09 (2025) 162, sections VI.4--VI.5 and appendix B. https://arxiv.org/html/2506.03257v2 .

[5] T. Banno, J. Hisano, T. Kitahara, N. Osamura, *Closer look at the matching condition for radiative QCD theta parameter*, arXiv:2311.07817v2, JHEP 02 (2024) 195. https://arxiv.org/html/2311.07817v2 .
