# A certified finite-radius basin for the one-loop potential

**12 December 2026. Direction: Willy Nilsson. Derivation, implementation and research: ChatGPT.**

## 1. Result and precise truncation

The selected strong-CP benchmark has a unique nearby local minimum after adding the complete specified renormalizable one-loop effective potential and every allowed classical scalar-potential quality operator in the round007 coefficient box. The finite-radius statement is uniform over the coherent parameter interval

\[
0.1\leq\delta\leq1.
\]

The potential being certified is exactly

\[
V_{\mathrm{cert}}=V_{0,\delta}
 + V_{1,\delta}[\text{quadratic fluctuation operators of }V_{0,\delta}]
 +V_{\mathrm{fin},\delta}+\Delta V_{\mathrm{quality}}.
\tag{1}
\]

The loop determinant is the renormalizable model's determinant, with all scalar, vector, longitudinal, ghost, down/D/F, up, exotic-E and charged-lepton contributions retained. The neutral-SM gauging of round007 has the same one-loop constant-background determinant. Hypercharge/new mixing has the declared one-scale boundary value zero and new/new mixing is 0.01. The gauge is background-field R-xi with xi=1. The subtraction and finite conditions are the same five modulus tadpoles and one Higgs-radial curvature condition used in round006.

The quality potential includes every ordinary-CP-even gauge-invariant derivative-free monomial of dimension at least five, with independent real unit coefficient bounds in the stated monomial/conjugate-pair basis and cutoff 2.4e18 GeV. These terms are added to (1) at classical order. **Quality insertions inside the one-loop determinant are outside (1).** Thus this is a complete finite-radius certificate for a stated mixed truncation, not the complete EFT potential at one-loop order including all quality insertions.

Use the seven dimensionless gauge-slice coordinates from round007,

\[
t=(h,x,c,a,b,p,q),\quad
(H^0,X,\chi,\eta_1,\eta_2)
=(h_0h,fx,wc,U(a+ib),U(p+iq)),
\]

with target \(t_*=(1,1,1,1,0,0,-1)\). On the closed anisotropic box

\[
|h-1|\leq10^{-5},\qquad
|t_j-t_{*j}|\leq10^{-7}\quad(j=1,\ldots,6),
\tag{2}
\]

a rationally certified preconditioned gradient map has weighted derivative norm below 0.371497 and maps the box into a relative radius below 0.524435. The resulting stationary point is unique within this box and has positive potential curvature on the local gauge quotient.

The refined coordinate enclosures are:

| Coordinate | Absolute displacement bound |
| --- | ---: |
| h | 5.242218e-6 |
| x | 6.251174e-10 |
| c | 7.841046e-12 |
| a | 5.804132e-10 |
| b | 5.679471e-10 |
| p | 5.679471e-10 |
| q | 5.804132e-10 |

Re-evaluating the all-degree tree mass/topological quality bound over this loop-corrected vacuum enclosure gives

\[
\boxed{|\Delta\bar\theta_{\mathrm{tree,quality}}|
<1.125219\times10^{-11}.}
\tag{3}
\]

The calculated envelope is 1.1252183087652681e-11. The local quality helper compares the exact rational total with 1125219/10^17 before producing a decimal display; the displayed inequality is therefore a certificate comparison. The bound is uniform in both eta phases; the phase enclosure is not required by the mass-quality argument. This is a tree-quality contribution evaluated over the specified loop-corrected vacuum, not the total radiative strong angle.

## 2. Matrix inequality that removes the light-mass obstruction

A direct bound using the reciprocal smallest fermion mass would make the certificate useless. The following trace inequality retains the needed relative-matrix structure.

For a positive definite real symmetric or complex Hermitian matrix A, set

\[
\Phi_c(A)=\operatorname{Tr}[A^2(\log A-cI)].
\]

For Hermitian E,F,G with \(-rA\preceq G\preceq rA\),

\[
\boxed{|D^3\Phi_c(A)[E,F,G]|
\leq2r\|E\|_F\|F\|_F.}
\tag{4}
\]

The constant is independent of c, the matrix dimension, and the ratio of the largest and smallest eigenvalues. The relative bound on G remains essential.

**Proof.** The gradient function is

\[
f_c'(x)=2x\log x+(1-2c)x.
\]

For R_s=(A+sI)^-1, the usual integral representation of x log x gives

\[
D^2f_c'(A)[E,E]
 =4\int_0^\infty s R_s E R_s E R_s\,ds\succeq0.
\tag{5}
\]

Positivity follows because R_s E R_s E R_s is a positive congruence of the square of a Hermitian matrix. This is the operator convexity of x log x; the standard result and its quantum-information setting are discussed by Effros [2]. The displayed integral proves the particular form needed here directly.

The Hessian scales as

\[
D^2\Phi_c(sA)[E,E]
=D^2\Phi_c(A)[E,E]+2\log s\operatorname{Tr}E^2.
\]

Differentiating at s=1 and using symmetry of the third derivative yields

\[
\operatorname{Tr}\{A D^2f_c'(A)[E,E]\}
=D^3\Phi_c(A)[E,E,A]=2\operatorname{Tr}E^2.
\tag{6}
\]

Combining (5), (6), and the relative order bound on G gives

\[
|D^3\Phi_c(A)[E,E,G]|\leq2r\operatorname{Tr}E^2.
\]

For fixed G, this is a symmetric real bilinear form in its first two arguments with operator norm at most 2r in the Hilbert-Schmidt space. Polarization therefore proves (4). Complex Hermitian matrices use the same real Hilbert space of Hermitian directions. No commuting-matrix assumption is made.

For an exactly quadratic matrix A(t), write A_i=partial_i A and A_ij=partial_i partial_j A. The chain rule gives

\[
\begin{split}
\partial_{ijk}\Phi_c(A(t))={}&D^3\Phi_c[A_i,A_j,A_k]\\
&+D^2\Phi_c[A_{ij},A_k]
 +D^2\Phi_c[A_{ik},A_j]
 +D^2\Phi_c[A_{jk},A_i].
\end{split}
\tag{7}
\]

If all eigenvalues lie in [m,M], the second derivative obeys

\[
|D^2\Phi_c(A)[E,F]|
\leq L_c\|E\|_F\|F\|_F,
\quad L_c=\max_{x\in[m,M]}|2\log x-2c+3|.
\tag{8}
\]

This follows from the divided-difference formula and the scalar mean-value theorem. Equations (4), (7), and (8) give a complete third-derivative envelope. The implementation takes the smallest of the three possible choices of the relative argument in (4), retaining the small absolute Higgs derivatives when the other arguments concern heavy scalar fields.

## 3. Complete quadratic operators on the chart

All quantities in the verifier are first expressed in units of MF=100 TeV. Squared-mass matrices A(t) are dimensionless, and the corresponding loop potential is multiplied by MF^4. The renormalization scale is MF, so no additional scale occurs inside the logarithm.

At zero hypercharge/new mixing and zero tree Higgs portals, the twelve real scalar fluctuation matrix separates into an eight-real-singlet block and four explicit Higgs-sector eigenvalues. The singlet block is

\[
A_s=V_{0,s}''+\Gamma_s\Gamma_s^T.
\]

The two new abelian vector eigenvalues are represented by a real 2x2 matrix in the basis that diagonalizes the new/new kinetic matrix. They enter with transverse multiplicity +3 and longitudinal-minus-ghost multiplicity -1. The electroweak W and Z sectors, three Higgs Goldstones and Higgs radial fluctuation are kept separately with their full background dependence. The massless photon is identically massless on the chart and contributes zero.

The active down/D/F mass matrix is

\[
M_a(t)=\begin{pmatrix}
m_1h&0&0&0&0\\
0&m_2h&0&0&0\\
0&0&M_Dx&-U(a+ib)&U(q-ip)\\
fx&0&0&M_F&0\\
0&fx&0&0&M_F
\end{pmatrix}.
\tag{9}
\]

This is the original five-state block after a fixed vectorial rephasing. The bottom is an exactly separate one-state block. For certification, the complex Hermitian matrix M_a M_a^dagger is represented by its realification

\[
\mathcal R(A)=\begin{pmatrix}\operatorname{Re}A&-\operatorname{Im}A\\
\operatorname{Im}A&\operatorname{Re}A\end{pmatrix}.
\]

Every eigenvalue occurs twice. Consequently its loop weight is -6, while the separate bottom, up quarks and exotic E have weight -12. Charged leptons have weight -4. The up sector is the exact 3x3 matrix H2*h²*Yu*Yu^T with Yu=O*diag(yu)*O^T and every printed entry of O treated as a rational number, as in round007. No exact orthogonality of the rounded O is assumed. This explicitly replaces the nominal up singular-value specification in the older spectrum script; the difference is retained in the independent transfer audit. The scalar function has c=3/2 for these sectors and c=5/6 for transverse vectors. These are the standard one-loop determinant functions and gauge multiplicities of [1], specialized exactly as in round006.

The source constructs all quadratic matrices symbolically. It checks that every third coordinate derivative is identically zero, then encloses their constant, linear and quadratic Taylor coefficients by rational intervals. No finite differences or finite set of sampled field points establish the bounds.

## 4. Certified center evaluation

Arbitrary-precision eigenvectors only propose a useful basis. Exact rational checks then validate the approximation. This removes the unverified numerical premise that remained in the older one-point curvature calculation.

Let U be the rational matrix obtained by printing proposed eigenvectors, and Lambda a rational diagonal matrix of proposed eigenvalues. Check

\[
\epsilon\geq\|U^TU-I\|_F,\qquad \epsilon<0.1.
\]

There is an exactly orthogonal polar matrix Q=U(U^TU)^-1/2 with \(\|Q-U\|_2\leq\epsilon\). Thus, with tau=3 epsilon,

\[
\|Q\Lambda Q^T-U\Lambda U^T\|_F\leq\tau\|\Lambda\|_F.
\]

Including the rational interval error of A_0 gives a certified distance d between the true center A_0 and B=Q Lambda Q^T. The interval

\[
[\min\Lambda-d,\max\Lambda+d]
\]

contains the true spectrum and has a strictly positive lower endpoint m. The whole line segment between A_0 and B is positive.

In the Q eigenbasis, the exact gradient and Hessian use f_c'(lambda_a) and its divided differences. The calculation uses U instead, with exact rational error bounds for the polar-basis change and interval coefficients. Specifically, if e_i bounds the Frobenius difference between the true rotated A_i and its rational U-basis proposal, the gradient error is bounded by

\[
L_c d\|A_i\|_F+\|f_c'(\Lambda)\|_F e_i.
\tag{10}
\]

The Hessian contains the corresponding linear A_ij error and the quadratic-term error

\[
\frac{2d}{m}\|A_i\|_F\|A_j\|_F
+L_c\{e_i\|A_j\|_F+e_j(\|A_i\|_F+e_i)\}.
\tag{11}
\]

The first term follows by integrating (4) along the positive segment from B to A_0. The coefficient intervals and polar errors supply e_i. Exact repeated proposed eigenvalues use f_c'' directly; they never divide by a zero gap.

Logarithms use a convergent rational enclosure: reduce x=2^k y with 1<=y<2, then use

\[
\log y=2\sum_{j=0}^{N-1}\frac{z^{2j+1}}{2j+1}+R_N,
\quad z=\frac{y-1}{y+1},\quad
0\leq R_N\leq\frac{2z^{2N+1}}{(2N+1)(1-z^2)}.
\tag{12}
\]

The verifier uses N=90. Square roots use integer-square floor brackets. Pi is enclosed by Machin's formula and alternating arctangent series. All subsequent outward rounding and acceptance inequalities use exact fractions. Approximate eigensolvers cannot make a false certificate pass; bad proposals cause the rational residual or positivity gates to fail.

## 5. Uniform finite-radius bounds and finite conditions

At the center, each derivative matrix receives a rational relative bound

\[
-r_iA_0\preceq A_i(0)\preceq r_iA_0,
\quad
-r_{ij}A_0\preceq A_{ij}\preceq r_{ij}A_0.
\tag{13}
\]

A generalized eigensolver proposes r_i and r_ij. Both signs of each inequality are then certified by exact rational LDL factorization with the interval-matrix error subtracted from the diagonal. For box radii R_i, put

\[
\rho=\sum_i r_iR_i+\tfrac12\sum_{ij}r_{ij}R_iR_j.
\]

The program checks rho<1/2. Hence

\[
(1-\rho)A_0\preceq A(t)\preceq(1+\rho)A_0,
\]

and a valid relative bound for A_i(t) is

\[
\frac{r_i+\sum_jr_{ij}R_j}{1-\rho}.
\tag{14}
\]

Together with direct coefficient Frobenius bounds, these inequalities supply every term of (7) throughout (2). All nonzero fluctuation blocks retained in the determinant remain positive; no logarithm crosses its branch point in the box.

The five finite mass coefficients are defined by the exact unperturbed one-loop gradient. This makes the unperturbed target exactly stationary in the truncated potential. It is not a finite-precision choice of a new target. CP-prime covariance of this one-loop determinant makes the two chart-odd tadpoles vanish, even though the full physical theory including higher-loop up-sector effects does not have that symmetry.

The finite Higgs quartic fixes its radial curvature as before. In dimensionless chart coordinates, writing g_h and H_hh for the unretuned loop derivatives, its coefficient is

\[
\delta\lambda_H=-\frac{H_{hh}-g_h}{8(h_0/M_F)^4}.
\]

The corrected loop contribution to H_hh at the center is therefore exactly zero. The finite mass Hessians are constant. The only finite-condition third derivative is the Higgs quartic term, bounded by

\[
3|H_{hh}-g_h|(1+R_h).
\tag{15}
\]

These finite terms are added at one-loop order; they are not reinserted into internal fluctuation masses.

## 6. Combine loops, tree variation and every quality degree

Let K_delta be the exact tree Hessian in the seven chart coordinates and P_delta=K_delta^-1. Its positivity follows from rational LDL. For

\[
T_\delta(t)=t-P_\delta\nabla V_{\mathrm{cert}}(t),
\]

the program bounds the center quality source by b and the Jacobian throughout the box by a nonnegative matrix A. It includes the exact polynomial tree variation, every dimension-five/six quality operator separately, the all-degree ordered-word tail and its derivatives, the certified center loop Hessian, and its finite-radius third-derivative variation.

Uniformity in delta does not come from sampling. In chart coordinates the entire renormalizable one-loop potential and its finite conditions are delta independent. The singlet tree Hessian scales as delta^-2, so the singlet rows of P_delta scale as delta^2, while the Higgs row is unchanged. The loop bound consequently uses its largest singlet preconditioner at delta=1. The tree preconditioned variation is unchanged. Finite quality terms are largest at delta=.1, with the same scaling argument as round007. The tiny higher-degree tail conservatively combines maximal field magnitudes at .1 and maximal inverse singlet curvature at 1.

The weighted row bounds for diag(R)^-1 A diag(R) are

\[
(0.000287561,\ 0.371496022,\ 0.014413479,\ 0.123206593,
\ 0.025954180,\ 0.025954180,\ 0.123206593).
\]

The corresponding normalized self-map bounds b_i/R_i+sum_j A_ij R_j/R_i are

\[
(0.524434566,\ 0.375590920,\ 0.014489425,\ 0.128341003,
\ 0.031486270,\ 0.031486270,\ 0.128341003).
\]

All are strictly below one. Banach's fixed-point theorem supplies existence and uniqueness. Positive curvature follows because P_delta V_cert'' is similar to a symmetric matrix and all its eigenvalues lie in the positive interval 1 plus/minus the certified Jacobian norm. This is potential stability on the local quotient.

Repeated positive iteration e <- b+A e, with upward rational rounding, gives the refined enclosure in section 1. The code checks that the final vector is a supersolution. A transparent local continuation of the previous all-degree mass/topological envelope function is then applied, with all original physical parameters and the original positive-scaling helper. It exposes the exact total and checks the tighter bound in (3) with fractions. Its decimal result is compared with the original function, the reused helper hash is recorded, and inverse-matrix denominators are enlarged consistently. The selected bare-theta-zero branch remains an input.

## 7. What has and has not advanced

The previous one-loop spectrum established positivity at one stationary point using high-precision calculations. The previous all-degree quality basin covered a classical potential. The present certificate supplies the missing finite-radius bridge for equation (1), with explicit interval bounds on the complete renormalizable determinant rather than an extrapolation from that point.

The all-degree quality potential's own loop insertions, two-loop gauge/up contributions to the vacuum, generic ultraviolet renormalizable alignment-breaking coefficients, direct radiative theta matching, pole masses, running/refitting and global vacuum selection remain separate physical tasks. No full strong-CP solution or historical priority for the general matrix tools is claimed.

Run `python verify_quantum_basin.py`, followed by `python audit_quantum_basin.py`. The first writes `quantum_basin_results.json`; the second writes `quantum_basin_audit_results.json`. The first script requires only the pinned common Python libraries and the published round006/007 quality helper sources. No network is used by the verifier.

## Primary sources

1. S. P. Martin and H. H. Patel, *Two-loop effective potential for generalized gauge fixing*, Phys. Rev. D 98, 076008 (2018), https://arxiv.org/html/1808.07615v1 . The general background-field gauge determinant and one-loop functions establish the conventions; the matrix certificate above is derived here.
2. E. G. Effros, *A matrix convexity approach to some celebrated quantum inequalities*, PNAS 106, 1006–1008 (2009), https://pmc.ncbi.nlm.nih.gov/articles/PMC2633548/ . Section 2 states the standard operator convexity of x log x. Equation (5) gives a self-contained proof of the particular derivative positivity used here.
3. G. H. S. Alves and C. C. Nishi, *Effective description of Nelson-Barr models and the theta parameter*, https://arxiv.org/html/2506.03257v2 . This source was inspected for the distinct quality-insertion matching question. Its one-loop matching results are not silently included in equation (1).
