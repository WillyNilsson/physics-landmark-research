# A mass-preserving weak-coupling deformation

**Result:** there is an exact one-parameter deformation of the specified zero-tree-portal model that preserves its full colored mass matrices and tree physical scalar spectrum while reducing the couplings of new scalar and vector fluctuations. It is a useful candidate parameter direction, not a bound on the total strong angle. Pure Standard Model boson graphs with the fixed heavy-quark mixing survive, and higher-dimensional quality operators become larger.

This addendum proves the tree relation and checks two vector quadratic forms. For the original nonzero-mixing boundary it does not rerun or claim a complete loop spectrum at the deformed point. Section 6 supplies a stronger exact one-loop continuation for a separately specified zero-hypercharge-mixing boundary, using one complete alternate baseline. The main one-loop curvature result in ONE_LOOP_SPECTRUM.md applies to the original point, denoted $\delta=1$ here.

## 1. Exact tree construction

Let $s$ denote all eight canonical real components of $X,\chi,\eta_1,\eta_2$. Keep their kinetic terms canonical. For a positive number $\delta$, define

$$
V_\delta(H,s)=V_H(H)+\delta^{-2}V_s(\delta s),
\tag{1}
$$

where $V_s$ is the singlet part of the specified potential. In its original parameterization this is

$$
(f,w,u)\longmapsto(f,w,u)/\delta,\qquad
\lambda_a\longmapsto\delta^2\lambda_a,\qquad
c=u^2/w\longmapsto c/\delta.
\tag{2}
$$

Only the **singlet** quartics are rescaled. The Higgs vev, Higgs quartic, messenger mass $M_F$, and Standard Model Yukawas stay fixed. All tree Higgs portals remain zero, as specified in the original boundary point. This zero-portal condition is part of the exact tree statement; general nonzero Higgs portals would require a separately stated deformation and would change its mixed tree Hessian.

At the target $s_{*,\delta}=s_*/\delta$,

$$
\left.\partial_{i_1}\cdots\partial_{i_n}V_\delta\right|_{s_{*,\delta}}
=\delta^{n-2}
\left.\partial_{i_1}\cdots\partial_{i_n}V_s\right|_{s_*}.
\tag{3}
$$

The singlet gradient therefore remains zero and the complete singlet Hessian is unchanged. Every singlet cubic is multiplied by $\delta$, and every singlet quartic by $\delta^2$. The gauge-orbit directions have the same normalized directions, so the seven physical-direction tree scalar eigenvalues, including the unchanged Higgs, are identical. This is a family of physically different canonical theories, not merely a field-coordinate change.

Scale each singlet–fermion Yukawa by $\delta$: the two aligned $\eta$ Yukawas, both $X^*\bar F_Ld_R$ Yukawas, $\lambda_D$, and $\lambda_E$. Their products with the enlarged singlet vevs are exactly fixed. Hence

$$
\mathcal M_{d,\delta}(H,s_*/\delta)=\mathcal M_{d,1}(H,s_*),
\qquad m_{E,\delta}=m_{E,1}.
\tag{4}
$$

This equality holds entry by entry in the complete six-state down matrix, for every constant Higgs background. It preserves all singular masses and both left and right mixing matrices. The up matrix is unchanged too. In particular, the weak phase and the CP-odd charge invariants are not removed.

The physical mixing parameter is now

$$
\epsilon_{\rm mix}=\frac{y_F f_\delta}{M_F}=0.1.
\tag{5}
$$

It must **not** be identified with the enlarged bare vev ratio $f_\delta/M_F$.

## 2. Gauge sector and kinetic mixing

Take

$$
g_A,g_T\longmapsto\delta(g_A,g_T),\qquad
K_{YA},K_{YT}\longmapsto\delta(K_{YA},K_{YT}),
\tag{6}
$$

leaving $g_Y,g_2,K_{AT}$ and the diagonal kinetic entries fixed. In the original gauge-field basis, the singlet contribution to the vector mass matrix is exactly unchanged: each coupling–vev product $g_i s_*$ is fixed. The Higgs has zero new charge and its electroweak contribution is also unchanged. Thus the unnormalized vector mass matrix is fixed, while its kinetic form is

$$
\mathcal K_\delta=
\begin{pmatrix}
I_{SU(2)}&0&0\\
0&1&\delta k^T\\
0&\delta k&K_{AT}
\end{pmatrix}.
\tag{7}
$$

If the hypercharge/new mixing vector $k$ were zero, every vector mass would be exactly fixed as well. For the nonzero values used here, the generalized eigenvalue problem is even in $\delta$: reversing the two new gauge fields changes $\delta$ to $-\delta$ without changing the mass form. With no accidental electroweak/new-vector degeneracy, the mass shifts about $\delta=0$ begin at $\delta^2$. Their small difference between $\delta=1$ and $0.1$ is computed directly below.

After canonical normalization and mass diagonalization, a new vector's coupling to a Standard Model current is $O(\delta)$. This includes its induced hypercharge coupling. Its coupling to a singlet fluctuation or a heavy-quark current is also $O(\delta)$. Longitudinal/Goldstone couplings obey the same counting: the fermion mass mismatch is fixed but the breaking vev grows as $1/\delta$.

The point $\delta=0.1$ has

| Parameter | Value |
|---|---:|
| $f_\delta$ | $100000$ GeV |
| $w_\delta$ | $1000000$ GeV |
| $u_\delta$ | $221672.6904$ GeV |
| All six singlet quartics | $0.005$ |
| Aligned $\eta$ and $X^*\bar F_Ld_R$ Yukawas | $0.1$ |
| $\lambda_D$ | $0.00392487266$ |
| $\lambda_E$ | $0.1$ |
| $g_A=g_T$ | $0.01$ |
| $(K_{YA},K_{YT},K_{AT})$ | $(0.002,-0.0005,0.01)$ |

The two new tree vector masses change from $(634.933821,63784.753444)$ GeV to $(634.876532,63776.994740)$ GeV. The complete colored masses and the seven tree physical scalar masses remain exactly those of the original point. No experimental exclusion analysis is inferred from this deformation.

## 3. What is suppressed, and what is not

Expand about the enlarged background while keeping all fluctuation fields canonical. A singlet fluctuation couples to fermions with strength $O(\delta)$. Its pure singlet cubic is $O(\delta)$, its quartic is $O(\delta^2)$, and a new vector's current coupling is $O(\delta)$. With the nonzero propagating masses fixed, a new-boson exchange therefore contributes at least $O(\delta^2)$. Tadpole-induced mass shifts carry the same counting: the tadpole is $O(\delta)$, the inverse curvature is fixed, and the final Yukawa insertion is another $O(\delta)$.

The finite singlet tadpole mass adjustments also scale as $O(\delta^2)$: a loop derivative contributes $\delta$, and division by the target coordinate contributes another $\delta$. The singlet curvature corrections are $O(\delta^2)$. Mixed Higgs–singlet curvature entries are generally $O(\delta)$. Small changes in vector masses from (7) modify the coefficients of these statements, not their powers. This gives a controlled perturbative direction for the local scalar hierarchy, but this addendum does not assign numerical loop curvatures at $\delta=0.1$.

Several effects survive the deformation:

- The complete colored mass matrix, charged-current mixing, and Standard Model Higgs Yukawa couplings in the mass basis are fixed. Graphs containing only Standard Model bosons and those fermions are therefore $O(\delta^0)$. A remaining strong-angle contribution from such a graph would not be reduced by taking $\delta$ small.
- A generated Higgs–singlet quartic is typically $O(\delta^2)$, because its fermion graph has two singlet Yukawa insertions. Its contribution to the Higgs mass at $s_*\sim1/\delta$ is nevertheless $O(\delta^0)$. The mixed cubic after one singlet vev insertion is $O(\delta)$. Suppressing the new scalar interactions does not remove every Higgs mass threshold.
- The CP-odd invariants constructed from the fixed colored matrices and charge generators remain finite. The pure $\delta\to0$ counting is a decoupling of fluctuations; it is not restoration of CP in the chosen vacuum.

Consequently, a schematic relation $\bar\theta_{\rm new\ bosons}=O(\delta^2)$ is a power-counting statement for a specified diagram class, not a numerical coefficient bound and not an assertion that $\bar\theta_{\rm total}=O(\delta^2)$. The independent matching branch treats the surviving Standard Model boson sector separately.

## 4. Technical stability of the small couplings

At fixed loop order, the powers in (2) and (6) are compatible with perturbative renormalization. A singlet Yukawa can run through ordinary QCD or electroweak interactions, but its correction remains proportional to at least one singlet Yukawa: its $\delta$ power is retained. Pure singlet quartic corrections from scalar, gauge, or fermion graphs start at $\delta^4$, whereas mixed Higgs–singlet quartics can be generated at $\delta^2$. These observations follow by counting external-field vertices; they are not a claim that the numerical ratios of all couplings remain fixed under running.

Hypercharge/new kinetic mixing cannot be consistently ignored. The explicit general abelian renormalization equations of Luo–Xiao contain an additive mixing anomalous dimension proportional to $g_p g_q$ times charge traces [1, equations (22)–(23)]. Thus $K_{Yi}=O(\delta)$ is stable in power counting when $g_i=O(\delta)$; its coefficient runs and need not vanish. $K_{AT}=O(1)$ is a permitted positive kinetic boundary value. None of these statements establishes a UV fixed point or the all-scale stability of the scalar potential.

The exact algebraic mass relations are one-scale boundary conditions. Running/refitting, the aligned flavor relations, finite mass adjustments, and the Higgs hierarchy remain separate questions. The singular background limit $s_*\to\infty$ should not be mistaken for an ordinary finite-field proof of enhanced CP symmetry.

## 5. The quality cost is calculable

For fixed independent higher-dimensional Wilson coefficients, an operator containing $n$ singlet fields grows as $\delta^{-n}$ at the enlarged background. In particular, the allowed operator

$$
\frac{X\eta_a^*}{\Lambda}\bar F_LD_R
\tag{8}
$$

grows as $\delta^{-2}$ while every renormalizable inverse mass remains fixed. This is the leading tree quality cost. The adjacent strong_cp_deformation verifier recomputes the all-degree coefficient-box certificate, with the original exact rational outward bounds, rather than multiplying a finite-order approximation.

| $\delta$ | Certified total derivative-free tree quality bound |
|---:|---:|
| 1 | $1.12521829264\times10^{-13}$ |
| 0.3 | $1.25024230939\times10^{-12}$ |
| 0.1 | $1.12521830488\times10^{-11}$ |
| 0.05 | $4.50087249406\times10^{-11}$ |
| 0.03 | $1.25024231045\times10^{-10}$ |

At $\delta=0.03$, an explicit permitted pair of $F_L\to D_R$ coefficients produces a determinant phase of $1.15924453665\times10^{-10}$. Thus the original coefficient box cannot be uniformly safe there; this is stronger than merely failing a sufficient upper-bound test. At $\delta=0.1$, the quality certificate remains below $10^{-10}$, but radiative corrections have not been added to it.

The audit compared the deformation code against the round005 source, verified its source hash, and found identical values for all 30 shared output fields at $\delta=1$. It independently reproduced the $\delta=0.1$ bound and the $\delta=0.03$ counterexample. Only singlet monomial weights change; Higgs weights and the full inverse mass matrix remain fixed. The exotic $E$ inverse mass remains $1/f$, because $\lambda_E X$ is fixed.

The quality certificate keeps the scalar magnitudes fixed and assumes its stated monomial basis and unit Wilson-coefficient box. Higher-dimensional scalar-potential terms, vacuum shifts, derivative operators and radiative quality insertions are not covered. They can have different negative powers of $\delta$, so unlimited weak-coupling dilation is not justified.

## 6. Exact one-loop continuation at a separate zero-mixing boundary

There is an exact stronger result if the renormalized boundary is instead

$$
K_{YA}=K_{YT}=0,\qquad K_{AT}=0.01,\qquad\mu=M_F.
\tag{9}
$$

This is a permitted finite choice at one scale, not a symmetry argument or a statement that mixing remains zero under RG evolution. Keep all other original inputs and the same background-field $\xi=1$, subtraction, tadpole, and Higgs-curvature conditions.

The canonical abelian coupling matrix is then block diagonal:

$$
C_\delta=\operatorname{diag}(g_Y,\delta C_{\rm new,1}).
\tag{10}
$$

For every constant background, not just at the stationary point,

$$
\Gamma_\delta(H,s)=\Gamma_1(H,\delta s),\qquad
V_{0,\delta}''(H,s)=
\operatorname{diag}\big[V_H''(H),V_s''(\delta s)\big].
\tag{11}
$$

Here both sides have the same canonical fluctuation indices. The Higgs carries no new charges and the new scalars carry no electroweak charges, which is essential for the first equality. Equations (4), (10) and (11) make **every** scalar, fermion, vector, longitudinal and ghost squared-mass matrix of the full one-loop determinant identical at $(H,s)$ and $(H,\delta s)$. Therefore

$$
\boxed{V_{1,\delta}(H,s)=V_{1,1}(H,\delta s)}
\tag{12}
$$

at the common renormalization scale. This is an equality of the complete specified one-loop potential, including light $D$, exotic $E$, charged leptons and internal Goldstones, rather than a heavy-fermion approximation. The determinant uses tree fluctuation masses; the finite one-loop counterterms are added at their stated order and are not resummed back into those propagators. Replacing the tree masses by corrected masses would be a different higher-order prescription.

Let $D_\delta=\operatorname{diag}(I_4,\delta I_8)$. From (12), the loop gradient and Hessian at the corresponding target scale as $D_\delta$ and $D_\delta(\cdot)D_\delta$. In the five tadpole conditions, the Higgs mass counterterm is unchanged and each singlet mass counterterm is multiplied by $\delta^2$. The finite Higgs quartic condition is unchanged. The tree Hessian $\mathcal H_0$ is the same at each target and has no Higgs–singlet block. Consequently the **renormalized, truncated one-loop curvature** obeys

$$
\boxed{
\mathcal H_{\rm curv}(\delta)
=D_\delta\mathcal H_{\rm curv}(1)D_\delta
 +(1-\delta^2)\operatorname{diag}(0_H,\mathcal H_{0,s}) .}
\tag{13}
$$

### Conditional positivity theorem

If the $\delta=1$ curvature is positive on the gauge-orbit quotient, equation (13) is positive there for every $0<\delta\le1$. The first term is a positive congruence, and the second is positive semidefinite because the singlet tree potential is a sum of squares. Both terms preserve the same gauge kernel: $D_\delta$ rescales each complete Higgs or singlet gauge-orbit subspace without changing it.

There is a quantitative version. If

$$
\left\|\mathcal H_0^{-1/2}
(\mathcal H_{\rm curv}(1)-\mathcal H_0)
\mathcal H_0^{-1/2}\right\|_{\rm physical}\le r<1,
\tag{14}
$$

then

$$
\mathcal H_{\rm curv}(\delta)
\succeq (1-r)\mathcal H_{0,H}
 +(1-r\delta^2)\mathcal H_{0,s}.
\tag{15}
$$

This follows by applying the congruence in (13) to
$\mathcal H_{\rm curv}(1)\succeq(1-r)\mathcal H_0$.
The inverses in (14) are only on the seven-dimensional positive tree subspace.

### One complete alternate baseline

The separately evaluated zero-mixing baseline gives the seven curvature roots

$$
(125.000000,14377.093187,30940.589527,31318.419951,
41779.302617,41867.088552,142509.424217)\ {\rm GeV},
\tag{16}
$$

with

$$
r=0.1190040331422345,\qquad 1-r=0.8809959668577655.
\tag{17}
$$

The independent potential-difference and analytic spectral Hessians differ by $4.05\times10^{-17}M_F^2$, and the gauge-zero residual is $1.46\times10^{-52}$ in the verifier's dimensionless units. The baseline uses all seven loop sectors, exactly as the main calculation. Its positive margin is substantial; it is a high-precision numerical verification of the premise of the exact theorem, not an interval-arithmetic theorem about transcendental evaluations.

The complete off-shell mass-matrix identity was also checked at two generic complex backgrounds and $\delta=2/7$, including charged Higgs components, to about $10^{-55}$. The finite-condition congruence was checked to $4.14\times10^{-56}$. These numerical checks audit the implementation; the all-$\delta$ conclusion follows from equations (10)–(15), not from sampling a range of $\delta$.

Thus the local one-loop curvature obstruction is removed along the whole interval for this precise alternate boundary. The theorem does not prove physical pole positivity, global or RG stability, higher-loop control, or a strong-angle bound. It also does not extend exactly to the nonzero $K_{Yi}$ point of Sections 1–5, and it does not include higher-dimensional scalar-potential shifts.

## Verification and novelty boundary

Run **python verify_homothety.py**. It verifies the complete singlet polynomial relation, every cubic/quartic coefficient, the entire eight-coordinate Hessian, the complete six-state colored mass matrix, and the exotic mass algebraically. It also evaluates the original and deformed tree vector quadratic forms and confirms unchanged physical tree scalar roots. Results are in homothety_results.json.

Run **python verify_zero_mixing_continuation.py** for the separate one-loop continuation. It computes exactly one complete zero-mixing baseline with two derivative methods, checks the off-shell matrix identity, and checks the scaling of all finite conditions. Its results are in zero_mixing_continuation_results.json.

The exact polynomial deformation is elementary scaling applied to this explicit model. Its contribution here is a tested parameter direction with a quantified quality cost and explicit surviving radiative sectors, not a claim of a new general Nelson–Barr mechanism or a completed strong-CP solution.

## Primary source

1. M. Luo, Y. Xiao, *Renormalization Group Equations in Gauge Theories with Multiple U(1) Groups*, Phys. Lett. B 555 (2003) 279–286, especially equations (22)–(23). https://arxiv.org/abs/hep-ph/0212152v2 . The remaining scaling identities are derived directly above and checked in the accompanying code.
