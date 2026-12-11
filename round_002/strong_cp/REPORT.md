# PC-2 continuation: ultraviolet tests of Hermitian flavor transmission

**11 December 2026. Status: PC-2 remains unsolved by this investigation.**

This continues the first exploration by replacing its arbitrary flavor matrices with explicit field contents, symmetries, matching equations, and counterexamples. Three candidate restrictions were tested: a minimal nonsupersymmetric CP × Z2 model; a stronger Abelian symmetry intended to forbid its dangerous operators; and a supersymmetric model with a specified CP-breaking vacuum and low-scale flavor-blind mediation as an intended completion.

The useful surviving results are a sharp mixing/quality bound within a stated one-vectorlike-quark class, a constructive minimum-mixing reconstruction, and an exact finite soft-threshold diagnostic with a controlled expansion. These are bounded mathematical/model-building results. They are not a new experimentally identified mechanism, a complete quantum-gravity completion, or an all-diagram calculation of the neutron electric dipole moment. Novelty is not established.

## 1. Target, conventions, and literature boundary

The catalogue metadata and authoritative statement URL are recorded in `problem.json`: explain why the rephasing-invariant strong angle is below roughly 10^-10 near zero while weak interactions violate CP. The previous report's Hermitian transport identity does not supply an ultraviolet symmetry or constrain finite matching by itself.

We track the mass contribution \(\vartheta=\arg\det\mathcal M\). Its overall sign in \(\bar\theta\) depends on mass-term conventions. All bounds below concern absolute values and are independent of that choice. In supersymmetric models the gluino phase also contributes with its adjoint anomaly coefficient; a real tree-level gluino mass is an explicit assumption, and the soft-threshold calculation below is identified as the quark self-energy contribution.

The mechanisms being explored are established. Hiller and Schmaltz explain how supersymmetric nonrenormalization permits complex Hermitian wave functions while protecting a chosen real superpotential, and why mediation below the CP scale is important [1]. Dine and Draper identify dangerous scalar portals, higher-dimensional operators, and soft terms [2]. The complete one-loop effective matching of Alves and Nishi gives a substantially stronger reference than an informal diagram estimate [3]. In particular, its CP4 cancellation is an existing result, already present in the model of Cherchiglia and Nishi [4].

The one-vectorlike-quark parameterization of Cherchiglia and Nishi already contains the whitened antisymmetric matrix used below [5, equations (55)–(62)]. Our sharp minimization is a direct corollary of that structure; we do not claim to have discovered Nelson–Barr matching or its parameterization. Work on orthogonal Nelson–Barr couplings and horizontal symmetries also exists [6, Appendix A]. Irreducible mediator corrections are separately studied by Valenti and Vecchi [7]; removing a scalar threshold is not a calculation of those corrections.

## 2. Candidate I: minimal CP × Z2 with one complex scalar

Add one vectorlike down quark \(D_L,D_R\sim(3,1,-1/3)\) and one complex gauge-singlet scalar \(S\). Let \(D_L,D_R,S\) be odd under Z2 and all SM fields even. With conventional CP, the following coefficients can be real:

\[
-\mathcal L\supset
\bar Q_LY_dHd_R+\bar Q_LY_u\widetilde H u_R
+\bar D_L(gS+\widetilde g S^*)d_R
+M\bar D_LD_R+\text{h.c.}
\]

Here \(g,\widetilde g\) are real row vectors, \(M>0\) has mass dimension one, and Yukawa couplings are dimensionless. CP restricts the bare topological angle to a CP-invariant branch; we select its zero branch and positive real determinant signs. This discrete branch choice is an assumption, not a cancellation adjusted to one part in 10^10.

After \(S\) acquires a complex expectation value, define \(B=g\langle S\rangle+\widetilde g\langle S\rangle^*\). The down mass matrix is

\[
\mathcal M_d=\begin{pmatrix}m&0\\B&M\end{pmatrix},\qquad
\det\mathcal M_d=M\det m\in\mathbb R.
\]

For light masses small compared with the heavy physical mass \(\sqrt{M^2+BB^\dagger}\), integrating out the heavy quark gives

\[
K_{d_R}=I+\frac{B^\dagger B}{M^2},\qquad
H_d=m\left(I-\frac{B^\dagger B}{M^2+BB^\dagger}\right)m^T.
\tag{1}
\]

Equation (1) is exact in \(B/M\), at leading order in light/heavy masses. It is the desired positive Hermitian transmission mechanism. The full block determinant is exact without that expansion.

### A genuine weak-CP benchmark with a controlled hierarchy

Take

\[
m=\epsilon\begin{pmatrix}1&1&0\\0&2&1\\1&0&3\end{pmatrix},
\quad M_u=\epsilon\operatorname{diag}(1,4,9),
\quad B=(1,i,0),\quad M=1.
\]

The determinant of the complete colored quark matrix is \(252\epsilon^6>0\), while

\[
\operatorname{Im}\det[H_u,H_d]
=-\frac{1040000}{3}\epsilon^{12}\ne0.
\]

At \(\epsilon=10^{-3}\), direct diagonalization of the full 4×4 down matrix gives a nonzero light CKM quartet of approximately -0.01000013. The effective light squared masses agree with the full calculation within \(3.55\times10^{-7}\) relative error. This verifies actual weak CP and the expansion regime. The benchmark is not a fit to measured flavor parameters.

### Scalar matching defeats generic protection

Write \(S=(S_1+iS_2)/\sqrt2\), with real scalar Yukawa vectors \(F_1=a\) and \(F_2=ib\). Let their vevs be \(u=(u_1,u_2)\), their real positive Hessian be \(\mathcal H\), and the portal matrix be \(\Gamma\), so \(\gamma'=\Gamma u\). The leading-log result of [3, equation (152)] depends on

\[
\vartheta_{\rm LL}
=\frac{a\cdot b}{8\pi^2}
\left[(\mathcal H^{-1}\Gamma u)_1u_2
-(\mathcal H^{-1}\Gamma u)_2u_1\right]
\log\frac{\Lambda_{\rm CP}}{M_{\rm VLQ}},
\tag{2}
\]

up to the overall angle convention. The bracket is dimensionless. Equation (2) is an application of an existing matching result, not an independently completed one-loop calculation.

A consistent separated-scale test chooses

\[
\mathcal H=f^2\begin{pmatrix}2&0.3\\0.3&3\end{pmatrix},
\quad\Gamma=\operatorname{diag}(0.1,0.2),\quad u=(f,f),
\]

The Hessian is realized at \((S_1,S_2)=(f,f)\) by the bounded CP- and Z2-invariant potential
\(V=(S_1^2-f^2)^2/4+3(S_2^2-f^2)^2/8+3(S_1^2-f^2)(S_2^2-f^2)/40\), before the small electroweak-vev corrections. The script differentiates this potential exactly.

\(a=g(1,0,0)\), \(b=g(1,1,0)\), and \(M=gf\). The physical heavy mass before electroweak breaking is \(2gf\). With \(g=0.005\), \(f/M_{\rm VLQ}=100\). The scalar bracket is exactly \(-13/591\), giving \(\vartheta_{\rm LL}\simeq-3.20739\times10^{-8}\). Thus even this small coupling does not automatically make the illustrated leading logarithm acceptable. Smaller couplings or alignment can suppress it; this is not a universal exclusion of the model.

## 3. Candidate II: strengthen the Abelian symmetry

An apparent repair is to replace Z2 by a larger Abelian group so that \(S^2\) and the phase-sensitive portal are forbidden. This fails to transmit a tree-level CKM phase in the following minimal class.

### Proposition 1: the one-scalar Abelian obstruction

Assume one Higgs doublet, one vectorlike down quark with an allowed real bare mass, one complex scalar, conventional CP in the charge basis, full-rank real renormalizable SM Yukawa matrices, and a diagonal phase symmetry which is a product of U(1) and finite Abelian groups. There are no additional CP-breaking sources or higher-dimensional transmission operators.

If \(S^2\) is not neutral, the quark mass matrices can all be made real after the scalar develops its vev. Consequently tree-level weak CP is absent. If the construction transmits nonzero tree-level weak CP, \(S^2\) must be neutral and the symmetry allows both

\[
S^2H^\dagger H+\text{h.c.},\qquad
\frac{S^2}{\Lambda}\bar D_LD_R+\text{h.c.}
\tag{3}
\]

with independent CP-even real coefficients.

**Proof.** Denote the scalar character additively by \(s\), and the vectorlike-quark character by \(d_D\). A right-handed down quark can couple through \(S\) only if its charge is \(d_D-s\), and through \(S^*\) only if its charge is \(d_D+s\). A field can have both couplings only when \(2s=0\).

When \(2s\ne0\), the two sets of right-handed fields are disjoint. Every entry of \(B\) in either charge block has just the common phase \(e^{+i\phi}\) or \(e^{-i\phi}\). Rephase the right-handed fields by the inverse of that block phase. The SM Yukawa selection rule connects each such right-handed charge block to a definite left-handed block. Apply the same phase to that left-handed block and to the up-type fields it couples to. All allowed SM Yukawa entries remain real, while \(B\) becomes real. Blocks not coupled to \(B\) need no phase. This proves the first claim, including generation-dependent charges and texture zeros. The allowed bare mass makes \(\bar D_LD_R\) neutral, proving the second claim when \(2s=0\).

The checker enumerates all coupling-charge assignments for Z2 through Z32 and explicitly tests a generation-dependent Z4 escape. Its rephased \(H_d\) is real to \(1.4\times10^{-16}\). Enumeration supports the proof; it is not the reason the all-Abelian statement holds.

The assumptions matter. Additional scalars, higher-dimensional spurions, non-Abelian flavor groups, and nonconventional CP such as CP4 can evade this proposition. It is not a no-go theorem for Nelson–Barr models generally. In particular, [4] and [6] already develop alternatives outside its exact unbroken-symmetry assumptions.

## 4. A sharp quality bound tied to required mixing

The previous obstruction permits a quantitative diagnostic rather than only an operator list.

### Proposition 2: minimum mixing for a fixed CP embedding

Let \(H\) be a positive Hermitian 3×3 target for (1) in a fixed ultraviolet CP basis, and put

\[
P=\operatorname{Re}H,\qquad Q=\operatorname{Im}H,\qquad
\ell^2=1-\frac{\det H}{\det P}.
\tag{4}
\]

Then \(0\leq\ell<1\). Every one-vectorlike-quark realization (1) obeys

\[
\boxed{\frac{\|B\|^2}{M^2}\geq\frac{2\ell}{1-\ell}},
\qquad
\boxed{\frac{\|\operatorname{Re}B\|\,\|\operatorname{Im}B\|}{M^2}
\geq\frac{\ell}{1-\ell}}.
\tag{5}
\]

Both bounds are sharp in this matching class with unrestricted real \(m\).

**Proof of the lower bounds.** Set \(p=\operatorname{Re}B/M\), \(q=\operatorname{Im}B/M\), \(s=\|p\|^2+\|q\|^2\), and \(A^2=\|p\|^2\|q\|^2-(p\cdot q)^2\). The determinant lemma applied before the real congruence by \(m\) gives

\[
\ell^2=\frac{A^2}{1+s+A^2}.
\]

Since \(s\geq2A\), solving this inequality yields \(A\geq\ell/(1-\ell)\). Also \(\|p\|\|q\|\geq A\). These prove (5). Equality requires equal-length orthogonal real and imaginary parts.

**Constructive attainment.** The real antisymmetric matrix \(K=P^{-1/2}QP^{-1/2}\) has eigenvalues \(0,\pm i\ell\). Choose real orthonormal vectors \(e,f\) with \(K=\ell(ef^T-fe^T)\), and set

\[
z=\sqrt\ell\,P^{1/2}(e+if),\qquad
A_0=H+zz^\dagger\in\mathbb R^{3\times3}.
\]

The matrix \(A_0\) is positive. Take any real factorization \(m m^T=A_0\), set \(w=m^{-1}z\), and choose

\[
B^\dagger=\frac{M w}{\sqrt{1-\|w\|^2}}.
\]

Direct calculation gives \(\|w\|^2=2\ell/(1+\ell)\), reproduces \(H\), and attains (5). The zero-\(\ell\) case is the real target with \(B=0\).

The checker reconstructs 250 random positive targets, with maximum entry error \(2.49\times10^{-14}\), and saturates the mixing bound within \(1.78\times10^{-13}\). The rational weak-CP benchmark has \(\ell=1/2\) and \(\|B\|^2/M^2=2\), exactly saturating it.

**Basis qualification.** Equation (4) is invariant under real congruences, but not under arbitrary complex rephasings of a phenomenological CKM input. It measures a specified CP embedding. A universal number inferred from observed quark data would require minimizing over those embeddings and fitting masses at a common scale. We have not done that. The underlying \(K\) parameterization is prior art [5]; the minimum and the following combined robustness statement are presented as derived diagnostics, without a priority claim.

### Corollary: sharp worst-case sensitivity to the allowed mass operator

For the one-scalar model suppose \(\|g\|,\|\widetilde g\|\leq g_*\). Write \(\langle S\rangle=x+iy\). Then

\[
\|\operatorname{Re}B\|\,\|\operatorname{Im}B\|
=|xy|\,\|g+\widetilde g\|\,\|g-\widetilde g\|
\leq g_*^2|\operatorname{Im}(\langle S\rangle^2)|.
\]

The last step follows from \(\|g+\widetilde g\|\|g-\widetilde g\|\leq\|g\|^2+\|\widetilde g\|^2\). By Proposition 1 the CP-invariant operator

\[
\delta\mathcal L=-\frac{c}{2\Lambda}(S^2-S^{*2})\bar D_LD_R+\text{h.c.}
\]

is allowed. It gives the purely imaginary mass shift \(\delta M=ic\operatorname{Im}(\langle S\rangle^2)/\Lambda\). Because the full block determinant is exact,

\[
|\delta\vartheta|=\arctan\frac{|c|\,|\operatorname{Im}(\langle S\rangle^2)|}{M\Lambda}.
\]

For \(0<\ell<1\), demand robustness against every allowed coefficient \(|c|\leq C\). Equations (5) imply

\[
\boxed{\sup_{|c|\leq C}|\delta\vartheta|
\geq\arctan\left[\frac{CM}{g_*^2\Lambda}\frac{\ell}{1-\ell}\right]}.
\tag{6}
\]

The bound is sharp: equal-length orthogonal \(g,\widetilde g\), a scalar phase of \(\pi/4\), and the constructive minimum-mixing solution attain the intervening inequalities. A necessary condition for the stated robustness at tolerance \(\theta_*\) is

\[
\frac M\Lambda\leq\tan\theta_*\,\frac{g_*^2(1-\ell)}{C\ell}.
\]

This is a **worst-case coefficient bound**, not an inevitable nonzero angle in every ultraviolet completion. A specified completion may have \(c=0\), suppress it dynamically, add a protecting symmetry outside the class, or arrange correlations. Such additional assumptions must be supplied. The bound also keeps a finite matching correction distinct from a statement about all higher-order diagrams.

### Constructive alignment and its failure channel

Minimum mixing has \(\operatorname{Re}B\perp\operatorname{Im}B\). Therefore the CP-even and CP-odd scalar Yukawa vectors are orthogonal, \(a\cdot b=0\), and the leading invariant in (2) vanishes even with nonzero weak CP. This is a practical constructive route to a better candidate, not merely a no-go argument.

It is not protected against generic SM flavor breaking. Right-handed down-quark wave-function running contributes

\[
\frac{d(a\cdot b)}{d\log\mu}\supset
\frac{2}{16\pi^2}a(Y_d^\dagger Y_d)b^T.
\]

For the exact benchmark, the unscaled expression on the right is 1 although \(a\cdot b=0\). Thus a high-scale orthogonality boundary condition produces a calculable leading-log misalignment. Substitution in (2) gives a two-loop double-log channel. The complete finite two-loop matching, other spurions, and flavor fit remain missing. The horizontal-symmetry and orthogonality literature [6] overlaps this idea; no new mechanism is claimed.

## 5. Candidate III: an explicit supersymmetric CP vacuum

Consider chiral superfields of the MSSM, vectorlike \(D,\bar D\), singlets \(S_1,S_2,X_1,X_2\), and the superpotential

\[
W=W_{\rm MSSM}^{\rm real}
+D(g_1S_1+g_2S_2)d^c+M D\bar D
+\lambda_1X_1(S_1^2+f_1^2)
+\lambda_2X_2(S_2^2-f_2^2).
\tag{7}
\]

All coefficients and \(f_i\) are real. With positive nonsingular Kähler metric, \(S_1=if_1\), \(S_2=f_2\), \(X_i=D=\bar D=0\) is an F-flat vacuum with massive CP-sector fluctuations for nonzero \(\lambda_i f_i\). The tree-level mixing is \(B=if_1g_1+f_2g_2\), so the benchmark above can be realized by field vevs and real couplings.

A Z2 assigns odd parity to \(S_i,D,\bar D\). As a perturbative selection rule one can additionally assign Z4 R charges

| Fields | R charge modulo 4 |
| --- | ---: |
| \(Q,L,S_1,S_2\) | 0 |
| \(u^c,d^c,e^c,H_u,H_d,D,\bar D\) | 1 |
| \(X_1,X_2\) | 2 |

The superpotential has R charge 2. These charges permit (7), forbid \(X_iH_uH_d\) and \(X_iD\bar D\), and let Z2 forbid the unwanted \(QH_d\bar D\) entry. This is a specified candidate superpotential, not a claim that the displayed terms are the most general allowed ones. Discrete-R anomaly cancellation and a complete supersymmetry-breaking sector have not been supplied.

Above supersymmetry breaking, holomorphic nonrenormalization and positive Hermitian canonical normalization preserve the chosen zero mass-determinant phase. Real flavor-blind gauge mediation below the CP scale is the intended protection after supersymmetry breaking. This strategy is established [1], rather than a new solution produced here.

### A decisive allowed ultraviolet deformation

Add two gauge-neutral chiral fields \(N,\bar N\), both Z2 even, with R charges 0 and 2. The real renormalizable superpotential

\[
W_N=\Lambda N\bar N+y\bar N S_1S_2+kN D\bar D
\tag{8}
\]

respects every listed symmetry. Eliminating the heavy neutral pair gives exactly

\[
W_{\rm eff}=-\frac{yk}{\Lambda}S_1S_2D\bar D,
\qquad M_D=M-i\frac{yk f_1f_2}{\Lambda}.
\tag{9}
\]

The full F-flat solution has \(N=-iyf_1f_2/\Lambda\), \(\bar N=0\). Color remains unbroken. The mass determinant therefore has phase

\[
\delta\vartheta=-\arctan\frac{yk f_1f_2}{M\Lambda}.
\]

This is tree-level matching, so supersymmetric nonrenormalization does not remove it. Integrating out the now complex colored mass shifts the low-energy topological coefficient; it does not erase the invariant angle. Positive canonical normalization cannot cancel its phase.

This deformation does not disprove the fixed renormalizable theory without \(N,\bar N\). It proves that the listed symmetries do not protect that theory against this allowed ultraviolet threshold. The same sharp bound (6) applies with \(\|g_1\|,\|g_2\|\leq g_*\), because \(f_1f_2\geq\|\operatorname{Re}B\|\|\operatorname{Im}B\|/g_*^2\).

## 6. Finite soft thresholds: aligned trilinears are insufficient

There is a second concrete obstruction after supersymmetry breaking. In the physical quark mass basis let \(D=\operatorname{diag}(d_i)>0\), let the gluino mass be real, and define the actual left-right block of the Hermitian squark mass-squared matrix as \(\Delta_{LR}=-aD\) with real mass \(a\). This fixes the sign convention: the finite zero-momentum self-energy is \(-k m_{\tilde g}[F(\mathcal S/m_{\tilde g}^2)]_{LR}\), where \(F(x)=x\log x/(x-1)\) and \(\mathcal S\) is the full squark matrix. The finite part of the usual \(B_0\) integral is \(-F\); its divergent identity has no LR block. Let \(L,R\) denote positive Hermitian left/right squark mass-squared matrices. The one-loop contribution linear in \(\Delta_{LR}\) is therefore

\[
\Sigma=\frac{2\alpha_s}{3\pi}m_{\tilde g}a
\int_0^\infty ds\,\frac{s}{s+m_{\tilde g}^2}
(s+L)^{-1}D(s+R)^{-1}.
\tag{10}
\]

Here \(s,L,R,m_{\tilde g}^2\) have mass dimension two and \(\Sigma\) dimension one. Quantitative use of the first-LR approximation requires \(\|aD\|\) small compared with the relevant positive squark mass-squared eigenvalues; for any fixed \(0<\varepsilon<1\) the counterexample can satisfy that condition by taking light quark masses sufficiently small. The usual one-loop degeneracy limit is \(\Sigma=k m_{\tilde g}aD/(2m_0^2)\), where \(k=2\alpha_s/(3\pi)\). The flavor danger behind this expression is already identified in [1, Appendix D]; the following finite formulas and error bounds are our independently checked diagnostic.

These are symmetry-allowed soft sources after CP breaking. For example, real-coefficient Kähler operators containing \(Z^\dagger Z S_1^\dagger S_2 Q_1^\dagger Q_2+\text{h.c.}\) can produce an imaginary Hermitian off-diagonal left mass, while \(Z^\dagger Z(d_1^{c\dagger}d_2^c+\text{h.c.})\) gives a real right mixing. Appropriate inverse powers of their mediation masses restore Kähler dimension two. Both structures respect the stated Z2 and R selection rules. Ideal flavor-blind mediation below the CP scale is an additional restriction that suppresses them.

### An elementary finite counterexample

Take two flavors, \(m_{\tilde g}=a=m_0>0\), and

\[
L=m_0^2(I+\varepsilon\sigma_y),\quad
R=m_0^2(I+\varepsilon\sigma_x),\quad0<\varepsilon<1.
\]

After the substitution \(t=m_0^2/(s+m_0^2)\), (10) is an integral on \([0,1]\). Define

\[
\begin{aligned}
c_0&=\frac{\operatorname{atanh}\varepsilon}{2\varepsilon},\\
c_1&=\frac{\operatorname{atanh}\varepsilon-\varepsilon}{2\varepsilon^2},\\
c_2&=-c_0-\frac{\log(1-\varepsilon^2)}{2\varepsilon^2}.
\end{aligned}
\]

Then

\[
D+\Sigma=A D+b(\sigma_yD+D\sigma_x)+c\sigma_yD\sigma_x,
\quad A=1+kc_0,\ b=-kc_1,\ c=kc_2.
\]

Its determinant is exactly

\[
\det(D+\Sigma)=d_1d_2(A^2+c^2-2b^2)
+i(d_1^2-d_2^2)(Ac-b^2).
\tag{11}
\]

**Strict noncancellation proof.** The three \(c_j\) are the moments of \((\varepsilon t)^j\) under the positive weight
\(w(t)=(1-t)/(1-\varepsilon^2t^2)^2\). Hence \(c_0c_2-c_1^2>0\), and

\[
Ac-b^2=kc_2+k^2(c_0c_2-c_1^2)>0.
\]

Also \(A^2+c^2-2b^2\geq1+2kc_0+k^2(c_0-c_2)^2>0\). Thus unequal quark masses give a nonzero phase of definite sign throughout \(0<\varepsilon<1\). This is an exact determinant statement for the specified one-loop threshold matrix. The powers of \(k\) generated by taking its determinant are not a computation of two-loop diagrams.

For illustrative \(\alpha_s=0.1\), \(d_2/d_1=20\), and \(\varepsilon=0.01\), the phase is \(-3.4667364101\times10^{-6}\). Reducing this particular mass-phase contribution below \(10^{-10}\) requires \(\varepsilon\lesssim5.3710\times10^{-5}\). These numbers are benchmark sensitivities, not a universal experimental bound on all squark spectra.

To test the left-right insertion approximation, the checker separately diagonalizes the full 4×4 Hermitian squark matrix and evaluates its finite matrix loop function \(F(x)=x\log x/(x-1)\). With largest quark mass \(0.002m_0\), its phase differs from (11) by \(1.60\times10^{-6}\) relative. Both squark eigenvalue sets remain positive. The separate gluino mass correction is suppressed as the light-quark masses divided by \(m_0\) vanish; it has not been included, nor have Higgs and other diagrams. No claim is made to have computed the complete physical angle through two loops.

### A controlled general bound

Let \(L=m_0^2(I+\epsilon_LX)\), \(R=m_0^2(I+\epsilon_RY)\), where \(X,Y\) are Hermitian with operator norms at most one, and \(0\leq\epsilon_L,\epsilon_R<1\). Keep \(m_{\tilde g}=a=m_0\). The part of the angle linear in \(k\) is

\[
\vartheta^{(1)}=\frac{k\epsilon_L\epsilon_R}{12}
\operatorname{Im}\operatorname{tr}(D^{-1}XDY)+\mathcal R,
\]

with the rigorous soft-expansion remainder

\[
|\mathcal R|\leq
\frac{kn\,\kappa_D\epsilon_L\epsilon_R
(\epsilon_L+\epsilon_R-\epsilon_L\epsilon_R)}
{20(1-\epsilon_L)(1-\epsilon_R)},\qquad
\kappa_D=d_{\max}/d_{\min}.
\tag{12}
\]

Expand both resolvents on \([0,1]\). Terms with only one nontrivial side have real trace. A term with powers \(p,q\geq1\) has integral coefficient \(1/[(p+q+1)(p+q+2)]\); it equals \(1/12\) at \(p=q=1\) and is at most \(1/20\) thereafter. Bounding each trace by \(n\kappa_D\) and summing the remaining two geometric series proves (12).

There is also a sharp invariant bound:

\[
\left|\operatorname{Im}\operatorname{tr}(D^{-1}XDY)\right|
\leq\frac{\kappa_D-\kappa_D^{-1}}2
\|X_{\rm off}\|_F\|Y_{\rm off}\|_F.
\tag{13}
\]

To see this, pair the \(i,j\) and \(j,i\) trace terms. Their imaginary part is
\((d_j/d_i-d_i/d_j)\operatorname{Im}(X_{ij}Y_{ji})\), then apply Cauchy–Schwarz. Matrices supported only on the extreme-mass pair, with a relative imaginary phase, attain equality. Sixty random matrix checks satisfy (12) and (13); these tests support the written proofs. Equation (12) controls the soft-splitting expansion at one loop, not unknown higher-loop diagrams.

## 7. Decisive conclusions and remaining work

The stronger Abelian symmetry attempt fails at tree level within its stated minimal class: it removes the weak CP phase along with the unwanted operator. The Z2 model has a concrete positive Hermitian matching and can generate weak CP, but it does not automatically suppress scalar thresholds or dimension-five mass operators. The supersymmetric candidate protects its chosen renormalizable superpotential and supplies an explicit CP vacuum, but the specified symmetries permit a neutral-mediator ultraviolet deformation that immediately produces a strong mass phase. After soft breaking, aligned trilinears alone do not suffice; the finite calculation exhibits the additional restriction needed on both chirality sectors.

The minimum-mixing reconstruction remains a constructive lead. It simultaneously gives real determinant, nonzero weak CP, and orthogonality that removes the leading scalar threshold invariant. A worthwhile next calculation is a complete two-loop matching for a specified symmetry/spurion completion of that alignment, with all allowed operators and a realistic flavor fit. That calculation has not been completed here. Neither a known gauge-mediated model nor a fitted benchmark would establish that Nature uses this mechanism; this work has not produced a new full resolution of PC-2.

The sharp robustness bound (6), the explicit neutral-mediator matching, and the finite soft-threshold formulas are suitable for independent scrutiny as scoped results. Existing NB quality arguments, parameterization, and mass-insertion formulas substantially overlap their ingredients. A dedicated priority review would be necessary before describing any part as a new publication result.

## Reproduction and sources actually read

Run:

```bash
python verify_uv_leads.py
python verify_soft_threshold.py
```

The scripts write `uv_results.json` and `soft_threshold_results.json`. Captured successful outputs are `uv_stdout.txt` and `soft_threshold_stdout.txt`. They are research checks, not official Commons verifiers. No formal proof assistant was used. Source URLs and retrieval hashes are recorded in `sources/retrieval_manifest.json`; research source caches are not part of the proposed publication deliverable.

1. Hiller and Schmaltz, *Strong-weak CP hierarchy from non-renormalization theorems*: https://arxiv.org/html/hep-ph/0201251v1 — sections 3–6 and Appendix D read.
2. Dine and Draper, *Challenges for the Nelson–Barr Mechanism*: https://arxiv.org/html/1506.05433v2 — scalar thresholds, higher-dimensional operators, and supersymmetric sections read.
3. Alves and Nishi, *Effective description of Nelson–Barr models and the theta parameter*: https://arxiv.org/html/2506.03257v2 — matching and applications, especially equations (114), (143), and (152), read.
4. Cherchiglia and Nishi, *Solving the strong CP problem with non-conventional CP*: https://arxiv.org/html/1901.02024v2 — retrieved; the one-loop result was cross-checked against the detailed treatment in [3].
5. Cherchiglia and Nishi, *Consequences of vector-like quarks of Nelson–Barr type*: https://arxiv.org/pdf/2004.11318 — full PDF obtained and section VII/Appendix D read.
6. Dine, Perez, Ratzinger and Savoray, *Nelson–Barr ultralight dark matter*: https://arxiv.org/pdf/2405.06744 — full PDF obtained, model and Appendix A read. Its orthogonality convention concerns the S/S* vectors; our scalar-component orthogonality is related but must not be conflated with it.
7. Valenti and Vecchi, *The CKM Phase and theta-bar in Nelson–Barr Models*: https://arxiv.org/pdf/2105.09122 — full PDF obtained; abstract and model/correction scope consulted.
8. Vecchi, *Spontaneous CP violation and the strong CP problem*: https://arxiv.org/html/1412.3805v1 — source/spurion discussion carried forward from exploration 001 and consulted for this continuation.

Research execution: ChatGPT / GPT-6 Astra Pro. Project direction: Willy Nilsson. These claims require independent scientific review.
