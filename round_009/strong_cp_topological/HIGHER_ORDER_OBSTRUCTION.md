# A nonzero flavor word beyond the special mass-phase traces

The exact finite-new-gauge mass-phase identities eliminate particular traces containing an inverse external mass. They do not imply that every interleaved neutral-current kernel has zero CP-odd flavor trace. This note gives an exact algebraic counterexample to that stronger inference. It neither computes a direct-theta diagram nor establishes that its full sum is nonzero.

Use the positive-parameter active five-state mass matrix M from the companion finite-gauge proof, H=MM^T, and

\[
E=e_1e_2^T-e_2e_1^T,\qquad Q=\operatorname{diag}(0,0,A,B,B).
\]

The physical left current is of this form with A=a+b and B=-a. Exact multiplication gives

\[
\boxed{\operatorname{Tr}(E H Q H^2 Q H^2)
=B^2m_1m_2f^2u^2F^2(m_1^2-m_2^2).}
\tag{1}
\]

Thus (1) is nonzero for positive nondegenerate light masses and B different from zero. The expression is the antisymmetric flavor coefficient that would multiply the imaginary part of a charged-current bilinear. It is not itself a dimensionless physical theta. A complete matching calculation must supply the actual chiral numerator, mass denominators, momentum integrals and sum over graph placements.

The verifier enumerates all56 words Tr(E H^p Q H^q Q H^r) with p+q+r at most5. Every word with total H degree at most4 vanishes. At degree5 the nonzero cases with p no greater than r are, after writing H_11=x, H_22=y, H_14=r0, H_25=t0, H_34=H_35=w:

| p,q,r | Trace divided by r0 t0 w^2 (x-y) |
| --- | ---: |
| 1,0,4 | B^2 |
| 1,1,3 | AB |
| 1,2,2 | B^2 |
| 2,0,3 | A^2-B^2 |

The reversed words have the opposite trace. H is the weighted path from d1 to F1 to D to F2 to d2, with diagonal entries. The first connecting path has four edges; at total degree5 a diagonal insertion can distinguish the two light endpoints. This explains the factor (m1 squared minus m2 squared) in this finite enumeration. The count of H factors has no direct interpretation as the number of Feynman loops.

For an explicit exact counterexample, take (m1,m2,d,u,f,F,A,B)=(2,3,5,7,11,13,17,19). The matrix M is nonsingular, so H is positive definite. The program compares the literal integer trace with (1), proves the reversal identity, and records the result without floating-point arithmetic.

This experiment rules out the shortcut of extending the companion arbitrary-scalar-kernel cancellation to every possible direct-matching flavor word. It also identifies light-mass and endpoint-exchange suppression in this particular allowed word. It supplies neither an evaluated higher-order matching kernel nor a uniform bound on the nonanalytic mass functions that may occur there.

Run:

```bash
python round_009/strong_cp_topological/verify_higher_order_obstruction.py
```
