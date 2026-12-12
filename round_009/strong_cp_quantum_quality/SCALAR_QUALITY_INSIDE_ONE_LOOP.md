# Scalar-potential quality inside the certified one-loop vacuum

**12 December 2026. Direction: Willy Nilsson. Derivation, implementation and research: ChatGPT.**

## 1. Statement and scope

The round008 local-vacuum theorem is extended by placing the complete scalar
quality potential inside the scalar fluctuation matrix. Every allowed
derivative-free, ordinary-CP-even scalar operator of dimension at least five is
included, with the same independent real coefficient bounds, operator basis,
cutoff and coherent parameter interval as before:

\[
|c_{\cal O}|\leq1,\qquad \Lambda=2.4\times10^{18}\ {\rm GeV},
\qquad 0.1\leq\delta\leq1.
\]

There are 17 conjugate-pair/self-conjugate operators of dimension five and 61 of
dimension six. The infinitely many higher degrees are controlled by an
absolutely convergent majorant. In particular, this statement does not assume
that the quality potential preserves the accidental CP-prime symmetry of the
renormalizable boundary potential.

In units of \(M_F^4\), with \(M_F=100\ {\rm TeV}\) and subtraction scale
\(\mu=M_F\), the potential proved to have a unique nearby local minimum is

\[
\begin{split}
\widehat V_{\rm new}(t)={}&\widehat V_{0,\delta}(t)
 +\Delta\widehat V_\delta(t)+\widehat V_{{\rm fin},\delta}(t)\\
&+\widehat V_{1,\rm other}(t)
 +\frac1{64\pi^2}\Phi(A(t)+E_\delta(t)),
\end{split}\tag{1}
\]

where

\[
\Phi(B)=\operatorname{Tr}\{B^2(\log B-\tfrac32 I)\},\qquad
A=\frac{V_{0,\delta}''+\Gamma\Gamma^T}{M_F^2},\qquad
E_\delta=\frac{(\Delta V_\delta)''}{M_F^2}.
\tag{2}
\]

Primes in (2) mean derivatives in all **twelve canonically normalized real
scalar directions**, before restriction to the seven-coordinate gauge slice.
The background-field gauge is \(R_\xi\) with \(\xi=1\). Hypercharge/new kinetic
mixing is zero at the declared subtraction scale, while new/new mixing is
0.01. The other determinants are precisely the complete renormalizable
vector, longitudinal/ghost and fermion determinants retained in round008.
They are unchanged by a derivative-free scalar-potential insertion.

The finite counterterms in (1) are fixed at the **quality-zero reference** by
the previous five modulus-tadpole conditions and Higgs radial-curvature
condition. They are not adjusted for each coefficient choice. Therefore the
quality-induced loop tadpole is part of the perturbation being bounded.
Finite one-loop counterterms are not reinserted into the classical quadratic
matrix, which would add selected terms of higher loop order.

The one-loop determinant is the renormalized constant-background Gaussian
determinant. The usual scalar subtraction function and gauge-sector
multiplicities are those of Martin and Patel [1]. For the infinite
derivative-free potential, the quadratic expansion gives (2) directly; the
renormalized local potential absorbs its one-loop local ultraviolet
counterterms. This is a specification of renormalized coefficients and finite
conditions at one scale, without an assertion of ultraviolet or RG stability.

### Certified result

The chart and target are

\[
t=(h,x,c,a,b,p,q),\quad
(H^0,X,\chi,\eta_1,\eta_2)
=(h_0h,fx,wc,U(a+ib),U(p+iq)),
\quad t_*=(1,1,1,1,0,0,-1).
\]

On the box

\[
|h-1|\leq3\times10^{-5},\qquad
|t_j-t_{*j}|\leq10^{-7}\quad(j=1,\ldots,6),
\tag{3}
\]

the exact rational acceptance gates give

\[
\|D\mathcal T\|_{R,\infty}<0.373453,
\qquad \sup_{t\in B}\|\mathcal T(t)-t_*\|_{R,\infty}<0.525315,
\tag{4}
\]

for the preconditioned gradient map
\(\mathcal T(t)=t-P_\delta\nabla\widehat V_{\rm new}(t)\).
Here \(P_\delta\) is the inverse tree Hessian at the target. Banach's theorem
gives existence and uniqueness in (3). Since the tree Hessian is positive,
the same derivative bound implies positive curvature of (1) on the gauge
quotient. The statement concerns the gauge-fixed constant-background
potential and its local minimum, not a pole-mass calculation or a global
minimum assertion.

The refined enclosures, rounded upward here, are:

| Coordinate | Absolute displacement bound |
| --- | ---: |
| h | 1.485853e-5 |
| x | 3.207303e-9 |
| c | 3.255784e-11 |
| a | 1.144582e-9 |
| b | 1.070952e-9 |
| p | 1.070952e-9 |
| q | 1.144582e-9 |

The exact all-degree tree mass/topological quality envelope evaluated over
this enlarged quantum-vacuum enclosure is

\[
|\Delta\bar\theta_{\rm tree,quality}|<1.125219\times10^{-11}.
\tag{5}
\]

Its numerical value is 1.1252183165556576e-11. The verifier compares the exact
rational total against \(1125219/10^{17}\), before displaying a decimal.
Equation (5) remains a **tree mass/topological contribution evaluated at the
specified one-loop vacuum**. It is not a bound on total radiative theta.

The newly closed gap is the placement of all scalar-potential quality
operators inside (2), and their resulting one-loop derivatives. Higher
dimension colored-fermion mass/Yukawa operators inside fermionic determinants,
derivative operators, two-loop corrections, and radiative theta from quality
vertices are separate obligations. The coefficient box for the scalar
potential and the coefficient boxes used in (5) remain independent.

## 2. Full canonical differentiation and the all-degree tail

Introduce twelve dimensionless real coordinates with target

\[
t^{(12)}_*=(0,0,1,0,1,0,1,0,1,0,0,-1).
\]

The first four are the real components of the Higgs doublet divided by \(h_0\);
the remaining pairs are the real and imaginary parts of \(X/f,\chi/w,
\eta_1/U,\eta_2/U\). The canonical real fields are
\(Q_a=D_a t^{(12)}_a\), with

\[
D_a^2=(2h_0^2,2h_0^2,2h_0^2,2h_0^2,
2f^2,2f^2,2w^2,2w^2,2U^2,2U^2,2U^2,2U^2).
\tag{6}
\]

Thus a twice-differentiated normalized potential acquires the factor
\(M_F^2/(D_aD_b)\). The verifier takes two derivatives before setting the five
gauge-slice coordinates to zero. This retains, in particular, the charged
Higgs fluctuation terms that would be lost by differentiating an already
neutral-only potential.

For degrees five and six, every independent operator is expanded exactly as
a rational polynomial around the full target. After two canonical
derivatives and chart restriction, absolute coefficient sums on (3) bound

\[
|E_{ab}|\leq\mathcal E_{ab},\quad
|(E_i)_{ab}|\leq\mathcal E_{i,ab},\quad
|(E_{ij})_{ab}|\leq\mathcal E_{ij,ab}.
\tag{7}
\]

Cancellation is retained within a single independent operator and never
assumed between independently bounded coefficients. The highest required
derivative is fourth order in the potential: two canonical derivatives and
two chart derivatives. These are precisely the quality-induced cubic and
quartic scalar vertices that enter the gradient and Hessian of its one-loop
determinant.

For a finite operator with \(n_s\) singlet fields and \(r_s\in\{0,1,2\}\)
canonical singlet derivatives, every surviving entry scales as
\(\delta^{r_s-n_s}\). The chart derivatives preserve this factor. Since
\(n_s\geq r_s\), evaluating at \(\delta=0.1\) bounds the full interval.
All baseline normalized fluctuation matrices and their chart derivatives are
independent of \(\delta\) under the previously specified coherent scaling.

For the tail, use all eight formal complex singlet letters and all four
formal Higgs-doublet letters. Their summed physical weight at the largest
fields is

\[
S=\frac{2f+2w+4U+4h_0}{\Lambda},\qquad
B=1+2\max_iR_i.
\tag{8}
\]

Both components of the Higgs doublet are present in (8). Ordered words
overcount the gauge-invariant monomials, their conjugate pairs and the
binomial expansion of powers of \(H^\dagger H\). Every letter and every first
real-coordinate derivative has the required unit-coordinate majorant.
Consequently, a fixed derivative of total order k has tail bound

\[
T_k=\left(\frac\Lambda{M_F}\right)^4
 S^7 B^{7-k}
 \sum_{j=0}^k {k\choose j}(7)_{k-j}j!
 \frac{(SB)^j}{(1-SB)^{j+1}},\qquad k=2,3,4,
\tag{9}
\]

where \((7)_r\) is a falling factorial. This is exactly the kth derivative
with respect to B of \((\Lambda/M_F)^4(SB)^7/(1-SB)\). Absolute convergence
with \(SB<1\) justifies termwise differentiation uniformly on a neighborhood
of the closed box. Two canonical conversion factors from (6) are then
applied. To cover the whole delta interval conservatively, the tail combines
largest field weights at delta=0.1 with the largest inverse canonical
singlet scales at delta=1.

The resulting dimensionless diagnostics are

\[
S<1.286412\times10^{-12},\quad
T_2<8.126114\times10^{-29},\quad
T_3<4.062814\times10^{-28},\quad
T_4<1.625028\times10^{-27}.
\]

The tail is kept in every matrix entry, even where additional charge or
symmetry information would force a smaller value.

## 3. A finite difference bound for the complete trace function

Write \(f(x)=x^2(\log x-3/2)\), so \(f'(x)=2x(\log x-1)\). Let

\[
e_0\geq\|E\|_F,\quad e_i\geq\|E_i\|_F,\quad
e_{ij}\geq\|E_{ij}\|_F,
\quad a_i\geq\|A_i\|_F,\quad a_{ij}\geq\|A_{ij}\|_F.
\]

All these are uniform bounds on (3). The baseline scalar matrix has certified
eigenvalues in \([m_0,M_0]\). In this calculation,

\[
e_0<2.880158\times10^{-10},\quad
m_0>6.391141\times10^{-7},\quad
m=m_0-e_0>6.388261\times10^{-7}.
\tag{10}
\]

The full scalar matrix, including arbitrary simultaneous quality
coefficients, is therefore strictly positive on the whole box. Every
intermediate matrix \(A+sE\), \(0\leq s\leq1\), has eigenvalues in
\([m,M]\), where \(M=M_0+e_0\). Set

\[
L=2\max(|\log m|,|\log M|),\qquad r=e_0/m.
\tag{11}
\]

The verified values are \(L<28.527267\) and \(r<0.000450852\).
Since \(-r(A+sE)\preceq E\preceq r(A+sE)\), the round008 relative trace
inequality gives

\[
|D^3\Phi(A+sE)[F,G,E]|\leq2r\|F\|_F\|G\|_F.
\tag{12}
\]

For completeness, (12) follows from
\(D^2f'(A)[F,F]=4\int_0^\infty u(A+uI)^{-1}F(A+uI)^{-1}
F(A+uI)^{-1}\,du\succeq0\), and
\(D^3\Phi(A)[F,F,A]=2\operatorname{Tr}F^2\), followed by polarization.
The operator convexity of x log x is standard [2]; the integral proves the
particular noncommuting-matrix inequality used here.

Also, by the spectral divided-difference formula,

\[
\|f'(A+E)-f'(A)\|_F\leq L e_0,\qquad
|D^2\Phi(B)[F,G]|\leq L\|F\|_F\|G\|_F
\tag{13}
\]

throughout the same positive interval. Integrating (12) bounds the change in
the Hessian of Phi by \(2r\|F\|_F\|G\|_F\). None of these steps truncates an
expansion in quality coefficients.

Let \(\Delta\Phi(t)=\Phi(A(t)+E(t))-\Phi(A(t))\). The exact chain rule and
(12)-(13) yield

\[
|\partial_i\Delta\Phi|
\leq L e_0(a_i+e_i)+|\operatorname{Tr}f'(A)E_i|,
\tag{14}
\]

and

\[
\begin{split}
|\partial_{ij}\Delta\Phi|\leq{}&
L e_0(a_{ij}+e_{ij})+|\operatorname{Tr}f'(A)E_{ij}|\\
&+2r a_i a_j
 +L(e_i a_j+e_j a_i+e_i e_j).
\end{split}\tag{15}
\]

At the zero-portal baseline, A is block diagonal with a four-real-Higgs block
and an eight-real-singlet block. Define uniform bounds
\(F_H\geq\|f'(A_H)\|_F\) and \(F_S\geq\|f'(A_S)\|_F\). For any perturbation
matrix X,

\[
|\operatorname{Tr}f'(A)X|
\leq F_H\|X_{HH}\|_F+F_S\|X_{SS}\|_F.
\tag{16}
\]

The HS entries may be nonzero and are retained in every full norm appearing
elsewhere. Equation (16) uses only baseline block structure, not an assumption
that the quality-corrected matrix remains block diagonal. This distinction
is necessary to retain a useful Higgs tadpole envelope.

Multiplying (14)-(15) by \(1/(64\pi^2)\) gives certified gradient and Hessian
envelopes \(g^q_i,H^q_{ij}\) for the full loop difference. A rational upper
prefactor using \(\pi>3.14\) is sufficient; the verifier independently checks
that inequality using its exact Machin-series enclosure.

## 4. Closing the nonlinear vacuum certificate

The previous exact one-loop proof is re-evaluated on (3). This matters because
its old Higgs radius was only 1e-5: the old result is not used outside its
certified box. The scalar, vector and fermion center enclosures, relative
matrix bounds, tree polynomial bounds, finite-counterterm third derivatives,
and classical quality envelopes are all recomputed with the wider radius.
The literal rational up-Yukawa matrix of round008 is retained unchanged.

The singlet rows of the tree inverse Hessian scale as delta squared. Therefore
its componentwise largest absolute value on the interval occurs at delta=1;
the Higgs row is constant. Denote this bound by \(|P|_{\max}\). If b and K
are the re-certified baseline source and derivative envelopes, the new ones
are

\[
b'_i=b_i+\sum_a |P|_{\max,ia}g^q_a,\qquad
K'_{ij}=K_{ij}+\sum_a |P|_{\max,ia}H^q_{aj}.
\tag{17}
\]

All entries are nonnegative exact fractions with outward rounding. The
acceptance conditions are

\[
\max_i\sum_j K'_{ij}R_j/R_i<1,\qquad
\max_i\left(b'_i/R_i+\sum_jK'_{ij}R_j/R_i\right)<1.
\tag{18}
\]

The actual upper values are 0.37345238088992533 and 0.5253148832591935.
Iterating the positive envelope map \(e\mapsto b'+K'e\) from the box gives
the displayed coordinate bounds. The final envelope satisfies the exact
componentwise supersolution check \(b'+K'e\leq e\).

All scalar quality effects occur twice where appropriate: their classical
gradient/Hessian is already in b,K, and their change to the scalar
determinant is the separately bounded loop difference. The latter is not
approximated by changing only one-point curvature or by evaluating loops
only at the shifted tree minimum.

## 5. Reproduction and audit

Run from the repository root:

```bash
python round_009/strong_cp_quantum_quality/verify_quality_in_loop.py
python round_009/strong_cp_quantum_quality/audit_quality_derivatives.py
```

The main verifier writes `quality_in_loop_results.json`, with exact rational
contraction, self-mapping, coordinate-envelope and positivity comparisons,
and source hashes. Its center eigensolvers only propose bases; exact rational
spectral-residual enclosures, LDL checks, logarithm series and square-root
brackets validate all uses of those proposals, as in round008. Floating-point
diagnostic fields are not acceptance gates.

The independent derivative audit constructs physical complex fields directly,
uses SymPy to take the complete twelve-coordinate Hessian before chart
restriction, and compares every finite operator with the sparse monomial
algorithm. It also checks the third/fourth derivative envelopes and the three
exact geometric-tail derivative identities. Its result is saved separately
in `quality_derivative_audit_results.json`. This algebraic audit supplements
the proof; no random field samples establish the uniform bounds.

## Sources

1. S. P. Martin and H. H. Patel, *Two-loop effective potential for generalized
   gauge fixing*, arXiv:1808.07615v1,
   <https://arxiv.org/html/1808.07615v1>. Used for the background-field R-xi
   determinant and subtraction convention, not as a proof of this EFT bound.
2. E. G. Effros, *A matrix convexity approach to some celebrated quantum
   inequalities*, PNAS 106 (2009), 1006-1008,
   <https://pmc.ncbi.nlm.nih.gov/articles/PMC2633548/>. Context for operator
   convexity of x log x; the precise relative trace inequality is derived here.
3. Repository round007 `strong_cp_vacuum_quality/verify_potential_quality.py`
   and round008 `strong_cp_quantum_vacuum/ONE_LOOP_QUALITY_BASIN.md`,
   `verify_quantum_basin.py`, and `quality_envelope.py`. These frozen artifacts
   specify the coefficient basis, coherent scaling, baseline matrices, finite
   conditions and tree mass/topological-quality envelope continued here.
