# Internal review record

**11 December 2026.** This is an internal AI review record. The reviewers are separate research agents in the same ChatGPT session, not independent human experts. No formal proof assistant was used.

## Root-agent review

The root agent independently checked the following written derivations and reported that all pass at the stated scopes:

- Proposition 1's Abelian rephasing argument, including generation-dependent charge blocks and a nonzero Higgs charge.
- Both mixing lower bounds from the area identity.
- The constructive reconstruction that saturates the mixing bound.
- The sharp worst-case quality bound and its equality conditions.
- The supersymmetric neutral-mediator matching.

The reviewer requested explicit parentheses in \(\operatorname{Im}(\langle S\rangle^2)\) to prevent confusion with \((\operatorname{Im}\langle S\rangle)^2\). That notation was corrected throughout the report before this review record was written.

The root review also confirmed that the report separates the omitted gluino contribution from the quark self-energy calculation. The separate measurement agent's soft-threshold review has now passed, including independent full-resolvent integration. Its requested LR/B0 sign clarification was applied consistently and the checker rerun. The detailed findings are in [AUDIT_SOFT_THRESHOLD.md](../measurement/AUDIT_SOFT_THRESHOLD.md).

## Verification state

Both research checkers pass in the recorded environment. The UV checker additionally differentiates a concrete bounded scalar potential to reproduce the threshold example's Hessian, and tests the light/heavy matching approximation against a full 4×4 fermion calculation. The soft checker compares its elementary formulas with high-precision quadrature, and its one-LR expression with a full 4×4 squark matrix function.

These reviews strengthen confidence in the scoped calculations. They do not certify priority, a complete physical model, or a full PC-2 solution.
