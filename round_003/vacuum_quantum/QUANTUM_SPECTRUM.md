# PC-109: the coupled scalar–gravity spectrum and its winding determinant

**Research round 003 — 11 December 2026. A bounded spectrum calculation, not a solution of the cosmological constant problem.**

The canonical compact-scalar continuation from round 002 can be taken substantially further. Its radius and scalar fluctuations can be diagonalized together with gravity on the exact classical product background. Every local propagating mode has positive quadratic kinetic sign for the stated branch. The scalar Kaluza–Klein tower has an exact mass formula and a positive, explicitly calculable residue. Its finite winding contribution is enhanced by its normal propagation speed; making the radius heavy does not suppress that tower when the graviphoton is light.

There is an important limitation to the old numerical example. The scalar winding energy scale required by its tiny assumed positive residual lies far above the gravitational cutoff. An enormous formal determinant in that regime is therefore **not** a controlled prediction of a large physical correction. The calculation identifies a missing ultraviolet requirement, rather than proving a universal obstruction to this class of theories. A separate weakly coupled AdS example below satisfies the elementary scale and real-flux conditions.

The results here concern the specified effective action and its classical AdS background. They do not establish an off-shell quantum effective action, a small positive vacuum, heavy-threshold protection, global radius selection, or a full nonlinear quantum completion. No novelty or priority claim is made.

## 1. Definite model and background

Use the Einstein–Hilbert point, the fixed-flux stress prescription of round 002, and the local scalar density obtained after eliminating the softened multiplier:

\[
S=\int d^5x\sqrt{-g}\left[\frac{R_5}{2\kappa_5^2}-\rho_f+F(X)\right],
\qquad
F(X)=-V\eta X+\frac K2(\eta X-1)^2-\frac Z2X^2,
\tag{1}
\]

\[
X=\sqrt{g^{ab}\partial_aY\partial_bY},\qquad K<0,\quad Z>0.
\]

The original top form has no local propagating bulk polarization. The leaf einbein is held fixed in the local fluctuation calculation and varied separately in the global background equations. The compact scalar has period one and unit winding. On a circle of proper circumference \(L\), let \(z\sim z+L\) and \(Y=z/L\). Then \(X_0=1/L\). The canonical term makes \(Y\) a physical compact scalar and breaks the arbitrary leaf-label symmetry of the original projectable theory; this is a modification of the source model, not an alternative gauge fixing.[1]

The classical homogeneous einbein equation gives

\[
q\equiv\eta/L=1+V/K>0,\qquad F_X=-Z/L,\qquad F_{XX}=K\eta^2-Z.
\tag{2}
\]

With no additional assumed Casimir potential, the exact product solution is AdS\(_4\times S^1\). Define

\[
b\equiv Z/L^2,\qquad
m_A^2=2\kappa_5^2b,\qquad
m_{s0}^2=-\frac23\kappa_5^2Kq^2,\qquad
m_{\rm rad}^2=m_{s0}^2+m_A^2.
\tag{3}
\]

The curvature and flux are

\[
R_{\mu\nu}=\lambda g_{\mu\nu},\quad
\lambda=-\kappa_5^2 b=-\frac3{\ell^2},\quad
R_4=-2m_A^2,\quad m_A^2=\frac6{\ell^2},
\tag{4}
\]

\[
\rho_f=-V-\frac{V^2}{2K}-\frac{3Z}{2L^2}.
\tag{5}
\]

All masses in (3) are four-dimensional physical masses in the frame whose background metric is displayed. The convention for the gravitational scale is \(M_5^3=1/\kappa_5^2\), and \(M_4^2=L/\kappa_5^2\). The script also obtains \(m_{\rm rad}^2\) independently from the fixed-einbein Einstein-frame radius Hessian.

Real top-form flux requires \(\rho_f\geq0\). For this minimal background,

\[
\rho_f=\frac{3}{4\kappa_5^2}
\left[m_{s0}^2(1-q^{-2})-m_A^2\right].
\tag{6}
\]

Thus \(q>1\) and \(m_{s0}^2>m_A^2\) are necessary. This restriction is stronger than the local positive-kinetic conditions. It is specific to the minimal background and the real-flux sign convention in (1); extra vacuum sources change its background equation.

## 2. Coupled local fluctuation equations

Work in unitary gauge for \(Y\), and write

\[
s=h_{zz},\qquad \beta_\mu=h_{\mu z},\qquad
h=g^{\mu\nu}h_{\mu\nu}.
\]

The full background density is \(F-\rho_f=b\), with stress \(T_{\mu\nu}=bg_{\mu\nu}\), \(T_{zz}=2b\), and \(T=6b\). Direct variation gives

\[
\delta X=-\frac{s}{2L},\qquad \delta F=\frac b2s,
\]

\[
\delta T_{\mu\nu}=bh_{\mu\nu}+\frac b2s g_{\mu\nu},
\qquad \delta T_{\mu z}=b\beta_\mu,
\]

\[
\delta T_{zz}=\delta T=
\left(\frac{3b}{2}+\frac{Kq^2}{2}\right)s.
\tag{7}
\]

The equality in the last line uses the full trace variation, including the inverse-metric variation. Omitting that term gives incorrect mass coefficients.

The five-dimensional trace-reversed Einstein equations are therefore

\[
\begin{split}
\delta R_{\mu\nu}&=\lambda h_{\mu\nu}
                  +\frac{m_{s0}^2}{4}s g_{\mu\nu},\\
\delta R_{\mu z}&=\lambda\beta_\mu,\\
\delta R_{zz}&=-\frac12m_{\rm rad}^2s.
\end{split}
\tag{8}
\]

The linear compact-scalar current equation, equivalently the relevant Bianchi constraint, is

\[
\partial_z h-2D^\mu\beta_\mu=c_y^2\partial_zs,
\qquad
c_y^2=1-\frac{K\eta^2}{Z}
     =1+\frac{3m_{s0}^2}{m_A^2}.
\tag{9}
\]

On the product background,

\[
\delta R_{zz}=\partial_zD^\mu\beta_\mu
             -\frac12\Box_4s-\frac12\partial_z^2h.
\]

Combining this identity with (8)–(9) yields the exact coupled scalar pole:

\[
\boxed{(\Box_4+c_y^2\partial_z^2-m_{\rm rad}^2)s=0},
\qquad
\boxed{M_{s,n}^2=m_{\rm rad}^2+c_y^2(2\pi n/L)^2}.
\tag{10}
\]

No approximation of negligible metric mixing was used. In particular, (10) remains valid when \(m_{\rm rad}L\gg1\).

### 2.1 Positive scalar residue

A positive pole mass alone does not establish a healthy mode. For \(k=2\pi n/L\ne0\), remaining four-dimensional diffeomorphisms permit \(\beta_\mu=0\). Define

\[
D_k=k^2+m_A^2/3,\quad
A_k=-\frac{m_A^2}{6D_k},\quad B_k=\frac1{D_k},
\]

and reconstruct the scalar part of the metric as

\[
h_{\mu\nu}=A_k g_{\mu\nu}s+B_kD_\mu D_\nu s.
\tag{11}
\]

The mixed Einstein constraint is \(D^\nu h_{\nu\mu}=D_\mu h\). With the curvature commutator \(D^\nu D_\nu D_\mu s=D_\mu\Box_4s+\lambda D_\mu s\), it reduces to \(3A_k=\lambda B_k\). The tangential Hessian equation reduces to \(-A_k+k^2B_k/2-1/2=0\). Both hold off shell in \(s\).

Let \(\mathscr E=(\Box_4-M_{s,n}^2)s\). Substitution into the trace-reversed residuals gives

\[
\widehat E_{\mu\nu}=-\frac{A_k}{2}g_{\mu\nu}\mathscr E,
\qquad \widehat E_{zz}=A_k\mathscr E.
\]

Converting to the ordinary Einstein residual gives \(E_{\mu\nu}=0\), \(E_{zz}=3A_k\mathscr E/2\). Since \(\delta g^{zz}=-\delta s\), variation of the original action then fixes the reduced kinetic coefficient:

\[
\boxed{\mathcal Z_{s,n}
=-\frac{3LA_k}{4\kappa_5^2}
=\frac{L m_A^2}{8\kappa_5^2(k^2+m_A^2/3)}>0.}
\tag{12}
\]

For each normalized real Fourier mode,

\[
S_{s,n}^{(2)}=\frac{\mathcal Z_{s,n}}2
\int\sqrt{-g_4}\,s_n(\Box_4-M_{s,n}^2)s_n.
\]

Complex Fourier coefficients instead pair \(n\) and \(-n\) with the usual reality condition. The positive coefficient is independent of that bookkeeping convention. At \(n=0\), (12) approaches \(3M_4^2/8\), agreeing with \(\phi=\sqrt{3/8}\,M_4h_{zz}\). The Hessian part of (11) is a removable four-dimensional diffeomorphism in that zero-mode limit. This zero-mode agreement independently checks the normalization and sign.

## 3. Tensor, vector and global sectors

For nonzero \(n\), set \(s=0\). The mixed equation and current equation imply that \(h_{\mu\nu}\) is four-dimensionally transverse and traceless. Its operator is

\[
\Box_4+2/\ell^2-k_n^2.
\tag{13}
\]

It is a positive-kinetic massive spin-2 representation with five polarizations and mass squared \(k_n^2\). Along with (10), this gives six local propagating degrees of freedom per nonzero Fourier label.

At \(n=0\), the spectrum is a massless graviton with two polarizations, a Proca graviphoton with three polarizations and mass \(m_A\), and the radius scalar with mass \(m_{\rm rad}\). The compact-scalar zero mode is the longitudinal vector polarization; it must not be added as a seventh mode. The metric Einstein–Hilbert and scalar residues have the positive signs on this branch.

This analysis excludes spacetime-constant global variations of the einbein and flux. Normalizable local modes on Euclidean H\(_4\) do not include a constant scalar mode. Boundary conditions, collective coordinates, topological sectors and global integration contours need their own treatment. The auxiliary multiplier was eliminated before local quantization; the original auxiliary-field integration contour is not fixed by a positive propagating spectrum.

### 3.1 A useful zero-mode ghost cancellation on this background

For the conventional Euclidean Einstein path integral on AdS\(_4\), after gauge-volume removal and the standard conformal-factor prescription, the propagating determinant has the ratio

\[
Z_{\rm grav,0}
=\left[\frac{\det_{1T}(-D^2+3/\ell^2)}
{\det_{2TT}(-D^2-2/\ell^2)}\right]^{1/2}.
\tag{14}
\]

This standard ratio is explicitly given in Irakleidou and Lovreković, equation (19), and in the spin-2 specialization of Giombi and Klebanov, equation (2.1).[2,3]

A Proca vector has transverse operator \(-D^2-3/\ell^2+m_A^2\). To see why no additional propagating scalar determinant is needed, decompose \(A=A_T+D\sigma\): the Jacobian \(\det(-D^2)^{1/2}\) cancels the scalar Gaussian derivative determinant, leaving only an ultralocal mass normalization and the transverse-vector determinant. Using \(m_A^2=6/\ell^2\), the Proca determinant cancels the numerator of (14).

Consequently, the zero-mode graviton and Proca combine into the same \(2TT\) determinant that appears in the nonzero spin-2 tower. This is a property of the exact AdS background. It need not survive additional stress or a change to de Sitter space.

Under canonical physical-mode normalization, the resulting **propagating Gaussian sectors** can be written

\[
Z_{\rm prop}\propto\prod_{n\in\mathbb Z}
\left[\det_{2TT}(-D^2-2/\ell^2+k_n^2)
\det_0(-D^2+m_{\rm rad}^2+c_y^2k_n^2)\right]^{-1/2}.
\tag{15}
\]

Equation (15) is not asserted to include every original five-dimensional constraint Jacobian, global measure, auxiliary contour, boundary determinant or local counterterm. A direct complete gauge-fixed off-shell computation remains a useful independent audit. Its physical poles, positive scalar residues and leading local heat-kernel degree count are explicitly established above.

## 4. Finite winding values on Euclidean H\(_4\)

The usual flat scalar winding formula alone is not an exact curved-space determinant. For the canonical propagating sectors in (15), the H\(_4\) spectral density supplies a direct curved calculation.

For integer spin \(s\), the density per unit H\(_4\) volume is

\[
\rho_s(\nu)=\frac{2s+1}{8\pi^2\ell^4}
\nu\left[\nu^2+(s+\tfrac12)^2\right]\tanh(\pi\nu),\qquad \nu\geq0.
\tag{16}
\]

The underlying transverse-traceless rough-Laplacian eigenvalue is \([\nu^2+9/4+s]/\ell^2\). These formulas follow from the Camporesi–Higuchi spectral measure as recorded with explicit normalization in Giombi and Klebanov, equations (2.2)–(2.3).[3] With the operators in (15), both scalar and spin-2 towers have the common base spectral term \((\nu^2+9/4)/\ell^2\).

Subtract the zero-winding part of the proper-time sum. The two remaining convergent integrals are

\[
\boxed{W_{2}^{\rm wind}
=\int_0^\infty d\nu\,\rho_2(\nu)
\log\left(1-e^{-(L/\ell)\sqrt{\nu^2+9/4}}\right)},
\tag{17}
\]

\[
\boxed{W_{s}^{\rm wind}
=\int_0^\infty d\nu\,\rho_0(\nu)
\log\left(1-e^{-L/(c_y\ell)\sqrt{\nu^2+9/4+m_{\rm rad}^2\ell^2}}\right)}.
\tag{18}
\]

The measure is positive and the logarithm is negative, so both displayed winding values are negative. This is a sign statement about the finite energy functional; it is not the sign of the curvature response after global variation.

The expressions are exact for the specified normalizable H\(_4\) propagating-mode determinants. They are **on-shell background values**. The relation \(m_A^2=6/\ell^2\), the reconstruction (11), and the global equation (2) were used to derive them. They cannot be treated as an independently varied \(W(L,\eta,R_4)\) without further off-shell work. In particular, a derivative along the classical curve \(R_4(L)=-4\kappa_5^2Z/L^2\) loses the independent curvature variation of the quantum functional.

### 4.1 Flat and small-curvature limits

For one real scalar with constant normal speed \(c\) and mass \(m\), the flat four-dimensional limit is

\[
W_s^{\rm flat}=-\frac{3c^4}{4\pi^2L^4}C(z),\quad
z=\frac{mL}{c},\quad
C(z)=\sum_{w=1}^\infty\frac{e^{-wz}}{w^5}
\left(1+wz+\frac{w^2z^2}{3}\right).
\tag{19}
\]

The checker verifies this formula against the independent Bose-log momentum integral at four masses. It is a standard anisotropic compactification effect: modifying the Kaluza–Klein spacing and the resulting fourth-power enhancement were already studied in aether compactification and enhanced Casimir calculations.[4–6]

For small \(z\), \(C(z)=\zeta(5)-\zeta(3)z^2/6+\cdots\). The first minimal-scalar curvature correction relative to its massless flat value is

\[
\frac{\delta W_{s,R}}{W_{s,0}}
=\frac{R_4(L/c)^2\zeta(3)}{36\zeta(5)}+\cdots.
\tag{20}
\]

The tensor has its own spin-dependent curvature term; it cannot be replaced by five minimal scalars beyond leading order. Expansion of (17) gives

\[
W_2^{\rm wind}=-\frac{15\zeta(5)}{4\pi^2L^4}
\left[1+\frac{2\zeta(3)}{3\zeta(5)}\frac{L^2}{\ell^2}+\cdots\right].
\tag{21}
\]

The independent numerical curvature checks agree with (20)–(21). The leading result for the complete local physical degree count is

\[
W_{\rm leading}^{\rm wind}
=-\frac{3\zeta(5)}{4\pi^2L^4}(5+c_y^4).
\tag{22}
\]

### 4.2 Why a heavy radius does not remove this winding sector

The exact coupled spectrum implies

\[
\frac{m_{\rm rad}^2}{c_y^2}
=m_A^2\frac{m_{s0}^2+m_A^2}{3m_{s0}^2+m_A^2}.
\]

Therefore

\[
\boxed{\frac{m_AL}{\sqrt3}\leq
\frac{m_{\rm rad}L}{c_y}\leq m_AL.}
\tag{23}
\]

When \(m_AL\ll1\), the scalar winding argument is small even if \(m_{\rm rad}L\) is enormous. Increasing the radius stiffness raises the scalar Kaluza–Klein spacing at the same time. It does not produce exponential suppression in (19). On this minimal real-flux branch, (6) also implies \(c_y^2>4\).

## 5. Off-shell derivatives must be preserved

One useful leading calculation can be done without imposing the einbein equation first. For fixed metric and constant \(L,\eta\), the scalar kinetic coefficients are

\[
T=-LF_X=Z-K\eta^2+\eta L(K+V),\qquad
N=-F_{XX}=Z-K\eta^2.
\tag{24}
\]

In the stable fixed-metric domain \(T,N>0\), its massless finite winding term is

\[
W_\pi(L,\eta)=-\frac{3\zeta(5)}{4\pi^2L^4}\left(\frac NT\right)^2.
\tag{25}
\]

This is the fixed-metric determinant, not a substitute for the complete off-shell metric–scalar Hessian. It captures the principal, short-circle coefficient; (10) and (23) explain why the scalar mass correction is small on the weak-curvature classical background.

For a curvature-independent finite term, the reduced background equations imply

\[
R_4=4\kappa_5^2\left(W_L+qW_\eta-W/L\right).
\tag{26}
\]

The separate round-003 global-response note derives this identity, its curvature-dependent extension, and the flux-ensemble qualifications. At first loop, inserting the classical \(\eta=qL\) only after differentiating (25), with \(a=-Kq^2/Z>0\), gives

\[
W_\pi(L,qL)=-C_0(L^{-4}+2aL^{-2}+a^2),
\qquad C_0=\frac{3\zeta(5)}{4\pi^2},
\]

\[
\delta R_\pi=4\kappa_5^2C_0
\left(5L^{-5}+6aL^{-3}+a^2/L\right).
\tag{27}
\]

Although the winding energy is negative, this leading global curvature source is positive. Replacing the off-shell functional by a radius-only ansatz before variation misses essential derivatives. Curvature-dependent quantum terms also require their independent metric variation; (17)–(18) alone do not provide it.

## 6. Effective-theory window and two numerical examples

The dominant proper times in the enhanced scalar winding integral are of order \((L/c_y)^2\). Its characteristic noncompact loop energy is consequently

\[
E_{\rm wind}\sim c_y/L.
\]

For a local effective theory with cutoff \(\Lambda\), a sufficient scale separation for using the full free-tower winding formula is

\[
\boxed{\Lambda L/c_y\gg1.}
\tag{28}
\]

Interactions must also be perturbative at that scale. Finiteness after zero-winding subtraction does not make an integral dominated above the cutoff predictive.

A quantitative diagnostic is available without choosing a speculative ultraviolet completion. Impose a proper-time cutoff \(s\geq\Lambda^{-2}\) on the massless flat determinant. The fraction of the formal winding integral discarded at shorter times is

\[
f_{\rm UV}(r)=\frac1{\zeta(5)}\sum_{w\geq1}
\frac{Q(5/2,w^2r^2/4)}{w^5},\qquad r=\Lambda L/c_y,
\tag{29}
\]

where \(Q\) is the upper regularized incomplete gamma function. This is a stated regulator diagnostic, not a regulator-independent bound on an unknown ultraviolet completion.

| \(r\) | Fraction from discarded short proper times |
|---:|---:|
| 0.1 | 0.9999980 |
| 1 | 0.9844427 |
| 2 | 0.8236249 |
| 5 | 0.0275266 |
| 10 | \(1.34\times10^{-9}\) |

The series truncation has an explicit positive tail bound recorded by the checker.

### 6.1 A controlled classical AdS example

Choose units with \(L=1\), and take

\[
\kappa_5^2=10^{-30},\quad q=2,\quad
m_A^2=0.01,\quad m_{s0}^2=0.02.
\]

Then

\[
K=V=-7.5\times10^{27},\quad Z=5\times10^{27},\quad
\rho_f=3.75\times10^{27},\quad c_y=\sqrt7,
\]

\[
\ell=24.494897\ldots,\quad
m_{\rm rad}=0.173205\ldots,\quad M_5=10^{10}.
\]

A cutoff \(\Lambda=100\) gives \(\Lambda L/c_y=37.7964\ldots\). Elementary local vertices are also weak at that scale. Writing \(F=-NX^2/2+\beta X+\mathrm{constant}\), where \(\beta=-\eta(K+V)\), the expansion in canonical scalar fluctuations has dimensionless parameter \(L\Lambda^{5/2}/\sqrt Z\simeq1.41\times10^{-9}\), with finite prefactor \(\beta L/Z=6\). The gravitational parameter is \(\kappa_5\Lambda^{3/2}=10^{-12}\). These are sufficient small-expansion checks, not a quoted physical scattering cutoff. The scalar winding argument is \(0.0654654\ldots\). Direct integration of (17)–(18) gives

\[
W_s=-3.857515756469\ldots,\qquad
W_2=-0.394489340513\ldots,
\]

\[
W_{\rm prop}^{\rm wind}=-4.252005096982\ldots.
\]

The leading flat value is \(-4.255041273860\ldots\), differing by approximately \(7.14\times10^{-4}\) in relative magnitude. The displayed winding value is approximately \(8.50\times10^{-28}\) of the absolute classical reduced vacuum energy.

There is a parametric weak-coupling limit behind this example: hold \(L,q,m_A,m_{s0}\) fixed while taking \(\kappa_5^2\to0\) and scaling \(K,V,Z\propto1/\kappa_5^2\). The action has an overall semiclassical prefactor, while all finite-mass mixing has already been included. At fixed nonzero \(m_A L\), canonical interaction coefficients decrease and \(M_5L\) grows. This supplies a controllable regime for the bounded Gaussian calculation; it is not an ultraviolet completion or a claimed physical scattering-cutoff computation. The background remains AdS and has no explained tiny positive curvature.

### 6.2 Why the earlier tiny-positive-residual example fails this test

The earlier normalization used \(K=-2,V=-1,\kappa_5^2=1\), \(L\simeq109.6966093\), and an assumed \(W_C\simeq7.65336\times10^{-56}\). Its classical positive-curvature condition was

\[
Z<LW_C,\qquad m_A^2<6H_C^2.
\]

Even evaluating at the upper boundary \(Z=LW_C\), conservatively minimizing the speed, gives

\[
c_y>8.0311\times10^{28},\qquad
c_y/L>7.3212\times10^{26}M_5.
\tag{30}
\]

Hence \(M_5L/c_y<1.37\times10^{-27}\). The free determinant samples energies far outside this action's gravitational effective-theory regime. The corresponding enormous formal winding value cannot be offered as a reliable physical correction or a no-go theorem. What fails is the claim that the old assumed small potential has already been embedded in a controlled quantum model.

More generally, \(m_A^2<6H_C^2\) and (9) imply \(c_y^2>1+m_{s0}^2/(2H_C^2)\). Keeping \(c_y/L\ll\Lambda\) therefore constrains how heavy the radius can be compared with the assumed residual curvature. This is a necessary scale consideration, not a universal proof against additional sectors or symmetries.

## 7. A further conditional radiative-branch test

The companion note `LEADING_RADIATIVE_BRANCH.md` takes the leading ansatz one step further. On the original real-flux branch, a first-order positive uplift from (22) requires a relative auxiliary shift strictly larger than \(16/57\). This excludes a parametrically small auxiliary deformation, but does not by itself exclude a controlled large-shift Coleman–Weinberg branch.

The companion then solves the auxiliary equation nonlinearly for the explicit curvature-independent functional \(W=-C_0[5+(N/T)^2]/L^4\). It proves that every Minkowski or de Sitter stationary point of that functional has a strictly negative fixed-einbein radius Hessian for \(K<0,Z>0,\eta>0,T>0,q_0=1+V/K>0\). The proof uses exact positive-polynomial identities, not a scan, and includes a positive-flux stationary example checked directly from the Einstein-frame potential. This closes that particular leading radiative ansatz as a stable uplift route. It does not replace the missing full off-shell quantum action or exclude extra sectors, other branches or higher-order effects.

## 8. Exploratory leads tested and what remains

The following tempting shortcuts were examined explicitly:

| Lead | Result |
|---|---|
| Neglect metric mixing because gravity is weak | Unnecessary for the minimal product vacuum: equations (10)–(12) include it exactly. A naive fixed-parameter decoupling estimate can miss enhanced coefficients. |
| Raise the radius mass until the scalar Casimir becomes exponentially small | Fails in the light-vector regime because (23) bounds the actual winding argument by \(m_A L\). |
| Count an independent compact-scalar zero mode as well as a massive vector | Double counts the longitudinal vector polarization. |
| Add a special zero-mode correction to a uniform spin-2 tower | On this AdS background, the Proca determinant cancels the massless-graviton ghost numerator. No such correction is required for the displayed propagating sectors. |
| Infer a scattering cutoff from the frozen-radius vector quartic | Still invalid: round 002 showed the leading contact term cancels against radius exchange. No such estimate is used here. |
| Solve the same leading fixed-metric winding ansatz at a large auxiliary displacement | The companion's conditional theorem finds a negative radius Hessian at every nonnegative-curvature stationary point in its stated domain. |
| Interpret a finite, very large formal winding integral as an actual loop obstruction | Invalid when \(c_y/L\) exceeds the cutoff. Equation (29) diagnoses that problem. |
| Cancel the extra bosonic term by choosing additional fermions | Possible as an algebraic spectral adjustment, but no symmetry here protects equal speeds, masses, curvature operators or threshold response. A matching at one parameter point is not a radiative-stability proof. |

A viable repair would need more than another adjustable minimum: a specified action that protects the relevant spectral relations, a valid cutoff and perturbative interaction window, the off-shell quantum response to heavy thresholds, and admissible global data selecting the observed scale. The standard ingredients of anisotropic spectra, enhanced Casimir energy and compact-scalar winding stabilization already have substantial primary literature.[4–7] In particular, Biswas, Juberi and Kamal explicitly warn that winding-induced scalar–graviphoton mixing requires using the mixed spectrum when mass splittings matter; their stabilizing examples do not certify radiative protection for the present modified action.[7]

| PC-109 obligation | Status after this calculation |
|---|---|
| Actual action and an exact background | Specified, on a minimal AdS\(_4\times S^1\) branch. |
| Full local propagating quadratic spectrum | Derived for that branch, including the scalar residue and graviphoton. |
| Finite one-loop winding values of canonical physical sectors | Explicit curved integrals and a controlled short-circle limit. |
| Complete five-dimensional gauge-fixed off-shell quantum functional | Not derived. Global/auxiliary/boundary measures and counterterms remain. |
| Controlled effective-theory domain | A parametric AdS domain exists; the old tiny-positive numerical example fails the required cutoff separation. |
| Small positive curvature with complete quantum backreaction | Not constructed. |
| Heavy-threshold and all-loop protection | Not established; separate Ward-identity and ensemble work is required. |
| Physical radius selection, cosmology and phenomenology | Not established. |
| Full solution of PC-109 or novelty certification | Neither is claimed. |

## Reproduction

Run `python verify_quantum_spectrum.py` in this directory. The script writes `quantum_spectrum_results.json`; `quantum_spectrum_output.txt` records the successful run. It uses SymPy for the independent Hessian, stress, constraint, residue and off-shell derivative identities, and mpmath at 70 decimal digits for the winding integrals and cutoff diagnostic. The numerical estimates are not interval-certified existence results or a proof-assistant verification. Source PDFs are not needed to run it.

## Primary sources and audit scope

1. J. Khoury, B. Muntz and A. Padilla, *A Lapse in the Cosmological Constant Problem with Bulk Dynamics*, arXiv:2608.12460. [Source](https://arxiv.org/abs/2608.12460). Original action and its quantum/global limitations are the background for round 002; the softened canonical-scalar action here is our modification.
2. M. Irakleidou and I. Lovreković, *Conformal gravity 1-loop partition function*, Phys. Rev. D **93**, 104043 (2016), arXiv:1512.07130v2. [Source](https://arxiv.org/abs/1512.07130). Full PDF read around its determinant derivation and equation (19); used only for the standard Einstein determinant ratio.
3. S. Giombi and I. R. Klebanov, *One Loop Tests of Higher Spin AdS/CFT*, JHEP **12** (2013) 068, arXiv:1308.2337v3. [Source](https://arxiv.org/abs/1308.2337). Full PDF equations (2.1)–(2.3) checked for gauge determinants and the Camporesi–Higuchi spectral normalization. The source does not analyze our action.
4. S. M. Carroll and H. Tam, *Aether Compactification*, Phys. Rev. D **78**, 044047 (2008), arXiv:0802.0521v3. [Source](https://arxiv.org/abs/0802.0521). Prior species-dependent Kaluza–Klein spacing; full PDF inspected for the scalar mechanism.
5. R. K. Obousy and G. Cleaver, *Radius Destabilization in Five Dimensional Orbifolds Due to an Enhanced Casimir Effect*, Mod. Phys. Lett. A **24**, 1495–1506 (2009), arXiv:0805.0019v2. [Source](https://arxiv.org/abs/0805.0019). Full Sections 3–4 read, including the fourth-power enhancement in equation (4.15). Its orbifold conventions differ from our full-circle normalization.
6. A. Chatrabhuti, P. Patcharamaneepakorn and P. Wongjun, *Æther Field, Casimir Energy and Stabilization of The Extra Dimension*, JHEP **08** (2009) 019, arXiv:0905.0328v2. [Source](https://arxiv.org/abs/0905.0328). Full model section read for modified scalar/fermion spectra and its explicitly stated aether-stability caveat. This is prior context, not a stability certificate for the present theory.
7. F. Biswas, Y. Juberi and A. R. Kamal, *Quality time in extra dimensions: axion quality and radion cosmology*, arXiv:2611.12765v1. [Source](https://arxiv.org/abs/2611.12765). Full Section 4.2.2 and footnote 6 read for canonical winding, AdS stabilization and the mixed-spectrum requirement. This is not a solution of vacuum-energy threshold protection.

Retrieval URLs, byte counts and SHA-256 hashes for the six newly downloaded primary PDFs are recorded in `source_cache/retrieval_manifest.json`. Cached source PDFs are reading material, not part of the proposed publication artifact. The literature search is a targeted overlap audit; it is not exhaustive and cannot establish novelty.
