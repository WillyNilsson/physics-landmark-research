# A positive-integral certificate for radiative communication between the two light families

**12 December 2026. Project direction: Willy Nilsson. Derivation, code and review: ChatGPT.**

The active squared down-quark mass matrix is a five-site Jacobi chain. Its endpoint propagator is a single rational function with a positive numerator. This gives an exact integral for the matrix logarithm that controls the up-Yukawa insertion into the one-loop scalar potential. We bound that integral by functions of the three heavy eigenvalues alone, without dividing by the tiny light-quark masses. The two bounds differ by less than two parts in a billion at the benchmark. We also give a uniform upper bound throughout the previously certified classical vacuum box.

This closes a numerical-cancellation and light-mass-bound problem for a specific radiative potential coefficient. It does not evaluate the missing physical strong-angle amplitude. General graph representations of matrix functions and resolvents are established mathematics [1]; no priority claim is made for those tools.

## 1. The exact chain

Remove the eta phases by the vectorial rephasing in round007. Omit the exactly disconnected bottom state and order the remaining left-handed states as

\[
(d_1,F_1,D,F_2,d_2).
\]

Their squared mass matrix is

\[
H=\begin{pmatrix}
 m_1^2&m_1f&0&0&0\\
 m_1f&f^2+M_F^2&-uM_F&0&0\\
 0&-uM_F&M_D^2+2u^2&-uM_F&0\\
 0&0&-uM_F&f^2+M_F^2&m_2f\\
 0&0&0&m_2f&m_2^2
\end{pmatrix}.
\tag{1}
\]

All displayed masses are positive and are the renormalized tree parameters of the existing benchmark. Define

\[
\mathcal P=m_1m_2 f^2u^2M_F^2>0.
\]

The inverse-matrix cofactor gives, at every Euclidean squared momentum \(t\ge0\),

\[
\boxed{[(H+tI)^{-1}]_{15}=\frac{\mathcal P}{\det(H+tI)}.}
\tag{2}
\]

The four off-diagonal factors are the only path between the endpoints. Their two negative signs cancel. Equation (2) is exact in every heavy mixing angle and every mass ratio. Equivalently, for an analytic function \(h\) and the five eigenvalues \(\lambda_j\),

\[
[h(H)]_{15}=\mathcal P\,h[\lambda_1,\ldots,\lambda_5],
\tag{3}
\]

where the bracket is the fourth divided difference, extended continuously at repeated nodes. This follows by the Cauchy formula and (2), or by residues for distinct eigenvalues and continuity. In particular, every endpoint matrix moment through degree three vanishes. The fourth is \(\mathcal P\).

A naive derivative bound on (3) can still be poor: the fourth derivative of a logarithmic function diverges near a massless eigenvalue. The resolvent integral retains the compensating mass factors.

## 2. A convergent integral with a definite sign

Let

\[
F_{12}=\left[H^2\left(\log(H/\mu^2)-I\right)\right]_{15}.
\tag{4}
\]

The notation retains the original two-light-family label, despite their new matrix positions. The logarithm has the standard resolvent representation. Polynomial division gives

\[
H^2(H+tI)^{-1}=H-tI+t^2(H+tI)^{-1}.
\]

The first two terms have zero endpoint entry, as do the scale and constant contributions proportional to \(H^2\). Therefore

\[
\boxed{F_{12}=-\mathcal P\int_0^\infty
\frac{t^2\,dt}{\det(H+tI)}<0.}
\tag{5}
\]

The integral converges at both ends. It is also exactly independent of \(\mu\). The sign has no dependence on choosing a renormalization scale or on numerical cancellation among eigenvectors.

More generally, for \(k=0,1,2,3\),

\[
[H^k\log H]_{15}
=(-1)^{k+1}\mathcal P\int_0^\infty
\frac{t^k\,dt}{\det(H+tI)}.
\tag{6}
\]

Only functions with an established integral representation may use such a sign argument. A physical multi-loop kernel is not presumed to have a positive measure merely because it contains logarithms.

## 3. Removing the light eigenvalues from the upper bound

Regroup (1) into its two endpoints and three internal states:

\[
H=\begin{pmatrix}A&B\\B^T&C\end{pmatrix},
\qquad A=\operatorname{diag}(a_1,a_2),\quad a_i=m_i^2.
\]

The heavy block \(C\) is positive definite. The Schur complement at momentum \(t\) is

\[
S(t)=tI+A-B(C+tI)^{-1}B^T.
\]

Positivity of \(H\) gives \(S(0)>0\). Inverse monotonicity for positive matrices implies

\[
tI\preceq S(t)\preceq tI+A.
\]

These are Loewner bounds on positive matrices, so determinant monotonicity yields

\[
t^2\det(C+tI)\le\det(H+tI)
\le(t+a_1)(t+a_2)\det(C+tI).
\tag{7}
\]

Combining (5) and (7),

\[
\boxed{
\mathcal P\int_0^\infty\frac{t^2\,dt}
{(t+a_1)(t+a_2)\det(C+tI)}
\le -F_{12}\le
\mathcal P\int_0^\infty\frac{dt}{\det(C+tI)}.
}
\tag{8}
\]

This is uniform in the small endpoint masses, with their explicit product retained in \(\mathcal P\). If both masses tend to zero proportionally, \(S(t)\to tI\) for each \(t>0\). Dominated convergence using the heavy-only upper integrand proves that the upper bound on \((-F_{12})/\mathcal P\) becomes an equality in that limit. The estimate is consequently close to optimal for the benchmark rather than an arbitrary norm envelope.

Write

\[
b=f^2+M_F^2,\quad c=M_D^2+2u^2,\quad d^2=2u^2M_F^2.
\]

The three heavy eigenvalues are

\[
b,\qquad \gamma_\pm=\frac{b+c\pm\sqrt{(b-c)^2+4d^2}}2.
\tag{9}
\]

Their positivity is proved by the rational comparisons \(b,c,bc-d^2>0\). At the benchmark they are approximately

\[
9.0151888558\times10^6,\quad 1.01\times10^{10},\quad
1.1073914491\times10^{10}\quad {\rm GeV}^2.
\]

Both integrals in (8) are elementary. For distinct positive poles \(p_j\) and \(0\le k\le n-2\),

\[
\int_0^\infty\frac{t^k\,dt}{\prod_{j=1}^n(t+p_j)}
=-\sum_{i=1}^n
\frac{(-p_i)^k\log p_i}{\prod_{j\ne i}(p_j-p_i)}.
\tag{10}
\]

Partial fractions prove (10); its divergent upper-limit logarithms cancel because the original integrand is integrable. The program evaluates the rational parameters, the square root, logarithms and every subsequent operation with outward interval rounding at 65 decimal digits. The underlying binary interval endpoints are saved alongside display decimals. This produces the rigorous enclosure

\[
21252.6973 < -F_{12} < 21252.6975\quad {\rm GeV}^4.
\tag{11}
\]

The sharper lower and upper expressions in (8) are approximately

\[
21252.6974486101,\qquad 21252.6974812076\quad {\rm GeV}^4.
\]

Independent 85-digit diagonalization and positive quadrature give

\[
-F_{12}=21252.6974635937963510\ldots\quad {\rm GeV}^4.
\]

The heavy-only upper expression exceeds the numerical value by a relative \(8.287781\times10^{-10}\). Numerical agreement supplements the interval proof; it does not supply its inequalities.

## 4. The actual radiative coefficient bounded by this expression

Round007 calculated a gaugeless charged-Goldstone two-loop potential on the phase slice through the tree broken-Higgs stationary point. There the Goldstone potential mass is zero. Its odd part is

\[
V^{(2)}_{\rm odd}=A_2\sin(\beta-\alpha).
\]

Martin's renormalized sunset functions [2], together with the exact zero moments in section 1, give

\[
\frac{\partial A_2}{\partial\log\mu^2}
=-\frac{6N_c}{(16\pi^2)^2}(Y_uY_u^T)_{12}F_{12}.
\tag{12}
\]

The literal benchmark defines a rational \(Y_u\), and

\[
(Y_uY_u^T)_{12}=-0.00001712369078677912876\ldots .
\]

Consequently (8) gives a negative slope with certified magnitude below

\[
\left|\frac{\partial A_2}{\partial\log\mu^2}\right|
<0.000262691\quad {\rm GeV}^4.
\tag{13}
\]

The numerical value is \(-0.00026269057184147633\ldots\ {\rm GeV}^4\), agreeing with the earlier explicit two-loop computation. Because \(F_{12}\) is scale independent at fixed parameters, this part of the fixed-parameter potential is exactly affine in \(\log\mu^2\). That observation is not a full renormalization-group evolution.

The one-loop beta function includes [3]

\[
\mu\frac{dY_d}{d\mu}\supset
-\frac{3}{2(16\pi^2)}Y_uY_u^T Y_d.
\]

Its insertion into the complete one-loop down-fermion potential has odd sine coefficient

\[
\left.\mu\frac{dV_{1,d}}{d\mu}\right|_{\beta_{Y_d},\rm odd}
=\frac{12N_c}{(16\pi^2)^2}(Y_uY_u^T)_{12}F_{12}
\sin(\beta-\alpha).
\tag{14}
\]

Equations (12) and (14) cancel with the required factor of two. This explains the physical role of the certified matrix function. It controls radiative communication into the scalar potential. It is not a mass-determinant phase or a direct coefficient of \(G\widetilde G\).

## 5. A uniform bound over the classical-quality vacuum box

The all-degree classical basin from round007 provides the conservative fractional magnitude bounds

\[
\epsilon_H=5.2431\times10^{-6},\qquad
\epsilon_X=4.0962\times10^{-10},\qquad
\epsilon_{\eta_1},\epsilon_{\eta_2}\le1.0672\times10^{-9}.
\]

The code compares these rational numbers against the previous exact coordinate envelopes. The eta magnitude bound follows from the triangle inequality, so it includes their permitted small phase movements. General eta phases can still be removed from the renormalizable mass matrix by the same vectorial rephasing, with unequal positive magnitudes allowed.

At fixed couplings, the path numerator obeys

\[
\mathcal P'\le\mathcal P(1+\epsilon_H)^2
(1+\epsilon_X)^2(1+\epsilon_\eta)^2.
\]

An exact rational maximum-row-sum estimate gives

\[
\|C'-C\|_{\rm op}\le\tau<6.829301\quad {\rm GeV}^2.
\]

The eigenvalues of \(C'\) are therefore bounded below by the eigenvalues of \(C\) minus \(\tau\), which remain strictly positive. Insert these three lower bounds into the upper integral of (8). No assumption that entrywise matrix inequalities imply Loewner inequalities is used. The result is

\[
-F'_{12}<21252.94\quad {\rm GeV}^4
\]

throughout the box and the stated coherent \(0.1\le\delta\le1\) family. The physical masses of the undeformed benchmark are fixed along that family, and the fractional envelopes used here are already uniform.

Thus the absolute coefficient in (14) is uniformly below

\[
\boxed{0.000525388\quad {\rm GeV}^4.}
\tag{15}
\]

This last result bounds the specified beta insertion into the fermion potential evaluated over the shifted box. It does not extend the zero-Goldstone-mass formula (12) to arbitrary off-shell Higgs backgrounds. It also does not insert higher-dimensional mass/Yukawa operators into loops. The classical potential operators move the point where the same renormalizable fermion function is evaluated.

## 6. Reproduction and limits

Run `python verify_resolvent_certificate.py`. It proves the cofactor and moment identities symbolically, checks exact rational positivity, encloses the elementary integral expressions with outward interval operations, verifies the uniform-box comparisons, and compares with full mass diagonalization, seven Euclidean propagator inversions and positive numerical quadrature. Its deterministic result is `resolvent_certificate_results.json`.

The remaining strong-CP obligations are unchanged by this scoped certificate: the physical weak/heavy two-loop angle, direct topological matching, radiative quality insertions, the full running theory and its phenomenology still require their own calculations. This is not a Lean formalization or an external verification verdict.

## Sources actually consulted

1. P.-L. Giscard, S. J. Thwaite and D. Jaksch, *Evaluating Matrix Functions by Resummations on Graphs: the Method of Path-Sums*, SIAM J. Matrix Anal. Appl. 34 (2013) 445–469, [arXiv:1112.1588v2](https://arxiv.org/html/1112.1588v2). General graph/resolvent/logarithm background; the scalar cofactor and integral inequalities above are derived explicitly.
2. S. P. Martin, *Two-loop effective potential for a general renormalizable theory and softly broken supersymmetry*, Phys. Rev. D 65 (2002) 116003, [arXiv:hep-ph/0111209v2](https://arxiv.org/html/hep-ph/0111209v2), equations (2.26), (4.4)–(4.5), (4.14)–(4.15). The original kernel and full benchmark sum are in the round007 phase-force note.
3. M. Luo and Y. Xiao, *Two-loop Renormalization Group Equations in the Standard Model*, Phys. Rev. Lett. 90 (2003) 011601, [arXiv:hep-ph/0207271v2](https://arxiv.org/pdf/hep-ph/0207271), equations (1)–(4). The down-Yukawa convention is transposed to left-times-right matrix notation here.
