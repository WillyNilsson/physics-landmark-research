# Quadratic norm replacement: exact finite integral and conditional saddle

**Round 006, 11 December 2026.** Replacing the nonlinear area constraint by a quadratic scalar norm gives a tractable new theory at fixed background. The finite scalar integral, its norm-source response, and its additive bulk-vacuum shift identity can be calculated exactly. A specified leading reduced action also has a positive homogeneous Hessian with only a pair of massive Dirac fields. The hard-norm prescription nevertheless fails an explicit fixed-background reflection-positivity test in `HARD_CONSTRAINT_POSITIVITY.md`. The homogeneous saddle is therefore retained as an algebraic diagnostic, not presented as a unitary vacuum or a solution of PC-109.

The exact fixed-background results, the leading gravitational ansatz, and the missing gravitational measure are kept separate throughout. In particular, conditioning on a fixed metric is not by itself a theorem that every full gravitational integral fails reflection positivity.

## 1. This is a new theory

Remove the previous area, foliation, rigid $\eta$, and Gauss–Bonnet constraints. Let $Y$ instead be an ordinary compact scalar of period one, with unit winding around a spatial circle. There is no restriction $(\partial Y)^2>0$ on its fluctuating fields. All matter vacuum terms discussed here are bulk terms, not leaf-localized terms.

An explicit Lorentzian action is

$$
 S=\int_{M_5}\sqrt{-g}\left[
 \frac{R_5}{2\kappa_5^2}-B+\Sigma
 -\frac{Z-\lambda}{2}(\partial Y)^2+\mathcal L_D\right]
 -\int_{M_5}\left[\Sigma\mathcal F_V+
 \frac{\lambda}{2}\mathcal F_K\right].
 \tag{1}
$$

Here $\mathcal L_D$ is the action of two free neutral periodic five-dimensional Dirac fields with signed masses $+M,-M$. Write

$$
 N=Z-\lambda.
$$

The five-form field strengths are closed forms in prescribed nontrivial flux sectors. Their four-form potentials are patchwise; a single globally exact field strength on a closed manifold would have zero total flux. We treat

$$
 \Phi_V=\int\mathcal F_V,\qquad
 \Phi_K=\int\mathcal F_K
$$

as continuous ensemble data. A flux-quantized ultraviolet completion and a mechanism selecting these data are not supplied.

Local form variations give $d\Sigma=d\lambda=0$. For this exploratory definition, the rigid Euclidean $\Sigma$ and $\lambda$ integrations are Fourier integrations imposing

$$
 V_5[g]=\Phi_V,\qquad
 K[Y,g]\equiv\int\sqrt g\,(\partial Y)^2=\Phi_K.
 \tag{2}
$$

They are not positive averages over $N$. Replacing them by positive averages defines a different ensemble, as the positivity note explains. These choices do not carry over any of the old theory's classical $\eta$-equations.

## 2. Exact finite-mode scalar integral

Fix a positive Riemannian metric on $S^4\times S^1$, let $v=\operatorname{Vol}(S^4)$, and let $L$ be the circle circumference. The unit-winding harmonic background has

$$
 K_{\rm cl}=\frac vL.
$$

Choose a finite regulator retaining $J$ real nonzero scalar fluctuation modes, with positive eigenvalues $a_j$ of $-\Delta$. Use a mode measure independent of $B,\lambda$. The harmonic background and fluctuation are orthogonal in the quadratic form, so

$$
 K=K_{\rm cl}+\sum_{j=1}^J a_j q_j^2.
 \tag{3}
$$

The compact global shift is treated separately. Its normalized Haar factor can be fixed; a volume normalization of the constant eigenfunction is constant after the volume constraint and must not be used to manufacture a norm-source term.

Integrate $\lambda$ first. With

$$
 E=\Phi_K-\frac vL>0,\qquad \nu=\frac J2-1,
$$

the scalar integral is exactly

$$
 \boxed{
 Z_Y=e^{-Z\Phi_K/2}
 (\det{}_J'[-\Delta])^{-1/2}
 \frac{\pi^{J/2}}{\Gamma(J/2)}E^{J/2-1}
 }
 \tag{4}
$$

up to the fixed Fourier normalization. It follows by $x_j=\sqrt{a_j}q_j$ and a radial delta integral. For $E<0$, the real shell is empty. We use $J>2$; the degenerate $E=0$ boundary is not an ordinary fluctuating shell.

Two distinct kinetic coefficients occur:

$$
 N_{\rm stress}=\frac{J-2}{E},\qquad
 N_{\rm canonical\ saddle}=\frac J E.
 \tag{5}
$$

The first is the exact coefficient obtained by differentiating $-\nu\log E$ with respect to the classical norm. The second follows from extremizing the fixed-multiplier effective action $N(K_{\rm cl}-\Phi_K)/2+(J/2)\log N$. They agree only to relative order $1/J$. Dropping the scalar determinant before the multiplier variation would miss the whole quantum term.

The exact oscillator moments make the distinction explicit:

$$
 \langle q_iq_j\rangle=\frac E J(\Delta^{-1})_{ij},
$$

$$
 \langle q_iq_jq_kq_l\rangle
 =\frac{E^2}{J(J+2)}\left[
 (\Delta^{-1})_{ij}(\Delta^{-1})_{kl}+\text{two pairings}\right].
 \tag{6}
$$

Thus the field is Gaussian at a fixed $N$, but not after the hard constraint. Relative to the Gaussian with the same covariance, the four-point Wick tensor is multiplied by $J/(J+2)$.

Equation (4) is a finite-regulator theorem, not a renormalized continuum assertion. The number of modes, scalar measure, zero modes, and composite-operator counterterms must be defined before a continuum limit. A spectral truncation proves the finite integral but need not itself be a reflection-positive local regulator. The positivity counterexample uses a separate connected local lattice to avoid attributing its sign to spectral nonlocality.

## 3. Global equations from one action

Let $\Gamma(v,L)$ be the remaining regulated scalar determinant $\tfrac12\log\det'\Delta$, the free Dirac determinant, and any explicitly specified additional terms. At this stage no complete graviton determinant is included. On a round four-sphere,

$$
 R=\sqrt{\frac{384\pi^2}{v}}.
$$

After the norm integration but before the volume integration, the exact finite-mode homogeneous effective action is

$$
 I=-\frac{vLR}{2\kappa_5^2}
 +(B-\Sigma)vL+\Sigma\Phi_V+\frac Z2\Phi_K
 +\Gamma(v,L)-\nu\log\left(\Phi_K-\frac vL\right).
 \tag{7}
$$

Its independent equations are

$$
 vL=\Phi_V,
 \tag{8}
$$

$$
 \frac R{2\kappa_5^2}
 =B-\Sigma-\frac{N_{\rm stress}}{2L^2}
 +\frac{\Gamma_L}{v},
 \tag{9}
$$

$$
 \frac R{4\kappa_5^2}
 =B-\Sigma+\frac{N_{\rm stress}}{2L^2}
 +\frac{\Gamma_v}{L}.
 \tag{10}
$$

All derivatives are taken before imposing the other equations. Eliminating the additive bulk coefficient gives

$$
 \boxed{\frac R{4\kappa_5^2}
 =-\frac{N_{\rm stress}}{L^2}
 +\frac{\Gamma_L}{v}-\frac{\Gamma_v}{L}.}
 \tag{11}
$$

For $\Gamma=vW(L,R)$, the last two terms are

$$
 W_L-\frac WL+\frac{R}{2L}W_R.
 \tag{12}
$$

This explicitly retains the off-shell curvature derivative. Substituting a curved determinant only along a previously imposed relation $R(L)$ would not supply the missing independent derivative.

### Additive-shift identity and its limits

At fixed fluxes, a shift $B\mapsto B+\delta B$ changes the exact constrained partition function by

$$
 Z\mapsto e^{-\delta B\Phi_V}Z.
 \tag{13}
$$

It therefore leaves normalized observables, $E$, and $N_{\rm stress}$ unchanged, provided the same regulator, measure, contour, and flux sector are used. In (9)–(10), $\Sigma\mapsto\Sigma+\delta B$ implements the same statement. Likewise $Z\mapsto Z+\delta Z$ in the microscopic quadratic term only multiplies the constrained partition function by $e^{-\delta Z\Phi_K/2}$.

These are ensemble identities for additive terms proportional to quantities fixed exactly by (2). They do not cancel a finite radius-dependent threshold, choose the fluxes, or predict the observed cosmological curvature. The identities also do not establish reflection positivity of the Fourier-defined measure.

## 4. Specified free determinants

The free scalar and paired Dirac determinants on a fixed round $S^4_a\times S^1_L$ are explicit. Here $R=12/a^2$, $v=8\pi^2a^4/3$, and $k_n=2\pi n/L$.

For a minimally coupled real scalar,

$$
 \lambda_{\ell n}=\frac{\ell(\ell+3)}{a^2}+k_n^2,
 \quad
 d^s_\ell=\frac{(\ell+1)(\ell+2)(2\ell+3)}6.
 \tag{14}
$$

The $(\ell,n)=(0,0)$ shift mode is excluded from $\det'$. For the pair of Dirac fields,

$$
 \omega_{\ell n}^2=M^2+\frac{(\ell+2)^2}{a^2}+k_n^2,
 \quad
 d^f_\ell=8\binom{\ell+3}{3}.
 \tag{15}
$$

The degeneracy in (15) includes both signs of the four-dimensional Dirac eigenvalue. The sphere Dirac spectrum and degeneracy follow from [Camporesi and Higuchi, *On the eigenfunctions of the Dirac operator on spheres and real hyperbolic spaces*](https://arxiv.org/abs/gr-qc/9505009), especially the even-dimensional spectrum and equation (3.44). Our product-circle eigenvalues then follow by separation of variables.

With a specified common regulator, the scalar oscillator contribution is $\tfrac12\sum' d^s_\ell\log\lambda_{\ell n}$. The parity-even Dirac pair contribution is

$$
 \Gamma_D=-\sum_{\ell,n}d^f_\ell\log\omega_{\ell n}^2
 =-\operatorname{Tr}_{4}\log(-\nabla^2+R_5/4+M^2).
 \tag{16}
$$

The signed pair admits conjugate regulators cancelling its parity-odd determinant phases in this specified neutral sector. This is not a classification of all global anomalies or a gravitational ultraviolet completion; the relevant five-dimensional parity terms were audited against [Bonetti, Grimm and Hohenegger](https://arxiv.org/abs/1302.2918) in round 005.

For a strictly positive four-dimensional frequency $\Omega$, summing the circle gives a finite winding term $\log(1-e^{-L\Omega})$ per real scalar oscillator. The paired Dirac term has coefficient $-2d^f_\ell$. These convergent oscillator sums provide exact fixed-background finite-size functions; local zero-winding terms and zero-mode normalizations must still be matched. The scalar $\ell=0$ sector, after removal of its total zero mode, contributes a global $\log(L\mu)$ in zeta normalization, rather than a divergent $\log(1-e^0)$.

In the small-curvature expansion, define

$$
 C=\frac{3\zeta(5)}{4\pi^2},\quad
 c(z)=\frac1{\zeta(5)}\sum_{w\geq1}
 \frac{e^{-wz}}{w^5}\left(1+wz+\frac{w^2z^2}{3}\right),
$$

$$
 C_3(z)=\sum_{w\geq1}\frac{e^{-wz}(1+wz)}{w^3}.
$$

Then the free scalar gives $-C/L^4$ at leading order, and the paired Dirac fields give

$$
 W_D=\frac{8C}{L^4}c(ML)
 -\frac{R}{12\pi^2L^2}C_3(ML)+O(R^2).
 \tag{17}
$$

The heat-kernel coefficients are effective rank $-8$ and effective $a_1=2R/3$. The squared spinor operator and Laplace coefficients were read in [Vassilevich, *Heat kernel expansion: user's manual*](https://arxiv.org/abs/hep-th/0306138), Sections 3.3 and 4, during the previous audit. Local bulk thresholds are absorbed into the defined local coefficients; their finite winding dependence remains.

## 5. Conditional homogeneous stability after eliminating the multipliers

The exact norm constraint does **not** freeze the geometry at its classical value: fluctuations can carry part of $\Phi_K$. The homogeneous reduction must therefore be varied after the multiplier integral.

To audit this point, explicitly choose the leading short-circle ansatz

$$
 W(L)=-\frac C{L^4}[6-8c(ML)].
 \tag{18}
$$

One of the six bosonic degrees is the scalar; five is the ordinary flat-space physical count of a five-dimensional graviton. Only the free-field contributions have been given exact curved determinants above. The full off-shell graviton, gauge, constraint and ghost determinant in the altered theory has **not** been computed. Equation (18), with matched local terms and negligible curvature corrections, is a conditional reduced-action ansatz. Combining it with a fixed finite $J$ does not silently constitute a covariant continuum regulator.

Using (8), set

$$
 R(L)=\sqrt{\frac{384\pi^2L}{\Phi_V}},\quad
 E(L)=\Phi_K-\frac{\Phi_V}{L^2},\quad
 N(L)=\frac{J-2}{E(L)}.
$$

The actual fixed-flux reduced functional is

$$
 I_{\rm red}=-\frac{\Phi_VR(L)}{2\kappa_5^2}
 +\frac{\Phi_V}{L}W(L)-\nu\log E(L)+\text{constants}.
 \tag{19}
$$

Introduce

$$
 Q_m=5c-zc',\quad P_m=20c-8zc'+z^2c'',
$$

$$
 Q=30-8Q_m(ML),\quad P=120-8P_m(ML),
$$

$$
 \widetilde r=\frac{RL^2}{4\kappa_5^2},\quad
 F=-N+\frac{CQ}{L^3}-\widetilde r,\quad
 \chi=\frac{\Phi_V}{EL^2}.
$$

Direct differentiation gives

$$
 I'_{\rm red}=\frac{\Phi_V}{L^3}F.
 \tag{20}
$$

For comparison, the local Einstein-frame radius potential at fixed $N$ has mass bracket

$$
 B_{\rm local}=N-\frac{CP}{L^3}-2\widetilde r.
 \tag{21}
$$

At a stationary point, the **fixed-flux** Hessian obeys the exact identity for this ansatz

$$
 \boxed{LF'=B_{\rm local}+\frac12\widetilde r+2N\chi.}
 \tag{22}
$$

Consequently $B_{\rm local}>0$ and $R>0$ imply a positive homogeneous Hessian after both constraints have been incorporated. This result is stronger than holding the rigid norm coefficient fixed. The $-\nu\log E$ term diverges positively as $E\downarrow0$, so this minimum is not produced by approaching the empty-shell boundary. No global minimum at arbitrarily large $L$ is claimed; that region can leave both the small-curvature ansatz and the effective theory.

### A reproducible diagnostic point

Choose units $L_0=1$, $M=2$, $\kappa_5^2=10^{-12}$, and

$$
 N_0=\frac{2C}{0.8}=0.196992651567597\ldots .
$$

At $ML=2$,

$$
 Q_0=2.839854287646237\ldots,\qquad
 P_0=-7.528130635068738\ldots .
$$

Set $R_0=4\kappa_5^2(CQ_0-N_0)$, $\Phi_V=384\pi^2/R_0^2$, and choose any specified fixed $J>2$ with $\Phi_K=\Phi_V+(J-2)/N_0$. For the illustrative Weyl estimate $J=\lfloor\Phi_V\Lambda^5/(60\pi^3)\rfloor$, $\Lambda L_0=10$, the results are:

| Quantity | Value |
|---|---:|
| $R_0L_0^2$ | $1.0711807563\times10^{-13}$ |
| $\Phi_V$ in the chosen units | $3.3029762107\times10^{29}$ |
| Illustrative $J$ | $1.7754341832\times10^{31}$ |
| $\Phi_V/E_0$ | $0.0036648051951$ |
| Empty-shell boundary $L_{\min}/L_0$ | $0.06042700919$ |
| $B_{\rm local}$ | $0.73662817981$ |
| $I''_{\rm red}/\Phi_V$ | $0.75146181865$ |

The large $J$ counts oscillator modes in a large spacetime volume, not additional field species. The Weyl value is not an enumeration of exact sphere modes and is not claimed as a complete cutoff matching prescription.

At fixed positive $N$, the canonical scalar has no square-root self-interaction. The exact zero-mode Kaluza–Klein reduction gives positive radion kinetic energy and a Stueckelberg vector with $m_A^2=2\kappa_5^2N/L^2$. The scalar zero-mode kinetic term is radius independent in Einstein frame; there is no frozen-radius quartic from the old area interaction. At the diagnostic point, inserting the large-$J$ representative $N_0$ gives $m_A^2\simeq3.94\times10^{-13}$ and local $m_{\rm rad}^2\simeq4.91\times10^{-13}$. These are local fixed-coefficient checks, not a spectrum of the exact globally constrained measure.

The nonzero Kaluza–Klein gaps are of order $2\pi/L$; curvature and classical mixing scales are parametrically smaller as $\kappa_5^2\to0$. The gravitational loop power-counting parameter using fourteen leading physical degrees and $\Lambda L=10$ is $14\kappa_5^2\Lambda^3=1.4\times10^{-8}$. This shows why the failure is not an evident local strong-gravity or empty-shell-boundary artifact. It is not a bound on every higher-curvature coefficient, a computation of the missing gravitational determinant, or a cure for reflection positivity.

### Finite thresholds still move the geometry

As a diagnostic of the shift-identity scope, add one free real bulk scalar of mass $M_h$, retaining the same $\Phi_V,\Phi_K,J$. Its flat winding term adds $-Cc(M_hL)/L^4$ to (18). Solving (20) again gives:

| $M_hL_0$ | $L/L_0$ | $R/R_0$ | $N_{\rm stress}$ |
|---:|---:|---:|---:|
| No added scalar | 1 | 1 | 0.19699265 |
| 0 | 0.59587558 | 0.77192978 | 0.19831274 |
| 1 | 0.61109206 | 0.78172377 | 0.19821145 |
| 5 | 0.90034556 | 0.94886541 | 0.19716146 |

All four displayed reduced saddles have positive local and fixed-flux Hessians. This table is an evaluation of the same conditional leading functional, not a precision error bound on those threshold-shifted points. It demonstrates that a bulk constant shift and a finite massive-size effect are different operations. Equation (13) does not force the latter to disappear.

## 6. What survives and what fails

The exact finite integral removes the old nonlinear composite source from this **new** scalar theory. Its source is nevertheless quantum corrected: $\Phi_K=v/L+E$, and the entropy coefficient is $J-2$, not a classical equality $\Phi_K=v/L$. The fixed-flux Hessian can be positive without an enormous number of field species. The same prescription, however, produces action-shell correlations, and the connected local example in the positivity note has negative reflection norm $-\Phi^2/60$.

The hard-norm fixed-background prescription therefore fails the exhibited positivity test. A positive measure over the canonical coefficients avoids that specific problem, but no longer imposes (2) sharply. A complete replacement must derive its geometry and source response afresh. A full gravitational contour, physical observable algebra, covariant measure, ultraviolet matching, and curvature-selection mechanism remain absent. The calculation does not establish a unitary small-species vacuum-energy solution.

## Reproducibility

`verify_gaussian_constraint.py` independently differentiates (7), derives (20)–(22), checks the exact finite-shell moments, reproduces the numerical stationary points, and verifies the explicit reflection-positivity violation. The results are in `gaussian_constraint_results.json`. The source manifest records the portions of primary literature actually read; no novelty claim is attached to Gaussian shells, fixed-action formulations, massive Casimir stabilization, or reflection positivity.
