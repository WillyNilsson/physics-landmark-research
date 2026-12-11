# Working derivation: the two-loop portal/up-Yukawa vertex suborder

**Status: independently cross-checked, scoped renormalized vertex-sector calculation; not a bound on the physical QCD angle.**

The target is the coefficient linear in a scalar--Higgs cubic `gamma'_i s_i H†H`, linear in its scalar Yukawa `F_i`, and quadratic in `Y_u`, in the leading, unbroken-electroweak matching of the down Yukawa. There is one heavy down-type singlet vectorlike quark, of real positive mass `M`; all light fermion masses, the Higgs mass parameter, and external momenta are set to zero in the hard matching expansion. Scalar masses need not be expanded relative to `M`. The scalar Yukawa is written in the vectorlike mass basis. There are no additional UV messenger couplings in this calculation.

The dangerous candidate flavor structure is

\[
 H_uY_BM F_i\gamma'_j,\qquad H_u=Y_uY_u^\dagger,
\]

with a scalar propagator connecting `i,j`. After the determinant trace it would contain `Im Tr(Y_d^{-1} H_u Y_B M F_i)`, which is not generally zero in our aligned benchmark. Thus a small polynomial contraction cannot be used to dismiss it.

## 1. Fermion chain and the three genuine vertex graphs

For an external left doublet `Q_a`, right down singlet `d`, and external Higgs `H_h`, the open fermion chain is forced to be

\[
 Q_a\xrightarrow{U_1}u_R\xrightarrow{U_2^\dagger}Q_d
 \xrightarrow{D_3} B_R\xrightarrow{M}B_L
 \xrightarrow{F_4}d_R.
\]

First collapse the scalar propagator and cubic into a local vertex `C_5 (bar B_L d_R) H†H`, called vertex 4. Restoring the scalar propagator later is straightforward because its momentum is always the momentum of the adjacent heavy quark.

The scalar factors at the four vertices are

\[
 U_1:\epsilon_{ab}H_b^*,\quad
 U_2^\dagger:\epsilon_{dc}H_c,\quad
 D_3:H_d,\quad
 4:H_e^*H_e.
\]

Choose `epsilon_12=+1`. The external Higgs can be at vertices 4, 3, or 2. At each choice there are two possible pairings of the remaining starred and unstarred Higgs fields. One pairing is reducible or a tadpole; the other is a genuine vertex graph. Their SU(2) weights, after extracting `delta_ah`, are:

| Graph | External H | Internal Higgs edges | SU(2) contraction | Weight |
|---|---|---|---|---:|
| A | 4 | 1--3, 2--4 | `epsilon_ab epsilon_be` | -1 |
| B | 3 | 1--4, 2--4 | `epsilon_ab epsilon_hb` | +1 |
| C | 2 | 1--4, 3--4 | `epsilon_ae epsilon_eh` | -1 |

No closed fermion trace, fermion permutation, or relative closed-loop minus sign distinguishes these three graphs. The two massless propagator numerators yield the same ordered two-gamma chain. After rotational integration its scalar part is the indicated dot product; any common Wick-rotation sign is immaterial for the cancellation.

With Euclidean integration measures suppressed, and extracting the common heavy numerator `M`, their integrals are

\[
 I_A=\int_{k,p}\frac{k\cdot(k+p)}{(k^2)^2(k+p)^2}
       \frac{1}{p^2(p^2+M^2)},
\tag{A}
\]

\[
 I_B=\int_{k,p}\frac{k\cdot p}{(k^2)^2(p-k)^2}
       \frac{1}{p^2(p^2+M^2)},
\tag{B}
\]

\[
 I_C=\int_{k,p}\frac{1}{(k^2)^2(p-k)^2}
       \frac{1}{p^2+M^2}.
\tag{C}
\]

For the full renormalizable scalar theory, multiply **each** outer kernel by the same scalar propagator matrix `[(p² I+M_s²)^(-1)]_ij`. The identity below is therefore unchanged for arbitrary positive scalar masses and mixings. In a scalar mass eigenbasis the extra factor is simply `1/(p²+m_s²)`.

## 2. Exact integrand reduction, including the scaleless term

Change `k -> -k` in A. With a common denominator for the inner integrals,

\[
 -I_A+I_B-I_C
 =\int_p\frac{1}{p^2(p^2+M^2)}
 \int_k\frac{-k\cdot(k-p)+k\cdot p-p^2}
                  {(k^2)^2(p-k)^2}
 =-T\,I_0,
\tag{1}
\]

where

\[
 T=\int_k\frac{1}{(k^2)^2},\qquad
 I_0=\int_p\frac{1}{p^2(p^2+M^2)}.
\]

Again insert the scalar propagator in `I_0` for the full theory. Equation (1) is an algebraic factorization, before dimensional integration. **It is more informative than simply declaring the sum zero because `T` is scaleless in dimensional regularization.** `T` has cancelling UV and IR poles when these are separately tracked. One must not use a UV/IR cancellation as a physical matching argument without including the corresponding subtraction terms.

Take `L_Y=-bar Q Y H d+h.c.` and standard Minkowski propagators before Wick rotation. The one-loop up vertex has three Yukawa vertices, two fermion propagators, and one Higgs propagator. Its SU(2) weight is -1. After Wick rotation its correction to `Y` is `+T H_uY`. The one-loop full-theory portal vertex has three vertices and three propagators, with one heavy-fermion mass numerator; its correction is `+I_0 Y_B M F_i gamma'_j`, with the scalar propagator included in `I_0`. The five-vertex, six-propagator two-loop graphs instead have an overall **minus** multiplying the Euclidean weighted sum in (1). Thus

\[
 \delta Y_u^{\rm(vertex\ on\ }Y_d\rm)}=T H_uY_d,
 \quad \delta Y_s=I_0Y_BMF_i\gamma'_j,
 \quad \delta Y_{us}=T H_u\delta Y_s.
\tag{2}
\]

The label on the first expression means the up-induced correction **to the down Yukawa**, not the correction to the up Yukawa matrix. Equation (2) fixes relative signs; an overall redefinition of the scalar-cubic convention does not change it. The one-loop scalar hard-region contribution has the minus sign in Alves--Nishi (51),(55), because subtracting its low-energy region from the positive full integral reverses its finite hard term.

The logarithm of the down determinant at the mixed order is therefore

\[
 \mathrm{Tr}\!\left[Y_d^{-1}\delta Y_{us}
 -Y_d^{-1}(T H_uY_d)Y_d^{-1}\delta Y_s\right]=0.
\tag{3}
\]

This cancellation holds as a complex equality, before taking its imaginary part.

For the full theory the outer scalar integral `I_0` is UV and IR finite for positive `M²,m_s²`; only the inner `T` needs subtraction. Write `T=T_UV+T_IR`, without pretending that its two pole origins are individually absent. The `Y_B` up-vertex counterterm in the one-loop portal graph subtracts `T_UV H_u delta Y_s`. The ordinary `Y_d` up-vertex counterterm subtracts `T_UV H_uY_d`. Equation (3) then holds with `T_IR` replacing `T`. There is no new overall UV pole left in this monomial. This is the explicit subtraction mechanism; it also shows why the naive scaleless-zero argument alone would be insufficient.

The residual `T_IR I_0` is an infrared-sensitive Green-function contribution, **not** by itself a hard Wilson coefficient. In matching below the scalar and vectorlike thresholds it is precisely the ordinary low-energy up-vertex graph with the already matched one-loop `delta Y_s` inserted as its Yukawa coupling. Full-theory-minus-EFT matching removes that common soft contribution. The logarithmic-determinant presentation and the EFT subtraction describe the same factorization; they are not two independent effects to add.

Every step must retain **the identical d-dimensional `I_0(d)`** in the two-loop, counterterm, cross-term, and EFT expressions. Although its four-dimensional limit is finite, its `O(epsilon)` terms can multiply poles in `T`. The integrand identity proves cancellation before expanding either factor. Replacing `I_0(d)` by its four-dimensional limit in only some terms would be inconsistent.

Canonical left and right field normalizations have positive Hermitian determinants and do not independently introduce a phase. Expanding their products generates the corresponding remaining reducible cross terms. A graph reducible through a heavy fermion must nevertheless be retained when matching light fields: in particular, induced heavy-light mass mixing belongs in the **full block determinant**. Its combined up correction is harmless by the common-left-factor argument, not merely by its topology. No gamma-five trace is used, and the two-gamma algebra and equation (1) hold in `d` dimensions; there is no dropped `(d-4)` remainder in this vertex reduction.

## 3. Dimensional-integral cross-check

Let `d=4-2e`, and write

\[
 B_{11}(p)=\int_k\frac1{k^2(p-k)^2},\qquad
 B_{21}(p)=\int_k\frac1{(k^2)^2(p-k)^2}.
\]

In ordinary dimensional regularization,

\[
 p^2 B_{21}=-(1-2e)B_{11},\quad
 \int_k\frac{k\cdot(k-p)}{(k^2)^2(p-k)^2}=(1-e)B_{11},\quad
 \int_k\frac{k\cdot p}{(k^2)^2(p-k)^2}=e B_{11}.
\]

The weighted sum is `-(1-e)+e+(1-2e)=0` in arbitrary `d`. The first and third integrals have different UV/IR origins; this is why equation (1), with `T` retained, is the preferred form of the result.

## 4. What is outside this calculation

- Nonzero Higgs mass, external momentum, and electroweak-vev corrections, including `v²/M²` terms.
- Extra down-Yukawa pairs, gauge vertices, portal or scalar-Yukawa insertions, and higher-loop orders.
- CP-breaking higher-dimensional quality operators and threshold couplings of new UV messenger fields.
- Direct topological matching, chromodipoles, and other operators needed for a **total** physical-angle result.
- A general-purpose proof for every other operator or graph class. The six open-chain Higgs contractions have been enumerated, and the specified vertex-sector subtraction has been cross-reviewed. Adjacent-class arguments in the report do not constitute a complete physical-angle matching calculation.

## Primary matching source used to identify the operator

G. H. S. Alves and C. C. Nishi, *Effective description of Nelson--Barr models and the theta parameter*, arXiv:2506.03257v2, JHEP 09 (2025) 162, https://arxiv.org/html/2506.03257v2 . Their tree matching has `C_BdHH=(M_s^-2 gamma')_i F_i`; their equations (51), (55), (95)--(98) give the one-loop scalar matching, canonical normalization, and dimension-five contribution to theta running. The two-loop graph reduction above is our own calculation, not an equation attributed to that paper.
