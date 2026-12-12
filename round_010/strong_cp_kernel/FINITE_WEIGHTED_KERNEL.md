# Finite scalar deformations in the complete direct-theta kernel

12 December 2026. Willy Nilsson directed the research. ChatGPT, GPT-6 Astra
Pro, derived and implemented the result.

## Result

Let A be a real positive definite matrix, J a real orthogonal involution,
and S a real positive definite matrix. Assume A,J,S commute pairwise.
Let E be any real symmetric matrix and define

\[
B=A^{-1/2}EA^{-1/2},\qquad
E_o=(E-JEJ)/2,\qquad
\eta=\|SBS^{-1}\|<1,\qquad
r_o=\|SA^{-1/2}E_oA^{-1/2}S\|.
\tag{1}
\]

All norms are operator norms for the Euclidean vector norm. For positive
fermion squared masses x,y, let K be the complete symmetrized scalar
direct-matching kernel

\[
K_{xy}(s)=I_{(2;2)}(x;y;s)
 +\bar I_{(3;1)}(x;y;s)+\bar I_{(1;3)}(x;y;s).
\tag{2}
\]

Then A+E is positive, and

\[
\boxed{\left\|S\,\frac{K_{xy}(A+E)-J K_{xy}(A+E)J}{2}\,S\right\|
\leq
\frac{r_o}{2(1-\eta)^2}
\left(\frac1{\sqrt{x}}+\frac1{\sqrt{y}}\right)^2.}
\tag{3}
\]

This includes all powers of E. Neither E nor A+E needs to commute with S.
One may certify eta by the simpler sufficient bound
eta <= ||S|| ||S^-1|| ||B||. The odd part must still be bounded with both
endpoint factors S as in (1). Replacing it by a bound that maximizes the
perturbation and Yukawa endpoints at incompatible parameters is unnecessary.

The direct kernel in (2) is established in Banno et al. [1, equation3.28].
The positive derivative identity was derived and audited in round009. The
new steps here are a stronger mass-dependent derivative bound and the finite,
weighted, noncommuting estimate (3).

## 1. Positive resolvent differences

For a=t(1-t), b=tx+(1-t)y, the preceding round proved

\[
-K'_{xy}(s)=\frac12\int_0^1dt\int_0^\infty dr\,
\frac{r}{(r+a)^2(b+sr)^2},
\quad
0<-sK'_{xy}(s)\leq
C_{xy}:=\tfrac12(1/\sqrt{x}+1/\sqrt{y})^2.
\tag{4}
\]

To prove the improved inequality, set t=q/(1+q) and r=rho/(1+q) in the
positive integral. Its Jacobian gives exactly

\[
-K'_{xy}(s)=\frac12\int_0^\infty dq\int_0^\infty d\rho\,
\frac{\rho}{[\rho+q/(1+q)]^2(qx+y+s\rho)^2}.
\tag{4a}
\]

For 0<=q<=q0 use q/(1+q)>=q/(1+q0) and qx+y>=y. Extend the resulting
q integral to infinity. Its value is 1+q0, and the remaining rho
integral is 1/(sy). This part is at most (1+q0)/(2sy).
On the complementary original t interval exchange t with 1-t and x with y.
The same calculation, with upper endpoint 1/q0, gives
(1+1/q0)/(2sx). Therefore

\[
-sK'_{xy}(s)\leq
\tfrac12[(1+q_0)/y+(1+1/q_0)/x].
\]

Minimizing at q0=sqrt(y/x) proves (4). This improves the round009 bound
2(1/x+1/y) by a factor between two and four, depending on the mass ratio.
It is a conservative uniform inequality; no optimality claim is made.

Integrating between two positive arguments gives

\[
K_{xy}(s_1)-K_{xy}(s_2)=
\frac12\int_0^1dt\int_0^\infty\frac{dr}{(r+a)^2}
\left(\frac1{b+rs_1}-\frac1{b+rs_2}\right).
\tag{5}
\]

Write z=b/r and let dnu denote the positive measure
dt dr/[2r(r+a)^2], pushed forward by this map. Equation(5) becomes a
difference of resolvents integrated against dnu. A separate integral for
K itself need not converge; only the resolvent difference is used.
The scalar-independent subtraction in [1, equation3.5] cancels in (5).

Functional calculus extends (5) to finite positive matrices. In particular,
with R0(z)=(zI+A)^-1,

\[
0\preceq
\int d\nu(z)\,A R_0(z)^2
=-A K'_{xy}(A)
\preceq C_{xy}I.
\tag{6}
\]

The integral is absolutely convergent in every matrix entry.

## 2. Positivity and the odd difference

The symmetric B is similar to S B S^-1. Every eigenvalue of B therefore has
absolute value at most eta. Consequently A+E is positive by congruence with
I+B. Set E_+=E, E_-=JEJ and A_±=A+E_±.
Since J commutes with A, A_- = J A_+ J and is also positive.
For R_±(z)=(zI+A_±)^-1, the exact resolvent identity gives

\[
\frac{K(A_+)-K(A_-)}2
=-\int d\nu(z)\,R_+(z)E_oR_-(z).
\tag{7}
\]

Although the product in this display does not appear symmetric, it equals
one half of a difference of two symmetric resolvents before integration.

## 3. Weighted Neumann estimate

Let T(z)=A R0(z), so 0 <= T <= I and T commutes with S,J. Expanding the
two resolvents around A, the p,q term of R_+ E_o R_- is

\[
(-1)^{p+q}R_0 A^{1/2}
(B_+T)^p B_o(TB_-)^q
A^{1/2}R_0,
\tag{8}
\]

where B_±=A^-1/2 E_± A^-1/2 and B_o=A^-1/2 E_o A^-1/2.
Sandwiching by S moves both endpoint weights into its middle factor:

\[
R_0A^{1/2}
\left[(SB_+S^{-1})T\right]^p
(SB_oS)
\left[T(S^{-1}B_-S)\right]^q
A^{1/2}R_0.
\tag{9}
\]

The right transformed matrix has the same norm eta as the left one:
B_- = J B J, S commutes with J, and transposition interchanges S B S^-1
with S^-1 B S. Hence the middle factor has norm at most
r_o eta^(p+q), uniformly in z.

For any vectors u,v and any matrix M(z) with ||M(z)||<=m0, positivity
of dnu and Cauchy-Schwarz give

\[
\begin{split}
\left|\int d\nu\,u^T R_0A^{1/2}M(z)A^{1/2}R_0v\right|
&\leq m_0
\left(u^T\!\int d\nu\,A R_0^2u\right)^{1/2}
\left(v^T\!\int d\nu\,A R_0^2v\right)^{1/2}\\
&\leq m_0 C_{xy}\|u\|\|v\|.
\end{split}
\tag{10}
\]

Thus every integrated p,q term is bounded by
Cxy r_o eta^(p+q). The sum of these bounds is finite:

\[
\sum_{p,q\geq0}\eta^{p+q}=(1-\eta)^{-2}.
\]

This domination justifies interchanging the Neumann sum with the
resolvent-difference integral. Equations(7)–(10) prove (3).

The p=q=0 term is the first derivative at A. The same proof also gives
an explicit finite-insertion remainder estimate:

\[
\left\|S\left[
\frac{K(A+E)-JK(A+E)J}{2}-DK_A[E_o]\right]S\right\|
\leq C_{xy}r_o\left[(1-\eta)^{-2}-1\right].
\tag{11}
\]

## 4. Direct-theta corollary

Suppose the real positive fermion masses are m_i and each scalar-index
Yukawa column has the form y_ij=S z_ij, with
J z_ij=conjugate(z_ij). This means the J-even vertices are real and the
J-odd vertices are purely imaginary. A J-even real scalar kernel then
contributes no imaginary part to z_ij^T K z_ji. Equation(3) implies

\[
\boxed{
|\theta_{\rm scalar}|
\leq\frac{r_o}{32\pi^2(1-\eta)^2}
\sum_{i,j}
\left(\frac{m_i}{m_j}+\frac{m_j}{m_i}+2\right)
\|z_{ij}\|\,\|z_{ji}\|.}
\tag{12}
\]

The scalar-independent subtraction in K is J-even and drops out under
these vertex hypotheses. The ordered flavor sum is exactly the
symmetrization used in (2); no additional factor of two is introduced.

The masses and vertices in (12) may vary over an independently certified
set. One must bound their displayed sum on that same set and prove the
parity relation there. Equation(12) does not on its own establish a
vacuum enclosure, a bound for fermionic quality operators, a charged
sector parity argument, or contributions at the next radiative order.

## 5. Checks and scope

The accompanying verifier checks the exact resolvent identity on
a rational noncommuting fixture, including the endpoint-weight
conjugations and a rational sufficient eta bound. It compares the
finite complete-kernel difference obtained from the independent analytic
sunset implementation with a positive two-parameter integral. It also
compares finite deformations with the first derivative and the explicit
remainder bound.

For the independent integral audit, the elementary radial integral is

\[
G_{a,b}(s)=\int_0^\infty\frac{dr}{(r+a)^2(b+sr)}
=\frac{1}{a(b-sa)}
-\frac{s\log[b/(sa)]}{(b-sa)^2}.
\]

Its coincident-pole limit is evaluated by the convergent logarithm series.
In G(s1)-G(s2), the common endpoint term is cancelled algebraically before
the remaining one-dimensional quadrature. This avoids the poor endpoint
resolution of an unsplit tensor quadrature for hierarchical masses.

The fixtures test normalization and the matrix algebra. The uniform
theorem is the proof above; finite numerical samples are not a proof of
the operator-norm inequality for all inputs. This is a finite-dimensional
matching lemma, not a complete solution of the strong-CP problem.

## Sources

1. T. Banno, J. Hisano, T. Kitahara and N. Osamura, *Closer look at the
matching condition for radiative QCD theta parameter*,
https://arxiv.org/html/2311.07817v2, equations3.5 and3.28 and AppendixA.
2. The preceding derivation and independent derivative audit:
[round009 reference-scalar note](../../round_009/strong_cp_quantum_quality/optional_quality_theta/REFERENCE_SCALAR_THETA.md).

No historical novelty certification is claimed for the abstract resolvent
method or this particular application.
