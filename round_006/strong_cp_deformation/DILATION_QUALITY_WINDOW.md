# A mass-preserving coupling deformation with a certified tree-quality window

**Result:** there is an explicit family that leaves the full colored tree mass matrices, weak mixing and physical-direction tree scalar Hessian unchanged while reducing the new singlet interactions. The all-degree derivative-free tree-quality certificate survives a tenfold enlargement of the singlet vevs. This gives a concrete branch to test in the remaining loop matching. It is not a bound on the total physical strong angle.

Willy Nilsson directed the project. ChatGPT performed the derivation, implementation and internal cross-review.

## 1. Change parameters while preserving the mass texture

Let $0<\delta\le1$ and denote the four canonically normalized complex singlets collectively by $s$. Starting from the $M_F=100\,\mathrm{TeV}$, $\epsilon=0.1$ point, make the changes

$$
\langle s\rangle_\delta=\frac{\langle s\rangle_1}{\delta},\qquad
y_{\eta,\delta}=\delta y_{\eta,1},\quad
y_{F,\delta}=\delta y_{F,1},\quad
\lambda_{D,\delta}=\delta\lambda_{D,1},\quad
\lambda_{E,\delta}=\delta\lambda_{E,1}.
$$

Keep the messenger mass $M_F$, Standard Model Yukawas and Higgs vev fixed. Every product of a singlet Yukawa and its vev is unchanged. The entire six-state down matrix, the up matrix and the exotic $E$ mass therefore remain identical, not merely close at first order in mixing. The previous weak Jarlskog invariant stays $3.256077435812\times10^{-5}$ at the common-parameter tree level.

The mixing parameter now means

$$
\epsilon=\frac{y_{F,\delta}\langle X\rangle_\delta}{M_F}=0.1,
$$

which differs from the enlarged vev ratio $\langle X\rangle_\delta/M_F=0.1/\delta$. Confusing these two quantities would change the intended fermion matrix.

At the zero-tree-Higgs-portal point, take

$$
V_\delta(H,s)=V_H(H)+\delta^{-2}V_s(\delta s).
$$

This multiplies every singlet quartic by $\delta^2$, replaces $c=u^2/w$ by $c/\delta$, and leaves the Higgs quartic fixed. At the dilated stationary point,

$$
\left.\partial_s^n V_\delta\right|_{s_*/\delta}
=\delta^{n-2}\left.\partial_s^n V_1\right|_{s_*}.
$$

The singlet Hessian is consequently identical; cubic couplings are reduced by $\delta$ and quartics by $\delta^2$. The full physical-direction tree scalar spectrum is preserved because the baseline has zero tree Higgs portals. Nonzero generated portals need their own perturbative treatment.

The new gauge couplings can also be reduced by $\delta$. Taking hypercharge/new-gauge kinetic mixing proportional to $\delta$ preserves the coupling power counting; keeping the new/new kinetic mixing fixed is consistent with it. With zero hypercharge mixing the new tree vector masses would be unchanged. With the stated nonzero mixing family they have only small changes: the two new vector roots change from approximately $(634.934,63784.753)\,\mathrm{GeV}$ at $\delta=1$ to $(634.877,63776.995)\,\mathrm{GeV}$ at $\delta=0.1$. These are tree quadratic-form results, not pole masses.

The exact parameter identity and vector comparison are checked in [the homothety verifier](../strong_cp_spectrum/verify_homothety.py), with the detailed scope in [the companion note](../strong_cp_spectrum/COUPLING_HOMOTHETY.md).

That companion note also proves a stronger one-loop continuation at the separate renormalized boundary $K_{YA}=K_{YT}=0$. The complete determinant obeys $V_{1,\delta}(H,s)=V_{1,1}(H,\delta s)$ at fixed scale and with tree masses in loops. The finite tadpole and Higgs-curvature conditions give

$$
\mathcal H_{\rm curv}(\delta)=D_\delta\mathcal H_{\rm curv}(1)D_\delta
+(1-\delta^2)\operatorname{diag}(0_H,\mathcal H_{0,s}).
$$

A complete zero-mixing baseline has positive physical-subspace curvature and normalized loop-Hessian norm $r=0.1190040331$. Its high-precision verification, together with the exact identity, establishes local positivity for all $0<\delta\le1$ in the stated one-loop prescription. This is a separate boundary from the nonzero-mixing vector comparison above; zero mixing is not preserved by RG evolution. The theorem does not include physical pole masses, higher-loop corrections or scalar-potential quality shifts.

## 2. Why the loop and quality effects move in opposite directions

Around the shifted vacuum, a new scalar or vector coupling to a fermion carries a factor $\delta$. Pure-singlet cubic and quartic vertices carry the powers above. At fixed nonzero fluctuation masses, the first radiative terms requiring these new-boson interactions consequently start at order $\delta^2$. This is perturbative power counting, not a computed numerical coefficient or an all-order convergence theorem.

The mass mixing has been kept fixed. Graphs containing only Standard Model bosons and those heavy fermions survive at order $\delta^0$. The exact reduction to a multi-mediator Nelson–Barr sector and its residual diagnostics are given in [the surviving-sector note](../strong_cp_matching/SM_SECTOR_FLOOR.md). In particular, electroweak-vev-suppressed two-loop terms are not removed by the deformation. Nor does it establish a complete gauge-invariant new-vector matching coefficient.

Higher-dimensional operators behave differently: their Wilson coefficients are held in the same fixed coefficient box while the scalar vevs increase. A dimension-five mass operator containing two singlets grows as $\delta^{-2}$. Reducing couplings indefinitely is therefore unavailable under this coefficient assumption.

Generated Higgs/singlet portal coefficients scale as $\delta^2$, but the vev-squared factor scales as $\delta^{-2}$. Their contribution to the Higgs mass need not decrease. This deformation is not a solution of the electroweak hierarchy problem or a complete renormalization-group stability theorem.

## 3. Recompute the full certificate rather than just the leading operator

`verify_dilated_quality.py` is an explicit fork of the published round005 verifier, whose source SHA-256 is recorded in its output. The modifications separate the singlet magnitudes from the renormalizable mass entries:

* The eight singlet/conjugate monomial weights are divided by $\delta$.
* Higgs-pair weights, the Higgs vev, the full inverse mass matrices and all unperturbed colored masses are fixed.
* The explicit cross-messenger test operator receives its exact $\delta^{-2}$ factor.

The method remains unchanged: enumerate every allowed mass/Yukawa/topological monomial through scalar degree four, bound all higher degrees by a positive geometric tail, and certify the nonlinear mass-determinant remainder using exact rational weighted matrix inequalities. Root intervals are certified with integer squares. Both CP-scalar phases may vary arbitrarily while the four magnitudes are fixed.

The coefficient convention is the same as before: real coefficients of absolute value at most one per specified commuting monomial and flavor entry, and cutoff $\Lambda=2.4\times10^{18}\,\mathrm{GeV}$. The normalized direct topological operators are included. Scalar-potential magnitude shifts, radiative insertions of quality operators and a UV derivation of the coefficient box are outside this certificate.

| $\delta$ | Singlet-vev enlargement | Certified total tree-quality bound | Explicit allowed cross-messenger phase |
| ---: | ---: | ---: | ---: |
| $1$ | $1$ | $1.125218293\times10^{-13}$ | $1.043320083\times10^{-13}$ |
| $0.3$ | $3.333\ldots$ | $1.250242309\times10^{-12}$ | $1.159244537\times10^{-12}$ |
| $0.1$ | $10$ | $1.125218305\times10^{-11}$ | $1.043320083\times10^{-11}$ |
| $0.05$ | $20$ | $4.500872494\times10^{-11}$ | $4.173280332\times10^{-11}$ |
| $0.03$ | $33.333\ldots$ | $1.250242310\times10^{-10}$ | $1.159244537\times10^{-10}$ |

Every quantity in the table is a **tree quality** contribution or bound, not a total-angle prediction. For $\delta=0.1$, the vevs are

$$
\langle X\rangle=10^5\,\mathrm{GeV},\quad
\langle\chi\rangle=10^6\,\mathrm{GeV},\quad
|\langle\eta_a\rangle|=221672.690402\,\mathrm{GeV},
$$

with $y_\eta=y_F=\lambda_E=0.1$, $\lambda_D=0.003924872663$ and common singlet quartics $0.005$. The messenger mass remains $10^5\,\mathrm{GeV}$. The numeric roots quoted for the original nonzero-mixing spectrum are not relabeled as this point's one-loop roots. Its local one-loop positivity follows from the separately proved continuation at zero renormalized hypercharge mixing described above.

## 4. A lower-limit counterexample within the coefficient box

The allowed pair of real cross-flavor coefficients in

$$
\frac{X\eta_a^*}{\Lambda}\bar F_L^iD_R+\mathrm{h.c.}
$$

produces the exact phase

$$
\Delta\theta_{FD}(\delta)
=\arctan\left[\frac{2\epsilon u^2}{\Lambda M_D\delta^2}\right],
$$

where $u$ denotes the fixed mass-matrix parameter, equal to the original vev at $\delta=1$. At $\delta=0.03$ this phase itself exceeds $10^{-10}$. The failure there is therefore not merely an upper bound that became loose: an explicit member of the permitted coefficient box violates the chosen target. It does not show that every UV coefficient choice at that point is excluded, since those two coefficients could be smaller.

The successful points make the finite tradeoff concrete. A tenfold deformation preserves the tree mass texture, reduces new interaction strengths, and retains a conditional tree-quality margin. The remaining SM and new-gauge matching coefficients are still needed before that margin can be assigned to the physical angle.

## 5. Verification and review

The verifier checks identical full down singular masses across all five points and the unchanged CKM comparison. A second agent independently diffed the complete fork, confirmed the fixed inverse/Higgs weights and exotic mass, reproduced the $\delta=0.1$ bound and $\delta=0.03$ counterexample, and compared the $\delta=1$ output with the published baseline. The shared baseline fields agree exactly. No external acceptance or historical-priority conclusion follows from this internal review.
