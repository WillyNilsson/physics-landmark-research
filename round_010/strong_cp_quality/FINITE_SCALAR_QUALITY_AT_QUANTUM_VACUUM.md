# Finite scalar quality at the certified one-loop vacuum

12 December 2026. Direction: Willy Nilsson. Derivation, implementation and
internal review: ChatGPT, GPT-6 Astra Pro.

## 1. Completed result and its physical scope

For every coefficient choice in the frozen all-degree scalar-potential
quality box, and every coherent parameter value
\(0.1\leq\delta\leq1\), the one-scalar-exchange **full direct matching
functional**, evaluated at the certified one-loop vacuum, obeys

\[
\boxed{|\theta_{\rm scalar}^{\rm direct}|<4.07\times10^{-11}.}
\tag{1}
\]

The exact computed upper bound is 4.064928835308836...e-11. The verifier
compares fractions before displaying this decimal. This result includes
arbitrarily many scalar Hessian insertions within that one exchanged scalar
propagator. It also includes the quality-induced vacuum displacement, the
change in renormalizable fermion masses, their diagonalization matrices,
and the corresponding mass-basis Yukawa vertices. It is not a first-order
expansion in scalar quality.

The scalar fluctuation matrix is the same normalized tree-plus-quality
matrix used in round009, in background R-xi gauge with xi=1. The vacuum is
the local minimum of the stated one-loop constant-background potential,
including the complete scalar-quality fluctuation determinant and the
fixed quality-zero finite conditions. The new estimate applies to those
vacua, which satisfy **both** the original coordinate enclosure and the
new delta-squared weighted enclosure below. It is not asserted for every
arbitrary point of the old Cartesian box.

The scalar coefficient box contains independent real coefficients of
magnitude at most one multiplying every ordinary-CP-even,
gauge-invariant, derivative-free potential operator of dimension at least
five. It includes CP-prime-odd operators. Dimensions five and six are
explicitly enumerated, with 17 and 61 operators; the remaining degrees
are bounded by the frozen convergent tail. The cutoff is
\(2.4\times10^{18}\) GeV, the subtraction scale is \(M_F=100\) TeV,
and the selected renormalizable boundary is unchanged. These hypotheses
are inherited from the [round009 vacuum proof][vacuum].

Equation (1) is a completed scalar-quality matching class. Higher-dimensional
colored-fermion mass or Yukawa operators inside loops, derivative operators,
the next radiative matching order, a two-loop vacuum, running, pole
observables, and generic ultraviolet renormalizable boundary values remain
outside it. Keeping all powers of scalar quality in this one-exchange
functional does not sum all Feynman-loop orders. The present result is
neither a total-angle certificate nor a solution of PC-2.

In the direct-diagram convention this one-exchange kernel has two Feynman
loops, counting the anomalous colored loop. The separately specified
vacuum is computed from a one-loop effective potential. Evaluating the
matching functional at that vacuum does not supply all terms at the next
matching loop order.

The numerical comparison is useful:

| Parameter interval | Certified direct scalar bound |
| --- | ---: |
| \(0.1\leq\delta\leq1\) | \(4.07\times10^{-11}\) |
| \(0.5\leq\delta\leq1\) | \(1.05\times10^{-11}\) |
| \(\delta=1\) | \(6.73\times10^{-12}\) |

The broad interval already passes (1). The narrower calculations are
additional certified benchmarks, not replacements chosen to hide a failure
of the broad result.

## 2. Why the full direct kernel remains necessary

For squared fermion masses x,y and scalar mass squared s, use

\[
K_{xy}(s)=I_{(2;2)}(x;y;s)
 +\bar I_{(3;1)}(x;y;s)+\bar I_{(1;3)}(x;y;s).
\tag{2}
\]

This is the ordered-flavor-sum symmetrization of the full direct
\(G\widetilde G\) matching kernel in Banno et al., equation 3.28 [1].
The scalar-independent mass-counterterm subtraction is their equation
3.5. No zero-momentum quark mass-phase kernel is substituted for (2).

The [round010 kernel proof][kernel] strengthens the previously derived
positive integral to

\[
0<-sK'_{xy}(s)\leq
\frac12\left(\frac1{\sqrt x}+\frac1{\sqrt y}\right)^2.
\tag{3}
\]

It also proves the finite matrix version. Suppose the reference positive
scalar matrix A commutes with the real parity J and endpoint scaling S.
For an arbitrary real symmetric total perturbation E, set

\[
B=A^{-1/2}EA^{-1/2},\quad
E_o=(E-JEJ)/2,\quad
\eta\geq\|SBS^{-1}\|<1,\quad
r_o\geq\|SA^{-1/2}E_oA^{-1/2}S\|.
\]

Then the odd part of the complete finite kernel is bounded by the
right side of (3) times \(r_o/(1-\eta)^2\). The proof expands positive
resolvent differences about A, sums the two insertion chains, and keeps
S on the two external scalar legs. Neither E nor A+E needs to commute
with S. This resolves the portal noncommutation left open by round009.

If the scalar-index Yukawa vectors are \(y_{ij}=Sz_{ij}\), with
\(Jz_{ij}=\overline{z_{ij}}\), the resulting direct-theta inequality is

\[
|\theta_{\rm scalar}^{\rm direct}|\leq
\frac{r_o}{32\pi^2(1-\eta)^2}
\sum_{i,j}\left(\frac{m_i}{m_j}+\frac{m_j}{m_i}+2\right)
\|z_{ij}\|_2\|z_{ji}\|_2.
\tag{4}
\]

The following sections prove every additional hypothesis needed to use
(4) at the moving vacuum. In particular, the fermion masses in (4) are
the changed masses; no fixed-reference mass or vertex approximation is
made.

## 3. An exact moving phase frame

Use the frozen gauge-slice coordinates

\[
t=(h,x,c,a,b,p,q),\quad
t_*=(1,1,1,1,0,0,-1),
\]

with \(\eta_1=U(a+ib)\) and \(\eta_2=U(p+iq)\). Define positive radii
and unit phases by

\[
a+ib=r_1z_1,\qquad q-ip=-r_2z_2,
\qquad |z_1|=|z_2|=1.
\tag{5}
\]

In MF units, the active five-state down mass matrix is

\[
M_{\rm lab}(t)=
\begin{pmatrix}
m_1h&0&0&0&0\\
0&m_2h&0&0&0\\
0&0&dx&-ur_1z_1&-ur_2z_2\\
fx&0&0&1&0\\
0&fx&0&0&1
\end{pmatrix}.
\tag{6}
\]

Here \(f=0.1\), \(u=\sqrt{U^2}\), d and \(m_{1,2}\) are the
unchanged normalized reference parameters. The coherent delta scaling
has canceled between each renormalizable singlet VEV and its coupling.

Apply the **same** unitary matrix on the left and right colored fermions,

\[
V=\operatorname{diag}(z_1^{-1},z_2^{-1},1,z_1^{-1},z_2^{-1}).
\]

Then \(M(t)=V^\dagger M_{\rm lab}(t)V\) is the real matrix obtained
from (6) by setting both z factors to one. This is a vectorial rephasing,
so it adds no anomalous axial mass phase. Its determinant remains
\(m_1m_2d\,h^2x>0\).

Rotate the two canonical eta fluctuation planes by

\[
R_1=\begin{pmatrix}a/r_1&-b/r_1\\b/r_1&a/r_1\end{pmatrix},\qquad
R_2=\begin{pmatrix}-q/r_2&-p/r_2\\p/r_2&-q/r_2\end{pmatrix}.
\tag{7}
\]

The complete twelve-dimensional R is the identity on the other fields.
At each background these are **constant linear changes of fluctuation
basis**. The calculation does not differentiate a field-dependent polar
coordinate chart, which would introduce different Hessian terms.

The corresponding canonical Yukawa matrices are exactly the reference
ones after these two changes of basis. Their seven nonzero directions
are Higgs radial, X radial, X phase, and the four eta components. The
Higgs derivative is its original constant derivative, rather than a
mass matrix divided by an unchanged reference VEV after inserting h.
X and eta derivatives are likewise constant. The change to mass-basis
vertices comes entirely from the real singular-vector matrices of M(t).

In the full scalar order the relevant even indices are
\([2,4,6,8,11]\), and the relevant odd indices are
\([5,7,9,10]\). Even vertices are real and odd vertices are purely
imaginary. Real left and right diagonalization matrices preserve this
property. The chi vertices vanish but its scalar mixing is retained.
Thus \(Jz_{ij}=\overline{z_{ij}}\) holds at every allowed background,
not only at the reference point.

Every scalar-potential operator depends on the one Higgs doublet through
\(H^\dagger H\). At a neutral real Higgs background its charged and
neutral-phase components have no mixed Hessian entry with the active
neutral block. The ordinary up and decoupled bottom neutral Yukawa
couplings are aligned with their masses and give real products. Charged
one-exchange endpoints give real mass factors times \(|V_{ij}|^2\),
including after the rephasing (5). They therefore do not add an omitted
CP-odd scalar contribution to (4). The nonzero bound needs only the
five-state down block and the separate colored exotic.

The symbolic program `audit_moving_frame.py` independently checks (5)–(7),
all seven vertex transformations, the real determinant, and a nontrivial
exact rational unitary fixture.

## 4. Transporting the light and heavy fermion eigenvectors

A crude absolute matrix perturbation estimate would compare a heavy-scale
mass perturbation to the smallest light squared-mass gap. That estimate
is needlessly large. The real mass matrix instead has the exact factorization

\[
M(t)=D_LM_0D_R,
\]

\[
D_L=\operatorname{diag}\!\left(
\frac h{xr_1},\frac h{xr_2},1,\frac1{r_1},\frac1{r_2}\right),
\quad
D_R=\operatorname{diag}(xr_1,xr_2,x,r_1,r_2).
\tag{8}
\]

All diagonal entries are positive and close to one. Their interval extrema
give multiplicative singular-value bounds by the minmax theorem. The
five resulting mass intervals remain disjoint. The reference singular
masses in MF units are approximately

\[
2.22654\times10^{-8},\quad4.41829\times10^{-7},\quad
0.0300253,\quad1.00499,\quad1.05233.
\]

Let \(M_0=U_0\Sigma V_0^T\), \(M(t)=U'\Sigma'V'^T\), and
\(C=U_0^TU'\), \(D=V_0^TV'\). Define the reference-basis matrices

\[
\begin{array}{ll}
A_L=U_0^T(I-D_L^{-1})U_0,& Z_L=U_0^T(D_L-I)U_0,\\
B_R=V_0^T(D_R-I)V_0,& W_R=V_0^T(I-D_R^{-1})V_0.
\end{array}
\]

The two exact decompositions of \(M(t)-M_0\) and its transpose give

\[
C\Sigma'-\Sigma D=A_LC\Sigma'+\Sigma B_RD,
\]

\[
D\Sigma'-\Sigma C=W_RD\Sigma'+\Sigma Z_LC.
\tag{9}
\]

For \(i\ne j\), eliminate the other overlap to obtain

\[
[(m'_j)^2-m_i^2]C_{ij}
=(m'_j)^2(A_LC)_{ij}
 +m_im'_j[(B_R+W_R)D]_{ij}
 +m_i^2(Z_LC)_{ij},
\tag{10}
\]

and the analogous equation for D. Every coefficient in (10) can be
bounded using the positive diagonal intervals and the certified reference
eigenvectors. The diagonal overlaps obey \(|C_{jj}|,|D_{jj}|\leq1\).
For each fixed j, the other eight absolute overlaps therefore satisfy
an affine nonnegative inequality \(v\leq b+Kv\).

The largest row norm of these five overlap matrices is below
\(2.079\times10^{-5}\). The verifier constructs an exact positive
supersolution and checks it entry by entry. It follows that
\(|U'^TY_aV'|\) is bounded by the product of the overlap envelopes and
the reference Yukawa envelopes. This step preserves the small
light-to-heavy entries that a single unstructured norm would obscure.

Using those envelopes and the shifted mass intervals gives

\[
\sum_{i,j}\left(\frac{m_i}{m_j}+\frac{m_j}{m_i}+2\right)
\|z_{ij}\|\|z_{ji}\| <338.505.
\tag{11}
\]

The value is 338.50427638134073..., including exactly four from the
separate exotic. Its two X vertices have total squared norm one at
delta=1; \(m_i/m_i+m_i/m_i+2=4\), independently of its changed mass.
For comparison, the older sum without the +2 is bounded by
332.51553309646306..., only slightly above its reference value.

Numerical eigensolvers supply reference bases only. Rational orthogonality,
spectral-residual and mass-gap bounds, inherited from the round009 helper,
certify those bases. Every transformed vertex is enlarged by the explicit
basis error before it enters (11).

## 5. A coherent weighted enclosure of the vacuum displacement

The original unweighted coordinate enclosure is retained:

\[
|t-t_*|\leq e,
\]

with the exact fraction vector stored in round009. Its displayed values
are \(e_h=1.485853\times10^{-5}\), \(e_x=3.207303\times10^{-9}\),
\(e_c=3.255784\times10^{-11}\), and eta component bounds near
\(1.1\times10^{-9}\). These largest shifts occur near the small-delta
end of the coherent family. Multiplying them by the largest Yukawas at
delta=1 would lose a useful correlation.

Write \(P_\delta\) for the frozen tree inverse Hessian in chart
coordinates. The exact scaling is

\[
P_\delta=\operatorname{diag}(1,\delta^2,\ldots,\delta^2)P_1.
\tag{12}
\]

For the gradient map \(\mathcal T_\delta\), the old derivative envelope
K is recomputed by the frozen round009 algorithms, including scalar
quality inside the loop determinant. Its weighted contraction is still
below 0.373453 on the same local box. The fixed quality-zero finite
conditions cancel the baseline center tadpoles. Only the classical
quality source and the change to the scalar loop gradient remain in
\(\mathcal T_\delta(t_*)-t_*\).

At a vacuum fixed point, multiply the componentwise gradient-map
inequality by delta squared:

\[
\delta^2|t-t_*|\leq b^{(2)}+K\,\delta^2|t-t_*|.
\tag{13}
\]

For a finite potential monomial with \(n_s\) singlet fields, the
classical source scales as \(\delta^{-n_s}\) in the Higgs row and
\(\delta^{2-n_s}\) in singlet rows. Its contribution to
\(b^{(2)}\) is maximized at the proper endpoint after multiplying by
delta squared, before summing independent coefficients.

For the full scalar loop difference, use the round009 uniform inequality

\[
|\partial_a\Delta\Phi|\leq
L\|E\|_F(\|A_a\|_F+\|E_a\|_F)
 +F_H\|(E_a)_{HH}\|_F+F_S\|(E_a)_{SS}\|_F.
\tag{14}
\]

The relevant row weight in \(\delta^2P_\delta\) is delta squared
for H and delta to the fourth for singlets. Each norm is bounded with
that power inserted. For a product of two norms, split the weight evenly
between them. For example,

\[
\delta^4\|E\|_F\|E_a\|_F
=\|\delta^2E\|_F\|\delta^2E_a\|_F.
\]

Every canonical Hessian entry of a finite monomial has exponent
\(\delta^{r_s-n_s}\), where \(r_s\) counts its two canonical
singlet legs. Chart differentiation leaves that exponent unchanged.
The new source code uses these exponents for powers 1, 2 and 4. The
already uniform all-degree tail is kept unchanged; multiplying it by
a nonnegative power of delta cannot enlarge it.

Applying the loop factor and \(|P_1|\) produces a rational
\(b^{(2)}\). Iterating its nonnegative affine map from the old box
gives v, with the exact supersolution check
\(b^{(2)}+Kv\leq v\). Consequently every certified vacuum also obeys

\[
\delta^2|t-t_*|\leq v.
\tag{15}
\]

On the broad interval the new values, rounded upward, are:

| Coordinate | Bound on \(\delta^2|t_i-t_{*i}|\) |
| --- | ---: |
| h | 1.495815e-7 |
| x | 8.836249e-12 |
| c | 1.031556e-13 |
| a | 6.368907e-12 |
| b | 6.182959e-12 |
| p | 6.182959e-12 |
| q | 6.368907e-12 |

Equation (15) is a consequence of the same one-loop vacuum equation. It
does not assume that arbitrary points of the old box have this stronger
bound. The separate interval calculations change only the endpoint used
to maximize these weighted sources; they keep the same certified K.

## 6. The complete moved scalar matrix and its odd part

Let \(A_0=A(t_*)\) be the quality-zero reference scalar matrix. In the
moving fluctuation frame the matrix entering the exchanged propagator is

\[
A_0+E_{\rm tot}(t,\delta)
=R(t)^T[A(t)+E_q(t,\delta)]R(t).
\tag{16}
\]

The reference A0 has no Higgs-singlet portal and commutes with both J and
\(S_\delta=\operatorname{diag}(I_H,\delta I_S)\). The eta rotations
also commute with S. No such commutation is imposed on the right side
of (16).

The old A(t) is a matrix polynomial of degree two on the chart:

\[
A(t)-A_0=\sum_i A_i\Delta t_i
 +\frac12\sum_{ij}A_{ij}\Delta t_i\Delta t_j.
\]

Use e to bound its ordinary entries. Use v in one factor to bound
\(\delta^2[A(t)-A_0]\), taking the smaller of
\(v_ie_j\) and \(e_iv_j\) for a quadratic monomial. Only the singlet
baseline block can contribute to the odd sector, where
\(S E S=\delta^2E\).

For \(Q=R-I\), the off-diagonal entries of each eta plane satisfy
\[
|Q_{12}|\leq e_{\rm angle}/(1-e_{\rm radial}),
\]
and the diagonal difference satisfies
\[
|Q_{11}|\leq e_{\rm angle}^2/[2(1-e_{\rm radial})^2].
\]
Their delta-squared versions replace one angular factor by its component
of v. The exact identity

\[
R^TA_0R-A_0=Q^TA_0+A_0Q+Q^TA_0Q
\tag{17}
\]

then bounds all rotation contributions, including quadratic terms.

For the explicit quality matrix, each entry of
\(S_\delta E_qS_\delta\) has exponent
\(\delta^{2r_s-n_s}\). The finite operators are maximized entry by
entry over the same delta interval and the old field box; the uniform
tail is retained. Multiplication by the entrywise envelope of R bounds
the rotated matrix, including leakage from its even part into its odd
part. Thus no first-order phase or insertion approximation appears in
(16)–(17).

A rational proposed inverse square root T certifies the relative norms
through

\[
\|T^TA_0T-I\|_F\leq\epsilon<1.
\]

For the full perturbation its transformed Frobenius envelope gives
\[
\|A_0^{-1/2}E_{\rm tot}A_0^{-1/2}\|\leq\rho
<0.000139470.
\tag{18}
\]

The sufficient weighted similarity estimate is
\(\eta\leq\rho/\delta_{\min}\); hence
\(\eta<0.00139470\) over the broad interval. Positivity and the
finite-insertion convergence therefore hold uniformly.

For the odd part, T is projected to the exact J-block structure before
its congruence error is certified. The symmetric odd matrix has form
\(\begin{pmatrix}0&C\\C^T&0\end{pmatrix}\), whose operator norm is
\(\|C\|\). Bounding only one rectangular block by its Frobenius norm
avoids an unnecessary factor of square root two. The exact result is

\[
r_o\leq3.778207408049910\ldots\times10^{-11}.
\tag{19}
\]

As diagnostics, the separately bounded baseline displacement/rotation
part has relative odd norm 3.428725947105579...e-11, and the explicit
quality part 7.270313587551927...e-12. These two norm bounds need not add
sharply: the certificate forms their entrywise sum and takes the norm
afterward. The shifted-vacuum contribution is material; replacing it
with another copy of the reference explicit insertion would miss it.

Substituting (11), (18) and (19) in (4), and using the exact rational
bound \(\pi>3.14\) checked by the inherited Machin-series certificate,
gives (1).

## 7. What changed from round009

Round009's optional result was linear in an explicit quality Hessian
with all masses and vertices fixed. It proved a different upper bound,
4.35e-11, and correctly left vacuum motion and repeated insertions open.
The new result closes those two gaps for the specified scalar class.
The smaller final number does not mean omitted terms were discarded:
the kernel inequality is stronger, coherent delta correlations are
retained, and the odd matrix norm is tightened.

An initial valid majorant used the old vacuum enclosure without its
delta correlation, the older kernel constant, and a full Frobenius norm.
It gave 3.55229196120739...e-8. The verifier reproduces it in
`unweighted_vacuum_diagnostic.json`. Such a large upper bound does not
prove a large physical amplitude. It records why that approach could
not establish the desired small scalar contribution.

The field rephasing also explains why no additional derivative of the
kernel with respect to the changing fermion masses is required here.
For **every** shifted real M(t), the J-even reference scalar kernel gives
zero imaginary contraction. The proof bounds the complete odd scalar
kernel with that point's masses and vertices directly, using a uniform
bound on their displayed sum. It never differentiates or freezes the
fermion spectrum.

## 8. Reproduction and remaining obligations

From the repository root:

```bash
python round_010/strong_cp_quality/verify_shifted_scalar_quality.py
python round_010/strong_cp_quality/audit_moving_frame.py
```

The first program reuses read-only frozen round008/009 algorithms and
recomputes the source and derivative enclosures. It writes the three
exact certificate cases, transported fermion bounds, scalar congruence
bounds, the weighted vacuum supersolutions, and source hashes. The
second program is an independent symbolic audit of the moving-frame
and singular-vector algebra. The kernel proof and its analytic-integral
audits are in the sibling `strong_cp_kernel` directory.

The remaining fermionic-quality loop problem is genuinely different:
generic higher-dimensional mass/Yukawa entries need not admit the real
five-state form (6), the fixed neutral parity, or factorization (8).
Their independent coefficient boxes must be inserted into fermionic
determinants and matching diagrams with their own bounds. The known
tree mass/topological quality envelope remains a tree contribution,
even when evaluated at the present one-loop vacuum. It must not be added
to (1) and labeled a completed physical strong angle while those terms
and the other radiative classes remain open.

## Sources and attribution

1. T. Banno, J. Hisano, T. Kitahara and N. Osamura, *Closer look at the
matching condition for radiative QCD theta parameter*, arXiv:2311.07817v2,
28 February 2024, <https://arxiv.org/html/2311.07817v2>, equations 3.5,
3.28 and Appendix A. Reopened and checked on 12 December 2026. Used for
the direct matching kernel and subtraction, not as a proof of the new
vacuum or finite-insertion bounds.
2. [Round009 scalar-quality one-loop vacuum theorem][vacuum] and
[reference linear direct insertion][reference], together with their
frozen exact verifiers. These specify the benchmark, coefficient box,
normalization, canonical Hessians and existing vacuum enclosure.
3. [Round010 finite weighted kernel theorem][kernel]. This companion
derivation proves the stronger kernel inequality and the noncommuting
finite-insertion result used in (3)–(4).

No historical novelty certification is claimed for diagonal relative
perturbation bounds, phase-frame transport, or resolvent methods. The
new completed work is their explicit quantitative connection for this
declared model and coefficient box.

[vacuum]: ../../round_009/strong_cp_quantum_quality/SCALAR_QUALITY_INSIDE_ONE_LOOP.md
[reference]: ../../round_009/strong_cp_quantum_quality/optional_quality_theta/REFERENCE_SCALAR_THETA.md
[kernel]: ../strong_cp_kernel/FINITE_WEIGHTED_KERNEL.md
