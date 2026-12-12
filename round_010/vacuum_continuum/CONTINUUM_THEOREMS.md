# A continuum construction, a uniform-decoupling obstruction, and state bounds

## Result and scope

The geometry coordinate is continuous in this note. On a fixed interval
\(I=(a,b)\), \(0<a<b<\infty\), and with a fixed finite number of even oscillator
channels, the unsubtracted coupled Hamiltonian has an explicit self-adjoint
Dirichlet realization. It propagates its \(H^1\) form domain and \(H^2\) operator
domain. A quantitative sine-Galerkin convergence theorem supplies a justified
geometry-cutoff limit.

The previous all-state, all-time finite-grid decoupling theorem cannot extend
uniformly to this continuum model. A ground-channel packet with a sufficiently
large volume momentum crosses a finite volume distance before the fast matter
Hamiltonian can act appreciably. Its oscillator channel undergoes nontrivial
parallel transport, with a strictly positive limiting excitation probability.
Taking carrier momentum \(p_m=m^2\) and time \(t_m=s/(2\alpha p_m)\) proves this
obstruction on every fixed time interval \([0,T]\), even as \(m\to\infty\).

There is a complementary, grid-independent state estimate. For a normalized
Dirichlet packet \(f\in H_0^1(I)\), let

\[
w_m(v)=\frac{m}{2v}-\frac{\alpha}{8v^2},\qquad
A_m=\alpha\partial_v^2+w_m(v),\qquad
\kappa_m(f)^2=\|f'\|^2+
\frac{\max_I w_m-\langle f,w_m f\rangle}{\alpha}.
\]

Then the full and compressed evolutions obey

\[
\boxed{\;
\|e^{-itH_m}Pf-Pe^{-itA_m}f\|
\le \min\left(2,\frac{\alpha |t|}{\sqrt2\,a}\kappa_m(f)\right).
\;}
\tag{1}
\]

The corresponding excitation probability is bounded by the square of the
nontrivial right-hand side, capped at 1. This retains the original
\(m/(2v)\), including its volume force. It is an \(H^1\) and finite-time
comparison theorem, not an asserted heavy-mass adiabatic estimate at fixed
\(\alpha\). For a fixed packet, \(\kappa_m=O(\sqrt m)\); the bound alone does not
decay as the mass increases. Combined with the derivative-growth variant
below, it gives uniform finite-time decoupling as \(\alpha\to0\) at fixed
\(m\), with an \(O(\alpha)\) bound.

An independent exact spectral result makes the resolvent issue concrete. In
the two-channel model, if \(b<5a\), every excited compressed eigenbranch crosses
the highest ground compressed eigenvalue at a unique mass \(m_j\), and
\(m_j=\Theta(j^2)\). At those masses the full excited-channel resolvent is
singular at a ground compressed eigenvalue, although the local fast gap is at
least \(2m_j/b\). This is a block-spectrum statement; it is not by itself a
theorem of complete dynamical population transfer.

All statements retain a positive lower volume boundary and a finite fast
cutoff. Neither the full field, the boundary at zero volume, a selected
cosmological state, nor PC109 is solved here.

## 1. The declared continuum Hamiltonian

Retain \(r\ge2\) even oscillator levels \(0,2,\ldots,2r-2\), and work on

\[
\mathcal H_r=L^2(I;\mathbb C^r).
\]

Let \(J_r=\operatorname{diag}(1/2,5/2,\ldots,2r-3/2)\). In this basis the
truncated anti-Hermitian dilation matrix is

\[
(D_r)_{j-1,j}=\frac{\sqrt{(2j)(2j-1)}}2,
\qquad (D_r)_{j,j-1}=-(D_r)_{j-1,j}.
\]

Put \(E_{\rm top}=|r-1\rangle\langle r-1|\) and
\(W_r=r(2r-1)/2\). The exact compression of the infinite oscillator dilation
square satisfies

\[
P_rD^2P_r=D_r^2-W_rE_{\rm top}.
\tag{2}
\]

This highest-channel correction is retained, as in round009. Define

\[
\nabla_v=\partial_v+\frac{D_r}{2v},\qquad
R_m(v)=\frac{mJ_r}{v}-\frac{\alpha W_r}{4v^2}E_{\rm top},
\]
\[
H_{m,B}=\alpha\nabla_v^2+R_m(v)+BI,
\qquad
\mathcal D(H_{m,B})=H^2(I;\mathbb C^r)\cap H_0^1(I;\mathbb C^r).
\tag{3}
\]

Here \(\alpha>0\), \(m\ge0\), and \(B\in\mathbb R\). The boundary values of
**every** channel vanish at both ends. Equation (3) is the finite-channel
Galerkin compression of the differential expression in round009, with
continuous volume. The sign of \(\alpha\partial_v^2\) gives negative
gravitational kinetic energy. No lower bound for \(H_{m,B}\) is assumed.

The scalar \(B\) changes only the overall phase:

\[
e^{-itH_{m,B}}=e^{-itB}e^{-itH_{m,0}}.
\tag{4}
\]

We set \(B=0\) below and restore it using (4). In particular, setting \(B=0\)
does not remove the nonconstant \(m/(2v)\).

## 2. Self-adjointness, compact resolvent, and propagated regularity

### 2.1 An explicit unitary gauge

Let

\[
S(v)=\exp\left[\frac{D_r}{2}\log\frac va\right].
\]

Multiplication by \(S\) is unitary. Because \(a>0\) and \(r<\infty\), it and
all of its derivatives are bounded on the closed interval. It maps both
\(H_0^1\) and \(H^2\cap H_0^1\) bijectively to themselves. Direct
differentiation gives

\[
\nabla_v=S^*\partial_vS,
\qquad
SH_{m,0}S^*=\alpha\partial_{v,D}^2+S R_m S^*.
\tag{5}
\]

The first term is the usual self-adjoint Dirichlet Laplacian with negative
spectrum. The second is bounded and Hermitian. To see the bounded-perturbation
step directly, choose \(|\operatorname{Im}z|>\|R_m\|_\infty\). Factoring
\(\alpha\partial_D^2+SR_mS^*-z\) through the free resolvent leaves
\(I+SR_mS^*(\alpha\partial_D^2-z)^{-1}\), which is invertible by its Neumann
series. The symmetric sum has both nonreal resolvents and is self-adjoint on
the free domain. Equation (5) transfers this conclusion to (3).

The free Dirichlet resolvent is compact; the same factorization makes the full
resolvent compact. Thus the spectrum is discrete, has finite multiplicities,
is bounded above, and tends to \(-\infty\). This is a complete realization of
the declared finite-channel interval problem. It is not a classification of
self-adjoint extensions on \((0,\infty)\).

### 2.2 The conserved positive form is \(c-H\), not \(H\)

Set \(j_{\max}=2r-3/2\) and \(c_m=mj_{\max}/a\). Since
\(R_m\le c_m I\), the operator \(K_m=c_m-H_{m,0}\) has the closed form

\[
\mathfrak k_m[\Psi]
=\alpha\|\nabla_v\Psi\|^2+
\langle\Psi,(c_m-R_m)\Psi\rangle,
\quad \mathcal D(\mathfrak k_m)=H_0^1(I;\mathbb C^r).
\tag{6}
\]

This form is nonnegative, and its norm is equivalent to the usual \(H^1\)
norm. The gauge in (5) and the Dirichlet Poincaré inequality also give a
strict positive lower bound. Spectral calculus shows that the evolution
preserves \(\|K_m^{1/2}\Psi\|\). If \(\|\Psi_0\|=n_0\) and the conserved
form energy is \(E=\langle H_{m,0}\rangle\), then, for all times,

\[
\|\nabla_v\Psi(t)\|^2
\le\frac{c_m n_0^2-E}{\alpha},
\]
\[
\|\Psi'(t)\|
\le K_1:=\sqrt{\frac{c_m n_0^2-E}{\alpha}}
+\frac{\|D_r\|}{2a}n_0.
\tag{7}
\]

For data in \(\mathcal D(H)\), the graph norm is conserved as well:
\(\|H_{m,0}\Psi(t)\|=G_0:=\|H_{m,0}\Psi_0\|\). Write

\[
H_{m,0}=\alpha\partial_v^2+T_1(v)\partial_v+T_0(v),
\]
\[
T_1=\frac{\alpha D_r}{v},\qquad
T_0=\frac{mJ_r}{v}
+\frac{\alpha(D_r^2-W_rE_{\rm top}-2D_r)}{4v^2}.
\tag{8}
\]

The explicit constants

\[
C_1=\frac{\alpha\|D_r\|}{a},\qquad
C_0=\frac{mj_{\max}}a+
\frac{\alpha}{4a^2}\left(\|D_r^2-W_rE_{\rm top}\|+2\|D_r\|\right)
\tag{9}
\]

bound \(\|T_1\|_\infty\) and \(\|T_0\|_\infty\), respectively. Consequently

\[
\boxed{\quad
\|\Psi''(t)\|\le M_2:=\frac{G_0+C_1K_1+C_0n_0}{\alpha}
\quad\text{for all }t.\quad}
\tag{10}
\]

These are actual propagated form and graph estimates. Their constants depend
on the finite fast cutoff and on \(a\); they do not justify either remaining
cutoff removal.

## 3. Why an ordered full band is unavailable

Let \(P=|0\rangle\langle0|\) act fiberwise and \(Q=1-P\). The ground
compression is

\[
A_m=PH_{m,0}P=\alpha\partial_{v,D}^2+
\frac m{2v}-\frac{\alpha}{8v^2}.
\tag{11}
\]

The excited compression \(C_m=QH_{m,0}Q\), on its Dirichlet operator domain,
has the same negative scalar second-order principal part. It is self-adjoint
by the same finite-dimensional connection argument. In particular,
\(\inf\sigma C_m=-\infty\). There is no finite \(c\) with \(C_m\ge cQ\).
The ordered-block assumption used in round009 therefore fails for the actual
continuum operator, regardless of the quality of a finite-grid norm estimate.

This does not say that the two discrete compressed spectra are equal, or that
every mass lies at a resonance. The next result locates a stronger, exact
obstruction at an unbounded sequence of masses.

### 3.1 Exact crossings in the two-channel model

For \(r=2\), retaining the correction (2),

\[
C_m=\alpha\partial_{v,D}^2+\frac{5m}{2v}
-\frac{7\alpha}{8v^2}.
\tag{12}
\]

Write \(a_1(m)=\max\sigma A_m\) and let \(c_j(m)\) be the \(j\)-th
eigenvalue of \(C_m\), ordered from the top. Assume

\[
\delta=\frac5{2b}-\frac1{2a}>0,
\qquad
\Delta=\frac5{2a}-\frac1{2b}.
\tag{13}
\]

**Crossing theorem.** For every \(j\ge1\), there is a unique \(m_j>0\) with
\(c_j(m_j)=a_1(m_j)\). These masses are distinct and tend to infinity.
Writing \(k_j=\pi j/(b-a)\), they satisfy

\[
\max\left(0,
\frac{\alpha[k_j^2-k_1^2+7/(8b^2)-1/(8a^2)]}{\Delta}\right)
\le m_j\le
\frac{\alpha[k_j^2-k_1^2+7/(8a^2)-1/(8b^2)]}{\delta}.
\tag{14}
\]

**Proof.** At \(m=0\), \(C_0=A_0-3\alpha/(4v^2)\), so
\(c_j(0)<a_1(0)\). For \(m_2>m_1\), the minmax principle and the bounds on
the multiplication coefficients imply

\[
\delta(m_2-m_1)
\le[c_j(m_2)-a_1(m_2)]-[c_j(m_1)-a_1(m_1)]
\le\Delta(m_2-m_1).
\tag{15}
\]

The difference is continuous, strictly increasing, starts negative, and
tends to infinity. This proves existence and uniqueness. Applying minmax
once more to the free eigenvalues \(-\alpha k_j^2\), with the pointwise
upper and lower bounds on the two scalar potentials, gives (14). Its lower
bound tends to infinity quadratically. Scalar Dirichlet Sturm–Liouville
eigenvalues are simple, so different \(j\) cannot have the same crossing
mass. \(\square\)

At \(E_j=a_1(m_j)\), the inverse \((C_{m_j}-E_j)^{-1}\) does not exist.
Meanwhile the local fast energy difference is \(2m_j/v\ge2m_j/b\), tending
to infinity. A bound for the inverse local fast gap is therefore not a bound
for this full excited resolvent. No ground-energy subtraction is involved in
this comparison: both raw scalar potentials occur explicitly.

For more retained channels, the same minmax monotonicity gives infinitely
many crossings after discarding finitely many low-index excited eigenbranches:
the excited matter coefficient is at least \(5/(2b)\), the ground coefficient
is at most \(1/(2a)\), and the excited spectrum at zero mass tends to
\(-\infty\). The two-channel case supplies the simple explicit enclosure
and the numerical examples in the verifier.

These crossings alone neither assert a nonzero matrix element at every
crossing nor determine a transition time in the full coupled Hamiltonian.
The numerical file records selected nonzero matrix elements and finite
Galerkin trajectories separately from the theorem.

## 4. A high-momentum obstruction to uniform decoupling

This result concerns the full coupled evolution, with any fixed finite
\(r\ge2\). It does not require \(b<5a\).

Choose a real normalized \(f\in C_c^\infty(I)\) supported in a compact
interval \(J\subset(a+s,b)\), where \(s>0\) is small enough that the translated
support stays inside \(I\). Set

\[
\Psi_{p,0}(v)=e^{ipv}f(v)e_0,
\qquad F(v)=S(v)f(v)e_0,
\qquad t_p=\frac{s}{2\alpha p},\quad p>0.
\]

For \(0\le t\le t_p\), define the admissible Dirichlet comparison state

\[
\Psi_p^{\rm tr}(t,v)
=S(v)^*e^{ipv+i\alpha p^2t}F(v+2\alpha pt).
\tag{16}
\]

The packet moves toward smaller volume because the kinetic energy has the
negative sign. Its support stays away from both walls throughout the
comparison interval.

### 4.1 Residual bound without an adiabatic approximation

In the gauge (5), direct differentiation cancels the \(p^2\) and \(p\) terms.
The only residuals are \(-\alpha F''\) and the bounded matrix potential.
Duhamel's formula therefore gives

\[
\boxed{\quad
\|e^{-it_pH_m}\Psi_{p,0}-\Psi_p^{\rm tr}(t_p)\|
\le \frac{s}{2\alpha p}
\left(\alpha\|F''\|+
\frac{mj_{\max}}a+\frac{\alpha W_r}{4a^2}\right).
\quad}
\tag{17}
\]

This estimate is for the continuum differential operator. No high-frequency
mesh assumption enters its proof.

At the final time, write \(w=v+s\). The fast vector in (16) is

\[
S(w-s)^*S(w)e_0
=\exp\left[\frac{D_r}{2}\log\frac{w}{w-s}\right]e_0.
\]

Thus the limiting excitation probability is the fixed number

\[
\mathcal L^2=
\int_J |f(w)|^2
\left\|Q\exp[\theta(w)D_r]e_0\right\|^2dw,
\qquad
\theta(w)=\frac12\log\frac{w}{w-s}.
\tag{18}
\]

To give a simple positive lower bound, note
\(\|D_re_0\|=1/\sqrt2\) and
\(\|D_r^2e_0\|\le\sqrt7/2\). Taylor's integral remainder and unitarity imply

\[
\|Qe^{\theta D_r}e_0\|
\ge\frac{\theta}{\sqrt2}-\frac{\sqrt7}{4}\theta^2
\ge\frac{\theta}{2\sqrt2}
\quad\text{if }0<\theta\le\sqrt{2/7}.
\tag{19}
\]

Choosing \(s\) to meet this condition on \(J\),

\[
\mathcal L\ge\frac{\min_J\theta}{2\sqrt2}>0.
\tag{20}
\]

### 4.2 The order of limits and the excluded state family

For fixed \(m\), (17) tends to zero as \(p\to\infty\), while \(t_p\to0\).
Consequently, for every \(T>0\),

\[
\sup_{0<t\le T}\|Qe^{-itH_m}P\|\ge\mathcal L.
\tag{21}
\]

The same fixed \(f,s,r,a,b,\alpha\) work for every mass. More explicitly,
choose \(p_m=m^2\) for \(m\ge1\). Then \(t_m=s/(2\alpha m^2)\) eventually
lies in any specified \([0,T]\); the residual is \(O(m/p_m)=O(m^{-1})\),
and the excited norm tends to \(\mathcal L\). Hence no bound

\[
\sup_{0\le t\le T}\|Qe^{-itH_m}P\|\le\epsilon(m),
\qquad\epsilon(m)\longrightarrow0,
\tag{22}
\]

can hold for this unrestricted initial subspace. At fixed \(m\), the
off-diagonal propagator is not operator-norm continuous at \(t=0\), although
the full group is strongly continuous on every fixed vector.

The carriers deliberately violate uniform state regularity and energy
restrictions:

\[
\|(e^{ipv}f)'\|^2=p^2+\|f'\|^2,
\qquad
\langle\Psi_{p,0},H_m\Psi_{p,0}\rangle
=-\alpha(p^2+\|f'\|^2)+\langle f,w_m f\rangle.
\tag{23}
\]

For \(p=m^2\), the negative kinetic energy grows as \(-\alpha m^4\).
Equations (21)–(22) do not refute an adiabatic theorem for an initial family
with uniform kinetic, graph, or suitable scaled-energy control.

## 5. A continuum comparison for regular initial states

### 5.1 An exact source identity

For \(r\ge3\), the only nonzero components of \(QH_mPf\) are

\[
(QH_mPf)_2=\frac{\alpha}{\sqrt2}
\left(-\frac{f'}v+\frac{f}{2v^2}\right),
\qquad
(QH_mPf)_4=\frac{\alpha}{4}\sqrt{\frac32}\frac f{v^2}.
\tag{24}
\]

For complex \(f\in H_0^1(I)\), integration by parts gives

\[
\int_I\frac{\operatorname{Re}(\overline f f')}{v^3}\,dv
=\frac32\int_I\frac{|f|^2}{v^4}\,dv.
\]

The boundary term vanishes precisely because of the Dirichlet trace. Therefore

\[
\boxed{\quad
\|QH_mPf\|^2
=\alpha^2\left[
\frac12\int_I\frac{|f'|^2}{v^2}\,dv
-\frac{17}{32}\int_I\frac{|f|^2}{v^4}\,dv\right]
\le\frac{\alpha^2}{2a^2}\|f'\|^2.
\quad}
\tag{25}
\]

For \(r=2\), the four-quanta component is absent and \(17/32\) is replaced by
\(5/8\). The same upper bound holds. Equation (25), initially obtained for
smooth Dirichlet functions, extends by density to \(H_0^1\). It is independent
of the geometry cutoff and, for this source only, independent of the number
of retained channels.

### 5.2 Proof of the state comparison

Let \(u(t)=e^{-itA_m}f\). For \(f\in H^2\cap H_0^1\), the exact residual of
\(Pu(t)\) under the full Schrödinger equation is \(-QH_mPu(t)\). Duhamel and
(25) give

\[
\|e^{-itH_m}Pf-Pu(t)\|
\le\frac{\alpha}{\sqrt2a}
\int_0^{|t|}\|u'(\pm s)\|\,ds.
\tag{26}
\]

The raw compressed form energy is conserved:

\[
-\alpha\|u'(t)\|^2+\langle u(t),w_m u(t)\rangle
=-\alpha\|f'\|^2+\langle f,w_m f\rangle.
\]

For normalized data, this implies \(\|u'(t)\|\le\kappa_m(f)\). Inserting
this into (26) proves (1). The form-domain invariance in section 2, applied
also to \(A_m\), and density extend the proof to every \(f\in H_0^1\).

The estimate compares full vectors, so it controls the excitation norm and
all bounded observables by the usual norm inequalities. It uses no full
resolvent and no replacement of the raw potential by a calibrated one.

### 5.3 A short-time variant and a uniform energy subspace

The scalar potential derivative obeys

\[
\|w_m'\|_\infty\le L_m:=\frac{m}{2a^2}+\frac{\alpha}{4a^3}.
\]

The form commutator with this bounded smooth potential gives
\(|d\|u'\|^2/dt|\le2L_m\|u'\|\), first for regular data and then by
approximation. Thus \(\|u'(t)\|\le\|f'\|+L_m|t|\), and

\[
\|e^{-itH_m}Pf-Pe^{-itA_m}f\|
\le\frac{\alpha}{\sqrt2a}
\left(|t|\|f'\|+\frac{L_mt^2}{2}\right).
\tag{27}
\]

The minimum of (1), (27), and the trivial bound 2 can be used.

Let \(F_E=\mathbf1_{[E,\infty)}(A_m)\), with \(E\le\max w_m\). This is a
finite-rank *lower* energy cutoff: it excludes the increasingly negative
kinetic energies. For normalized \(f\in\operatorname{Ran}F_E\), energy
conservation gives \(\|u'(t)\|^2\le(\max w_m-E)/\alpha\). Therefore

\[
\boxed{\quad
\|(e^{-itH_m}P-Pe^{-itA_m})F_E\|
\le\frac{|t|}{a}
\sqrt{\frac{\alpha(\max w_m-E)}2}.
\quad}
\tag{28}
\]

The cutoff direction matters because the kinetic sign is negative. An upper
energy cutoff alone would retain arbitrarily large volume momenta.

At fixed \(m\), fixed normalized \(f\in H_0^1\), and bounded time, (1) is
\(O(\sqrt\alpha)\) as \(\alpha\to0\), while (27) gives the sharper
\(O(\alpha)\) bound. At fixed \(\alpha\), the general large-mass upper bound
from (1) grows as \(\sqrt m\). This is a limitation of the proved comparison,
not a proof of failure for every fixed regular packet.

## 6. A quantitative geometry-Galerkin limit

Let \(R_M\) project each fast component onto the first \(M\) normalized
Dirichlet sine modes. The ideal Galerkin Hamiltonian is
\(H_m^{(M)}=R_MH_mR_M\) on \(\operatorname{Ran}R_M\). For initial data
\(\Psi_0\in\mathcal D(H_m)\), set

\[
\Psi(t)=e^{-itH_m}\Psi_0,
\qquad
\Psi_M(t)=e^{-itH_m^{(M)}}R_M\Psi_0,
\qquad
\lambda_M=\frac{\pi(M+1)}{b-a}.
\]

The sine tail inequalities are

\[
\|(1-R_M)\Psi(t)\|\le\lambda_M^{-2}M_2,
\qquad
\|\partial_v(1-R_M)\Psi(t)\|\le\lambda_M^{-1}M_2,
\tag{29}
\]

where (10) supplies a time-independent \(M_2\). The principal Laplacian
commutes with \(R_M\), so the projected exact solution has residual

\[
R_MH_m(1-R_M)\Psi
=R_M(T_1\partial_v+T_0)(1-R_M)\Psi.
\]

Duhamel within the finite subspace, followed by (9) and (29), proves

\[
\boxed{\quad
\sup_{|t|\le T}\|\Psi_M(t)-\Psi(t)\|
\le M_2\left[
\frac1{\lambda_M^2}+
T\left(\frac{C_1}{\lambda_M}+\frac{C_0}{\lambda_M^2}\right)
\right].
\quad}
\tag{30}
\]

This is an explicit \(O(M^{-1})\) convergence rate for every graph-domain
initial vector. Unitarity and density of that domain then imply convergence,
uniform on compact time intervals, for every initial vector in \(L^2\).
No numerical observation is needed for this existence or convergence claim.
The constants depend on \(m,r,a,b,\alpha\) and the initial graph norm; (30)
is not a simultaneous limit theorem in mass or fast cutoff.

### Matrix construction used by the verifier

For scalar sine modes \(s_n\), define

\[
(V_q)_{nk}=\int_I s_ns_kv^{-q}\,dv,
\qquad
L_{nk}=\int_I s_ns_k'v^{-1}\,dv,
\qquad
K=L-\frac12V_2.
\]

Dirichlet integration by parts gives \(L+L^T=V_2\), hence \(K^T=-K\). The
ideal real symmetric matrix is

\[
H_m^{(M)}=
-\alpha I_r\otimes\operatorname{diag}(k_n^2)
+\alpha D_r\otimes K
+\frac\alpha4(D_r^2-W_rE_{\rm top})\otimes V_2
+mJ_r\otimes V_1.
\tag{31}
\]

The program evaluates its smooth integrals by Gauss–Legendre quadrature and
checks the integration-by-parts identity. Floating-point matrices approximate
the ideal Galerkin matrices; their numerical stability checks are not
directed-rounding certificates for those integrals.

## 7. Why the formal inverse-gap dressing does not close the next theorem

The first local two-quanta correction obtained from (24) is

\[
\chi_2(v)=\frac{v}{2m}(QH_mPf)_2
=-\frac{\alpha}{2\sqrt2m}f'(v)
+\frac{\alpha}{4\sqrt2mv}f(v).
\tag{32}
\]

For generic \(f\in H^2\cap H_0^1\), its boundary trace is

\[
\chi_2(a)=-\frac{\alpha}{2\sqrt2m}f'(a),\qquad
\chi_2(b)=-\frac{\alpha}{2\sqrt2m}f'(b).
\tag{33}
\]

These do not vanish in general. Thus the formal dressed vector fails the
declared Dirichlet form domain, even though its \(L^2\) norm is finite and
contains an explicit factor \(1/m\). An argument commuting the full
Hamiltonian through that vector must solve a boundary problem first.
Requiring \(f'(a)=f'(b)=0\) only initially does not settle the issue. For
\(f\) proportional to \(\sin^3[\pi(v-a)/(b-a)]\), one has
\(f\in\mathcal D(A_m^2)\) and initially \(f=f'=f''=0\) at the walls, but
\[
\left.\frac{d}{dt}u'(a,t)\right|_{t=0}
=-i(A_mf)'(a)=-i\alpha f'''(a)\ne0.
\]
The derivative trace required by (33) is therefore generated immediately
even for this initially compatible regular packet.
Equations (12)–(15) further show why a uniformly bounded full excited
resolvent is unavailable at all masses. Boundary corrections, possible
resonances, and propagation of the required scaled regularity must be handled
together before claiming a heavy-mass theorem on this interval.

The state comparison in section 5 does not use this invalid domain step.
The high-momentum construction does not use the wall, since its packet stays
strictly inside the interval. These are separate obstructions and estimates.

## 8. Attribution and remaining physical work

The need for momentum or energy restrictions in space-adiabatic theory is
established. Panati, Spohn, and Teufel explicitly discuss loss of uniformity
at high momentum and energy cutoffs in *Space-Adiabatic Perturbation Theory*,
section 4.5. Their later *The time-dependent Born–Oppenheimer approximation*,
sections 2.1–2.2, explains finite-energy estimates and momentum-dependent
corrected subspaces. These primary sources provide context, not a theorem
automatically imported into the negative-kinetic Dirichlet problem. The
specialized constructions and bounds above are derived here. Historical
novelty is not certified. Full source metadata and exact sections read are in
[SOURCES.json](SOURCES.json).

The positive-interval, finite-channel continuum problem is now mathematically
defined and controlled in the senses stated above. This does not renormalize
the full-field Born–Huang sum, remove the oscillator cutoff, select a boundary
condition at \(v=0\), control inhomogeneous geometry, or choose an initial
curvature distribution. Constant-shift invariance continues to preserve a
chosen state's predictions; it supplies no state-selection mechanism. PC109
remains open.
