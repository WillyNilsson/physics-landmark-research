# The Higgs-potential completion cancels the scoped portal/up phase

**The common-positive-Higgs-mass remainder from round005 does not survive the completed stationary-vacuum calculation in the stated gaugeless sector.** The missing charged-Goldstone cubic graphs cancel it. A scalar-potential identity proves the result with arbitrary tree neutral-scalar masses and mixing, so it does not depend on fitting a special scalar spectrum.

This closes a specific calculation left open in round005. It does not establish a total physical strong-CP angle for the 100 TeV messenger model. Gauge graphs, additional fermion-vev/Yukawa orders and other direct topological matching remain separate.

## 1. The calculated quantity

The result concerns the open flavor chain

$$
Q_L\to u_R\to Q_L\to B_R\to B_L\to d_R,
$$

with two up Yukawas, one down-Higgs heavy Yukawa $Y_B$, and one new-neutral-scalar Yukawa endpoint $F_j$. Its flavor tensor is $H_uY_BMF_j$, where $H_u=Y_uY_u^\dagger$. No additional internal light-fermion Higgs-vev insertions or gauge vertices are included. Heavy singlet mixing and scalar quadratic mixing are exact.

The raw two-loop Yukawa correction need not vanish. Its mixed contribution to the logarithm of the mass determinant does vanish because it equals the product of the one-loop up correction and the one-loop scalar correction. The proof retains this product, the counterterms and the corresponding effective-theory infrared subtraction. It does not set a scaleless integral to zero to obtain the result.

## 2. Why a physical radial Higgs mass could not be substituted into round005

Write

$$
H=(G^+,(v+h+iG^0)/\sqrt2),\qquad
V=m^2H^\dagger H+\lambda(H^\dagger H)^2+\gamma sH^\dagger H+V_s.
$$

The charged Goldstone and radial masses are

$$
g=m^2+\lambda v^2,\qquad r=m^2+3\lambda v^2.
$$

The cubic $2\lambda v hG^-G^+$ is fixed by the same potential. There are two additional two-loop graphs: the portal mixes the new scalar with $h$, which then joins the charged pair at this cubic. Their relative coefficient is $-2\lambda v^2/(P+r)$.

If $R_3(g,r)$ denotes the three previous graphs plus their determinant product, the completed integrand is

$$
\boxed{R_{\rm completed}(g,r)=\frac{P+g}{P+r}
R_{\rm common}(g,g).}
$$

At a stationary Higgs vacuum $g=0$, the massless round004 identity makes this exactly zero. The radial mass $r$ remains arbitrary. Inserting $r$ as the common mass in only the old graphs would therefore retain a term that is absent from the potential-completed result.

The first hard electroweak-mass expansion checks the same conclusion. In units of $B_{11}(P)/P^2$, the charged and radial insertions have coefficients $-1+\varepsilon+2\varepsilon^2$ and $1-\varepsilon$. Adding the cubic pair yields

$$
2\varepsilon^2(m^2+\lambda v^2),
$$

instead of a coefficient proportional to the physical radial mass. Thus the finite evanescent-times-pole coefficient found in round005 completes into the constant-background Higgs stationarity equation.

## 3. The arbitrary-spectrum proof

For any tree potential $V(\rho,s)$, $\rho=H^\dagger H$, let $\mathbb M^2$ be the neutral Hessian in the original canonical $(h,s_j)$ fields, and let $c_A$ be the cubic coupling of neutral field $A$ to $G^+G^-$. Elementary differentiation gives

$$
v c=(\mathbb M^2-gI)e_h,
\qquad g=V_\rho,
\qquad t_h=vg.
$$

For $D(P)=(PI+\mathbb M^2)^{-1}$, a new-scalar endpoint $j\ne h$ therefore satisfies

$$
(Dc)_j=-\frac{P+g}{v}D_{jh}.
$$

The neutral-mixing graph uses $D_{jh}/v$; the charged-pair cubic graphs use $(Dc)_j$. At $g=0$, this turns their sum and the determinant product into

$$
\frac{D_{jh}}{v}\,[J_A-J_B+PJ_C-T]=0.
$$

The last equality is an unintegrated numerator identity, valid in arbitrary dimension. It holds separately for each heavy fermion and new-scalar endpoint. A complicated physical scalar spectrum therefore cannot invalidate this particular zero, provided its tree masses and cubics come from the same invariant potential.

One-loop effective-potential curvatures must not be substituted selectively into a two-loop amplitude: the accompanying momentum-dependent corrections belong to the same higher-order calculation. Similarly, a gauge-fixing Goldstone mass is not $V_\rho$. The companion spectrum calculation and this gaugeless identity have different purposes.

## 4. Completeness and the operator claim

The graph classification is finite. The external down component fixes the first up vertex to a charged Goldstone. The conjugate up and down-Higgs vertices contain one charged and one neutral field, so at most one of them can be a vev. After quadratic scalar mixing is resummed, loop counting gives

$$
L=2-n_v/2+\tfrac12\sum_a(n_a-2).
$$

At two loops, this permits only the neutral-mixing graph with no scalar interaction vertex, or the two charged-pair graphs with one cubic. Other pairings are common-left normalization or one-point terms. Tadpoles are removed by stationarity or included with their equivalent full-block determinant contributions; a heavy bridge is not discarded by a light-field 1PI rule.

The proof consequently covers the scalar-potential completion of this specified open-chain mass sector. It does not claim that every electroweak two-loop graph has been computed.

The result also needs a precise EOM qualification. The nonderivative hard potential part combines as $[m^2+2\lambda H^\dagger H]\bar QHd$, which vanishes on the constant stationary vev. The external-momentum coefficient of $\bar Q(D^2H)d$, its fermionic EOM partners and a full Warsaw-basis operator coefficient have not been determined. A complete momentum-dependent redundancy claim would require those calculations. The constant-background mass-sector zero does not require making that stronger claim. The standard dimension-six EOM analysis explains why these distinctions matter [1].

## 5. Direct theta matching is assessed separately

[DIRECT_THETA_SCOPE.md](DIRECT_THETA_SCOPE.md) supplies an independent flavor-degree exclusion at the exact monomial. In the same light-field basis above and below threshold, an analytic hard pure-gluon coefficient must be a light-flavor singlet. The tensor $H_uY_BF_j$ has an unclosed left-doublet/right-down index pair. A further down-sector spurion such as $Y_d^\dagger$ is required to close it. The analytic hard expansion cannot provide $Y_d^{-1}$.

This excludes a separate analytic hard $G\widetilde G$ or $(H^\dagger H)G\widetilde G$ coefficient at exactly that flavor order. It does not exclude infrared mass phases, anomalous basis redistributions, quark dipole matrices or higher-Yukawa/vev direct matching. It is not inferred from the mass-sector zero. The known distinction between topological matching and a selected mass determinant remains relevant [2,3].

## 6. Consequence for the 100 TeV branch

The results can be applied after exact diagonalization of the unbroken-electroweak heavy sector of the $M_F=100$ TeV, $\epsilon=0.1$ benchmark. No expansion in the CP-scalar/messenger vev ratio is needed. The numerical tree-quality certificate and the scalar-potential stability analysis do not change this algebraic conclusion, and the conclusion does not replace those independent checks.

The next likely obstruction is now more specific: a genuinely linked gauge/up contribution or a contribution with additional internal fermion vevs/Yukawas. Heavy-U(1)/up effects were already identified in primary Nelson–Barr work [4], so a zero cannot be assumed from the scalar-potential result. Their coefficient in this particular two-U(1) messenger model is still uncomputed. The parent branch's allowed gauge-sensitive invariant is a diagnostic of that gap, not a physical-angle calculation.

| Question | Status after this calculation |
|---|---|
| Is the positive common-Higgs-mass kernel mathematically nonzero? | Yes; round005 remains valid |
| Does it survive the specified stationary Higgs-potential completion? | No; exact cancellation |
| Does arbitrary tree neutral-scalar mixing spoil the zero? | No; the resolvent identity includes it |
| Is the full momentum-dependent EOM/Warsaw matching completed? | No |
| Is an analytic direct hard pure-gluon coefficient allowed at the exact open flavor monomial? | No, under the explicitly stated flavor/basis/analyticity assumptions |
| Are all gauge, higher-Yukawa and internal-fermion-vev terms controlled? | No |
| Is the total physical angle or Physics Commons landmark solved? | No |

The bounded follow-on [SM_SECTOR_FLOOR.md](SM_SECTOR_FLOOR.md) checks the proposed scaling of new interactions while keeping colored masses fixed. It gives an exact mapping of the surviving fermion/SM sector to the conventional three-down-singlet theory, identifies an exact pure-down CP restriction of this texture, and provides finite-matrix diagnostics of the mixed up/heavy terms that remain. Those diagnostics are explicitly not theta coefficients. Hypercharge/new-vector kinetic mixing must scale away too; the parent construction includes that condition.

## Verification, files and sources

Run `python verify_portal_vacuum.py`. The script passes and writes the included JSON result. It checks symbolic potential derivatives, a general mixed scalar resolvent, the five-graph cancellation, the hard-mass coefficients, exact nonzero individual terms that sum to zero, doublet assignments, loop counting and the separate closed-flavor-path condition. The detailed proof is in [PORTAL_VACUUM_CANCELLATION.md](PORTAL_VACUUM_CANCELLATION.md).

Run `python verify_decoupling_residual.py` for the additional exact rephasing, fixed-mass scaling, kinetic-mixing caveat and finite heavy-state diagnostics. It writes `decoupling_residual_results.json`. Neither verifier computes the missing total angle.

The parent and an independent sibling agent checked the key identities and found them consistent within the stated scope. This is internal review, not external peer review or an official Physics Commons validation. Source metadata and precise uses are in `sources.json`. No assertion of literature priority is made.

[1] Jenkins, Manohar and Trott, JHEP 10 (2013) 087, https://arxiv.org/html/1308.2627v4 .

[2] Alves and Nishi, JHEP 09 (2025) 162, https://arxiv.org/html/2506.03257v2 .

[3] Banno, Hisano, Kitahara and Osamura, JHEP 02 (2024) 195, https://arxiv.org/html/2311.07817v2 .

[4] Schwichtenberg, Tremper and Ziegler, Eur. Phys. J. C 78 (2018) 910, section 4.2, https://doi.org/10.1140/epjc/s10052-018-6388-6 .
