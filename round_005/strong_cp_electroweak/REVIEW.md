# Review record

The following is internal independent-agent review, not external peer review or an official Physics Commons validation.

## Massive kernel

An independent sibling agent rederived the bubble numerator directly from

$$
C(P+Q)-PK=\frac12(P^2-PK+KQ-Q^2),
$$

and reproduced the coefficients of `b00`, `b0h`, `bhh` and the tadpole in `MASSIVE_KERNEL.md`.

The reviewer separately performed the Schwinger/Gaussian tensor average. Its symmetrized numerator gives `(3/2) P [P t(1-t)-1/S]` in four dimensions, leading to the same negative triple-parameter representation.

For the hard region, the reviewer checked

$$
P B_{12}=-(1-2\varepsilon)B_{11},\qquad
P^2 B_{22}=-2(1+\varepsilon)(1-2\varepsilon)B_{11},
$$

the resulting `2 epsilon^2 B11` factor, and the outer infrared pole `-1/(2 epsilon A B)`. The finite coefficient is consequently `-1/(AB)` with the stated loop normalization. The all-soft variable change gives `-T_h J_h` and is canceled by the identical factorized term.

The reviewer found no algebra, sign or regions error and agreed with the limits on interpreting a common positive mass as a broken-electroweak result. The script's independent parameter quadrature and the primitive provide additional checks, not replacements for the derivation.

## Neutral-exchange factorization

The parent raised the possibility that the initially listed two-neutral-Yukawa/up class was not an independent leading threshold. The field-species enumeration confirms that concern. An independent sibling agent found no counterexample under the stated monomial and exclusions: the only open word is `U,Udag,Y,S,S`, both Higgs placements leave the bridge after `Y`, and the common left factor must be applied to the full heavy/light block before the log-det subtraction.

The derivation also handles a neutral-scalar tadpole attached on the singlet side and a closed-up correction proportional to real `Tr(Hu)`. A separate exact verifier records the allowed words, bridge tests, determinant identity, loop count after adding a down-Yukawa pair, and an exact complex example of the mixed-product cancellation.

No assertion is made about excluded portals, gauge links, internal vevs, additional down-Yukawa pairs, higher-dimensional operators or every physical-theta graph. The original completion map was amended to remove the falsely independent leading class.

## Quality certificate

A read-only independent review of the parent's quality files is recorded in `QUALITY_REVIEW.md`. The sole requested clarification was the chosen exotic coupling `lambda_E=1`; the parent added it explicitly, and that issue is resolved. The all-degree tree theorem otherwise passed the checks described there. That review does not certify the quantum matching left open here.
