# An exact zero for mixed charged-Higgs/new-singlet nested insertions

**Scope:** the aligned renormalizable mass benchmark, with electroweak and both new gauge couplings set to zero, at zero external momentum. This note proves the mixed nested-fermion-insertion V class of the parallel scalar-Yukawa calculation. It does not assert a finite-gauge cancellation, a zero for other two-loop topologies, or complete topological matching. Higher-dimension quality deformations of the vacuum and vertices are excluded from this zero.

## 1. The mass texture and its scalar vertices

After the fixed vectorial rephasing used in round007, order the five active down states as (d1,d2,D,F1,F2). Their mass matrix is real:

\[
M=\begin{pmatrix}
m_1&0&0&0&0\\
0&m_2&0&0&0\\
0&0&d&-u&-u\\
f&0&0&F&0\\
0&f&0&0&F
\end{pmatrix},\qquad H=MM^T.
\tag{1}
\]

Let P be the projector onto D and c=d²+2u². In particular H has no direct D-to-d1 or D-to-d2 element. The bottom is an exactly disconnected spectator and none of the new scalar vertices couples to it.

The derivative with respect to the canonically normalized real X fluctuation is

\[
(C_X)_{DD}=\frac{d}{\sqrt2 f},\qquad
(C_X)_{F_1d_1}=(C_X)_{F_2d_2}=\frac1{\sqrt2},
\tag{2}
\]

with all other entries zero. For its imaginary partner, the DD entry acquires +i and the Fd entries acquire -i. Define

\[
J_C=C M^{-1} C M^T.
\tag{3}
\]

Direct exact algebra gives

\[
J_{X_R}=Pp(H),\qquad
p(H)=\frac{H[(c+F^2)I-H]}{2F^2f^2},
\tag{4}
\]

\[
J_{X_I}=P\left[p(H)-\frac{d^2}{f^2}I\right].
\tag{5}
\]

For every linear combination C of the chi/eta vertices, C has only its D row and F1/F2 columns nonzero. Therefore

\[
C M^{-1}C=0.
\tag{6}
\]

These are symbolic matrix identities for arbitrary nonzero real m1,m2,d,f,u,F; the verifier does not test them at numerical masses only.

### Why this covers all eight new real scalar modes

The declared tree potential separates X from the six chi/eta real coordinates. Thus an allowed scalar eigenbasis contains X_R, X_I, and six modes made only of chi/eta. X_I is one global Goldstone when the new gauge couplings are zero; another Goldstone lies in the chi/eta block. The six massive modes and two massless modes are all retained.

If a numerical eigensolver rotates the two massless modes together, summing their identical-mass propagators removes the mixed basis terms by orthogonality. One may therefore use the adapted basis above without changing any loop amplitude. The same applies to accidental mass degeneracies. CP-prime covariance permits a basis of vertices that are real or purely imaginary in the real mass basis. The coherent delta deformation multiplies each new scalar vertex by delta and leaves the relevant masses fixed, so J acquires an overall delta² and the zero below survives that deformation. This does not extend to arbitrary quality-induced misalignment.

## 2. A functional identity for the charged CP direction

Fix an internal up mass eigenstate. Its charged-current row has the form

\[
V_{i\alpha}=a_i x_\alpha+i b_i y_\alpha
\]

on the active down block. Consequently its CP-odd bilinear, transformed back to the real basis of (1), is a real multiple of

\[
E=e_1e_2^T-e_2e_1^T.
\tag{7}
\]

The overall multiple does not affect a zero. The mass texture gives

\[
PE=PHE=EP=0.
\tag{8}
\]

For a real continuously differentiable function f on an interval containing the positive spectrum of H, define Df(H)[E] by the full divided-difference linear map on arbitrary matrix directions: in an orthogonal eigenbasis its entries are f[lambda_a,lambda_b] E_ab. E is antisymmetric and is not a tangent direction within the real symmetric matrices. For the actual analytic loop functions, this map is their ordinary analytic matrix-function Frechet derivative. The product rules below also follow directly from scalar divided-difference identities. Since the divided difference is symmetric in a,b, the displayed map is real antisymmetric and its diagonal vanishes.

Take J=Pp(H), with p of degree at most two as in (4) or (5). By the product rule,

\[
D[p(H)f(H)][E]=Dp(H)[E]f(H)+p(H)Df(H)[E].
\]

The trace against P of the left side vanishes because it is the D diagonal of an antisymmetric matrix. Also P Dp(H)[E]=0 by (8), since D(H²)[E]=HE+EH. Thus

\[
\boxed{\operatorname{Tr}\{J Df(H)[E]\}=0.}
\tag{9}
\]

A second needed identity follows from

\[
Df(H)[E]H=D[Hf(H)][E]-f(H)E
\]

and EP=0:

\[
\boxed{\operatorname{Tr}\{HJ Df(H)[E]\}=0.}
\tag{10}
\]

All relevant masses in the fermion block are nonzero. The actual scalar-Yukawa kernels are smooth in these positive fermion squared masses, including coincident-mass divided-difference limits. Equations (9)–(10) do not require distinct eigenvalues or any hierarchy approximation.

### Equivalent all-momentum rational identity

For R(z)=(zI+H)^-1,

\[
p(H)R(z)=\frac{-H+(c+F^2+z)I-z(c+F^2+z)R(z)}{2F^2f^2}.
\]

Equations (8) and the antisymmetry of RER immediately give

\[
\operatorname{Tr}[J R(z)E R(z)]=0,
\qquad
\operatorname{Tr}[HJ R(z)E R(z)]=0.
\tag{11}
\]

The constant term in (5) also vanishes because RER has zero diagonal. Thus the observed divided-difference cancellation has an exact resolvent explanation; it is not special to the numerical sunset kernel.

## 3. Exact mapping of the three nested Weyl contractions

Use Martin's equation (4.5), the Weyl conventions and scalar normalization of the parallel calculation. Let D be the diagonal positive down masses in the mass basis, K=C D^-1 C, and J=KD there. The external inverse-Weyl-mass trace supplies K/2 and its transpose as the two off-diagonal chiral blocks. Let mu be the fixed internal up mass, and

\[
Q_{ab}=V_{ia}^*V_{ib},\qquad E_{ab}=\operatorname{Im}Q_{ab}.
\]

The two real charged Higgs components are summed separately before using their equal mass. For a common symmetric divided-difference kernel f[lambda_a,lambda_b], lambda_a=D_a², their CP-odd coefficients reduce to

\[
\begin{aligned}
V_1:&\quad
\frac{2\mu^2}{v^2}\operatorname{Tr}\{J Df(H)[E]\},\\
V_2:&\quad
-\frac2{v^2}\operatorname{Tr}\{(H+\mu^2I)J Df(H)[E]\},\\
V_4:&\quad
\frac{2\mu^2}{v^2}\operatorname{Tr}\{HJ Df(H)[E]\}.
\end{aligned}
\tag{12}
\]

Here V2 includes both of Martin's exchanged one-mass-insertion terms. Each line uses its own appropriate f; the argument does not assume that those functions agree. Their exact functions at zero external momentum are respectively

\[
\begin{aligned}
f_1(a)&=aU(x,a,\mu^2,m_G^2),\\
f_2(a)&=\tfrac12\{(a+\mu^2-m_G^2)U(x,a,\mu^2,m_G^2)
+[A(\mu^2)-A(m_G^2)]B(x,a)\},\\
f_4(a)&=U(x,a,\mu^2,m_G^2).
\end{aligned}
\tag{13}
\]

In the current subtheory m_G²=0; the algebraic trace zero is independent of the particular real scalar kernel values. Equation (12) includes the complete four-component/Weyl counting used in the parallel coefficient calculation, before its common two-loop factor.

For clarity, the mass-basis pair coefficients of V1 and V4, without the common 1/v², are

\[
-\mu^2 E_{ab}(J_{ab}-J_{ba}),\qquad
-\mu^2 E_{ab}(\lambda_aJ_{ab}-\lambda_bJ_{ba}),
\]

respectively. The corresponding summed V2 coefficient is

\[
E_{ab}\{(\mu^2+\lambda_a)J_{ab}
 -(\mu^2+\lambda_b)J_{ba}\}.
\]

Summing these against the symmetric kernel yields exactly (12). The accompanying verifier independently contracts the Weyl indices for an arbitrary real 2x2 K and arbitrary complex charged-current row. Because the formula is linear in each K_ab and Q_ab, this checks every generic pair of indices and hence the all-size component identity. It does not use a physical numerical mixing matrix to establish the mapping.

Equations (9), (10) and (12) prove that every nested V contribution with an outer new scalar and inner charged Higgs has zero CP-odd inverse-mass trace. The chi/eta outer vertices already vanish by (6).

For the reverse assignment, with a charged outer scalar and new scalar insertion inside it, the external inverse-mass sum reduces the up-current factors to V^dagger V=Z. The benchmark's Z is real, while each new-scalar vertex is real or purely imaginary in its CP-prime basis. The remaining paired Yukawa products are real. Its CP-odd coefficients therefore vanish directly. This covers both assignments in the mixed nested class.

## 4. The one-loop cross term

The pure-new-scalar one-loop mass correction has zero original-Q rows, since its first scalar vertex does. Its left multiplicative factor L_s=deltaM_s M^-1 therefore satisfies Z L_s=0 in the mass basis. The charged-Higgs left factor satisfies L_ch=Z L_ch Z in the down block and the singlet correction has no up block. Consequently

\[
\operatorname{Tr}(L_{\rm ch}L_s)=0.
\tag{14}
\]

This proves the mixed one-loop logarithmic-determinant product is zero. It does not require the singlet left factor to be Hermitian; that stronger property is generally false.

## 5. Verification and boundaries

Run `python verify_nested_resolvent_zero.py`. It checks the arbitrary-parameter texture identities (4)–(6), the support identities (8), the polynomial division in (11), and the generic Weyl contraction mapping in (12), all symbolically. It writes `nested_resolvent_zero_results.json`.

The earlier numerical exploration found that individual symmetric V coefficients were nonzero but every divided-difference node weight vanished to working precision. That observation motivated the proof; it is not its premise. The proof covers the nested V class and its one-loop cross term at the specified aligned tree point. It supplies no bound on direct G-tilde-G matching, finite-gauge diagrams, quality insertions, other topologies, or the total theta parameter.

Primary convention and diagram source: S. P. Martin, *Fermion self-energies and pole masses at two-loop order in a general renormalizable theory with massless gauge bosons*, https://arxiv.org/html/hep-ph/0509115v2 , equations (3.2), (3.4), (4.5), and the nested V functions in section IV.1. The polynomial and functional identities above are derived for the explicit benchmark here.
