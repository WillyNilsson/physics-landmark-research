# Exact heavy-messenger potential, portals, and finite vacuum adjustments

This note computes the complete contribution of the **two heavy $F$ mass branches** to the one-loop constant-background fermion potential of the aligned renormalizable model. It also gives the remaining nonzero fermion branches at $H=0$, so the distinction between a full potential and a heavy-threshold subtraction is explicit. It is not a complete matching of derivative operators or all higher-loop strong-angle terms.

The convention is $\overline{\mathrm{MS}}$, with a color-triplet Dirac fermion of squared mass $s$ contributing
$$
-\frac{N_c}{16\pi^2}F_\mu(s),\qquad
F_\mu(s)=s^2\left(\log\frac{s}{\mu^2}-\frac32\right),\quad N_c=3.
\tag{1}
$$
This follows the one-loop conventions of Martin, Section 3, equations (3.1)–(3.4), https://arxiv.org/abs/hep-ph/0111209v2 .

## 1. Exact spectrum at zero Higgs background

Use the fields and mass matrix specified in ONE_LOOP_CLOSURE.md. Define
$$
x=|X|^2,\qquad \rho=|\eta_1|^2+|\eta_2|^2,\qquad
d=\lambda_D^2,\qquad
A=dx+\rho,\qquad B=M^2+x.
\tag{2}
$$
At $H=0$, the nonzero part of $\mathcal M_d\mathcal M_d^\dagger$, in the $D_L,F_L^1,F_L^2$ rows, is
$$
\mathcal C=
\begin{pmatrix}
A&-M\eta_1&-M\eta_2\\
-M\eta_1^*&B&0\\
-M\eta_2^*&0&B
\end{pmatrix}.
\tag{3}
$$
The orthogonal messenger direction has squared mass $B$. The parallel messenger direction and $D_L$ form a two-state block with eigenvalues
$$
s_\pm=\frac{A+B\pm\Delta}{2},\qquad
\Delta=\sqrt{(B-A)^2+4M^2\rho}.
\tag{4}
$$
The characteristic polynomial is exactly
$$
(\lambda-B)\big[(\lambda-A)(\lambda-B)-M^2\rho\big].
\tag{5}
$$
For numerical stability,
$$
s_-=\frac{x(dB+\rho)}{s_+}.
\tag{6}
$$
For the separated-messenger regime, $B,s_+$ are the two $F$ branches and $s_-$ is the light $D$ branch. No expansion in $x/M^2,\rho/M^2$ has been made in (3)–(6).

The exact two-heavy-branch potential is consequently
$$
\boxed{\displaystyle
V_F^{(1)}(x,\rho)=-\frac{N_c}{16\pi^2}
\left[F_\mu(B)+F_\mu(s_+)\right].}
\tag{7}
$$
It is a function only of $x,\rho$, with no relative $\eta$ phase. Its contribution to all CP′-odd tadpoles vanishes. It generates radial terms and an $X$-$\eta$ portal, so it does not leave the original sum-of-squares potential unchanged.

For comparison, the full nonzero colored-singlet fermion potential at $H=0$ is
$$
V_{\mathrm{fermion}}^{(1)}
=V_F^{(1)}
-\frac{N_c}{16\pi^2}
\left[F_\mu(s_-)+F_\mu(\lambda_E^2x)\right].
\tag{8}
$$
The additional terms are the $D$ and exotic $E$ branches; the three ordinary down states and the up states are massless on this background. They, too, are phase blind. Equation (7) isolates the heavy-$F$ contribution; the numerical vacuum certificate below does not silently count (8)'s remaining terms as already included.

For a diagonal $Y_d$ and a neutral Higgs background $H^0=h$, the full six-by-six matrix remains phase blind in its singular spectrum: the nontrivial off-diagonal graph of $\mathcal M_d\mathcal M_d^\dagger$ is the chain
$q_1-F^1-D-F^2-q_2$, with $q_3$ disconnected. Diagonal field rephasings remove every edge phase because this graph has no cycle. The checker verifies this full-matrix statement at 128 random backgrounds. This stronger phase blindness is a property of the specified aligned matrix, not a general statement about all CP′-invariant models.

## 2. Renormalizable terms and the finite $X$-$\eta$ portal

Set $L=\log(M^2/\mu^2)$. Expanding the heavy branch in the dimension-two backgrounds gives
$$
s_+=M^2+x+\rho-\frac{(1-d)x\rho}{M^2}
+O\!\left(\frac{(x+\rho)^3}{M^4}\right).
\tag{9}
$$
Since $F_\mu'(M^2)=2M^2(L-1)$ and $F_\mu''(M^2)=2L$, equation (7) becomes
$$
\begin{split}
V_F^{(1)}
=-\frac{N_c}{16\pi^2}\bigg\{&
2F_\mu(M^2)+2M^2(L-1)(2x+\rho)\\
&+L(2x^2+\rho^2)
+2[1+d(L-1)]x\rho
+O\!\left(\frac{(x+\rho)^3}{M^2}\right)
\bigg\}.
\end{split}
\tag{10}
$$
At the common matching scale $\mu=M$,
$$
\Delta m_X^2=\frac{N_cM^2}{4\pi^2},\qquad
\Delta m_\eta^2=\frac{N_cM^2}{8\pi^2},\qquad
\Delta\kappa_{X\eta}=-\frac{N_c(1-\lambda_D^2)}{8\pi^2}.
\tag{11}
$$
For $N_c=3$ and small $\lambda_D$, these are $0.0759909M^2$, $0.0379954M^2$, and $-0.0379954$, respectively.

The unsuppressed $x\rho$ coefficient is a **finite threshold** even as $\lambda_D\to0$; it is not absent because its logarithmic beta-function term vanishes in that limit. The $\lambda_D$-independent $G$-$H_F$ chain needs two messenger chirality-changing mass insertions. Equivalently, the exact $\operatorname{Tr}(\mathcal M\mathcal M^\dagger)^2$ has an $x\rho$ term proportional to $2\lambda_D^2$, but the finite spectral function has the additional constant in (10). Keeping only logarithmic running would miss this portal.

Mass parameters and finite threshold splits are scheme dependent; (10)–(11) specify the scheme and scale. The displayed ratios quantify adjustments under those boundary conditions, not scheme-independent measures of naturalness. They nevertheless exhibit why the original **unretuned** $\overline{\mathrm{MS}}$ scalar parameters at $\mu=M$ do not retain their small vevs.

## 3. Exact Higgs-mass coefficient from the two heavy branches

Let $z=H^\dagger H=|h|^2$, and write the first two diagonal ultraviolet Higgs Yukawas as $y_1,y_2$. At $z=0$, a heavy eigenvector has zero ordinary-$q_L$ component. Mixing with the massless $q_L^i$ row at order $\sqrt z$ shifts its squared mass by
$$
\frac{\partial s_j}{\partial z}\bigg|_0
=\frac{x}{s_j}\sum_{i=1}^2 y_i^2\,|(v_j)_{F^i}|^2.
\tag{12}
$$
The orthogonal messenger eigenvector has weighted norm
$y_1^2+y_2^2-\bar y^2$, while the parallel heavy eigenvector has weighted norm $w_+\bar y^2$, with
$$
\bar y^2=\frac{y_1^2|\eta_1|^2+y_2^2|\eta_2|^2}{\rho},\qquad
w_+=\frac12\left(1+\frac{B-A}{\Delta}\right).
\tag{13}
$$
Thus
$$
\boxed{\displaystyle
\Delta m_{H,F}^2(x,\rho)=
-\frac{N_c x}{8\pi^2}
\left[
(y_1^2+y_2^2-\bar y^2)
\left(\log\frac{B}{\mu^2}-1\right)
+w_+\bar y^2
\left(\log\frac{s_+}{\mu^2}-1\right)
\right].}
\tag{14}
$$
The apparent $\rho=0$ ambiguity has a continuous, orientation-independent limit. Direct high-precision differentiation of the full six-by-six spectral potential agrees with (14) to $2.26\times10^{-47}$ at the nondegenerate test point in the checker.

At $\eta=0$, the exact result reduces to
$$
\Delta m_{H,F}^2(x,0)=
-\frac{N_c x}{8\pi^2}(y_1^2+y_2^2)
\left(\log\frac{M^2+x}{\mu^2}-1\right).
\tag{15}
$$
In particular, at $\mu=M$ the renormalizable potential portal is
$$
\Delta\kappa_{HX}=
\frac{N_c}{8\pi^2}(y_1^2+y_2^2).
\tag{16}
$$
It is nonzero even though the messenger has no direct $QHF_R$ coupling: $F_L$ and $Q_L$ both connect to $d_R$, via $X^*$ and $H$.

Expanding (14) further at $\mu=M$ gives
$$
\Delta m_{H,F}^2=
\frac{N_cx}{8\pi^2}(y_1^2+y_2^2)
-\frac{N_c}{8\pi^2M^2}
\left[x^2(y_1^2+y_2^2)+
2x\sum_i y_i^2|\eta_i|^2\right]+\cdots.
\tag{17}
$$
The displayed dimension-six terms are coefficients in this **heavy-branch constant-background subtraction convention**. They are not a basis-complete dimension-six EFT matching with derivative operators and equations of motion. In particular, they must not be inserted directly into a claimed physical strong-angle estimate without that matching.

The light $D$ branch's contribution to the Higgs coefficient is obtained by adding
$$
-\frac{N_cx}{8\pi^2}(1-w_+)\bar y^2
\left(\log\frac{s_-}{\mu^2}-1\right).
\tag{18}
$$
It belongs in the theory below $M_F$, or in a subsequent $D$ threshold. It is excluded from (14) to avoid double counting.

An indirect portal is also possible after a radial $X$ is eliminated. For a potential containing
$\lambda_X(x-f^2)^2+\kappa_{X\eta}x\rho+\kappa_{HX}xz$,
its local stationary elimination generates
$$
\Delta\kappa_{H\eta}^{(X\ \mathrm{exchange})}
=-\frac{\kappa_{X\eta}\kappa_{HX}}{2\lambda_X}.
\tag{19}
$$
If both input portals come only from (11) and (16), this is a product of one-loop thresholds. All these terms are CP′ even; their existence changes scalar matching inputs but not the one-radiative-order zero.

## 4. A corrected vacuum with explicit finite adjustments

For clarity, take the sum-of-squares tree potential
$$
\begin{split}
V_0={}&(|X|^2-f^2)^2+(|\chi|^2-w^2)^2
+\sum_{a=1}^2(|\eta_a|^2-u^2)^2\\
&+|\eta_1^2-c\chi|^2+|\eta_2^2+c\chi|^2,\qquad
c=u^2/w.
\end{split}
\tag{20}
$$
The parameters in this equation label the target background. Define
$$
A_x=\partial_xV_F^{(1)}(f^2,2u^2),\qquad
A_\rho=\partial_\rho V_F^{(1)}(f^2,2u^2).
$$
Allowed real, CP′-even quadratic terms give the adjusted potential
$$
V_{\mathrm{adj}}=V_0+V_F^{(1)}
-A_x(x-f^2)-A_\rho(\rho-2u^2).
\tag{21}
$$
The background (2) is now exactly stationary for the **specified** one-loop potential. This is a finite renormalization condition on two scalar mass parameters, not a claim that the original bare sum of squares already had the same corrected minimum.

Let $\phi$ denote the eight coordinates
$(\operatorname{Re}X,\operatorname{Im}X,\operatorname{Re}\chi,
\operatorname{Im}\chi,\operatorname{Re}\eta_1,\operatorname{Im}\eta_1,
\operatorname{Re}\eta_2,\operatorname{Im}\eta_2)$.
With $g_x=\nabla_\phi x$, $g_\rho=\nabla_\phi\rho$, the exact Hessian correction is
$$
\Delta\mathcal H=
V_{xx}g_xg_x^T+
V_{x\rho}(g_xg_\rho^T+g_\rho g_x^T)+
V_{\rho\rho}g_\rho g_\rho^T.
\tag{22}
$$
The terms proportional to $\nabla^2x,\nabla^2\rho$ cancel against the finite quadratic adjustments. At the target, $g_x$ has only the $\operatorname{Re}X$ component, and $g_\rho$ only the $\operatorname{Re}\eta_1,\operatorname{Im}\eta_2$ components. Thus no CP′-odd tadpole or odd-mode correction is hidden in the adjustment. The two gauge tangent vectors remain exact zero modes.

The canonical continuation of the previous flavor point uses
$$
\begin{gathered}
\widehat M=374.5152576900933\ {\rm GeV},\quad
b=5.619865660388614\,\widehat M,\\
f=\epsilon M,\quad
u_0=\frac{b\sqrt{1+\epsilon^2}}{\epsilon},\quad
u=\frac{u_0}{\sqrt{1-2u_0^2/M^2}},\\
\lambda_D=\frac{\widehat M\sqrt{1+2u^2/M^2}}{f}.
\end{gathered} \tag{23}
$$
The bare first two down Yukawas are rescaled by $\sqrt{1+\epsilon^2}$. The validity condition $M>\sqrt2\,u_0$ is checked. These are the previous 3 TeV Yukawa benchmark values used as explicit boundary inputs, not values obtained by running and refitting at $\mu=M_F$. The exact six-state comparison is a common-parameter tree comparison.

At $M=w=10^5\ {\rm GeV}$, $\epsilon=0.1$, this gives
$$
f=10000\ {\rm GeV},\quad u=22167.2690402\ {\rm GeV},
\quad\lambda_D=0.03924872663.
$$
The exact heavy-$F$ corrections are
$$
A_x=7.245679729\times10^8\ {\rm GeV}^2,\qquad
A_\rho=3.747310213\times10^8\ {\rm GeV}^2,\qquad
\Delta m_{H,F}^2=0.4421248272\ {\rm GeV}^2.
\tag{24}
$$
Their ratios to $f^2,u^2$ are 7.24568 and 0.762597. In contrast, the previous $M=10^{10},\epsilon=10^{-3}$ point has ratios $7.59909\times10^4$ and $8.57709\times10^5$.

For the low point, the six positive eigenvalues of the adjusted Hessian in the stated real-coordinate convention are approximately
$$
(0.800481,\ 3.93110,\ 4.02769,\ 7.84442,\ 7.86221,\ 80.1018)
\times10^9\ {\rm GeV}^2.
\tag{25}
$$
There are exactly two gauge zero modes. Since $|\partial X|^2=(\partial\operatorname{Re}X)^2+(\partial\operatorname{Im}X)^2$, canonical real fields are $\sqrt2$ times these coordinates: physical scalar mass-squared eigenvalues are one-half of (25).

If all six positive quartics in (20) are multiplied by a common $\lambda$, the physical Hessian is $\lambda\mathcal H_0+\Delta\mathcal H$. The checker verifies positivity at $\lambda=0.1$. Positivity then holds for the full interval $0.1\leq\lambda\leq1$, because the tree Hessian is positive on the physical subspace. This supplies a concrete modest-coupling interval, with the finite quadratic adjustments retained.

It does not establish a global all-field or all-scale minimum, include the remaining $D,E$, scalar, and vector one-loop radial corrections in (25), or predict the chosen mass parameters. These are explicit limits of the certificate. Pure-sector CP′ protection continues to apply to those omitted radial terms, but their effects on the physical scalar spectrum require their own calculation.

## 5. Interpretation and reproducibility

The calculation gives two distinct conclusions:

1. The aligned heavy messenger sector generates no relative-phase potential at this order, and its finite radial adjustment can be made without breaking CP′.
2. Its finite $M_F^2$ mass corrections and unsuppressed $X$-$\eta$ portal invalidate an unretuned small-vev assumption. Lower $M_F$ and a larger $\epsilon$ substantially reduce this particular hierarchy while retaining the exact one-loop phase protection.

This is not a total-theta bound or a precision phenomenological fit of the new spectrum. General one-loop Nelson–Barr matching and the limitations of mass-only topological matching are discussed respectively in Alves–Nishi, https://arxiv.org/abs/2506.03257v2 , and Banno et al., https://arxiv.org/abs/2311.07817v2 .

Run **python verify_uv_loops.py**. The resulting uv_loop_results.json contains the exact symbolic checks, high-precision derivative comparison, all four radial benchmarks, the finite-adjustment Hessians, and the kinetic-mixing examples discussed in ONE_LOOP_CLOSURE.md.
