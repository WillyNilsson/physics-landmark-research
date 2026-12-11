# A complete one-loop local vacuum and curvature spectrum

**Result:** the lower-messenger branch has a positive local scalar curvature spectrum after a complete one-loop constant-background calculation, including all scalar, colored-fermion, charged-lepton, vector, Goldstone and ghost contributions of the specified renormalizable model. Five gauge directions remain zero modes. This closes the earlier heavy-$F$-only radial calculation.

The result uses explicitly stated finite renormalization conditions and background-field $R_\xi$ gauge with $\xi=1$. The seven positive eigenvalues are **curvature masses in that gauge and field convention**, not physical pole masses. The Higgs-radial curvature is an input condition. There is no global-vacuum, experimental-fit, or total-strong-angle claim.

Research and derivation: ChatGPT. Direction: Willy Nilsson. 11 December 2026.

## 1. Fixed model and boundary parameters

The field content and charges are those of the continuously anomaly-free aligned messenger model in rounds 004–005. It contains the Standard Model with three right-handed neutrino spectators, two vectorlike color-triplet messengers $F^{1,2}$, the ordinary Nelson–Barr down singlet $D$, the exotic charge-$+1/3$ quark $E$, four complex singlets $X,\chi,\eta_1,\eta_2$, and two extra abelian gauge factors.

The new charges are

| Field | $A$ | $T$ |
|---|---:|---:|
| Standard Model fermions | $3(B-L)$ | 0 |
| $D_L,D_R$ | $2,1$ | $1,1$ |
| $E_L,E_R$ | $-2,-1$ | $-1,-1$ |
| $F_L^{1,2},F_R^{1,2}$ | 0 | 0 |
| $X$ | 1 | 0 |
| $\chi$ | 4 | 2 |
| $\eta_1,\eta_2$ | 2 | 1 |
| Higgs $H$ | 0 | 0 |

The aligned Yukawa couplings $-\bar D_L\eta_aF_R^a$ and $X^*\bar F_L^a d_R^a$, $a=1,2$, have unit magnitude. The messenger mass is $M_F I_2$. The $D$ and $E$ Yukawas are $\lambda_DX\bar D_LD_R$ and $\lambda_EX^*\bar E_LE_R$.

Use
$$
M_F=w=10^5\ {\rm GeV},\quad \epsilon=f/M_F=0.1,\quad
f=10^4\ {\rm GeV},\quad
u=22167.2690402\ {\rm GeV},
$$
$$
\lambda_D=0.03924872663,\qquad \lambda_E=1,\qquad
v=246\ {\rm GeV},\qquad \langle H^0\rangle=v/\sqrt2.
\tag{1}
$$
The target singlet background is
$$
X=f,\quad \chi=w,\quad \eta_1=u,\quad\eta_2=-iu.
\tag{2}
$$
The values continue the previous tree flavor point. The renormalized boundary Yukawas used in this calculation are
$$
\begin{split}
y_u&=(5.84\times10^{-6},\,0.00295,\,0.8242),\\
Y_d&=\operatorname{diag}
(7.49930836\times10^{-5},\,3.50748310\times10^{-4},\,0.01321),\\
Y_e&=\operatorname{diag}(2.94\times10^{-6},\,6.07\times10^{-4},\,0.0102).
\end{split}
\tag{3}
$$
The first line specifies exact up singular values for this calculation. Its real left rotation, needed for weak CP violation, drops out of the one-loop constant-background determinant. The separate charge-invariant verifier constructs the literal real matrix from the previously displayed rounded rotation $O$; its singular values agree up to that rotation's rounding rather than being an identical decimal specification. This potential calculation does not use or silently assume exact orthogonality of that rounded matrix. The neutrino Dirac Yukawa is set to zero in this specified model, so the massless neutrino spectators contribute zero to this potential. Supplying realistic neutrino masses remains a separate physical obligation.

These are displayed common-scale boundary inputs, not an RG-improved fit of the measured spectrum at $M_F$. In particular, the up/down inputs originate from the earlier 3 TeV benchmark. The charged-lepton values are declared diagonal boundary inputs. No pole-mass interpretation is assigned to their products with the Higgs vev.

Define $\rho=H^\dagger H$ and $c=u^2/w$. The tree scalar potential is
$$
\begin{split}
V_0={}&\lambda_H(\rho-v^2/2)^2\\
&+\lambda\left[
(|X|^2-f^2)^2+(|\chi|^2-w^2)^2
+\sum_{a=1}^2(|\eta_a|^2-u^2)^2
+|\eta_1^2-c\chi|^2+|\eta_2^2+c\chi|^2
\right],
\end{split}
\tag{4}
$$
with
$$
\lambda=0.5,\qquad \lambda_H=\frac{125^2}{2(246)^2}
=0.1290980898.
$$
All other renormalizable scalar coefficients, including Higgs portals, have zero finite boundary value at the stated scale before the finite conditions below are imposed. Their radiatively generated effects are included through the determinant. This is a parameter choice, not a claim that gauge symmetry forbids those operators.

The gauge inputs at $\mu=M_F$ are
$$
g_2=0.65,\quad g_Y=0.36,\quad g_A=g_T=0.1,
$$
with a nonzero real abelian kinetic matrix
$$
K=
\begin{pmatrix}
1&0.02&-0.005\\
0.02&1&0.01\\
-0.005&0.01&1
\end{pmatrix}_{Y,A,T}.
\tag{5}
$$
It is positive definite. To construct canonically normalized generators, set
$$
Z=\operatorname{diag}(g_Y^{-1},g_A^{-1},g_T^{-1})
K\operatorname{diag}(g_Y^{-1},g_A^{-1},g_T^{-1}),
\qquad C=Z^{-1/2}.
\tag{6}
$$
A complex scalar with charge vector $q$ then has canonical abelian coupling vector $Cq$. These are explicit nonzero mixing values at one scale, not a claim that kinetic mixing vanishes under running.

## 2. Gauge choice and the complete quadratic determinants

Let $\phi$ be the twelve canonically normalized real scalar coordinates, with each complex field written $(\phi_R+i\phi_I)/\sqrt2$. Their order is
$$
(H^+_R,H^+_I,H^0_R,H^0_I,X_R,X_I,
\chi_R,\chi_I,\eta_{1R},\eta_{1I},\eta_{2R},\eta_{2I}).
$$
The target is
$$
\phi_*=(0,0,v,0,\sqrt2f,0,\sqrt2w,0,\sqrt2u,0,0,-\sqrt2u).
\tag{7}
$$

Write the six real antisymmetric scalar generators, including their canonical gauge couplings, as $T_a$. Define the $12\times6$ matrix
$$
\Gamma_{ia}=(T_a\phi)_i,\qquad
\mathcal V=\Gamma^T\Gamma.
\tag{8}
$$
$\mathcal V$ is the electroweak-plus-new-abelian vector mass-squared matrix. Its rank is five at this background; the photon remains massless.

Use **background-field $R_\xi$** gauge with $\xi=1$: the gauge-fixing scalar background follows the varied background $\phi$, rather than being frozen at $\phi_*$. Scalar–vector kinetic mixing cancels for every background. This distinction matters when differentiating an effective potential. Martin–Patel describe it explicitly and give the general one-loop determinant [1].

The scalar fluctuation matrix is
$$
\mathcal S=V_0''(\phi)+\Gamma\Gamma^T.
\tag{9}
$$
It includes all twelve real scalar fluctuations, including the five gauge-fixing Goldstone modes. The longitudinal vector eigenvalues and ghost eigenvalues are both those of $\mathcal V$. Combining their multiplicities gives
$$
\begin{split}
V_1(\phi)=\frac1{64\pi^2}\bigg\{&
\operatorname{Tr}F_s(\mathcal S)
+3\operatorname{Tr}F_v(\mathcal V)
-\operatorname{Tr}F_s(\mathcal V)\\
&-12\operatorname{Tr}F_s(\mathcal M_d\mathcal M_d^\dagger)
-12\sum_i F_s(y_{u_i}^2\rho)
-12F_s(\lambda_E^2|X|^2)
-4\sum_iF_s(y_{e_i}^2\rho)
\bigg\},
\end{split}
\tag{10}
$$
where
$$
F_s(s)=s^2\left(\log\frac{s}{\mu^2}-\frac32\right),\qquad
F_v(s)=s^2\left(\log\frac{s}{\mu^2}-\frac56\right),
\qquad \mu=M_F.
\tag{11}
$$
The $-F_s(\mathcal V)$ in (10) is **one longitudinal vector minus two ghost degrees of freedom**; it must not be omitted. The transverse-vector constant is $5/6$, while longitudinal, ghost, and scalar terms have $3/2$. Equation (10) is the $\xi=1$ specialization of [1], equations (3.1), (3.69)–(3.70).

At the tree stationary point, the twelve eigenvalues of $\mathcal S$ are the seven physical-direction tree scalar eigenvalues together with the five nonzero eigenvalues of $\mathcal V$. Thus Goldstone, longitudinal and ghost contributions cancel in the potential value there. Their **derivatives do not separately cancel**, so they must remain in (10) when calculating tadpoles and curvature.

This treatment avoids differentiating $F_s''(s)=2\log(s/\mu^2)$ at a massless Landau-gauge Goldstone. It is not a claim that the Goldstone problem is absent in every gauge or prescription; resummed Landau-gauge treatments are discussed in [2]. The massless photon is identically massless along the backgrounds used and contributes zero, rather than a Goldstone infrared singularity.

For constant $H$, an electroweak rotation makes its neutral component $\sqrt\rho$. The full down matrix entering (10) is
$$
\mathcal M_d=
\begin{pmatrix}
\sqrt\rho\,Y_d&0&0\\
0&\lambda_DX&(-\eta_1,-\eta_2)\\
X^*\begin{pmatrix}1&0&0\\0&1&0\end{pmatrix}&0&M_FI_2
\end{pmatrix}.
\tag{12}
$$
All six singular masses are retained. The light $D$, the three ordinary down quarks, both $F$'s, and $E$ are therefore included, rather than subtracting the light branch as in the earlier heavy-threshold calculation. Gluons remain massless because all background scalars are color singlets, and their one-loop determinant contributes zero.

## 3. Renormalization conditions and local stationarity

The loop functions use $\overline{\mathrm{MS}}$ subtraction. We then specify finite conditions using five allowed CP′-even modulus-squared terms:
$$
V_{\rm fin}
=\sum_{a=H,X,\chi,1,2}\delta m_a^2(I_a-I_{a*})
+\delta\lambda_H(\rho-v^2/2)^2,
\tag{13}
$$
where $I_a=(\rho,|X|^2,|\chi|^2,|\eta_1|^2,|\eta_2|^2)$.

Each mass coefficient is fixed by the corresponding nonzero radial coordinate:
$$
\delta m_a^2
=-\frac{1}{\phi_{a*}}\frac{\partial V_1}{\partial\phi_a}\bigg|_*.
\tag{14}
$$
These conditions retain all five target magnitudes. CP′ invariance makes the odd tadpoles zero; gauge invariance supplies the remaining angular stationarity conditions. They are choices of renormalized scalar mass parameters, not predictions of the vevs.

The finite quartic coefficient fixes the **Higgs-radial curvature entry**, after the tadpole conditions, to $125^2\ {\rm GeV}^2$:
$$
\delta\lambda_H
=-\frac{
\partial_h^2V_1-(\partial_hV_1)/v
}{2v^2}\bigg|_*.
\tag{15}
$$
The mixed Higgs–singlet entries are retained. This is not an on-shell condition and does not assert that a measured pole mass has been computed.

The finite coefficients are

| Coefficient | Value |
|---|---:|
| $\delta m_H^2$ | $-5.21815368\times10^3\ {\rm GeV}^2$ |
| $\delta m_X^2$ | $-7.35993530\times10^8\ {\rm GeV}^2$ |
| $\delta m_\chi^2$ | $+1.00875342\times10^8\ {\rm GeV}^2$ |
| $\delta m_{\eta_1}^2$ | $-2.51115968\times10^8\ {\rm GeV}^2$ |
| $\delta m_{\eta_2}^2$ | $-2.51115968\times10^8\ {\rm GeV}^2$ |
| $\delta\lambda_H$ | $-0.07893925949$ |

The two $\eta$ coefficients differ by about $7\times10^{-6}\ {\rm GeV}^2$, due to the unequal first two down Yukawas. The displayed equality is rounding.

$\lambda_H+\delta\lambda_H=0.05015883027>0$. The unadjusted Higgs-radial curvature after the tadpole conditions was $25179.17645\ {\rm GeV}^2$; the $125$ GeV value is therefore visibly an input rather than a new prediction. The sizeable finite Higgs quartic correction reflects the widely separated masses and the displayed common-scale Yukawa inputs. Running, finite wavefunction effects, and a pole-mass refit have not been performed.

The $X$ finite mass adjustment is about $7.36f^2$, while the $\eta$ adjustments are about $0.51u^2$. These are actual parameter adjustments, not an unretuned-vacuum claim.

## 4. Corrected local curvature spectrum

Define
$$
\mathcal H_{\rm curv}
=\left[V_0+V_1+V_{\rm fin}\right]''_{\phi_*}.
\tag{16}
$$
Its five gauge directions are zero modes. The remaining seven roots are:

| Dominant direction | Tree curvature root (GeV) | One-loop curvature root (GeV) |
|---|---:|---:|
| Higgs radial | 125.000 | 125.000, imposed curvature condition |
| $X$ radial | 14142.136 | 14377.096 |
| CP′-odd $\eta$ difference | 31349.253 | 30940.586 |
| CP′-odd $\chi,\eta$ combination | 31732.032 | 31318.417 |
| CP′-even $\eta,\chi,X$ combination | 44319.717 | 41779.300 |
| CP′-even $\eta$ combination | 44334.538 | 41867.086 |
| $\chi$ radial | 141511.343 | 142509.495 |

These roots are positive on the gauge-orbit quotient. The maximum shift of the six singlet roots is below 6%. On the seven-dimensional tree physical subspace, let $R$ contain orthonormal tree eigenvectors and $D_0$ their positive squared masses. The normalized correction
$$
D_0^{-1/2}R^T(\mathcal H_{\rm curv}-\mathcal H_0)R D_0^{-1/2}
$$
has operator norm $0.1190041$. This checks that the adjusted local curvature correction is modest in the six singlet directions; it does not bound unknown two-loop terms.

The full calculation materially changes the earlier heavy-$F$-only answer. For example, the scalar/Goldstone contribution to the $\eta$ tadpole coefficient is about $-1.2134\times10^8\ {\rm GeV}^2$, while the complete down/$D/F$ fermion contribution is about $+3.7475\times10^8\ {\rm GeV}^2$. The exotic $E$ contributes $+2.1297\times10^7\ {\rm GeV}^2$ to the $X$ tadpole coefficient. No such contributions have been silently absorbed into an uncomputed remainder.

The specified vector mass roots at this background are
$$
0,\quad79.950,\quad79.950,\quad91.393,\quad
634.934,\quad63784.753\ {\rm GeV}.
\tag{17}
$$
The last two require a separate experimental analysis. The displayed gauge couplings and mixing matrix are calculation inputs, not a fit to new-vector constraints.

The complete colored singular spectrum contains
$$
m_D=3002.5304\ {\rm GeV},\quad
m_{F_1}=100498.7562\ {\rm GeV},\quad
m_{F_2}=105232.6684\ {\rm GeV},\quad
m_E=10000\ {\rm GeV}.
\tag{18}
$$
The ordinary down masses remain those of the previous tree continuation to its stated precision. These singular masses are parameters of the one-loop potential, not their one-loop pole masses.

### Why this is not a pole spectrum

The effective-potential Hessian depends on gauge fixing, the finite tadpole/curvature prescription, and the normalization of background fields. Physical poles require the full momentum-dependent quadratic effective action, kinetic corrections and scalar–gauge mixing treatment. The background-field $\xi=1$ condition is imposed at the displayed scale and is not assumed to be preserved automatically under running [1].

Positive curvature establishes a **local** stationary branch under these conditions. It does not show that no deeper minimum exists elsewhere or establish all-scale vacuum stability. In particular, no large-field extrapolation of the one-loop potential is used as a proof.

## 5. Portal derivatives and coordination with the matching calculation

At the target, the CP′-even mixed derivatives can be expressed as
$$
c_j^{\rm pot}=\frac{(\mathcal H_{\rm curv})_{hj}}{v}.
$$
For canonical coordinates $(X_R,\chi_R,\eta_{1R},\eta_{2I})$, the result is approximately
$$
(0.00042954,\ 0.00497076,\ -0.00010989,\ 0.00010229)\ {\rm GeV}.
\tag{19}
$$
They are one-loop, gauge- and scheme-dependent **potential derivatives**, not tree Wilson coefficients. Inserting them into a nominal two-loop amplitude changes perturbative order. The tree Higgs portals were set to zero at the displayed boundary; their loop generation is retained in (10).

The parallel matching branch derives a more useful identity that does not require substituting these numbers. For a gaugeless potential $V(\rho,s)$, define $g=V_\rho$ and the Goldstone-pair cubic vector $c_a=V_{aG^+G^-}$. With $H^0=(v+h+iG^0)/\sqrt2$,
$$
v\,c=(\mathcal M_{\rm neutral}^2-gI)e_h.
\tag{20}
$$
It follows directly from $\mathcal M_{hh}^2=g+v^2V_{\rho\rho}$ and $\mathcal M_{ih}^2=vV_{i\rho}$. For $D(P)=(P+\mathcal M_{\rm neutral}^2)^{-1}$,
$$
(Dc)_j=-\frac{P+g}{v}D_{jh},\qquad j\ne h.
\tag{21}
$$
This independently checks the matching branch's general neutral-mixing reduction and its $g=0$ gaugeless portal cancellation. The internal $R_\xi$ Goldstone masses in (9) are gauge-fixing masses; they must not be identified with the gaugeless $g$ in (20).

## 6. The neutral-gauge/up class remains a separate physical target

A neutral gauge link can connect the $Q/u_R$ segment of an up-Yukawa loop to a heavy/down-singlet segment after the down-Higgs vertex. It therefore bypasses the bridge responsible for the earlier neutral-scalar factorization zero.

This is a known kind of Nelson–Barr danger: Schwichtenberg–Tremper–Ziegler discuss a two-loop new-$U(1)$/up-Higgs contribution in Section 4.2 and equation (4.11) of [3]. Their spurion estimate and mass hierarchy are not transferred as a numerical bound for this model.

The parent branch's charge-sensitive invariant gives a precise algebraic diagnostic. With $H_d=\mathcal M_d\mathcal M_d^\dagger$, $U=\operatorname{diag}(H_u,0_{\rm heavy})$, and
$$
Q_R^A=\operatorname{diag}(1,1,1,1,0,0),
$$
the first two moments
$\operatorname{Im}\operatorname{Tr}(UH_d^n\mathcal M_dQ_R^A\mathcal M_d^{-1})$
vanish for $n=0,1$, but the $n=2$ moment is exactly
$$
I_2=f^2u^2(H_u)_{12}
\left(\frac{m_2}{m_1}-\frac{m_1}{m_2}\right).
\tag{22}
$$
The sign has been checked independently for $\eta_2=-iu$. For the left charge
$Q_L^A=\operatorname{diag}(1,1,1,2,0,0)$, replacing the charge factor by
$$
Q_L^A-\mathcal M_dQ_R^A\mathcal M_d^{-1}
$$
gives $-I_2$, not zero. This is the charge-mismatch structure entering Goldstone Yukawas. The gauge Ward relation alone therefore does not prove that the candidate is absent.

The parent also derives an all-momentum resolvent formula. In the five-state active block, for $Q_R=\operatorname{diag}(q,q,d,t,t)$,
$$
\operatorname{Im}\operatorname{Tr}
\left[U(z+H_d)^{-1}\mathcal M_dQ_R\mathcal M_d^{-1}\right]
=
\frac{I_2z[(d-t)(z+f^2)+(d-q)M_F^2]}
{\det(z+H_d)}.
\tag{23}
$$
We independently checked (23) at four exact rational mass/momentum/charge points, including $A,T,A-T$. The generic identity is supplied by the parent's exact algebra; finite samples are not substituted for that proof. Canceling the $I_2$ moment with $A-T$ does not cancel the full resolvent.

Equations (22)–(23) establish an allowed nonzero CP-odd algebraic structure, **not** a gauge-complete two-loop coefficient. Transverse, longitudinal, Goldstone, counterterm and topological matching still have to be combined. The exotic $E$ has no up/down charged-current Yukawa coupling and supplies no immediate flavor identity canceling this structure. No total-angle conclusion follows from the invariant alone.

## 7. Verification and remaining obligations

The code uses 55-digit arithmetic and two independent derivative methods:

- Central potential differences at steps $0.2,0.1,0.05\ {\rm GeV}$, with Richardson improvement.
- Analytic spectral Fréchet derivatives of $\operatorname{Tr}F(A)$. Every squared-mass matrix is exactly quadratic on the active neutral-coordinate slice, so its matrix derivatives have no finite-step truncation. Repeated eigenvalues use the continuous divided-difference limit.

For reference,
$$
\partial_i\partial_j\operatorname{Tr}F(A)
=\operatorname{Tr}[F'(A)A_{ij}]
+\sum_{ab}F'[\lambda_a,\lambda_b]
(U^\dagger A_iU)_{ab}(U^\dagger A_jU)_{ba}.
\tag{24}
$$
The two methods agree in Hessian norm to $4.04\times10^{-17}M_F^2$. The final gauge-zero residual is $8.26\times10^{-51}$ in the dimensionless $M_F$ units used by the verifier. Independent gauge rotations preserve every fluctuation spectrum to about $10^{-55}M_F^2$, CP′ covariance of the potential is checked, and the internal Goldstone/vector mass pairing is verified before differentiation.

All contributions in (10) are included; the remaining gaps concern different tasks: physical pole masses, running and refitting, global stability, new-vector/flavor/EDM constraints, the $E$ decay/abundance problem, CP domain walls, realistic neutrinos, and complete mixed higher-loop strong-angle matching. The calculation does not bound quality-operator loop insertions or assert a solved Physics Commons landmark.

Run **python compute_spectrum.py** and **python verify_charge_audit.py**. Results are in spectrum_results.json and charge_audit_results.json. Primary-source retrieval metadata is in sources.json; cached papers are not publication artifacts.

## Primary sources

1. S. P. Martin, H. H. Patel, *Two-loop effective potential for generalized gauge fixing*, Phys. Rev. D 98 (2018) 076008, especially the gauge definitions in Section II and equations (3.1), (3.69)–(3.70). https://arxiv.org/abs/1808.07615v1 .
2. S. P. Martin, *Taming the Goldstone contributions to the effective potential*, Phys. Rev. D 90 (2014) 016013. https://arxiv.org/abs/1406.2355v2 . The present calculation uses finite background-$R_\xi$ Goldstone eigenvalues rather than claiming to perform that paper's Landau resummation.
3. J. Schwichtenberg, P. Tremper, R. Ziegler, *A grand-unified Nelson–Barr model*, Eur. Phys. J. C 78 (2018) 910, Section 4.2 and equation (4.11). https://link.springer.com/article/10.1140/epjc/s10052-018-6388-6 . Prior discussion of the mixed new-gauge/up-Higgs two-loop class.
