# A nonzero massive-Higgs kernel, with the remaining matching problem isolated

**Result:** the massless cancellation established in round004 has a nonzero continuation when all internal Higgs components are assigned a common positive mass-squared. For the specified three-graph sector and its factorized subtraction, the two-loop integral is finite, negative, has an exact one-dimensional representation, and has the small-mass coefficient

$$
\boxed{\mathcal R(h;M^2,m_s^2)
=-\frac{h}{(16\pi^2)^2M^2m_s^2}[1+o(1)]\quad(h\to0^+).}
$$

The all-soft contribution cancels exactly in dimensional regularization. The displayed coefficient survives in the hard region through an evanescent factor multiplying an infrared pole. This is a completed integral and a scoped Green-function matching result. **It is not the physical strong-CP angle:** the broken-electroweak operator completion and the new messenger/scalar/vector thresholds have not been computed.

A second completed result narrows the remaining work: the unbroken-electroweak five-Yukawa class with one neutral-scalar exchange and no connecting portal or gauge line factorizes and has zero mixed mass-determinant phase. The topology proof and its separate verifier are included below.

Research, derivation and code: ChatGPT. Project direction: Willy Nilsson. 11 December 2026.

## 1. What was calculated

The calculation keeps the three nontraced-up portal vertex graphs from round004, their one-loop-product subtraction, zero external momenta, massless light fermions, a heavy down-type fermion of mass $M$, and one real scalar mass eigenstate of mass $m_s$. The common Higgs mass-squared $h>0$ is a Euclidean probe. It is not identified with either the negative unbroken-SM potential parameter or the physical radial Higgs mass.

With $A=M^2$, $B=m_s^2$, $P=p^2$, $K=k^2$, $Q=(p-k)^2$, and $C=k\cdot p$, the finite combination is

$$
\mathcal R=\int_{p,k}
\frac{h[C(P+Q)-PK]}
{P(P+h)K(K+h)Q(Q+h)(P+A)(P+B)}.
$$

The Euclidean measures are $d^4k/(2\pi)^4$. With the previous Yukawa convention, the isolated unfactorized correction is $-\mathcal R H_uY_BMF\gamma'$. No angle is extracted from this correction alone.

The complete derivation is in [MASSIVE_KERNEL.md](MASSIVE_KERNEL.md). It establishes

$$
\mathcal R=\frac{h}{(16\pi^2)^2AB}\,Q(A/h,B/h),\qquad
Q(a,b)=ab\int_0^\infty\frac{f(z)}{(z+a)(z+b)}\,dz,
$$

where

$$
\begin{split}
f(z)={}&\frac1{2(1+z)}-\frac{z^2\log z}{2(1+z)}
+\left(z+\frac12-\frac1{2z}\right)\log(1+z)\\
&-\sqrt{z(z+4)}\operatorname{arsinh}(\sqrt z/2).
\end{split}
$$

An independent parameter representation proves $f(z)<0$; an elementary primitive proves $\int_0^\infty f(z)dz=-1$. Consequently,

$$
-1<Q(a,b)<0\qquad(a,b>0),
$$

and the displayed small-$h$ coefficient follows by dominated convergence. This also supplies an exact upper bound on the magnitude of this kernel for every positive mass ratio, including equal heavy masses. It supplies no bound on omitted graph classes.

## 2. Why the finite coefficient is not a soft contribution

In the region where both loop momenta are soft, replace the heavy propagator product by $1/(AB)$. A change of integration variables combines the two nonfactorized terms into the negative of the factorized product. This identity holds in $d=4-2\varepsilon$, before any separate divergent integral is evaluated. The all-soft matching-EFT combination is exactly zero.

The hard expansion to first order in $h$ instead gives the inner bubble combination

$$
\frac h{P^2}\left[\frac{P^2}{2}B_{22}+(1-\varepsilon)B_{11}\right]
=\frac{2\varepsilon^2h}{P^2}B_{11},
$$

because

$$
P^2B_{22}=-2(1+\varepsilon)(1-2\varepsilon)B_{11}.
$$

Since $B_{11}$ has a simple pole, the combined inner integral is of order $\varepsilon$. The outer integral has an infrared pole introduced by expanding the light mass in the hard region. Their product is finite and gives $-1/(AB)$ with the stated loop normalization. Other mixed regions are scaleless at this order or begin at higher powers of $h$.

This calculation follows the standard expansion-by-regions prescription [1,2], while the bubble recurrence and cancellation are explicit calculations in this work. Setting the inner evanescent term to zero before the outer integration would lose the answer. Conversely, extending the constant-heavy-kernel approximation to an unregulated four-dimensional integral would misassign the finite term: the individual soft pieces are not absolutely convergent. The exact primitive and the dimensionally regulated hard-region calculation independently agree.

## 3. Numerical checks and parameter scope

[verify_massive_kernel.py](verify_massive_kernel.py) verifies the algebraic identities with SymPy and compares the closed kernel against its independent parameter representation. It also integrates the entire parameter representation by two-dimensional Gaussian quadrature, without using the elementary closed form for $f$.

| Check | Result |
|---|---:|
| Exact moment $\int f$ | $-1$ |
| $Q(1,1)$, one-dimensional integration | $-0.08597680967236472265$ |
| $Q(1,1)$, independent 512-by-512 parameter quadrature | $-0.08597680967783011$ |
| Difference of the two evaluations | $5.47\times10^{-12}$ |
| $Q(10,10)$ | $-0.40578390159589294$ |
| $Q(10^3,10^3)$ | $-0.94535144992658831$ |
| $Q(10^6,10^6)$ | $-0.99975156323471875$ |

The prior low-energy probe $M=3000$ GeV, $m_s=9.4126183\times10^6$ GeV, $h=(125\,\mathrm{GeV})^2>0$ gives

$$
Q=-0.9530134838,\qquad
\mathcal R=-7.488868607\times10^{-22}\ \mathrm{GeV}^{-2},
$$

with kernel-only magnitude bound $7.858093023\times10^{-22}\ \mathrm{GeV}^{-2}$. These numbers are not a physical-angle estimate.

The script keeps an illustrative scaling $m_s\propto1/\epsilon$ at fixed old effective mixing and scalar quartic. It is explicitly labeled as an illustration. The new gauged model contains mixed $X,\chi,\eta$ scalar modes, and its actual spectrum must be calculated from its own potential. In particular, changing the messenger scale to 100 TeV does not justify substituting the old illustrative scalar mass into a physical threshold formula.

## 4. The smallest useful electroweak completion

The next complete subcalculation should match the same portal/up coupling order onto an electroweak-covariant operator basis through dimension six, keeping the terms proportional to the Higgs potential parameter, to external momentum squared, and to three external Higgs fields together. This gives a well-defined finite goal before attempting every UV graph.

For

$$
V=m^2H^\dagger H+\lambda(H^\dagger H)^2,\qquad
\langle H\rangle=(0,v/\sqrt2),
$$

the charged/Goldstone and radial masses are $m_G^2=m^2+\lambda v^2$ and $m_h^2=m^2+3\lambda v^2$. In complex neutral-field notation the normal and anomalous quadratic entries are $m^2+2\lambda v^2$ and $\lambda v^2$. These differ from the common-mass probe already before gauge fixing.

At the same two-loop order, a quartic Higgs vertex can carry two background vevs, one background vev with additional vevs at other vertices, or the tadpole-related distributions. These generate mass insertions, cubic Higgs vertices, and three-Higgs Yukawa amplitudes. Replacing the common $h$ by a radial mass accounts for only part of this set. A general off-shell matching calculation must also retain derivative operators until the equations of motion are applied consistently.

In our potential convention the Higgs equation of motion has the structure

$$
D^2H=-m^2H-2\lambda(H^\dagger H)H-\text{fermion sources}.
$$

Thus a coefficient of $\bar Q(D^2H)d$ can move contributions between a term proportional to $m^2\bar QHd$, $Q_{dH}=(H^\dagger H)\bar QHd$, and four-fermion operators. The known dimension-six formalism explicitly requires this operator bookkeeping [3]. The zero-momentum massive kernel does not by itself determine these coefficients separately, and a cancellation after imposing the vev equation is still possible.

The necessary checks for that restricted completion are:

| Matching object | Purpose | Current status |
|---|---|---|
| One-Higgs Yukawa vertex through $m^2$ and external momentum squared | Separate the massive remainder from derivative/EOM terms | Common-positive-mass part calculated; momentum dependence uncomputed |
| Three-Higgs Yukawa vertex at the same coupling order | Fix $Q_{dH}$ and quartic/background-field completion | Uncomputed |
| Fermion and Higgs two-point functions, vev and tadpole prescription | Include normalization, mass insertions and log-det products consistently | Only the factorized product belonging to the three-graph sector included |
| Goldstone and gauge contributions at their respective coupling orders | Establish gauge-parameter independence of a broken-phase result | Uncomputed |
| Topological matching, including anomalous field redefinitions | Track the part of $\bar\theta$ not encoded by the selected mass vertex | Uncomputed at the proposed mixed order |

The known Nelson–Barr EFT calculation shows explicitly how the Higgs-dependent mass operator and the anomalous topological term compensate [4]. Direct two-loop matching studies also show that a loop-corrected mass determinant need not capture every contribution [5]. These are reasons to compute the operator completion; neither paper supplies the missing result for our UV model.

## 5. Priority for the 100 TeV messenger branch

The companion UV and quality work now considers

$$
M_F=w=10^5\ \mathrm{GeV},\quad
\epsilon=f/M_F=0.1,\quad f=10^4\ \mathrm{GeV},\quad
u\simeq2.22\times10^4\ \mathrm{GeV}.
$$

The independent quality audit recorded in [QUALITY_REVIEW.md](QUALITY_REVIEW.md) reproduces the conditional all-degree tree-quality bound $1.12521829264026\times10^{-13}$ and the very small full-six-state light-spectrum residuals. That certificate fixes scalar magnitudes and Wilson-coefficient assumptions. **It leaves the renormalizable mixed quantum thresholds open.**

For this lower-scale branch, the next UV calculation should retain the full down-sector mixing and target genuinely linked graphs at the first nontrivial order in $H_u=Y_uY_u^\dagger$. An initially suspected extra class can now be removed from that list. With exactly two up Yukawas, one external down-Higgs Yukawa and two neutral-scalar Yukawas, no scalar-Higgs connection and no gauge line, the open fermion chain is forced to be `U,Udag,Y,S,S`. Both external-Higgs placements leave a fermion bridge separating the scalar correction from the up correction. Keeping the full block determinant gives a common left factor with real determinant, and its mixed log-det coefficient vanishes exactly. Neutral tadpole and closed-up alternatives do not evade the argument.

This is the scoped theorem in [NEUTRAL_EXCHANGE_ZERO.md](NEUTRAL_EXCHANGE_ZERO.md), verified by [verify_neutral_factorization.py](verify_neutral_factorization.py). It includes a potentially heavy bridge; it does not discard that bridge by a light-field 1PI criterion. A linked unbroken graph can be obtained by adding a down-Yukawa pair, which raises this Yukawa-only class to three loops. Replacing two Higgs legs by vevs permits a two-loop but vev-suppressed class. The pure down-sector CP-prime symmetry and the one-loop analysis do not determine these remaining coefficients.

The calculation should use the exact six-state mass matrix and the actual scalar Hessian, rather than a leading expansion that silently drops powers of $u/M_F\simeq0.22$. It should include:

* The portal/up vertices for every scalar and heavy-fermion eigenstate, with the electroweak completion described above.
* Mixed up/scalar graphs with internal Higgs-vev insertions, and the extra-down-Yukawa classes at three loops. The five-Yukawa unbroken neutral-exchange class just proved to factorize should not be counted again as an independent leading threshold.
* The associated parameter counterterms, light/heavy mixing corrections, lower-order determinant products, and the same infrared subtraction in the full and effective theories. A bridge through a heavy fermion does not justify discarding a graph from the full block determinant.
* The corresponding topological and dipole matching at the same specified order in couplings, using a common anomaly and $\gamma_5$ convention.

After fixing the two new gauge couplings and kinetic mixing, the mixed up/new-vector class is a separate required extension. Its omission can be a declared gaugeless suborder; it cannot be part of a total-angle claim. One-loop matching of CP-even scalar portals also sets the boundary coefficients used by these calculations, so setting all portals to zero is not a substitute for their matched values.

This identifies more precise targets: complete the linked portal/up electroweak matching, then the genuinely linked gauge and vev-suppressed two-loop classes, and determine the first irreducible higher-loop neutral-scalar contribution. A result proportional to the first up-flavor spurion cannot be inferred merely by writing an allowed inverse-Yukawa contraction; the factorization theorem provides an explicit reason such a candidate can vanish. The exact positive-mass kernel is a reusable component and a check on the remaining matching, but it does not close it.

## Reproduction and sources

Run `python verify_massive_kernel.py` and `python verify_neutral_factorization.py`. They write `kernel_results.json` and `neutral_factorization_results.json`; corresponding stdout files preserve runs. Dependencies are in `requirements.txt`. The proof statements and scope are in the two derivation notes; machine checks are supporting evidence rather than a formal proof assistant or an official Physics Commons checker. No priority claim is made beyond the stated derivations and source audit.

[1] M. Beneke and V. A. Smirnov, *Asymptotic expansion of Feynman integrals near threshold*, Nucl. Phys. B 522 (1998) 321–344, https://arxiv.org/abs/hep-ph/9711391 .

[2] V. A. Smirnov, *Expansion by regions: an overview*, https://arxiv.org/html/2406.11475v1 .

[3] E. E. Jenkins, A. V. Manohar and M. Trott, *Renormalization Group Evolution of the Standard Model Dimension Six Operators I: Formalism and lambda Dependence*, JHEP 10 (2013) 087, sections 2–4 and Eq. (19), https://arxiv.org/html/1308.2627v4 .

[4] G. H. S. Alves and C. C. Nishi, *Effective description of Nelson–Barr models and the theta parameter*, JHEP 09 (2025) 162, sections VI.4–VI.5 and appendix B, https://arxiv.org/html/2506.03257v2 .

[5] T. Banno, J. Hisano, T. Kitahara and N. Osamura, *Closer look at the matching condition for radiative QCD theta parameter*, JHEP 02 (2024) 195, https://arxiv.org/html/2311.07817v2 .
