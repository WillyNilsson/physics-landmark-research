# The first calculated up-Yukawa force on the aligned scalar phases

**Result:** the physical up Yukawa matrix produces a nonzero, explicitly calculated two-loop scalar-potential force at the aligned vacuum. In the **gaugeless, zero-tree-Higgs-portal theory**, the CP′-odd part is

$$
V_{\rm odd}^{(2)}=A\sin(\beta-\alpha),\qquad
A=-0.00141431376106773287\ {\rm GeV}^4
\tag{1}
$$

at the displayed common-scale inputs and $\mu=M_F=100$ TeV. We define

$$
\eta_1=Ue^{i\alpha},\qquad
\eta_2=-iUe^{i\beta},\qquad\chi>0.
$$

The associated leading two-loop phase response at $\delta=0.1$ is

$$
\alpha=-\beta=-1.464323414\times10^{-23}.
\tag{2}
$$

These are a potential coefficient and a vacuum-phase displacement, **not $\bar\theta$**. Gauge/W vacuum graphs, generic CP′-odd renormalizable boundary terms and quality-insertion loop effects are not included. The calculation supplies an actual finite radiative alignment test rather than declaring the full $Y_u\ne0$ theory CP′ symmetric.

## 1. Why only the charged scalar contributes to this CP′-odd subproblem

Use the real diagonal down Yukawa and the real nondiagonal up matrix specified in the published benchmark. The literal rounded up rotation is used as input and diagonalized; exact orthogonality of its printed decimals is not presumed. Keep zero tree Higgs–singlet portals and derive the masses and cubics from the same invariant tree potential.

At two loops, purely bosonic vacuum graphs preserve CP′. Neutral Higgs/up-fermion graphs depend on the up sector and the Higgs magnitude, without eta phases. New-scalar/down-fermion graphs preserve CP′. With the gauge interactions omitted, the only vacuum graph joining the up and down sectors is the charged-Goldstone fermion–fermion–scalar graph, including both its chirality-preserving and chirality-flipping numerators.

At the tree broken Higgs stationary point, the charged Goldstone potential mass is $g=0$. Its phase derivative is zero because the tree Higgs portals vanish. Thus the scalar-phase derivative used here does not differentiate a massless Goldstone mass or invoke an unperformed Goldstone resummation. A Higgs-radial derivative would require its own infrared analysis.

The renormalized two-loop vacuum functions are those of Martin [1], equations (4.4)–(4.5), (4.14)–(4.15), in the $\overline{\mathrm{MS}}$ convention. They include the corresponding ultraviolet subtraction. Finite scalar counterterms from the earlier tadpole/Higgs-curvature prescription are CP′ even; inserting them does not create an additional CP′-odd term at this order. A separately chosen finite CP′-odd boundary coefficient could change the vacuum and is not assumed to be predicted by this calculation.

## 2. Couplings, multiplicities and the exact kernel

Let $v_H=v/\sqrt2$, $x_i=m_{u_i}^2$, $y_j=m_{d_j}^2$, with all six down states retained, and $V_{ij}$ the full $3\times6$ charged-current matrix. The charged-scalar couplings satisfy

$$
g_L^{ij}=\frac{m_{u_i}}{v_H}V_{ij},\qquad
g_R^{ij}=-\frac{m_{d_j}}{v_H}V_{ij}.
\tag{3}
$$

The relation for $g_R$ follows from the complete mass matrix's upper three rows, not a light-only approximation. The opposite signs are essential.

Writing $G^+=(G_1+iG_2)/\sqrt2$, the two real-scalar Weyl vertices have pairs

$$
(y_d,-y_u)/\sqrt2,\qquad(iy_d,iy_u)/\sqrt2.
$$

The $\frac12\sum|y|^2$ term gives $y_u^2+y_d^2$. The $\frac14yyM^*M^*+\mathrm{c.c.}$ term gives $-2y_uy_dm_um_d$. The code checks these factors with explicit symmetric four-Weyl matrices, and a separate agent checked the same counting independently.

Define the finite one-loop function

$$
J(x)=x\left[\log(x/\mu^2)-1\right].
$$

Martin's functions at zero scalar mass are

$$
f_{FFS}(x,y,0)=J(x)J(y)+(x+y)I(0,x,y),\qquad
f_{\overline{FF}S}(x,y,0)=2I(0,x,y).
$$

The complete charged-scalar contribution is consequently

$$
V_{G^\pm}^{(2)}=
\frac{N_c}{(16\pi^2)^2v_H^2}
\sum_{i=1}^{3}\sum_{j=1}^{6}|V_{ij}|^2K(x_i,y_j),
\tag{4}
$$

$$
\boxed{K(x,y)=(x+y)J(x)J(y)+(x-y)^2I(0,x,y).}
\tag{5}
$$

For $x>y>0$, the sunset used in the code is the explicit finite expression [1, equation (2.26)]

$$
\begin{split}
I(0,x,y)={}&(x-y)\left[
\operatorname{Li}_2(y/x)-\log(x/y)\log((x-y)/\mu^2)
 +\tfrac12\log^2(x/\mu^2)-\frac{\pi^2}{6}\right]\\
&-\tfrac52(x+y)+2x\log(x/\mu^2)+2y\log(y/\mu^2)
-x\log(x/\mu^2)\log(y/\mu^2).
\end{split}
\tag{6}
$$

Its equal-mass and zero-mass limits are checked separately. No unknown loop kernel has been replaced by a diagnostic logarithm.

## 3. Exact phase dependence and GIM cancellations

Let $R$ be the real left diagonalization of the down matrix after removing its eta phases, and $O_u$ the real left up rotation. The exact vectorial rephasing

$$
P(\alpha,\beta)=\operatorname{diag}
(e^{-i\alpha},ie^{-i\beta},1,1,e^{-i\alpha},ie^{-i\beta})
$$

obeys $P^\dagger M_d(\alpha,\beta)P=M_R$, where $M_R$ is real and phase independent. All singular masses therefore remain fixed at fixed magnitudes. The third down family is an unmixed spectator in this phase dependence.

The only phase-dependent term in $|V_{ij}|^2$ is

$$
2(O_u)_{1i}(O_u)_{2i}R_{1j}R_{2j}\sin(\beta-\alpha).
$$

It follows that

$$
A=\frac{2N_c}{(16\pi^2)^2v_H^2}
\sum_{ij}(O_u)_{1i}(O_u)_{2i}R_{1j}R_{2j}K(x_i,y_j).
\tag{7}
$$

The full sum must be retained. Orthogonality gives $\sum_i(O_u)_{1i}(O_u)_{2i}=0$. The special down texture has the stronger exact moments

$$
\sum_jR_{1j}R_{2j}y_j^n=(H_R^n)_{12}=0,
\quad n=0,1,2,3,
$$

$$
(H_R^4)_{12}=m_1m_2f^2u^2M_F^2.
\tag{8}
$$

The checker verifies (8) symbolically for arbitrary positive masses. These cancellations explain why isolated heavy terms would give a misleading answer.

For fixed radii the tree angular potential is

$$
V_{0,\rm angular}
=\kappa U^4\left[4-2\cos(2\alpha)-2\cos(2\beta)\right].
$$

Combining its Hessian with (1) gives the leading perturbative response

$$
\alpha=-\beta=\frac{A}{8\kappa U^4}.
\tag{9}
$$

The value is $-1.464323414\times10^{-21}$ at $\delta=1$, and $-1.464323414\times10^{-23}$ at $\delta=0.1$. The mass matrices and $A$ are fixed along the deformation, while $\kappa U^4\propto\delta^{-2}$. Using a loop-corrected stiffness in (9) would include a selected higher-loop correction; the tree stiffness is the consistent leading two-loop response.

## 4. An exact renormalization-scale check

Put $t=\log\mu^2$. The finite functions obey

$$
\partial_tJ(x)=-x,\qquad
\partial_t I(0,x,y)=J(x)+J(y)-x-y.
$$

Therefore

$$
\partial_tK=x(x-3y)J(x)+y(y-3x)J(y)
 -(x-y)^2(x+y).
\tag{10}
$$

After the exact up/down sums in (8), every term except the mixed $xyJ(y)$ term cancels. Define

$$
F_{12}=\left[H_R^2\left(\log(H_R/\mu^2)-I\right)\right]_{12}.
$$

Then

$$
\partial_t A=-\frac{6N_c}{(16\pi^2)^2}(H_u)_{12}F_{12}.
\tag{11}
$$

In the original real up basis, the CP′-breaking part of the one-loop down-Yukawa beta function is [2, equation (4), transposed to our convention]

$$
\mu\frac{dY_d}{d\mu}\supset
-\frac{3}{2(16\pi^2)}H_uY_d.
$$

Insert this into the full one-loop down potential

$$
V_{1,d}=-\frac{N_c}{16\pi^2}
\operatorname{Tr}\left[H_d^2\left(\log(H_d/\mu^2)-\tfrac32I\right)\right].
$$

Its odd sine coefficient changes by

$$
\left.\mu\frac{dV_{1,d}}{d\mu}\right|_{\beta_{Y_d},\rm odd}
=+\frac{12N_c}{(16\pi^2)^2}(H_u)_{12}F_{12}
\sin(\beta-\alpha).
\tag{12}
$$

Equations (11) and (12) cancel because $\mu\partial_\mu=2\partial_t$. The other one-loop running pieces are CP′ even at this boundary or affect only the eta-independent up potential. This is a useful exact check on signs, multiplicities and the retained full mass sum; it is not a full RG trajectory or a determination of ultraviolet scalar coefficients.

Numerically,

$$
\partial_{\log\mu^2}A=-0.00026269057184147633\ {\rm GeV}^4,
$$

while the beta insertion is $+0.00052538114368295266\ {\rm GeV}^4$. Their required combination cancels to $3.38\times10^{-81}\ {\rm GeV}^4$ at the working precision.

## 5. An explicit higher-dimensional potential phase force

The allowed coefficient-one operator

$$
\Delta V=\frac{\chi^*\eta_1\eta_2|\chi|^2}{\Lambda}
+\mathrm{h.c.}
\tag{13}
$$

is ordinary-CP even and CP′ odd. It gives a different leading phase direction: $\alpha=\beta$. Its first-order response is

$$
\alpha=\beta=-\frac{w^3}{4\kappa U^2\Lambda}.
\tag{14}
$$

At $\delta=0.1$, this is $-4.23969268779\times10^{-10}$. The code also solves its exact symmetric radial/phase stationary equations without retaining the radii by hand. The fractional chi shift is $2.38571263\times10^{-21}$, and each eta-radius shift is $9.04713986\times10^{-20}$. Their first-order radial tadpoles vanish, so these changes begin at second order in the quality coefficient.

For completeness, write the common eta radius as $r$, the chi radius as $W$, and $c=U^2/w$. Define

$$
S(W)=\sqrt{(2\kappa c)^2+(W^2/\Lambda)^2}.
$$

At equal radial quartics $\lambda=\kappa$, the exact minimized phase and eta radius obey

$$
\alpha=-\frac12\arctan\frac{W^2}{2\kappa c\Lambda},
\qquad r^2=\frac{2\kappa U^2+WS(W)}{4\kappa}.
$$

The remaining chi equation is

$$
4\kappa W(W^2-w^2)+4\kappa c^2W
-2r^2\frac{(2\kappa c)^2+3(W^2/\Lambda)^2}{S(W)}=0.
\tag{15}
$$

The solution is within the uniform basin proved in POTENTIAL_QUALITY_BASIN.md. Its relative eta phase stays exactly $-\pi/2$, while the common eta/chi phase changes. In every case the renormalizable colored tree determinant remains real. The absence of a tree angle is not a guarantee of zero quality-insertion loop effects.

## 6. Independent checks and limitations

The main verifier uses 85-digit arithmetic, exact symbolic Weyl factors and moment identities, explicit special-function limits, and direct complex $6\times6$ mass diagonalizations at opposite phases. The direct phase calculation agrees with (7) to $2.57\times10^{-75}\ {\rm GeV}^4$.

A separate agent independently used the parent branch's physical-GeV mass construction and a Spence-transformed sunset formula, without importing this model/kernel code. Its 18-mass sum reproduces (1), and direct phases $(0.17,-0.23)$ and $(-0.17,0.23)$ give the same sine coefficient. A factor-four change of $\mu^2$ independently reproduces (11). This is internal computational cross-review, not external acceptance.

The computed force demonstrates that exact aligned phases are not an all-orders property of the full $Y_u\ne0$ theory. It is far smaller here than the permitted potential-quality phase envelope. That comparison does not certify the full nonlinear quantum vacuum: W/gauge graphs and its local Hessian variation remain to be included. No phase in this note is substituted for a mass-determinant phase or a physical strong angle.

Run **python verify_phase_forces.py**. It writes phase_force_results.json. The two-loop functions and beta coefficient are established primary results; the complete mass-texture sum, phase response and cross-checks are calculations for this specified model. Historical novelty is not certified.

## Primary sources

[1] S. P. Martin, *Two-loop effective potential for a general renormalizable theory and softly broken supersymmetry*, Phys. Rev. D 65 (2002) 116003, arXiv:hep-ph/0111209v2, equations (2.26)–(2.28), (4.4)–(4.5), (4.14)–(4.15), https://arxiv.org/abs/hep-ph/0111209v2 .

[2] M. Luo, Y. Xiao, *Two-loop Renormalization Group Equations in the Standard Model*, Phys. Rev. Lett. 90 (2003) 011601, arXiv:hep-ph/0207271v2, equations (1)–(4), https://arxiv.org/abs/hep-ph/0207271v2 .
