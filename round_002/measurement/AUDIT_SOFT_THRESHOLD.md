# Independent audit of the round-002 soft-threshold diagnostic

11 December 2026. Requested by root. Reviewed `strong_cp/verify_soft_threshold.py`, `soft_threshold_results.json`, and section 6 of `strong_cp/REPORT.md`. No source files in that branch were edited by this auditor.

## Verdict

**Pass for the stated quark-self-energy diagnostic.** The nonzero determinant phase genuinely survives Hermitian positive LL/RR matrices and a real trilinear aligned with the quark mass matrix. The result does not compute the complete physical strong angle. One overall-sign convention ambiguity was identified, communicated to the author branch, and resolved in the current files.

## Independent algebra

The dimensions of the resolvent integral are correct: ds contributes mass squared, the two inverse squark operators contribute mass to the minus four, D contributes mass, and the gluino times trilinear prefactor contributes mass squared.

With m_gluino=a=m0, the substitution t=m0²/(s+m0²) gives the weight (1−t) and the two resolvents (I+epsilon t sigma_y)^−1 and (I+epsilon t sigma_x)^−1. Expanding their numerators reproduces c0 D−c1(sigma_y D+D sigma_x)+c2 sigma_y D sigma_x. The closed formulas have the correct small-epsilon expansions: c0=1/2+epsilon²/6+…, c1=epsilon/6+…, c2=epsilon²/12+….

Direct multiplication gives the written determinant

\[
d_1d_2(A^2+c^2-2b^2)+i(d_1^2-d_2^2)(Ac-b^2).
\]

The positive-moment argument is valid: c0c2−c1² is strictly positive because epsilon t is nonconstant under a strictly positive weight. Therefore Ac−b²>0 for k>0. The real-part bound also follows correctly from c1²<c0c2. The phase is nonzero for unequal positive masses in this stated threshold matrix.

The mixed invariant has the correct flavor-space order. D maps the right sector to the left sector; D^−1 X D Y is an operator in the right sector. Its trace is invariant under the corresponding basis changes. The two-flavor example has additional soft CP spurions, so absence of a two-generation CKM phase is not an objection.

The controlled expansion bound correctly sums p,q>=1, p+q>=3 terms. Their integral coefficients are <=1/20, and the geometric-series factor is epsilonL epsilonR(epsilonL+epsilonR−epsilonL epsilonR)/[(1−epsilonL)(1−epsilonR)]. The Frobenius bound's factor one-half is correct because each Hermitian off-diagonal pair appears twice in the norm. The extreme-mass two-entry example attains it.

## Independent finite-integral check

I separately integrated the full four-by-four resolvent rather than repeating the author's matrix-function diagonalization. At epsilon=0.1, D=diag(0.001,0.02), m0=1, and 45-digit arithmetic, the integral agrees with the LR block of F(S)=S log(S)/(S−I) to approximately 1.49×10^−46. The resulting phase is −0.000349476325923883365282870245814. The independently evaluated leading quark invariant is −19.95. Actual tool stdout is saved in `soft_threshold_independent_check.txt`.

## Sign convention: resolved

Initially the script used S_LR=+aD and Sigma=+k m_gluino F(S/m_gluino²)_LR. The author now explicitly defines the physical squark block as S_LR=−aD and the finite B0 convention as Sigma=−k m_gluino F(S/m_gluino²)_LR. This yields exactly the displayed positive first-insertion resolvent integral. Both code signs and the note have been changed, and the author reran the checker.

The numerical results must be unchanged: conjugating S by diag(I,−I) reverses its LR block and also reverses the LR block of every matrix function F(S). Reversing the self-energy prefactor then restores the same Sigma. I inspected the updated signs and the added explicit small-LR condition in the current script and note.

## Physical scope

The conclusion is that alignment alone does not force the **quark self-energy mass correction** to have a real determinant. Hermiticity of L and R does not make the product (s+L)^−1 D(s+R)^−1 Hermitian when the two chirality sectors have independent orientations.

The powers k² produced by the finite determinant are not a two-loop field-theory result. The first-LR formula also needs the stated small-insertion regime; near a very small squark eigenvalue one must check this regime and loop perturbativity independently. The full four-by-four check addresses higher LR insertions in that one-loop self-energy only.

The separate gluino correction carries extra light-quark mass factors and is parametrically suppressed as those masses/m0 vanish. In the leading mass-independent quark-propagator approximation, the candidate trace Tr[D A D B] is real for Hermitian A,B; this observation does not replace a complete gluino calculation. Higgs, other threshold diagrams and the anomaly-weighted gluino phase remain outside the checked calculation. The report states those omissions and does not present the benchmark phase as a complete prediction of bar-theta or a universal experimental bound.

No additional necessary mathematical correction was found after the convention clarification.
