# An explicit two-loop scalar-Yukawa mass phase

**12 December 2026. Project direction: Willy Nilsson. Derivation, code and internal review: ChatGPT.**

For the renormalizable six-down-state benchmark, the complete scalar-Yukawa contribution to the **zero-external-momentum quark mass phase** from the four real SM Higgs components is numerically

\[
\boxed{\Delta\theta^{(2)}_{\mathrm{mass},\,H}
 =+6.216591435808559953\ldots\times10^{-27}.}
\]

This is an evaluated finite two-loop coefficient, using the published general self-energy functions and the exact mass matrices. It replaces the earlier unspecified real-kernel assumption for this particular scalar mass-sector contribution. It is not the complete physical strong angle: vector contributions, direct gluonic matching and other sectors remain outside this number.

The result uses the MSbar scheme at zero external momentum, a fixed stationary Higgs vev, tree masses in loops, and the same literal common-scale quark inputs as round007. The Higgs mass parameter is 125 GeV and the reference renormalization scale is 100 TeV. No running fit or pole-mass interpretation is added. Electroweak and new gauge couplings are set to zero for the coefficient; the three electroweak Goldstone fields are consequently massless physical scalars in this specified subtheory. The singlet scalar fluctuations are treated in a separate exploratory calculation.

## 1. Couplings and phase convention

Let the positive Dirac masses be

\[
D=\operatorname{diag}(m_u,m_c,m_t,m_{d_1},\ldots,m_{d_6}).
\]

Round007 supplies the exact charged-current isometry \(V\), the real rank-three projector \(Z=V^\dagger V\), and the neutral Higgs coupling \(Y_h=Z D_d/v\). We recompute these quantities from the literal input mass matrices with guard precision. The rounded up-rotation input is diagonalized again rather than treated as exactly orthogonal.

In the four-component convention \(-s\bar\Psi_LY_s\Psi_R+\mathrm{h.c.}\), the real scalars are \((h,G^0,G^1,G^2)\), with \(G^+=(G^1+iG^2)/\sqrt2\). Their Yukawa matrices are

\[
\begin{aligned}
Y_h&=v^{-1}\begin{pmatrix}D_u&0\\0&ZD_d\end{pmatrix},&
Y_0&=v^{-1}\begin{pmatrix}-iD_u&0\\0&iZD_d\end{pmatrix},\\
Y_1&=v^{-1}\begin{pmatrix}0&VD_d\\-V^\dagger D_u&0\end{pmatrix},&
Y_2&=v^{-1}\begin{pmatrix}0&iVD_d\\iV^\dagger D_u&0\end{pmatrix}.
\end{aligned}
\tag{1}
\]

These are all four Higgs components, including both charged real fields and their relative up/down sign. The convention is checked by independent fermion rephasings.

For the left-handed Weyl vector \((\Psi_L,\Psi_R^c)\), the symmetric matrices are

\[
\mathsf m=\begin{pmatrix}0&D\\D&0\end{pmatrix},\qquad
 y_s=\begin{pmatrix}0&Y_s^*\\Y_s^\dagger&0\end{pmatrix}.
\tag{2}
\]

The complex conjugation in (2) follows from the four-component mass convention. The perturbative phase **variation** satisfies

\[
\Delta\theta_{\rm mass}
=\frac12\operatorname{Im}\operatorname{Tr}
\log(1+\mathsf m^{-1}\Omega).
\tag{3}
\]

There is a constant \((-1)^9\) in the determinant of the block-off-diagonal Weyl matrix. It cancels in the variation; (3) does not assert an equality of absolute determinant branches.

Writing \(\Omega=\Omega_1/(16\pi^2)+\Omega_2/(16\pi^2)^2+\cdots\), the second-order coefficient is

\[
\Delta\theta^{(2)}_{\rm mass}=
\frac{1}{(16\pi^2)^2}\operatorname{Im}
\left[\frac12\operatorname{Tr}(\mathsf m^{-1}\Omega_2)
-\frac14\operatorname{Tr}(\mathsf m^{-1}\Omega_1)^2\right].
\tag{4}
\]

The trace is over the nine Dirac flavors, represented as eighteen Weyl fields. There is no extra factor of three multiplying an open quark self-energy; the color representation already has the usual anomaly normalization. Closed-fermion-loop scalar insertions carry their color factors, but their CP contribution vanishes by the identities below.

## 2. Why the one-loop determinant product vanishes

At zero momentum, define the real MSbar scalar function

\[
B(x,y)=-\frac{A(x)-A(y)}{x-y},\qquad
A(x)=x\,[\log(x/\mu^2)-1],
\tag{5}
\]

with the continuous derivative at coincident arguments. Martin's one-loop chirality-flip function is \(\overline B_{FS}=-B\).

For the neutral Higgs contribution, the four-component left multiplicative factor has the form

\[
\delta M_d D_d^{-1}
=-\frac1{v^2}Z\,[D_d^2 B(D_d^2,m_h^2)]\,Z.
\tag{6}
\]

It is Hermitian. The neutral Goldstone changes the relevant sign while retaining Hermiticity. Summing the two charged real fields gives Hermitian blocks proportional to

\[
V[D_d^2B(D_d^2,0)]V^\dagger,
\qquad
V^\dagger[D_u^2B(D_u^2,0)]V.
\tag{7}
\]

Thus the full one-loop left factor is Hermitian. Both its trace and the trace of its square are real. The second term in (4) vanishes exactly. This argument uses the loop functions at their actual masses and does not replace them with constants. Hermitian kinetic normalization has a real positive determinant and supplies no additional phase.

## 3. Complete scalar topology bookkeeping

We use the no-vector chirality-flip self-energy in Martin, *Fermion self-energies and pole masses at two-loop order in a general renormalizable theory with massless gauge bosons*, hep-ph/0509115v2, equation (4.5). That equation contains the MSbar counterterm subtractions through its finite basis functions. We use its self-energy at \(s=0\), not its subsequent pole-mass formula.

The program includes all four-Yukawa crossed \(M\) terms, all nested fermion-insertion \(V\) terms, and both scalar-cubic terms. The latter use the Higgs potential couplings \(\lambda_{hhh}=3m_h^2/v\), \(\lambda_{hG_aG_a}=m_h^2/v\). No numerical CP coefficient is removed by a significance cutoff.

The remaining terms in equation (4.5) insert a scalar self-energy, quartic tadpole or pair of scalar cubics on a scalar line. In this sector the scalar two-point functions are diagonal in \((h,G^0,G^1,G^2)\). For a fermion bubble the off-diagonal coefficients

\[
\operatorname{Re}(y_i^{LN}y_j^{LN*}),\qquad
\operatorname{Re}(y_i^{LN}y_j^{L'N'}m_{LL'}m_{NN'})
\]

vanish for \(i\ne j\); this follows directly from (1), the disjoint charged/neutral support and the relative imaginary factors. The tree scalar potential has the same diagonal two-point restriction. For each allowed diagonal scalar insertion, the external inverse-mass trace has the same real two-Yukawa structure as (6) or (7), with an arbitrary real internal kernel. Its CP contribution therefore vanishes independently of the scalar-insertion integral. Real diagonal scalar counterterms, including a fixed-vev tadpole prescription, obey the same argument.

The scalar-cubic terms are retained explicitly even though their CP coefficients vanish after the external inverse-mass trace. The charged terms reduce using \(VZ=V\) and \(ZV^\dagger=V^\dagger\); the neutral terms use the common real down-sector basis. The numerical coefficient audit is supplemental to these support identities.

This bookkeeping establishes the completed scalar-Yukawa mass-sector calculation in its declared subtheory. It does not cover a general scalar potential with extra Higgs/singlet portals, an arbitrary off-shell background or finite-gauge Goldstone masses.

## 4. Explicit finite kernels

At \(s=0\), the two-loop masters are divided differences of the renormalized sunset \(I\):

\[
U(x,y,z,u)=\frac{I(x,z,u)-I(y,z,u)}{y-x},
\tag{8}
\]

\[
M(x,y,z,u,w)=
\frac{I(x,y,w)-I(x,u,w)-I(z,y,w)+I(z,u,w)}{(x-z)(y-u)}.
\tag{9}
\]

Coincident arguments use derivatives. These relations agree with the official TSIL implementation. The sunset is evaluated with its analytic logarithm/dilogarithm expression and the appropriate real continuation. To avoid catastrophic cancellation at hierarchical masses, its small dilogarithm arguments are evaluated in the equivalent rationalized form

\[
a=\frac{2x}{z+x-y+R},\qquad
b=\frac{2y}{z+y-x+R},\qquad
R^2=x^2+y^2+z^2-2xy-2xz-2yz.
\tag{10}
\]

Caches include the active arithmetic precision, including the guard precision used inside numerical derivatives. This prevents a lower-precision cached value from entering a higher-precision derivative.

For example, the first two crossed kernels used in the code are

\[
\begin{aligned}
K_{M1}&=\tfrac12\{(x+u-w)M-U(y,u,z,w)-U(z,x,y,w)+B(x,z)B(y,u)\},\\
K_{M2}&=\tfrac12\{(x-y-w)M+U(x,z,u,w)-U(y,u,z,w)+B(x,z)B(y,u)\}.
\end{aligned}
\tag{11}
\]

The three-mass-insertion kernel is \(-M\). The nested kernels are divided differences of \(yU(x,y,u,w)\), of \([(y+u-w)U+(A(u)-A(w))B]/2\), and of \(U\). Every chirality mass factor is retained in the corresponding finite Weyl coefficient, following equation (4.5). The implementation makes no arbitrary-kernel norm assumption.

## 5. Numerical result and conditioning

The reference result decomposes as follows; the names match the source-code groups.

| Group | Contribution to the mass phase |
| --- | ---: |
| Crossed \(M1\) | \(+7.31388816813212\times10^{-27}\) |
| Crossed \(M2\), including its reversed term | \(-1.09729673232356\times10^{-27}\) |
| Three-mass crossed term | Numerical zero at the working precision |
| Nested \(V\) terms | Numerical zero at the working precision |
| Scalar-cubic terms | Zero CP coefficients; computed residual below \(10^{-94}\) |
| One-loop determinant product | Exactly real by (6)–(7) |
| **Total** | **\(+6.21659143580856\times10^{-27}\)** |

The sums of absolute individual contributions in the two nonzero crossed groups are approximately \(2.39\times10^{-16}\) and \(6.08\times10^{-15}\). Their much smaller final sums contain substantial physical flavor cancellations. A standard double-precision evaluation would not establish the reported value.

The complete calculation was repeated at 50, 80 and 110 decimal digits. The 50-digit run already agrees with the higher-precision result to more than twenty significant digits after using (10). The 80- and 110-digit results agree much further. We report the calculation as a high-precision numerical result, not an interval-certified inequality.

The result is unchanged by independent up/down mass-state rephasings, flips sign under CP conjugation, and vanishes for a real weak matrix. Replacing the light charged-current block by its unitary polar reference gives zero; making the up masses degenerate gives zero. Keeping the same input parameters, the explicit scale dependence cancels between 1 TeV, 100 TeV and 1000 TeV. These checks test conventions, numerical cancellation and expected flavor support; they are not substitutes for the missing gauge/topological calculation.

## 6. Independent integral checks and provenance

We downloaded and compiled the authors' official TSIL 1.45 distribution and evaluated thirteen master-integral fixtures. The package URL, SHA256, compiler command and actual numeric outputs are in `tsil_master_audit.json`. The source for our small driver is supplied separately; the third-party library is not vendored.

The fixtures include a complex-discriminant sunset, one/two massless sunset arguments, coincident masses and hierarchical cases. Agreement is at the expected precision of C `long double`; the worst scaled discrepancy among the retained fixtures is about \(5.45\times10^{-12}\). Very severe hierarchies were not used as high-precision TSIL references: an exploratory sunset comparison differed by \(1.47\times10^{-9}\) relatively. The independently compiled library checks the master formulas and their normalization. It does not independently certify the tiny complete flavor sum; that sum has the separate arbitrary-precision tests described above.

A separate research agent reran the complete verifier and checked the omitted-topology and one-loop determinant arguments against the primary source. This is internal review, not external acceptance.

Run `python verify_gaugeless_mass_phase.py`. It performs the precision, scale, symmetry and recorded-TSIL-fixture checks and writes `gaugeless_mass_phase_results.json`. It requires no network. The complete result JSON distinguishes exact identities, high-precision evaluations and omitted physical sectors.

## 7. What remains

This result controls a concrete scalar mass-sector contribution that previously had no computed kernel. A physical strong-angle prediction still requires the finite-gauge weak/vector contributions and direct topological matching. The known distinction between a quark mass phase and complete QCD theta matching is not removed by this calculation. No external acceptance, historical-priority verdict, Lean formalization or full landmark solution is claimed.

## Primary sources

1. S. P. Martin, hep-ph/0509115v2, equations (2.43), (3.2), (4.5)–(4.34): https://arxiv.org/abs/hep-ph/0509115 . The paper's original TeX and PDF were both read to preserve the barred-fermion indices.
2. S. P. Martin and D. G. Robertson, *TSIL: A program for the calculation of two-loop self-energy integrals*, hep-ph/0501132: https://arxiv.org/abs/hep-ph/0501132 . Official code: https://www.niu.edu/spmartin/tsil/ . This is the independent master-integral implementation.
3. S. P. Martin, *Evaluation of two-loop self-energy basis integrals using differential equations*, hep-ph/0307101: https://arxiv.org/abs/hep-ph/0307101 . Basis-integral conventions and vacuum limits.
4. A. Valenti and L. Vecchi, arXiv:2105.09122v2, appendix B: https://arxiv.org/html/2105.09122v2 . The published mass-basis weak contribution classification and GIM context are prior work. Their estimated kernels are not used as our numerical values.
5. T. Banno et al., arXiv:2311.07817v2: https://arxiv.org/html/2311.07817v2 . Direct theta matching can contain contributions absent from a selected radiative quark mass phase.
6. G. H. S. Alves and C. C. Nishi, arXiv:2506.03257v2: https://arxiv.org/html/2506.03257v2 . Reviewed for the EFT matching boundary and one-loop SMEFT running; its results are not called the missing two-loop weak kernels.
