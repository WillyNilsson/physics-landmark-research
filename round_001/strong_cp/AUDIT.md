# Independent mathematical and interpretation audit of PC-2 exploration

Audit date: 11 December 2026. Auditor: a separate ChatGPT / GPT-6 Astra Pro research branch. Reviewed `RESEARCH_NOTE.md`, `explore_sector_cutoffs.py`, `explore_flavor_transport.py`, and their reported outputs. This audit used independent targeted calculations and did not rerun the complete parameter sweep or repeat the literature review.

## Verdict

The Skellam relative-error certificate, exact negative truncated-partition example, Hermitian transport identity, flavor determinants, and binary-word trace-reality claim are mathematically sound under the stated assumptions. Independent calculations reproduce the highlighted numbers.

One physical interpretation requires clarification: **the cubic expression `Im Tr(A Hu Hd)=282` is not automatically a flavor-basis invariant in the kinetic-normalization realization described in the note.** The abstract three-Hermitian-matrix claim is correct. Its application to flavor thresholds requires all three objects to transform in the same flavor space. A second clarification concerns real coefficients in any use of the trace-word lemma to infer CP protection.

No result in the audited package establishes a full solution of PC-2. The note already says this clearly. The findings below do not change that status.

**Resolution checked later in the same run:** the root agent corrected the research note, script and JSON to distinguish the mixed-space algebraic value 282 (which becomes -966 under rephasing) from the common-left-space invariant 8112. The note now explicitly requires real CP-even coefficients and explains that a particular threshold contribution has not been derived. I inspected those updated passages, assertions and output fields. Both interpretation findings are resolved in the current files. The audit below preserves the original findings and their evidence.

## 1. Skellam relative-error bound: passes

For independent Poisson variables of mean x/2, their difference has moment-generating function `exp[x(cosh t - 1)]`. With `a=K+1`, the positive-tail Chernoff exponent is minimized at `t=asinh(a/x)`, producing

\[
P(Q\ge a)\le \exp[-x\mathcal I(a/x)],\qquad
\mathcal I(c)=c\operatorname{arsinh}c-\sqrt{1+c^2}+1.
\]

Symmetry and the triangle inequality bound the absolute omitted Fourier sum by twice this quantity. Dividing by the exact positive characteristic function `exp[x(cos theta - 1)]` gives exactly the proposition in the note. The `K+1` in the cutoff is correct for integer Q. The uniform angle bound uses `max(1-cos theta)=2` correctly.

The inferred cutoff slope is explicitly only sufficient, which is the appropriate interpretation. The estimate does not give a necessary or sharp cutoff, nor does relative accuracy of the partition function alone control every logarithmic derivative. The note does not claim either stronger result.

An independent implementation evaluated the modified Bessel quantities using their factorial power series rather than the script's `mpmath.besseli`. The two highlighted x=100, K=60 values were reproduced:

| theta | Independent truncated value | Independent relative error |
| --- | ---: | ---: |
| 1 | -3.9996405637704154440e-10 | 3.6850056222673036920e10 |
| pi | 6.6265741279567258809e-10 | 4.7883450821156063435e77 |

Both errors lie below the written bound. These independent 120-digit calculations remain numerical checks, not interval certificates. The analytic inequality supplies the proof.

## 2. Exact negative-partition counterexample: passes

Expanding the two Bessel series at x=2 gives

\[
I_0(2)-2I_1(2)
=\sum_{k=0}^{\infty}\frac{k-1}{(k+1)(k!)^2}
=-1+\sum_{k=2}^{\infty}\frac{k-1}{(k+1)(k!)^2}.
\]

The coefficients in the positive tail are strictly below `1/(k!)^2`. Starting at k=2, the successive-term ratio of that majorant is at most 1/9. Therefore the proposed geometric upper bound `9/32` is valid and the bracket is strictly less than `-23/32`. Multiplication by `exp(-2)>0` preserves the sign. The full value is `exp(-4)>0`.

An independent factorial-series evaluation gave the truncated normalized value `-0.12203025594420427878...`, consistent with the rational sign proof. The result is a counterexample to the chosen finite-cutoff reconstruction. It is not a proof resolving every infinite-volume QCD limiting prescription, as the note already acknowledges.

## 3. Flavor matrices and determinant transport: pass

Independent exact arithmetic confirms:

- The leading principal minors of A are 3, 11 and 48; Hermiticity plus Sylvester's criterion gives positive definiteness.
- `det Mu=10`, `det Md=1008`.
- `det[Hu,Hd]=640120320 i`.
- `det(Md+i epsilon E11)=1008+399 i epsilon`.
- The local determinant-phase derivative is `399/1008=19/48`.

The transport identity follows from Jacobi's formula and cyclicity:

\[
\frac{d}{dt}\det M=\det M\,[\operatorname{Tr}G_L+\operatorname{Tr}G_R].
\]

Hermitian generators have real traces. Integrating gives a strictly positive real factor multiplying the initial determinant, so its phase is conserved continuously modulo 2 pi. No commutation of generators at different times is needed. The assumptions are differentiable invertible M and suitable integrability of the generators. This is a sufficient algebraic class; it has not been shown to contain the physical finite thresholds of a complete model.

The perturbation by `i epsilon E11` correctly demonstrates that generic complex perturbations can leak determinant phase. It does not show that a specific symmetry-protected ultraviolet model permits that perturbation. The note preserves this distinction.

## 4. Binary-word reality: passes, with a direct proof

For two Hermitian letters, conjugating a trace reverses the word and cyclic rotations preserve its trace. The finite combinatorial claim can be checked without any matrix computation:

For a word of length at most five, one letter occurs at most twice. If it occurs zero or once, reversal is clearly a rotation. If it occurs exactly twice, write the circular word as two occurrences of that letter separated by two runs of the other letter. Reversal exchanges the run lengths, and rotating to start at the other occurrence does the same. Therefore the reverse is a cyclic rotation in every case.

At length six, the word AABABB has three occurrences of each letter and is not cyclically equivalent to its reversal. An independent necklace-canonicalization implementation found 0 exceptions for lengths 1 through 5 and 12 words at length 6, agreeing with the script. The given matrices make the exceptional traces non-real. The statement is dimension-independent for the lower-degree reality assertion; existence of a non-real example at length six uses the explicit three-dimensional matrices.

### Clarification needed for physics

The lemma establishes reality of individual traces. It implies reality of a polynomial combination only when its scalar coefficients are real, or have independently established CP-even phase properties. A complex scalar Wilson coefficient can create an imaginary singlet even when each trace is real. "Bounded analytic coefficients" alone is insufficient. The physical selection-rule discussion should explicitly include real CP-even coefficients and the allowed invariant structures. Word length also does not determine loop order, as the note already states.

## 5. Cubic three-source example: algebra correct, flavor interpretation needs a shared representation

The exact identity

\[
\operatorname{Im}\operatorname{Tr}(A H_u H_d)=282
\]

is correct as matrix algebra. However, the note introduces `Md=Y_d A`, with A a normalization matrix for a right-handed down-quark kinetic term. In that interpretation, A lives in the right-handed down flavor space, while `Hu=Mu Mu†` and `Hd=Md Md†` transform in the common left-handed flavor space. Their numerical 3x3 size does not by itself permit a basis-invariant trace product.

A targeted check exhibits the issue. Apply the common left-handed rephasing `U_L=diag(i,1,1)` with the right-handed down basis unchanged. Then A is unchanged and both H matrices transform as `H -> U_L H U_L†`. The proposed cubic imaginary trace changes from **282 to -966**. It therefore is not an invariant of that physical flavor realization.

Two ways to state the valid result are available:

1. Label the triple `(A,Hu,Hd)` as an abstract algebraic illustration only, without identifying its trace with a physical flavor singlet in the kinetic construction.
2. Introduce a genuinely common-left-space Hermitian spurion. For example, with `Y_d=diag(1,3,7)`, define `T=Y_d A Y_d†`. It transforms as `T -> U_L T U_L†` and the illustrative invariant becomes `Im Tr(T Hu Hd)=8112`, unchanged by the same rephasing. Whether T is an independent allowed source in a physical matching expansion still requires a model and cannot be inferred from this algebra.

The broad warning remains valid: three Hermitian spurions in the same conjugation representation can generate an imaginary trace at cubic order. The note should keep that condition explicit.

## 6. Code and scope observations

The cutoff script evaluates 36 parameter combinations, consistent with the note. It sets high precision, reports when the truncated partition is negative, and does not take a real logarithm of negative values. Its finite numerical comparison is not represented as a proof checker. The flavor script performs exact SymPy arithmetic and separates the dimension-independent word enumeration from its particular matrix example.

The current programs do not calculate a QCD vacuum, neutron dipole moment, quark fit, all-loop correction, or ultraviolet matching. The package does not claim otherwise. No broad novelty or physical-model assessment was repeated in this audit.

Independent spot-check outputs are in `audit_results.json`. The authors' source files were not edited by this audit.
