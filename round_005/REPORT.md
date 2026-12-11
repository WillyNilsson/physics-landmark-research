# Physics landmark research — round 005

**11 December 2026. No full landmark problem has been solved.** This round closes several specified strong-CP calculations, identifies a substantially less hierarchical parameter branch, and corrects a missing quantum term in the vacuum-energy construction. All results below retain explicit assumptions; neither the calculation workflow nor internal AI review is an external physics verdict.

Willy Nilsson directed the project. ChatGPT (GPT-6 Astra Pro) performed the research, derivations, code and internal cross-review.

## 1. The strongest surviving direction

The aligned gauged strong-CP model now has four separately checked components: a vanishing renormalizable correction at one radiative order; an all-degree conditional bound on derivative-free tree quality operators; a finite heavy-messenger potential with a locally stable adjusted scalar branch; and additional specified two-loop cancellations and an exactly reduced nonzero kernel. A lower messenger scale brings these results together at a much less hierarchical point. They still do not add up to a bound on the total physical strong angle: the genuine mixed higher-loop, broken-electroweak and direct-matching calculations remain open.

The vacuum-energy exploration produced a different outcome. A small fermion spectrum appeared to replace the previous enormous number of fields. Varying the quantum effective action consistently exposed a missing global source term. Computing its next two orders then showed that the small-spectrum stationary point is outside the proposed perturbative expansion. We retain the exact reduced-action calculation and the obstruction, and withdraw the earlier claim that its classical geometric constraints fix the quantum background unchanged through thresholds.

| Workstream | Completed result this round | Physical limit |
|---|---|---|
| Strong CP, PC-2 | One-radiative-order zero for the aligned renormalizable theory | Generic higher-dimensional insertions and mixed higher loops are outside the theorem |
| Strong CP, PC-2 | All-degree mass/topological tree-quality certificate; low-scale bound below $1.1253\times10^{-13}$ | Explicit coefficient box, fixed scalar magnitudes and specified normalization |
| Strong CP, PC-2 | Exact two-heavy-messenger potential, Higgs threshold and adjusted scalar Hessian | Remaining bosonic/exotic/light thresholds and precision running/refit are open |
| Strong CP, PC-2 | Scoped five-Yukawa factorization zero and exact positive-Higgs-mass two-loop kernel | Neither is a complete physical two-loop angle |
| Cosmological constant, PC-109 | Corrected global quantum equations and simultaneous leading stationary points | The small-field branch fails its next scalar-source loop test |
| Cosmological constant, PC-109 | Finite-energy scattering, winding tails and replicated-spectrum diagnostics | All-mode, all-vertex, composite-matching, ultraviolet and Lorentzian completion remain open |

PC-308, quantum measurement, received no new claim in this round. Its round004 Bell-dynamics construction remains an explicit application of established prior work. Effort was concentrated on the two calculations with concrete unresolved tests rather than expanding that finite example further.

## 2. Strong CP: one radiative order is now closed under stated hypotheses

The full renormalizable down sector contains the three ordinary down quarks, the Nelson–Barr state $D$, two messenger states $F_1,F_2$, the exotic colored state $E$, two CP scalars, and the $X,\chi$ scalars that supply the hierarchy and gauge breaking. The round004 anomaly certificate and full colored tree determinant remain the starting point.

The aligned down/scalar/gauge sector has a generalized CP transformation: ordinary CP followed by a reflection of the second CP scalar, both chiralities of its messenger, and the full second Standard Model family. Its chosen vacuum preserves that transformation. Consequently the restricted sector cannot generate a CP-odd effective-action coefficient perturbatively. This includes neutral scalar, gauge, exotic and messenger corrections and real abelian kinetic mixing. The up Yukawa matrix breaks the reflection, so the complete model does not inherit an all-order zero.

At one radiative order the up-sector exceptions can nevertheless be treated exactly. Write $V=U_{uL}^\dagger P U_{dL}$, where $P$ selects the three doublet rows of the full six-state down system. The charged scalar couplings obey

$$
g_R=V\widehat m_d/v_H,\qquad
g_L=\widehat m_uV/v_H.
$$

For every internal up/down pair, their relevant product is proportional to $m_um_d|V_{ij}|^2$, which is real. Charged gauge vertices have the same two-vertex property. The argument includes heavy down states inside up self-energies and direct external-gluon matching; it is not based solely on a light-quark mass determinant. The one-loop potential is also invariant under the generalized CP because its up determinant depends only on the Higgs magnitude. Positive Hermitian kinetic normalizations add no determinant phase.

This establishes a **one-radiative-order zero for the specified aligned renormalizable theory on its stable invariant branch**. Generic quality operators break that reflection and are explicitly excluded from the zero theorem. The background choice and its local stability assumptions remain visible in [ONE_LOOP_CLOSURE.md](strong_cp_uv_loops/ONE_LOOP_CLOSURE.md). Generalized-CP one-loop suppression already has published examples; our claim is the model-specific closure and calculation, not priority for the general mechanism.

## 3. Strong CP: a previously unchecked operator and an infinite-series certificate

The enlarged messenger theory admits

$$
\frac{c_{ia}}{\Lambda}X\eta_a^*\bar F_L^iD_R+\mathrm{h.c.}
$$

This dimension-five interaction fills a block that was absent in the renormalizable matrix. Two real cross-flavor coefficients can generate the exact phase

$$
\delta\theta=\arctan\!\left(\frac{2\epsilon u^2}{\Lambda M_D}\right).
$$

At the previous $\epsilon=10^{-4}$, $M_F=10^{10}\,\mathrm{GeV}$ point, it is about $9.86\times10^{-11}$. The earlier finite charge audit had explicitly left the full quality problem open. Gauging the texture had therefore not removed this danger automatically.

We now enumerate every derivative-free colored mass/Yukawa operator through total scalar degree four, including powers of $H^\dagger H$, then bound the entire higher-degree series. The coefficient assumption is one independent real coefficient of absolute value at most one per specified commuting monomial and flavor entry. The scalar magnitudes are fixed, both CP-scalar phases are arbitrary, $\Lambda=2.4\times10^{18}\,\mathrm{GeV}$, and $\lambda_E=1$. Direct topological terms have their own explicit normalized coefficient convention.

The tail is controlled by a positive geometric majorant. The nonlinear determinant is controlled with exact rational diagonal-similarity inequalities, which retain the small closed cycles in the hierarchical mass matrix. A crude unscaled matrix norm would lose that structure. The proof covers infinitely many allowed operators under the stated convergence assumption; it does not treat unknown ultraviolet coefficients as established facts.

The low-scale point is

$$
M_F=w=10^5\,\mathrm{GeV},\quad \epsilon=0.1,\quad
f=10^4\,\mathrm{GeV},\quad u=22167.2690402\,\mathrm{GeV},
$$

$$
\lambda_D=0.03924872663,\qquad
\boxed{|\delta\theta_{\rm quality,tree}|<1.1253\times10^{-13}.}
$$

The bound includes the six-state down determinant, three-state up determinant, exotic determinant, direct topological terms and all-degree tails. Full six-state diagonalization preserves the prior effective tree benchmark to $3.43\times10^{-15}$ in relative light masses and $3.78\times10^{-15}$ in CKM moduli, with weak Jarlskog invariant $3.256077435812\times10^{-5}$. This is a common-parameter tree comparison, not a renormalization-group-improved experimental fit.

[ALL_DEGREE_QUALITY.md](strong_cp_quality/ALL_DEGREE_QUALITY.md) contains the proof, operator convention and all limitations. The certificate does not cover loop insertions of those operators, scalar-magnitude shifts, or a generic nonconvergent effective expansion. It is not a total-angle prediction.

## 4. Strong CP: the scalar hierarchy led to a better parameter branch

The exact two-heavy-messenger Coleman–Weinberg potential depends on $x=|X|^2$ and $\rho=|\eta_1|^2+|\eta_2|^2$, with no relative CP phase. At renormalization scale $\mu=M_F$, its leading terms are

$$
\Delta V_F=
\frac{N_cM_F^2}{8\pi^2}(2x+\rho)
-\frac{N_c(1-\lambda_D^2)}{8\pi^2}x\rho+\cdots.
$$

The absence of a CP phase does not make these radial corrections small. At the $10^{10}\,\mathrm{GeV}$, $\epsilon=10^{-3}$ point, the exact heavy-messenger mass shifts divided by $f^2,u^2$ are approximately $7.60\times10^4$ and $8.58\times10^5$. The unadjusted tree potential cannot keep the claimed small vevs.

At the $100\,\mathrm{TeV}$ point they are 7.24568 and 0.762597. Explicit CP-even quadratic mass adjustments retain the target background. The eight-real-field Hessian for the tree potential plus this specified heavy-messenger correction then has six positive eigenvalues and two gauge zero modes. Positivity persists when the six positive tree quartics are rescaled together over $[0.1,1]$. The heavy-messenger Higgs-mass threshold at this point is $0.4421\,\mathrm{GeV}^2$.

These are scheme-specified potential calculations, with the previous 3 TeV Yukawa benchmark used as displayed boundary inputs. They do not predict the scalar masses or include every remaining radial loop. The other scalar, vector, light-$D$ and exotic-$E$ terms, running/refitting, gauge and flavor constraints, and cosmological obligations remain necessary. [COLEMAN_WEINBERG.md](strong_cp_uv_loops/COLEMAN_WEINBERG.md) provides the exact spectral formulas and separates the heavy and light contributions to prevent double counting.

## 5. Strong CP: two-loop exploration becomes more specific

### A removable candidate

With unbroken electroweak symmetry, one external Higgs, two up Yukawas, one down-Higgs Yukawa and two neutral-singlet Yukawas, fermion species force the open chain $U,U^\dagger,Y,S,S$. The neutral scalar cannot attach to the doublet or up-singlet segment. A fermion bridge consequently separates the two loop corrections. Treating the complete mass block gives a common left factor; its determinant and the logarithmic cross term cancel the mixed phase. A closed up loop contributes only a real trace.

This removes a specifically identified candidate from the leading two-loop search. It excludes Higgs portals, gauge links, extra down Yukawas and background vevs. Heavy-light mixing must be retained: reducibility alone would not have justified discarding a graph. The proof and finite topology check are in the electroweak directory.

### A nonzero kernel computed completely

The previous portal/up calculation canceled at leading electroweak order. Retaining a common positive Higgs mass squared $h$ leaves a finite two-loop remainder. For positive heavy mass squares $A=M^2$ and $B=m_s^2$, the calculation now reduces exactly to

$$
\mathcal R(h;A,B)=\frac1{(16\pi^2)^2h}
\int_0^\infty\frac{f(z)}{(z+A/h)(z+B/h)}\,dz,
$$

where a positive parameter representation proves $f(z)<0$, and an explicit primitive proves $\int_0^\infty f(z)dz=-1$. Thus

$$
-\frac{h}{(16\pi^2)^2AB}<\mathcal R<0,
\qquad
\mathcal R\sim-\frac{h}{(16\pi^2)^2AB}\quad(h\to0^+).
$$

An independent parameter quadrature and dimensional-regularization regions analysis agree. The leading hard coefficient survives as an evanescent term times an outer infrared pole; discarding the evanescent factor too early would give a false zero.

This is a completed integral and a sharp bound for the specified Green-function sector. Substituting physical Higgs and Goldstone masses does not turn it into the physical angle. Broken-phase quartic/vev graphs, operator equations of motion, direct topological and dipole matching, and the actual mixed scalar spectrum are still required. [MASSIVE_KERNEL.md](strong_cp_electroweak/MASSIVE_KERNEL.md) and its completion map make those distinctions explicit.

## 6. Vacuum energy: correct the global equation before interpreting a minimum

The microscopic fixed-flux constraint contains the nonlinear gradient operator $X$. Once its fluctuations are integrated out, its expectation generally differs from its value on the mean background. Varying one consistent effective action gives

$$
\boxed{\Phi_Q=v(\eta+W_D)},\quad
\Phi_1=v(L-W_\Sigma),\quad
\Phi_G=64\pi^2\eta-vW_\Theta.
$$

For the known compact-scalar winding determinant,

$$
W_D=\frac{2C\eta N^2}{L^3T^3},\qquad
C=\frac{3\zeta(5)}{4\pi^2}.
$$

Round004 used the classical relation $\Phi_Q=\eta v$ alongside loop-corrected local equations. That was inconsistent. The old classical finite Hessian and geometric relations remain classical results, but their exact quantum interpretation and unchanged-geometry threshold claim are withdrawn. The conditional microscopic additive-constant identity survives: it is a separate statement about the stipulated full-field fixed-sector integral.

The corrected equations admit a simultaneous leading stationary point with only a parity-paired massive Dirac sector added. Its leading curvature and local radion bracket are positive, and all six homogeneous equations are checked together. The next test is decisive, however. Even when the local scalar oscillator is Gaussian, the global derivative inserts the nonlinear $X$. Its scalar source expansion is

$$
\frac{U_D}{\eta}=1+2a_*-11a_*^2+180a_*^3+\cdots,
\qquad a_*=\frac{C}{NL^3}.
$$

At the small-spectrum example the successive corrections are $+0.8,-1.76,+11.52$. Over its entire canonical positive-curvature window, the absolute two-loop term exceeds the one-loop term by a factor greater than 1.9367. The proposed small-spectrum shortcut therefore fails this expansion's control test. A high-precision stationary point of an uncontrolled truncation is not a physical solution.

[CORRECTED_GLOBAL_SADDLE.md](vacuum_control/CORRECTED_GLOBAL_SADDLE.md) identifies every superseded statement and derives the new equations. Its threshold examples now shift geometry at fixed flux, as the corrected equations require. They are illustrative leading saddles, not completed physical predictions.

The companion [scattering and control note](vacuum_control/LOCAL_SCATTERING_AND_CONTROL.md) computes a finite-energy contact plus radion exchange, derivative-sensitive winding tails, and a replicated-spectrum family. At 1,998 Maxwell and 2,000 Dirac fields its known two-loop/one-loop source ratio is 0.0022. This suggests a less extravagant future direction, but remains a lead: the full vertex expansion, composite matching, spacelike-gradient domain, off-shell gravity spectrum, flux selection and Lorentzian theory are unfinished.

## 7. Verification, publication and the next decisive test

The new runners preserve the actual symbolic/numerical output and hashes. The quality certificate uses exact rational accepted inequalities; the loop notes include analytic derivations and independent reductions; the vacuum correction is obtained by direct variation of the same effective action used for its stationary equations. Internal cross-review caught the exotic-mass assumption and the formerly omitted global response. Those corrections are explicit in the final notes.

Run `python round_005/run_all.py` from the repository root after installing the pinned root requirements. The result is `verification_summary.json`, with each calculation's stdout and generated data retained in `verification/`. Historical rounds remain reproducible, including calculations whose physical interpretation is now corrected; passing a historical script does not reinstate a withdrawn interpretation.

The most useful next calculation is the **complete remaining mixed matching for the lower-scale strong-CP branch**, with gauge couplings and scalar parameters fixed, the known factorizable classes removed, and the full operator/direct-topological treatment retained. A consistent running/refit and the remaining radial terms should accompany it. Power counting and a small tree-quality certificate cannot replace that calculation.

This update is published as research material in the authorized GitHub repository. It is not an official Physics Commons acceptance or a full-solution claim. The notes and captured calculation outputs provide substantial but partial provenance; a complete redacted conversation/tool trajectory is still not available. The Physics Commons landmark submission requirement for that trajectory remains applicable. Novelty has not been certified, and no Lean proof is claimed.
