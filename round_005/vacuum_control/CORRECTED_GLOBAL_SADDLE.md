# PC-109: corrected global quantum saddle and a failed small-spectrum shortcut

**Round 005 — 11 December 2026. Correction to the interpretation of round 004; no claim that PC-109 is solved.**

The exact microscopic fixed-flux constraints cannot be imposed unchanged on a homogeneous quantum effective action whose determinant depends on the global multipliers. Round 004 differentiated its loop potential in the local radius and auxiliary equations, but did not include that same potential in the multiplier equation. This note corrects that inconsistency without changing the earlier files.

The correction leaves the conditional microscopic constant-shift identity intact. It limits the claimed quantum interpretation of the classical homogeneous volume constraints, the old bordered Hessian, and the unchanged-geometry threshold tests. A small specified fermion sector does give a simultaneous stationary point of the **corrected leading one-loop functional**. A complete scalar source calculation at the next order then shows why that point is not a controlled small-species solution.

## 1. Precisely what is superseded

| Round-004 statement | Correct scope or replacement |
|---|---|
| The exact microscopic constraints are $I_Q=\Phi_Q$, $I_1=\Phi_1$, $I_G=\Phi_G$. | Retained within the stipulated fixed-flux contour and topology sector. They constrain the full fields, not just their homogeneous mean values. |
| A homogeneous product obeys $\eta v=\Phi_Q$, $Lv=\Phi_1$, $64\pi^2\eta=\Phi_G$. | Correct for the classical restricted finite model. After integrating fluctuations, derivatives of the effective action must be included. |
| $R_4^2=6\Phi_G/\Phi_Q$ exactly specifies the quantum background curvature. | Not established. The composite area response changes the relation between these fluxes and the homogeneous background. |
| The full homogeneous Hessian has block $\begin{pmatrix}H&J^T\\J&0\end{pmatrix}$. | Correct for the classical finite constraint integral. A multiplier-dependent determinant produces a nonzero multiplier block. |
| Massive threshold tests at unchanged flux leave the homogeneous geometry unchanged. | Their imposed classical geometric constraints were incomplete at loop order. Corrected simultaneous threshold tests below shift both radius and curvature. |
| The leading fixed-$\eta,D$ local radius inequalities follow from the displayed potential. | This algebraic local result remains valid for that potential. It is not all-mode stability or a complete quantum solution. |
| Additive constants factor from normalized fixed-sector observables. | Retained as a conditional microscopic identity; a complete measure, sector selection and general threshold protection are still absent. |

The patchwise higher-form potentials, prescribed nontrivial flux sectors and continuous-flux assumption of round 004 are retained. The Fourier contours are for $\Lambda,\Sigma,\Theta$. The rigid auxiliary $\eta$ retains its nonlinear integral; it is not silently converted into another Fourier multiplier.

## 2. Derive every equation from one effective action

Use the round-004 notation

$$
D=V-\Lambda,\qquad \rho=\rho_f+B-\Sigma,
\quad N=Z-K\eta^2,\quad T=N+\eta L(K+D),
$$

and the homogeneous potential

$$
U=\rho L+D\eta-\frac K{2L}(\eta-L)^2+\frac Z{2L}
+W(L,D,\eta,R_4,\Sigma,\Theta).
\tag{1}
$$

On a round Euclidean $S^4$, $R_4^2v=384\pi^2$ and the integrated Euler density is $A_E=64\pi^2$. A consistent finite effective action is

$$
\begin{split}
I={}&-\frac{vLR_4(v)}{2\kappa_5^2}+vU-A_E\Theta\eta\\
&+\Lambda\Phi_Q+\Sigma\Phi_1+\Theta\Phi_G+\eta\Phi_\eta.
\end{split}
\tag{2}
$$

Varying before eliminating any global variable gives

$$
\boxed{\Phi_Q=v(\eta+W_D)},\qquad
\boxed{\Phi_1=v(L-W_\Sigma)},\qquad
\boxed{\Phi_G=A_E\eta-vW_\Theta},
\tag{3}
$$

$$
vU_\eta-A_E\Theta+\Phi_\eta=0,
\qquad U_L=\frac{R_4}{2\kappa_5^2},
\qquad U-\frac{R_4}{2}W_R=\frac{LR_4}{4\kappa_5^2}.
\tag{4}
$$

All partial derivatives are independent off-shell derivatives. The verifier obtains these equations directly from (2), including the metric curvature derivative.

For the leading fixed-metric flat winding functional, $W_\Sigma=W_\Theta=0$. The latter also reflects the local topological nature of the rigid Euler coupling in the fixed smooth topology sector. These simplifications are not a computation of the missing off-shell gravity determinant. Gravity loops, local counterterms and global measure factors must be treated consistently if included.

In particular,

$$
W_\pi=-\frac C{L^4}\left(\frac NT\right)^2,
\quad C=\frac{3\zeta(5)}{4\pi^2},
$$

has

$$
\boxed{W_D=\frac{2C\eta N^2}{L^3T^3}},\qquad
W_{DD}=-\frac{6C\eta^2N^2}{L^2T^4}.
\tag{5}
$$

The second derivative explicitly invalidates the zero multiplier block of the old *quantum* Hessian interpretation. With

$$
n=N/Z,\quad x=N/T,\quad e=C/(ZL^3),
$$

the relative area response is

$$
u\equiv\frac{W_D}{\eta}=\frac{2ex^3}{n}.
\tag{6}
$$

At the moderate round-004 example it is $1/94$, small but nonzero. Its smallness in a large-species limit never made it identically zero.

The microscopic reason for (3) is simple: integrating $\Lambda$ constrains $\int\sqrt g\,\eta X$, while integrating fluctuating $Y$ replaces that nonlinear composite operator by its quantum expectation in a background-field calculation. In general $\langle X\rangle\ne X[\langle Y\rangle]$. Composite-operator renormalization is part of the same matching problem.

## 3. A specified two-fermion experiment

Replace the extra Maxwell fields of the moderate round-004 example by a neutral pair of periodic five-dimensional Dirac fields with equal physical mass $M$ and opposite signed mass terms. There are eight fermionic physical polarizations. The parity-even Gaussian contribution is

$$
W_F=+\frac{8C}{L^4}c(ML),
\quad c(z)=\frac1{\zeta(5)}\sum_{w\geq1}
\frac{e^{-wz}}{w^5}\left(1+wz+\frac{w^2z^2}{3}\right).
\tag{7}
$$

There is no boson/fermion matching imposed at one chosen radius. The known massive spectral function supplies different pressure and Hessian kernels,

$$
Q_M=5c-zc',\qquad P_M=20c-8zc'+z^2c''.
\tag{8}
$$

The complete leading flat functional used in this experiment is

$$
W=-\frac C{L^4}[5+x^2-8c(ML)].
\tag{9}
$$

The five ordinary-speed polarizations are the leading weak-gravity contribution, as in round 004. Equation (9) is not an uncomputed full off-shell gravitational determinant. At the local canonical point $x=1$, the compact scalar's oscillator action is free. This does **not** make its nonlinear global source operator free of higher-loop contractions.

The local metric/radius combination and the fixed-$\eta,D$ radion bracket are

$$
r=-\frac nx+eQ,\qquad
\mathcal M=n-eP-2r,
\tag{10}
$$

$$
Q=25+7x^2-2x^3-8Q_M(ML),\quad
P=100+42x^2-28x^3+6x^4-8P_M(ML).
$$

Here $r=R_4L^2/(4\kappa_5^2Z)$ and
$m_\phi^2=2\kappa_5^2Z\mathcal M/(3L^2)$ at the displayed leading order.

At $ML=2,x=1$,

$$
Q=2.839854287646237\ldots,\qquad
P=-7.528130635068738\ldots.
\tag{11}
$$

These allow an open leading positive-curvature, positive-radion-mass interval. The local radius algebra therefore does not require the old massless-only multiplicity bound. This is a reduced-action existence result, not yet quantum control.

### A simultaneous corrected stationary point

Take

$$
L=1,\quad\eta=2,\quad n=2,\quad e=0.8,\quad x=1,
\quad\kappa_5^2=10^{-12},\quad M=2,
$$

$$
Z=C/0.8,\quad K=-Z/4,\quad D=-K,
\quad B=\Sigma=\Lambda=0,\quad V=D.
$$

The metric equation fixes a positive real original flux density,

$$
\rho_f=0.0285130805337503\ldots,
$$

while

$$
r=0.271883430116990\ldots,\quad
\mathcal M=7.47873764782101\ldots,
\quad R_4=1.07118075632079\times10^{-13}.
$$

Set $v=384\pi^2/R_4^2$, $\Phi_\eta=0$, and choose

$$
\boxed{\Phi_Q=1.8\eta v},\qquad
\Phi_1=Lv,\qquad\Phi_G=A_E\eta,
\qquad\Theta=\frac{vU_\eta}{A_E}.
\tag{12}
$$

The factor 1.8 is essential. The verifier differentiates (2) in all six homogeneous variables and finds residuals below $10^{-65}$ in its normalized variables. It also checks the full six-variable Hessian is nondegenerate. Its indefinite multiplier directions are not labeled propagating ghosts or masses. This numerical verification pertains to the displayed flat leading effective functional; curvature terms and the higher-loop failure below are not hidden by its high precision.

### Corrected fixed-flux threshold responses

For this example, keeping $\Phi_1,\Phi_Q,\Phi_G$ fixed gives

$$
\eta=\eta_0,\quad v=v_0/L,\quad R_4=R_{4,0}\sqrt L,
\quad \frac{1+2e_0x^3/(nL^3)}L=1.8.
\tag{13}
$$

Together with (10), these equations determine the shifted background after adding a massive free real bulk scalar. Its local vacuum term shifts $\Sigma$; its finite winding term contributes $+Q_{M_h}$ to $Q$ and $+P_{M_h}$ to $P$. All original fluxes and microscopic parameters are held fixed.

| Additional scalar $M_hL_0$ | $L/L_0$ | $x$ | $R_4/R_{4,0}$ | Leading radion bracket |
|---:|---:|---:|---:|---:|
| 0 | 0.818911 | 0.687826 | 0.904937 | 9.20531 |
| 1 | 0.832406 | 0.710905 | 0.912363 | 8.13827 |
| 5 | 0.968950 | 0.945838 | 0.984352 | 5.61401 |
| 10 | 0.999070 | 0.998373 | 0.999535 | 7.33055 |
| 30 | 0.999999999965 | 0.999999999938 | 0.999999999982 | 7.47874 |

The verifier rechecks all six stationary equations at each point. These are simultaneous solutions of the corrected leading functional. They are **not** complete physical threshold solutions: the small-spectrum loop hierarchy fails next. Values $x<1$ remove the old superluminal principal speed at this leading level, but that observation supplies neither a complete cutoff nor an ultraviolet completion.

## 4. The decisive source calculation at the Gaussian local point

Write the local density as

$$
F(X)=-\frac N2X^2+A X+\mathrm{constant},
\qquad A=-\eta(K+D).
\tag{14}
$$

At $A=0$, the local scalar oscillator action is Gaussian. Nevertheless $\partial_D\Gamma$ inserts $\eta X$. Let $Y=y/L+\pi$, $X_0=1/L$, and define
$q=\pi_y/X_0$, $s=(\partial_\mu\pi)^2/X_0^2$ in Euclidean signature. Then

$$
\frac X{X_0}=1+q+\frac s2-\frac{qs}2
+\frac{q^2s}2-\frac{s^2}8+\cdots.
\tag{15}
$$

In flat dimensional regularization, with the local zero-winding contractions subtracted, the finite circle contractions at $x=1$ are

$$
\langle\partial_\mu\pi\partial_\nu\pi\rangle
=a\delta_{\mu\nu},\quad
\langle\pi_y^2\rangle=b=-4a,
\qquad a=\frac C{NL^5}.
\tag{16}
$$

The negative finite value of $b$ is a subtracted winding contraction, not a negative probability variance. Wick's theorem gives

$$
\langle s\rangle=4aL^2,\quad
\langle q^2s\rangle=4abL^4,\quad
\langle s^2\rangle=24a^2L^4.
$$

Hence, with $a_*=C/(NL^3)$,

$$
\boxed{\frac{U_D}{\eta}
=1+2a_*-11a_*^2+180a_*^3+\cdots.}
\tag{17}
$$

The displayed two-loop coefficient is the complete **scalar** two-loop source derivative at this canonical point for the stated subtraction and action. The cubic sunset is proportional to $A^2$, so its first $D$ derivative vanishes at $A=0$. The quartic figure-eight is linear in $A$ and survives that derivative. Explicitly, away from the point its value is

$$
W_{2,\mathrm{fig8}}=
\frac{C^2(x-1)x^3(3x+8)}{TL^7},
$$

$$
W_{2,\mathrm{fig8}}\big|_{A=0}=0,
\qquad
\partial_D W_{2,\mathrm{fig8}}\big|_{A=0}
=-\frac{11C^2\eta}{N^2L^6}.
\tag{18}
$$

The sixth-order term in the same single insertion yields the complete scalar three-loop coefficient at this point. The verifier also records the next formal Wick coefficients. It does not assert convergence or a nonperturbative sum. Local counterterms and composite-operator matching in another regulator must be specified; this calculation does not remove that EFT obligation.

For the two-fermion example, $u=2a_*=0.8$, and the one-, two- and three-loop source contributions are

$$
\boxed{+0.8,\qquad-1.76,\qquad+11.52.}
\tag{19}
$$

The one-loop stationary point is therefore not supported by a small scalar-composite loop expansion. The exact free vacuum value at one selected compensator value did not protect the derivative needed by the global equation.

There is a stronger statement over the entire canonical positive-curvature window for this $ML=2$ spectrum. Equation (10) gives $r=-n+eQ>0$, so

$$
u=\frac{2e}{n}>\frac2Q,
\qquad
\frac{|\Delta_2|}{\Delta_1}=\frac{11}4u
>\frac{11}{2Q}=1.93671908587908\ldots.
\tag{20}
$$

No choice of $n,e$ inside that canonical de Sitter window makes this expansion parametrically controlled. This is an obstruction to the proposed shortcut and the stated expansion, not a no-go theorem against every resummation, different matched EFT or different spectrum.

## 5. What remains exact and what remains open

The microscopic identity

$$
Z_{V+\delta V,B+\delta B}[\Phi]
=e^{-\delta V\Phi_Q-\delta B\Phi_1}Z_{V,B}[\Phi]
$$

still follows from the stipulated delta constraints and an additive-constant-independent measure. Normalized observables in a fixed sector retain that conditional identity. A physical mass change alters finite functions and composite responses; it is not covered by the constant-shift theorem.

The curvature input remains unselected, the new forms' flux quantization is unspecified, and the full Lorentzian theory and gravity measure are unfinished. Renormalized composite constraints, the compact scalar's nonanalytic domain and off-shell graviton mixing remain essential. The companion note gives a real finite-energy contact/exchange calculation and a bounded replicated-spectrum lead. Neither note promotes the leading radius Hessian to all-mode stability.

## Reproduction

Run `python verify_corrected_saddle.py`. It checks the global variation, the six simultaneous stationary equations, the corrected six-variable Hessian, threshold responses, Wick/source coefficients, the decoupling scattering vertices and regulator-specific tail diagnostics. `corrected_saddle_results.json` contains the complete numerical output. The source manifest distinguishes newly reviewed primary papers from prior-round background references. No novelty or priority claim is made.
