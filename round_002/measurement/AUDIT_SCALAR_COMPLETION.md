# Independent audit of the bounded PC-109 scalar continuation

**11 December 2026. Scope:** `vacuum_energy/SOFTENED_SCALAR_COMPLETION.md` and `verify_softened_scalar.py`. This audit checks the stated classical identities and their scope, not a cosmological-constant solution.

## Verdict

No material algebraic error was found. The quadratic source, zero-mode Einstein identities, radion mass, canonical scalar principal coefficients, Einstein-frame vector normalization, curvature cost, and zero-derivative radius-exchange cancellation are mutually consistent. The note appropriately distinguishes local quadratic improvement from a complete nonlinear or quantum theory.

## Checks and qualifications

The stationary softened density has second variation `K (delta Q)^2 / 2`, with `delta Q = -Q0 h55 / 2` in unitary gauge. This gives `K Q0^2 h55^2 / 8` and the normal source `T55 = K Q0^2 h55 / 2`. The tangential trace and normal Einstein equation give `m_s^2 = -2 kappa5^2 K Q0^2 / 3`. The fixed-einbein Bianchi constraint on nonzero normal Fourier modes is properly distinguished from the global sector.

For the added canonical term, the scalar tangential coefficient is `F_X/(2 X0) = -Z/2` and the normal coefficient is `(K eta^2 - Z)/2`. Thus the displayed positive time kinetic and positive normal squared speed follow for `Z > 0, K < 0`. Its superluminal normal speed and the absence of an ultraviolet-completion claim are correctly acknowledged.

The Kaluza–Klein reduction gives the radius-independent Einstein-frame mass density `-Z L0 (A - d pi)^2/2` and vector kinetic coefficient `-L^3 F^2/(8 kappa5^2)`. Canonical normalization at `L0` gives `m_A^2 = 2 kappa5^2 Z/L0^2`. The winding potential `Z/(2L)` gives `Delta R4 = -4 kappa5^2 Z/L^2`, and hence `Delta R4 = -2 m_A^2` at the reference radius. The eaten scalar should not also be counted as an independent zero-mode particle; the note treats this correctly.

The leading soft density is proportional to `(-u + L0^2 B^2/2)^2`; solving its zero-derivative radius equation cancels that entire contribution. This validates the decision not to infer a physical scattering cutoff from the frozen-radius contact term. Derivative terms and the other stated effects remain necessary for any scattering claim.

One qualification was sent to the author for explicit inclusion: at the old stationary radius, existence of a real flux additionally requires

\[
\rho_f=-V-\frac{V^2}{2K}-\frac{3Z}{2L_0^2}\geq0,
\qquad Q_0>0.
\]

This follows from the main note's general flux relation, with `W = W_C + Z/(2L)` and `L0 W_C' = 2 W_C`. The claim that the softened background can be placed at the old radius must remain conditional on this domain; positive curvature alone does not ensure a real flux. This is a scope clarification, not a failure of the conditional construction.

No extra numerical test was needed: the independent review concerned exact derivative, reduction, and normalization identities. The author's existing symbolic checks cover the displayed formulas.
