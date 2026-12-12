# A direct-theta bound for explicit scalar-quality insertions at the reference background

**Optional round009 continuation. 12 December 2026. Direction: Willy Nilsson.
Derivation and implementation: ChatGPT.**

## 1. Precisely bounded contribution

This calculation proves

\[
\boxed{|\theta^{(1)}_{\mathrm{explicit\ scalar\ quality}}|
<4.35\times10^{-11}.}
\tag{1}
\]

The superscript means **first order in the scalar-potential quality Hessian**.
The fermion masses, their Yukawa vertices, and the reference scalar
fluctuation matrix are held at the aligned reference background of the
frozen vacuum certificate. The estimate is uniform over the same independent
real all-degree scalar-potential coefficient box and over
\(0.1\leq\delta\leq1\). It uses the full direct \(G\widetilde G\) matching
kernel of Banno et al. [1], rather than replacing that kernel by a
zero-momentum quark mass phase.

This is a bound on a specified additional graph class. It does **not** bound
the change from moving the vacuum, changing the fermion masses or Yukawa
vertices, or taking higher powers of the scalar insertion. It must not be
reported as a complete quality-induced radiative angle or added to a purported
total-theta certificate. The previously frozen quantum-vacuum result is
unchanged.

## 2. Positive representation for the full direct kernel

For positive squared fermion masses x,y and scalar mass squared s, define

\[
K_{xy}(s)=I_{(2;2)}(x;y;s)
 +\bar I_{(3;1)}(x;y;s)+\bar I_{(1;3)}(x;y;s).
\tag{2}
\]

This is the symmetrized kernel in [1, equation3.28]. The symmetrization is
valid under the ordered fermion-flavor sum. The scalar-independent
subtraction in [1, equation3.5] drops out on differentiation in s. Wick
rotation of the convergent differentiated integrals gives

\[
-K'_{xy}(s)=\int_{p,q}^{E}
\frac{(16\pi^2)^2}{[(p+q)^2+s]^2}
\left[
\frac1{(p^2+x)^2(q^2+y)^2}
+\frac1{(p^2+x)^3(q^2+y)}
+\frac1{(p^2+x)(q^2+y)^3}
\right]>0.
\tag{3}
\]

The measure contains the usual two factors \(d^4p/(2\pi)^4\). All three
terms of the direct kernel are retained. The derivative is ultraviolet
finite and strictly positive after the minus sign for every positive x,y,s.

Introduce Schwinger parameters u,v,w on the simplex. Their common
denominator is \((uv+uw+vw)^2(ux+vy+ws)^2\). The numerator combines to

\[
uvw+\tfrac12u^2w+\tfrac12v^2w
=\tfrac12w(u+v)^2.
\]

Set \(u=(1-w)t\), \(v=(1-w)(1-t)\), and then
\(r=w/(1-w)\). The result is the useful exact formula

\[
\boxed{
-K'_{xy}(s)=\frac12\int_0^1dt\int_0^\infty dr\,
\frac{r}{[r+t(1-t)]^2[tx+(1-t)y+sr]^2}.}
\tag{4}
\]

This positive representation avoids dilogarithmic cancellations and is
valid without a hierarchy among the masses.

### A uniform kernel inequality

For \(0\leq t\leq1/2\), use
\(t(1-t)\geq t/2\) and \(tx+(1-t)y\geq y/2\). Extending that t integral to
infinity gives

\[
\begin{split}
\frac12\int_0^{1/2}dt\int_0^\infty dr\,
\frac{r}{[r+t(1-t)]^2[tx+(1-t)y+sr]^2}
&\leq \frac12\int_0^\infty dr\frac1{(y/2+sr)^2}
 \int_0^\infty dt\frac{r}{(r+t/2)^2}\\
&=\frac2{sy}.
\end{split}
\]

The other half of the interval exchanges x and y. Hence

\[
\boxed{0<-sK'_{xy}(s)\leq2(1/x+1/y).}
\tag{5}
\]

The constant is conservative. Unlike a light-mass expansion, (5) covers
equal, hierarchical and inverted masses with the same inequality.

## 3. The matrix-function version

Let A be the strictly positive scalar mass-squared matrix, in units of MF².
For a real symmetric insertion E, the derivative of (2) is the linear map
\(DK_{xy,A}[E]\). Equation(3), with its scalar propagator replaced by
\((\ell^2I+A)^{-1}\), shows that

\[
-DK_{xy,A}[E]
=\int d\nu_{xy}(\ell)\,
(\ell^2I+A)^{-1}E(\ell^2I+A)^{-1},
\tag{6}
\]

where the measure is positive. The scalar-independent ultraviolet
subtractions do not enter this convergent derivative. Thus minus DK is an
order-preserving map on symmetric matrices. If

\[
-rA\preceq E\preceq rA,
\]

then positivity of (6), followed by (5) in the eigenbasis of A, gives

\[
\boxed{\|DK_{xy,A}[E]\|_2\leq2r(1/x+1/y).}
\tag{7}
\]

No commutation of A and E is assumed.

For each pair of positive fermion masses m_i,m_j, let the scalar-index
column \(y_{ij}\) collect all canonical Yukawa vertices. Generalizing [1,
equation3.28] to a scalar matrix by spectral decomposition gives

\[
\theta^{(1)}=
\frac1{16\pi^2}\sum_{i,j}m_i m_j\,
\operatorname{Im}\{y_{ij}^{T} DK_{m_i^2m_j^2,A}[E]y_{ji}\}.
\tag{8}
\]

The scalar derivative is symmetric in its scalar indices. Consequently the
ordered i,j sum uses the symmetrized kernel(2), with no extra multiplicity.
All masses in (8) can be expressed in MF units because the dimensions cancel.
Equation(7) implies

\[
|\theta^{(1)}|\leq\frac r{8\pi^2}\,
\sum_{i,j}\left(\frac{m_j}{m_i}+\frac{m_i}{m_j}\right)
\|y_{ij}\|_2\|y_{ji}\|_2.
\tag{9}
\]

This is a direct-matching inequality. It does not substitute a quark
self-energy or a guessed order-one coefficient for any term of (2).

## 4. Which insertion and vertices enter

At the aligned reference point the down and exotic masses can be made real
by the fixed vectorial rephasing used in the earlier rounds. Their neutral
scalar vertices have definite CP-prime character: each is real or purely
imaginary. The baseline scalar matrix A commutes with the same scalar
parity. Only the even/odd block of E can contribute to the imaginary part of
(8) at first order.

In the full twelve-coordinate ordering, the potentially relevant even
indices are [2,4,6,8,11], while the odd indices are [5,7,9,10]. These include
the Higgs radial direction and all singlet directions. The chi vertices are
zero, but chi mixing is retained in A and E.

The neutral Higgs phase and charged Higgs components do not mix into this
block. Every gauge-invariant scalar-potential operator depends on the one
doublet through H-dagger H. At the neutral real Higgs reference, its mixed
derivatives with a charged or neutral-phase Higgs direction vanish. The
zero hypercharge/new boundary mixing keeps the same separation in A.
The one-exchange charged-scalar products are real, and the up/bottom neutral
products cannot close through this even/odd insertion. Hence only the
active five-state down block and the exotic colored Dirac fermion need
enter (9). This is an exact support statement for the reference calculation,
not an omission based on their numerical Yukawa sizes.

### Uniform coherent delta scaling

All reference masses and A are independent of delta in the coherent family.
Every singlet Yukawa vertex scales by delta; Higgs Yukawa vertices are fixed.
Let S_delta be diagonal in scalar-index space, equal to one on the Higgs
coordinates and delta on the singlets. Since A has no baseline Higgs/singlet
portal, S_delta commutes with A and its resolvents. Thus

\[
S_\delta DK_A[E_\delta]S_\delta
=DK_A[S_\delta E_\delta S_\delta].
\tag{10}
\]

The Yukawa vectors in (9) may therefore all be evaluated at delta=1 if E is
replaced by the effective insertion in (10). This avoids combining the
largest quality insertion and largest Yukawas at incompatible parameter
values.

For a finite potential monomial with n_s singlet fields and r_s canonical
singlet derivatives among its two legs, the ordinary Hessian entry scales
as delta^(r_s-n_s). The two endpoint factors in (10) change this to
delta^(2r_s-n_s). The verifier chooses the appropriate endpoint of [0.1,1]
for every such entry before summing absolute coefficient bounds. It uses
the actual full twelve-coordinate Hessian polynomials of all78 finite
operators from the frozen vacuum verifier. Its all-degree tail is already
uniform in delta, and the additional endpoint rescalings have norm at most
one, so that tail remains conservative.

The existing field box is used to overbound the insertion entries. The
reference scalar matrix and fermionic data in (8) are nevertheless held
fixed: borrowing an insertion envelope valid on a larger field box does
not establish a moving-vacuum matching result.

## 5. Exact rational numerical certificate

A proposed rational matrix T approximates A^(-1/2). The verifier checks

\[
\|T^TAT-I\|_F\leq\epsilon<1,
\]

including the interval errors of A. If the entrywise nonnegative matrix B
bounds the effective CP-odd insertion, then

\[
\|T^T E T\|_F\leq\||T|^T B|T|\|_F=e,
\qquad r=\frac e{1-\epsilon}
\tag{11}
\]

proves the required Loewner bounds. The measured congruence error is below
2.52e-29. The outward rational result is

\[
r=1.0281776063872517\ldots\times10^{-11}<1.02818\times10^{-11}.
\]

The two fermion singular-vector matrices are proposed separately from MM^T
and M^TM, then validated with rational orthogonality and spectral residuals.
If the exact matrix lies within d of the polar-orthogonalized proposal and
the proposed eigenvalue gap is g with 4d<g, the signed eigenvector distance
is bounded by 4d/g, plus the polar error. This follows by projecting an
exact eigenvector onto the other proposed eigenspaces; their denominators
are at least g-d. The left Frobenius vector error is below 2.203e-18 and the
right error below 5.053e-51. These explicit errors enlarge every transformed
Yukawa magnitude. Square-root intervals enclose every positive singular
mass. Independent sign choices for left and right vectors do not affect
these absolute bounds.

The five-state down vertices used are H radial, X radial, X phase, and the
four eta real/imaginary derivatives, all canonically normalized. The exotic
fermion contributes exactly2 to the sum in (9) at delta=1. The final bound is

\[
\sum_{i,j}\left(\frac{m_j}{m_i}+\frac{m_i}{m_j}\right)
\|y_{ij}\|_2\|y_{ji}\|_2
<332.502.
\]

Using the conservative rational loop factor based on pi>3.14 gives

\[
|\theta^{(1)}|\leq4.334229014213664\ldots\times10^{-11}
<4.35\times10^{-11}.
\]

The final inequality and the displayed bounds on r and the Yukawa sum are
exact fraction comparisons in `verify_reference_scalar_theta.py`. Numerical
eigensolvers only propose the bases used in those comparisons.

## 6. The original sparse trace lead, and why it was not enough by itself

For the real five-state texture M, write H=MM^T, let e_D select its D row,
and e_Fj select an F row. Define the unnormalized X-radial vertex

\[
X_+=d e_De_D^T+f\sum_j e_{F_j}e_j^T,
\quad C_j=e_De_{F_j}^T,\quad C_H=P_QM/v.
\]

Exact multiplication gives

\[
(X_+M^{-1}C_j+C_jM^{-1}X_+)M^T
=\frac1F e_De_{F_j}^T H.
\tag{12}
\]

For R=(H+zI)^(-1), its trace is -z R_(Fj,D)/F. Similarly,

\[
\operatorname{Tr}[(C_HM^{-1}C_j+C_jM^{-1}C_H)M^TR]
=-\frac{f^2z}{Fv(m_j^2+z)}R_{F_jD}.
\tag{13}
\]

For (13), use the exact F-row Schur identity

\[
\left[F^2+z+\frac{f^2z}{m_j^2+z}\right]R_{F_jD}
=uF R_{DD}.
\]

These identities remove the apparent inverse-light-mass enhancement in the
corresponding one-loop mass-phase contractions. The symbolic verifier checks
them for arbitrary positive masses. They alone do not control the full
direct kernel(2). The separate positive-integral argument in sections2–5
is what permits the direct-theta bound reported here.

## 7. Reproduction and precise remaining obligations

From the repository root:

```bash
python round_009/strong_cp_quantum_quality/optional_quality_theta/verify_reference_scalar_theta.py
python round_009/strong_cp_quantum_quality/optional_quality_theta/audit_direct_kernel.py
```

The second program compares the positive integral(4) with third derivatives
of the independent analytic sunset master, at two precisions and both
ordinary and hierarchical masses. Those checks test normalization and the
three-term kernel combination; they are not the proof of the uniform
inequality(5).

To turn (1) into a quality-deformed-vacuum result, the next calculation must
include the variation of the scalar baseline matrix caused by the certified
vacuum displacement and the accompanying changes of fermion masses,
diagonalization matrices and vertices. At first order these give additional
derivative terms in (8), rather than another copy of the explicitly inserted
quality Hessian. Their common field rephasings and tadpole prescription must
be tracked consistently. A bound on the vacuum coordinates alone does not
bound these matching derivatives.

For finite insertions, positivity of the map(6) suggests integrating along a
positive scalar-matrix path. However, the endpoint rescaling in (10) was
used at the block-diagonal reference; it does not automatically commute
with a portal-deformed matrix on that path. A proof must retain this issue
or use a separate delta-dependent majorant. No finite-insertion remainder
bound is claimed in this note. Fermionic quality vertices and higher
radiative orders remain additional obligations.

## Primary source

[1] T. Banno, J. Hisano, T. Kitahara and N. Osamura, *Closer look at the
matching condition for radiative QCD theta parameter*, arXiv:2311.07817v2
(28 February 2024), <https://arxiv.org/html/2311.07817v2>. Equation3.28
provides the full scalar-exchange direct-matching kernel; equation3.5 fixes
its scalar-independent mass-counterterm subtraction; AppendixA fixes the
loop-integral normalization. The positive derivative representation, its
uniform inequality, and the present exact rational bound are derived above.
