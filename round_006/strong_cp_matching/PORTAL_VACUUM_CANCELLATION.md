# Higgs-potential completion of the portal/up mass sector

**Result:** the nonzero common-positive-Higgs-mass remainder from round005 cancels at a stationary Higgs vacuum when its radial/charged mass splitting and the required charged-Goldstone cubic graphs are included. The cancellation is exact at the integrand level for the stated gaugeless, nontraced-up, leading-light-Yukawa mass sector. A neutral-scalar resolvent identity extends it to arbitrary tree scalar mixing and masses. It is not a cancellation theorem for every contribution to the physical QCD angle.

Research, derivation and code: ChatGPT. Project direction: Willy Nilsson. 11 December 2026.

## 1. Scope and conventions

Use the down-singlet vectorlike mass basis before electroweak breaking, with a real positive heavy mass $M$. A heavy-state sum can be taken after the calculation. The open fermion chain has exactly the vertices

$$
Q_L\xrightarrow{Y_u}u_R\xrightarrow{Y_u^\dagger}Q_L
\xrightarrow{Y_B}B_R\xrightarrow{M}B_L
\xrightarrow{F_j}d_R.
$$

The scalar Yukawa endpoint $F_j$ is an original new-scalar field, not the Higgs radial field. The flavor structure is $H_uY_BMF_j$, with $H_u=Y_uY_u^\dagger$; the up Yukawas are not in a separate flavor trace.

Light fermions are massless inside propagators. The Higgs vev can occur at the displayed $Y_u^\dagger$ or $Y_B$ vertex, but **additional** light-fermion mass insertions are excluded: they add Yukawa spurions and define a different order. Heavy singlet mixing and neutral-scalar quadratic mixing are retained exactly. The gauge couplings are set to zero for this calculation. No gauge-fixing Goldstone mass is inserted.

Write

$$
H=\begin{pmatrix}G^+\$v+h+iG^0)/\sqrt2\end{pmatrix},\qquad
\rho=H^\dagger H,
$$

and take canonically normalized real neutral fields $\phi_A=(h,s_1,\ldots,s_n)$. The tree scalar potential is any real function $V(\rho,s)$ with the stated stationary background. A tadpole-free parametrization is used; retaining the equivalent one-point contributions and full heavy/light mass blocks gives the same answer.

For the explicit one-portal example,

$$
V=m^2\rho+\lambda\rho^2+\gamma s\rho+V_s(s),
$$

the charged-Goldstone and radial mass squares are

$$
g=m^2+\lambda v^2,\qquad r=m^2+3\lambda v^2.
$$

The potential contains $\gamma vsh$, $\gamma sG^-G^+$, and $2\lambda v hG^-G^+$. These normalizations are essential. In particular, the physical tree vacuum has $g=0$, while $r=2\lambda v^2$ need not vanish.

## 2. A scalar-potential identity that includes arbitrary mixing

Let $\mathbb M^2$ be the neutral Hessian in the $(h,s)$ basis. Define the charged-Goldstone cubic vector and the radial unit vector by

$$
c_A=\left.\frac{\partial^3 V}
{\partial\phi_A\partial G^+\partial G^-}\right|_0,
\qquad e_h=(1,0,\ldots,0)^T,
\qquad g=V_\rho|_0.
$$

Differentiating $V(\rho,s)$ gives

$$
\mathbb M^2_{hh}=g+v^2V_{\rho\rho},\qquad
\mathbb M^2_{jh}=vV_{j\rho},
$$

$$
c_h=vV_{\rho\rho},\qquad c_j=V_{j\rho}.
$$

Consequently,

$$
\boxed{v c=(\mathbb M^2-gI)e_h.}
\tag{1}
$$

The Higgs one-point condition is $t_h=vg$. At a stationary vacuum with $v\ne0$, it sets $g=0$.

For Euclidean $P=p^2$, define the full tree neutral propagator

$$
D(P)=(PI+\mathbb M^2)^{-1}.
$$

Equation (1) implies

$$
D(P)c=\frac{e_h-(P+g)D(P)e_h}{v}.
$$

In particular, at every new-scalar endpoint $j\ne h$,

$$
\boxed{(Dc)_j=-\frac{P+g}{v}D_{jh}.}
\tag{2}
$$

This is an exact matrix identity. It makes no expansion in scalar mass ratios or mixing angles. In a one-portal expansion,

$$
D_{sh}=-\frac{v\gamma}{(P+r)(P+m_s^2)}+O(\gamma^3),
$$

which fixes the relative signs when (2) is compared with separate mass-mixing and cubic diagrams.

Equation (1) is a tree potential identity in this calculation. Substituting selected derivatives of a one-loop effective potential into tree propagators and vertices would not supply a consistent higher-loop amplitude: the accompanying momentum-dependent self-energies and vertices must also be included. Likewise, a gauge-fixing mass $\xi m_W^2$ is not the $g=V_\rho$ appearing in (1).

## 3. The complete nonfactorized graph set at this order

Set $\epsilon_{12}=+1$ and take the external left quark to be the down component. The first up vertex always contains a charged field $G^-$. If the intermediate doublet component is up, the conjugate up vertex is neutral and the down-Higgs vertex is charged. If it is down, these assignments are interchanged. There is therefore at most one Higgs vev among the original Yukawa vertices; a vev at the first up vertex vanishes by the antisymmetric doublet contraction.

After all quadratic scalar masses and mixings are included in propagators, a connected graph with these four fermionic vertices, $n_v$ original Yukawa vevs, and scalar interaction vertices of valence $n_a\ge3$ has

$$
L=2-\frac{n_v}{2}+\frac12\sum_a(n_a-2).
\tag{3}
$$

Since $n_v\le1$, two loops allow only:

| Original Yukawa vevs | Scalar interaction vertices | Nonfactorized result |
|---:|---|---|
| 0 | None; neutral quadratic mixing retained | A: charged line between the first up and down-Higgs vertices; neutral propagator from the conjugate up vertex to $F_j$ |
| 1 | Exactly one cubic | B: vev at $Y_B$, or C: vev at $Y_u^\dagger$; the cubic joins the two charged lines to the neutral propagator ending at $F_j$ |

The alternate pairing with no scalar cubic is an ordinary left-doublet wavefunction correction multiplying the scalar correction. Alternate cubic pairings contain a one-point subgraph on the singlet side. They must be canceled in a tadpole-free scheme or retained with the corresponding full-block mass and determinant terms. Their up dependence is a common left factor. They are not omitted merely because the connecting fermion can be heavy.

A neutral $G^0$ cannot replace the genuine charged pair: the first up vertex fixes a charged field, and $V(\rho,s)$ gives no $G^0$-singlet quadratic mixing at this background. A quartic vertex with two vevs has already become a quadratic mass insertion. A quartic with one vev has become the cubic just counted. An additional valence-four interaction or two cubic interactions would require two original Yukawa vevs to remain at two loops, which the doublet contractions forbid, apart from one-point/reducible terms already described.

This enumeration establishes completeness for the stated **open-chain scalar-potential sector**. It does not enumerate extra scalar-Yukawa endpoints, closed-up loops proportional to $\operatorname{Tr}H_u$, gauge graphs or additional light-fermion vev insertions.

## 4. Integrand cancellation

Use $K=k^2$, $P=p^2$, $Q=(p-k)^2$, and $C=k\cdot p$. Suppress the common heavy propagator $1/(P+M^2)$, its mass numerator and the flavor factors. Define the inner integrals in $d=4-2\varepsilon$:

$$
J_A(g)=\int_k\frac{K-C}{K(K+g)Q},\qquad
J_B(g)=\int_k\frac{C}{K(K+g)(Q+g)},
$$

$$
J_C(g)=\int_k\frac1{K(K+g)(Q+g)},\qquad
T(g)=\int_k\frac1{K(K+g)}.
$$

Set $X_j(P)=D_{jh}(P)/v$ and $Z_j(P)=(D(P)c)_j$. With the Yukawa convention of round004, the weighted vertex sum is

$$
W_j=X_jJ_A+Z_j\left(\frac{J_B}{P}-J_C\right).
\tag{4}
$$

The one-loop scalar correction has the common neutral kernel $-X_j$. The mixed logarithmic-determinant subtraction therefore corresponds to $-X_jT$ in the weighted sum. Combining it with (4) and using (2) gives

$$
\mathcal R_j=X_j\left[J_A-(P+g)
\left(\frac{J_B}{P}-J_C\right)-T\right].
\tag{5}
$$

At the stationary vacuum $g=0$, the massless identity is elementary:

$$
J_A(0)-J_B(0)+PJ_C(0)-T(0)=0,
\tag{6}
$$

because its common-denominator numerator is

$$
(K-C)-C+P-Q=K-2C+P-Q=0.
$$

It follows that

$$
\boxed{\mathcal R_j=0\quad\text{for every heavy state and new-scalar endpoint.}}
\tag{7}
$$

This cancellation precedes loop integration and is valid in arbitrary dimension. It does not drop an evanescent factor, identify a scaleless integral with zero, or assume a hierarchy among heavy masses.

In the relative-sign convention of round004, the one-loop correction is

$$
\delta Y_s=-\sum_jY_BMF_j\int_p\frac{X_j(P)}{P+M^2},
$$

and (4),(6) give $\delta Y_{us}=T(0)H_u\delta Y_s$. The mixed term in $\log\det Y_d$ cancels this product. Canonical field normalizations and the left-wavefunction placement supply the corresponding factorizable terms; positive Hermitian normalizations have no independent determinant phase.

The up-vertex counterterm removes the UV part of the same $T$ in both the one- and two-loop expressions. The remaining infrared part is the identical effective-theory up vertex with the matched scalar correction inserted. It cancels in the logarithmic determinant or full-minus-EFT matching. The full $d$-dimensional neutral kernel $X_j(P;d)$ must be retained consistently in every product, including its evanescent terms.

## 5. Explicit five-graph check and relation to round005

To first order in one portal $\gamma$, the old three graphs and product become

$$
R_3(g,r)=-\frac{J_A(g)}{P+r}+\frac{J_B(g)}P-J_C(g)
+\frac{T(g)}{P+r}.
$$

There are two additional diagrams: replace the portal's charged pair in B or C by the $\gamma vsh$ mixing, a radial propagator, and the cubic $2\lambda vhG^-G^+$. Euclidean scalar Wick expansion supplies the relative minus sign. Together they contribute

$$
R_{\rm cubic}=-\frac{2\lambda v^2}{P+r}
\left(\frac{J_B(g)}P-J_C(g)\right).
$$

Since $2\lambda v^2=r-g$,

$$
\boxed{R_3+R_{\rm cubic}=
\frac{P+g}{P+r}R_{\rm common}(g,g).}
\tag{8}
$$

At $g=0$, the right-hand side vanishes by the round004 massless integrand identity. The apparent mass-dependent remainder obtained by retaining only the original three graphs is canceled by the missing cubic pair.

The hard expansion to first order in the electroweak potential parameters makes the EOM relation especially explicit. In units of $B_{11}(P)/P^2$, the charged and radial mass insertions have coefficients

$$
a_g=-1+\varepsilon+2\varepsilon^2,\qquad a_r=1-\varepsilon.
$$

The common-mass sum is $a_g+a_r=2\varepsilon^2$, which produced the finite round005 coefficient after the outer infrared pole. The physical background mass insertions and cubic pair instead give

$$
\begin{split}
&(m^2+\lambda v^2)a_g+(m^2+3\lambda v^2)a_r
-2\lambda v^2(1-\varepsilon)\\
&\hspace{25mm}=2\varepsilon^2(m^2+\lambda v^2).
\end{split}
\tag{9}
$$

Thus the corresponding hard potential part is proportional to the Higgs stationarity equation $m^2+\lambda v^2$, and it vanishes on the physical tree vev. In the zero-momentum Green-function basis, its nonderivative completion has the form $[m^2+2\lambda H^\dagger H]\bar QHd$ with the same flavor tensor, rather than a standalone physical-Higgs-mass correction.

Equation (9) does **not** by itself determine the external-momentum coefficient of $\bar Q(D^2H)d$, its fermionic EOM partners, or a full Warsaw-basis Wilson coefficient. The exact constant-background cancellation (7) is sufficient for the mass-sector conclusion at this Yukawa order; a stronger claim that the entire momentum-dependent operator is redundant has not been established. The need to distinguish these assertions follows the usual EOM treatment of dimension-six matching [1].

## 6. What this establishes, and what it leaves open

The common-positive-mass result of round005 is mathematically unchanged. Its promotion to a physical Higgs mass was previously blocked by the missing potential completion. That specific obstruction is now resolved: the stated gaugeless potential-completed nontraced-up mass sector cancels, including arbitrary tree neutral-scalar mixing.

The result applies to the low-scale messenger branch after its heavy states are put in the unbroken-electroweak mass basis. It does not require the scalar Hessian to be approximated by a single mass, or an expansion in the messenger/CP-scalar vev ratio. It is still an expansion in the explicitly specified light Yukawa and internal-fermion-vev order.

Physical $\bar\theta$ also involves direct topological matching. A separate light-flavor-degree argument excludes an independent **analytic hard pure-gluon coefficient at exactly this open flavor monomial**, as explained in `DIRECT_THETA_SCOPE.md`. That is not inferred from (7), and it does not exclude other direct matching terms. Known Nelson–Barr EFT and direct-theta calculations show why the distinction is essential [2,3].

New-vector graphs, electroweak gauge graphs, additional fermion Higgs-vev insertions, extra down-Yukawa pairs, additional scalar-Yukawa endpoints, and higher-loop thresholds remain. In particular, the new-U(1)/up contribution discussed in prior work [4] is outside this scalar identity. This note does not supply a total-angle bound or a full landmark solution.

## Sources and reproduction

Run `python verify_portal_vacuum.py`. The verifier checks the potential derivatives, a general mixed neutral resolvent, the full five-graph algebra, the hard-mass coefficients, doublet assignments and loop counting, and the separate closed-flavor-path condition. It writes `portal_vacuum_results.json`. The proofs above specify the assumptions; this is not formal proof-assistant verification or external peer review.

[1] E. E. Jenkins, A. V. Manohar and M. Trott, *Renormalization Group Evolution of the Standard Model Dimension Six Operators I*, JHEP 10 (2013) 087, sections 2–4, https://arxiv.org/html/1308.2627v4 .

[2] G. H. S. Alves and C. C. Nishi, *Effective description of Nelson–Barr models and the theta parameter*, JHEP 09 (2025) 162, sections VI.4–VI.5 and appendix B, https://arxiv.org/html/2506.03257v2 .

[3] T. Banno, J. Hisano, T. Kitahara and N. Osamura, *Closer look at the matching condition for radiative QCD theta parameter*, JHEP 02 (2024) 195, https://arxiv.org/html/2311.07817v2 .

[4] J. Schwichtenberg, P. Tremper and R. Ziegler, *A grand-unified Nelson–Barr model*, Eur. Phys. J. C 78 (2018) 910, section 4.2, https://doi.org/10.1140/epjc/s10052-018-6388-6 .

Related prior cancellation: M. Luo and Y. Xiao, *Two-loop Renormalization Group Equations in the Standard Model*, Phys. Rev. Lett. 90 (2003) 011601, Fig. 1 and discussion after Eqs. (6)–(7), https://arxiv.org/abs/hep-ph/0207271 . Their absence of the mixed quartic/opposite-Yukawa term in the SM beta function is relevant prior context; it is not the derivation of the mixed-heavy-spectrum identity above. No literature-priority claim is made.
