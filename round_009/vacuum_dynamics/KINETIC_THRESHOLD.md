# Finite time-derivative threshold on a cubic three-torus

## Result and precise scope

For a free minimally coupled real scalar of mass \(m>0\), the first local two-derivative term of the adiabatic vacuum phase on a prescribed isotropic torus history is

\[
L_{2,T}=C_m(v)(v')^2.
\]

After matching the infinite-volume local kinetic term into gravitational couplings, the finite topology remainder is

\[
\boxed{
\Delta C_m(v)=\frac1{144\pi^2}
\sum_{\ell\in\mathbb Z^3\setminus\{0\}}
\left[
\frac{2m}{r_\ell}K_1(mr_\ell)+2m^2K_0(mr_\ell)
+\frac{m^3r_\ell}{6}K_1(mr_\ell)
\right],
\quad r_\ell=v^{1/3}|\ell|.
}
\tag{1}
\]

It is positive and decreases with \(v\). It decouples exponentially at every fixed positive volume. A probability density reaching the small-volume boundary changes the averaged heavy-mass law. If \(p(v)\sim c v^s\) with \(c>0\) and \(s>0\), then

\[
\boxed{
\langle\Delta C_m\rangle\sim
\frac{c\,2^{3s-1}(3s^2+16s+9)}{48\pi^2}
\Gamma\!\left(\frac{3s+3}{2}\right)
\Gamma\!\left(\frac{3s+1}{2}\right)
Z_{3s+3}\,m^{-1-3s},
}
\tag{2}
\]

where \(Z_r=\sum_{\ell\ne0}|\ell|^{-r}\).

Equation (2) is a theorem about averages of a coefficient function with a fixed, mass-independent density. It is not a full quantum velocity expectation, a solution for a mass-dependent evolving state, or an all-orders determinant. Initial-state boundary phases, nonlocal particle production, in-in stress tensors, full-field Born–Huang renormalization, and continuum quantum-gravity evolution need additional treatment. The companion [mode and quantum dynamics note](MODE_AND_QUANTUM_DYNAMICS.md) supplies exact time-dependent tests and explains the quantum-domain limitations.

## 1. Single-mode coefficient from virtual excitations

Use the conventions \(v=a^3\), \(dT=v\,d\tau\), \(v'=3H\). The mode Hamiltonian is

\[
h_k(v)=\frac{p_q^2}{2v^2}
+\frac{m^2+k^2v^{-2/3}}2q^2.
\]

Write \(\omega=\sqrt{m^2+k^2v^{-2/3}}\), \(\Omega=\omega/v\), and \(\gamma=v\omega\). Its ground Gaussian changes only into the two-quanta state at first derivative order. Therefore

\[
|\langle2|\partial_v0\rangle|^2
=\frac18(\partial_v\log\gamma)^2,\qquad
E_2-E_0=2\Omega.
\]

The local adiabatic phase coefficient is the virtual-excitation sum

\[
C_k(v)=\sum_{n\ne0}
\frac{|\langle n|\partial_v0\rangle|^2}{E_n-E_0}
=\frac{v}{16\omega}(\partial_v\log(v\omega))^2.
\tag{3}
\]

The gap-weighted mass correction is established adiabatic-response physics [D'Alessio–Polkovnikov 2014, equations (20), (26), (27)]; our convention puts the factor one-half of the mass correction into the Lagrangian coefficient \(C_k\).

With physical momentum \(p_{\rm phys}=k/v^{1/3}\),

\[
\partial_v\log(v\omega)
=\frac1v\left(1-\frac{p_{\rm phys}^2}{3\omega^2}\right),
\]

so

\[
C_k(v)=\frac1{144v}
\left(\frac4\omega+\frac{4m^2}{\omega^3}
+\frac{m^4}{\omega^5}\right).
\tag{4}
\]

In particular \(C_0=1/(16mv)\).

### Independent canonical-field derivation

In proper time, rescale \(\chi=\sqrt v\,q\). After one integration by parts its squared frequency is

\[
\omega_{\rm rescaled}^2
=\omega^2-\frac94H^2-\frac32\dot H.
\tag{5}
\]

The rescaling and time-dependent determinant setup have a direct primary-source precedent [Kaya–Kutluk 2015, equations (4)–(16)]. Expanding the oscillator vacuum phase through two derivatives, then integrating the \(\dot H\) term by parts and using \(\dot\omega=-Hp_{\rm phys}^2/\omega\), gives

\[
L_{2,\tau}
=\frac{9H^2}{16\omega}
-\frac{3H^2p_{\rm phys}^2}{8\omega^3}
+\frac{H^2p_{\rm phys}^4}{16\omega^5}
=\frac{H^2}{16\omega}
\left(3-\frac{p_{\rm phys}^2}{\omega^2}\right)^2.
\tag{6}
\]

Since \(L_T=L_\tau/v\), (6) is \(9H^2C_k=(v')^2C_k\), agreeing with (3). The integrations by parts specify a bulk local coefficient. Boundary terms and the state defining the vacuum amplitude must still be handled for a particular preparation.

The exact stable de Sitter zero-mode quasienergy provides a third check: its term \(+9H^2/(16m)\) in the proper-time effective Lagrangian becomes \(C_0(v')^2\) in volume time.

## 2. Poisson subtraction and the finite expression

For a cubic torus the comoving momenta are \(k=2\pi n\), \(n\in\mathbb Z^3\). A real field has one zero oscillator and two real oscillators for each nonzero pair \(\{n,-n\}\), so summing the real-oscillator coefficient (4) over the full lattice has the correct counting.

The infinite-volume coefficient is

\[
C_{\infty,m}=\frac1{144}
\int\frac{d^3p}{(2\pi)^3}
\left[
\frac4{\sqrt{p^2+m^2}}
+\frac{4m^2}{(p^2+m^2)^{3/2}}
+\frac{m^4}{(p^2+m^2)^{5/2}}
\right].
\tag{7}
\]

It is ultraviolet divergent. It belongs to the local two-derivative matching problem, including the gravitational coupling; it is not set to zero as a physical prediction. Define \(\Delta C_m\) as the torus coefficient minus (7) in a common proper-time regulator. Poisson summation cancels the zero winding and leaves only nonzero windings.

For \(r>0\), the needed Fourier transforms, obtainable from a positive Schwinger parameter integral, are

\[
\begin{aligned}
I_{1/2}(r)&=\frac{m}{2\pi^2r}K_1(mr),\\
I_{3/2}(r)&=\frac1{2\pi^2}K_0(mr),\\
I_{5/2}(r)&=\frac{r}{6m\pi^2}K_1(mr),
\end{aligned}
\qquad
I_\nu(r)=
\int\frac{d^3p}{(2\pi)^3}
\frac{e^{ip\cdot r}}{(p^2+m^2)^\nu}.
\tag{8}
\]

Combining \((4I_{1/2}+4m^2I_{3/2}+m^4I_{5/2})/144\) gives (1).

Put

\[
f(x)=\frac{2K_1(x)}x+2K_0(x)+\frac{xK_1(x)}6.
\tag{9}
\]

Then \(\Delta C_m=m^2\sum_{\ell\ne0}f(mv^{1/3}|\ell|)/(144\pi^2)\). Every term is positive. Each of \(K_1(x)/x\), \(K_0(x)\), and \(xK_1(x)\) decreases for \(x>0\), the last because its derivative is \(-xK_0(x)\). Hence \(\Delta C_m\) decreases with volume.

At fixed \(v>0\), Bessel decay gives exponential suppression. For example, on any \(v\ge v_{\min}>0\),

\[
0<\Delta C_m(v)\le\Delta C_m(v_{\min})
=O_{v_{\min}}\!\left(m^{5/2}e^{-m v_{\min}^{1/3}}\right).
\tag{10}
\]

This restores uniform exponential decoupling for a density supported away from zero.

### Independent heat-kernel check

For a finite winding cube \(|\ell_i|\le R\), define

\[
\Theta_R(s)=1+2\sum_{j=1}^R e^{-a^2j^2/(4s)}.
\]

The same finite sum equals

\[
\frac1{288\pi^2}\int_0^\infty\frac{ds}{s}
e^{-m^2s}[\Theta_R(s)^3-1]
\left(\frac1s+2m^2+\frac{m^4s}{3}\right).
\tag{11}
\]

At \(m=3,a=1.25,R=3\), independent high-precision Bessel summation and logarithmic proper-time integration both give
\(0.00278774245257153536031179731567782336976005\) at the displayed precision. The decimal agreement is a numerical regression; the proper-time truncation in the numerical integral is not a directed-rounding certificate. The identity (11) follows from the Schwinger integral.

## 3. Small volume and the exact integrability threshold

The nonzero-winding sum becomes a Riemann sum as \(y=ma\to0\). Its radial integral is

\[
\int_{\mathbb R^3}f(|x|)\,d^3x
=4\pi\int_0^\infty x^2f(x)\,dx
=9\pi^2.
\tag{12}
\]

Near zero, \(f(x)\sim2/x^2\), which is integrable in three dimensions. At large \(x\) it decays exponentially. To justify the singular Riemann-sum limit, first exclude a ball of radius \(\delta\) and a large outer region. The remaining integrand is smooth and integrable. The omitted small-ball lattice contribution is uniformly \(O(\delta)\): the shell count is \(O(j^2)\), while the singular term is \(O((yj)^{-2})\), and the Riemann weight is \(y^3\). The outer tail is uniformly controlled by exponential decay. Taking the Riemann limit, then \(\delta\to0\) and the outer radius to infinity, gives

\[
\boxed{\Delta C_m(v)\sim\frac1{16mv}\quad(v\to0,\ m>0\ {\rm fixed}).}
\tag{13}
\]

Thus a density \(p(v)\sim c v^s\), \(c>0\), has a finite \(\Delta C_m\) expectation exactly when \(s>0\), provided it is an integrable density away from zero. For \(s=0\) the divergence is logarithmic. In comparison, the static Casimir potential requires \(s>1/3\), as proved in round008.

## 4. General state-tail theorem

**Theorem.** Let \(p(v)\ge0\), \(\int_0^\infty p(v)\,dv=1\), and \(p(v)/(cv^s)\to1\) as \(v\downarrow0\), for \(c>0,s>0\). Hold this density fixed as \(m\to\infty\). Then (2) holds. The normalization condition can be replaced by any finite total mass, which will be useful for the positive-form diagnostic in section 7.

**Proof.** Split the integral at a small fixed \(\epsilon>0\). Monotonicity and (10) imply

\[
\int_\epsilon^\infty p(v)\Delta C_m(v)\,dv
\le\Delta C_m(\epsilon),
\]

which vanishes after multiplication by any fixed power of \(m\).

In the small-volume integral, set \(y=mv^{1/3}\), so \(v=y^3/m^3\) and \(dv=3y^2m^{-3}dy\). The rescaled integrand contains
\(m^{3s}p(y^3/m^3)\to c y^{3s}\).
The endpoint assumption gives an upper bound \(m^{3s}p(y^3/m^3)\le C y^{3s}\) within this region. By positivity and Tonelli's theorem,

\[
\int_0^\infty y^{3s+2}
\sum_{\ell\ne0}f(y|\ell|)\,dy
=Z_{3s+3}J_s,
\]
\[
J_s=\int_0^\infty x^{3s+2}f(x)\,dx.
\tag{14}
\]

Both factors are finite when \(s>0\). This gives an integrable dominating function and establishes the limit by dominated convergence. The standard positive Bessel integral gives

\[
\int_0^\infty x^{\mu-1}K_\nu(x)\,dx
=2^{\mu-2}\Gamma((\mu+\nu)/2)\Gamma((\mu-\nu)/2).
\]

Applying it to the three terms in (9) yields

\[
J_s=
2^{3s-1}(3s^2+16s+9)
\Gamma((3s+3)/2)\Gamma((3s+1)/2).
\tag{15}
\]

The prefactor from the substitution is \(c/(48\pi^2)\), proving (2). \(\square\)

The relevant volumes scale as \(v=O(m^{-3})\). Thus the algebraic law is caused by the small-volume tail of the fixed state. It does not imply failed exponential decoupling at a macroscopic fixed geometry.

## 5. Relation to the static threshold

For the same density with \(s>1/3\), round008 established

\[
-\langle U_m\rangle\sim
\frac{3c\,2^{3s-1}}{4\pi^2}
\Gamma((3s+3)/2)\Gamma((3s-1)/2)
Z_{3s+3}\,m^{1-3s}.
\tag{16}
\]

Dividing (2) by (16) gives the exact leading coefficient ratio

\[
\boxed{
\frac{\langle\Delta C_m\rangle}{-\langle U_m\rangle}
\sim\frac{(3s-1)(3s^2+16s+9)}{72m^2}.}
\tag{17}
\]

For prescribed histories with uniformly bounded speed, the first two-derivative coefficient contribution can therefore be small relative to the static contribution. This is a fixed-density coefficient comparison. It is not a ratio of operators involving an unbounded quantum volume velocity.

For the round008 Dirichlet Gaussian

\[
p_b(v)=\frac{4b^{3/2}}{\sqrt\pi}v^2e^{-bv^2},
\]

equations (2) and (17) become

\[
\langle\Delta C_m\rangle\sim
\frac{27825b^{3/2}}{16\pi^{3/2}}Z_9\,m^{-7},
\qquad
\frac{\langle\Delta C_m\rangle}{-\langle U_m\rangle}
\sim\frac{265}{72m^2}.
\tag{18}
\]

The heavy-mass limits in this note are formal within the stated effective model. They do not assert validity at arbitrarily trans-Planckian mass.

## 6. Exact Gaussian remainder and independent checks

For \(p_b\), use \(1-z\le e^{-z}\le1\) in the \(y=mv^{1/3}\) integral. This gives a global algebraic enclosure

\[
\frac{D}{m^7}-\frac{E}{m^{13}}
\le\langle\Delta C_m\rangle\le\frac{D}{m^7},
\tag{19}
\]
\[
D=\frac{4b^{3/2}/\sqrt\pi}{48\pi^2}J_2Z_9,\qquad
E=\frac{4b^{3/2}/\sqrt\pi}{48\pi^2}bJ_4Z_{15},
\]
\[
J_2=\frac{83475\pi}{4},\qquad
J_4=\frac{169972127325\pi}{4}.
\]

The lower bound may be negative at modest mass; it remains a valid inequality.

For a winding cube \(|\ell_i|\le R\), the omitted Epstein tail obeys

\[
0<Z_r-Z_r^{(R)}
\le\frac{26}{(r-3)R^{r-3}}\quad(r>3).
\tag{20}
\]

Indeed the shell \(\max_i|\ell_i|=j\) contains \(24j^2+2\le26j^2\) points, and every such point has \(|\ell|\ge j\).

The verifier also supplies an explicit exponential remainder for fixed-volume Bessel sums. The integral representation gives

\[
K_\nu(x)\le e^{-x}\sqrt{\frac{\pi}{2x}}e^{\nu^2/(2x)}.
\tag{21}
\]

This follows from \(\cosh t\ge1+t^2/2\) and a Gaussian integral of \(\cosh(\nu t)\). Combined with the shell count, each of the three contributions is bounded by an exactly summable geometric polynomial tail. This is an analytic truncation bound; the floating-point summation itself does not use directed rounding.

For \(b=0.7,R=20\), (20) places the leading \(D\) between approximately 1212.48461052 and 1212.48462291. Independent direct quadrature gives:

| \(m\) | \(m^7\langle\Delta C_m\rangle\), finite cube | Analytic scaled lower | Analytic scaled upper |
|---:|---:|---:|---:|
| 20 | 1190.42723167 | 1187.76298293 | 1212.48462291 |
| 40 | 1212.09925025 | 1212.09833509 | 1212.48462291 |
| 80 | 1212.47857519 | 1212.47857497 | 1212.48462291 |

The missing lattice contribution to the scaled integral is at most \(1.239\,10^{-5}\); quadrature error estimates are below \(4\,10^{-11}\). The analytic inequality applies to the complete infinite sum; decimal outputs are regression estimates, not a fully rounded interval certificate.

At fixed \(m=3\), the positive coefficient falls from about 0.00781259 at \(v=1\) to 0.000190749 at \(v=8\); the analytic tails of the \(R=20\) Bessel sums are below \(7\,10^{-26}\). No observed cosmological scale is assigned to these dimensionless samples.

## 7. A quantum kinetic-form diagnostic

A finite coefficient average is weaker than a finite kinetic quadratic form. For example, the natural positive form associated with the ordering \(p_v\Delta C_m(v)p_v\) is

\[
\mathcal Q_m[\psi]=\int_0^\infty
\Delta C_m(v)|\psi'(v)|^2\,dv.
\tag{22}
\]

This is a diagnostic ordering, not a claim that the full quantum effective Hamiltonian has already been derived.

For the old packet \(\psi_1=C_1ve^{-bv^2/2}\), the derivative approaches \(C_1\) at the origin. Equation (13) therefore makes (22) logarithmically divergent for every \(m>0\), although \(\langle\Delta C_m\rangle\) is finite. The separate one-mode calculation also finds that its norm-finite inverse-gap correction has infinite fast-excitation energy.

For the graph-regular packet

\[
\psi_2=N_2v^2e^{-bv^2/2},\qquad
N_2^2=\frac{8b^{5/2}}{3\sqrt\pi},
\]

the form is finite. Since \(|\psi_2'|^2\sim4N_2^2v^2\), the same positive-kernel theorem gives

\[
\mathcal Q_m[\psi_2]\sim
\frac{9275b^{5/2}}{2\pi^{3/2}}Z_9\,m^{-7}.
\tag{23}
\]

Its coefficient expectation instead scales as \(m^{-13}\), and its static energy satisfies

\[
-\langle U_m\rangle_{\psi_2}\sim
\frac{127702575b^{5/2}}{\pi^{3/2}}Z_{15}\,m^{-11}.
\tag{24}
\]

Derivatives alter the endpoint weight. Thus the \(m^{-2}\) relation (17) cannot be transferred to a quantum kinetic form without further work. The exact massive coupled differential operator, its full resolvent, operator ordering, and boundary domain must be controlled together. Equations (22)–(24) identify a concrete missing estimate instead of treating a coefficient average as a completed quantum-gravity argument.

## 8. Scientific interpretation

Adding the first genuine time-derivative term preserves a quantitative state-tail law, with an explicit positive kernel and rigorous asymptotic coefficient. Fixed-volume exponential decoupling and state-averaged algebraic decoupling coexist without contradiction.

The result also exposes why a full landmark solution cannot be inferred from that law. The state density is not selected; a coefficient average is weaker than a kinetic form; the old vacuum-bundle packet fails a fast-energy form condition; and the full massive coupled boundary problem is not classified. The finite coupled theorem and repaired initial family in the companion note solve narrower, precisely stated problems.

The next substantive step would be a renormalized continuum coupled construction with a specified boundary/state prescription and estimates on the relevant graph or energy forms. Another homogeneous-radius minimum would not supply that information.

## Sources and verification

Primary source metadata and sections read are in [SOURCES.json](SOURCES.json). Established inputs are attributed to D'Alessio–Polkovnikov for the gap-weighted response and Kaya–Kutluk for the canonical rescaling and time-dependent determinant. The static torus reference and round008 baseline are recorded there as well.

The finite coefficient, endpoint theorem, Gaussian inequalities, and quantum-form diagnostic are derived explicitly above. Historical novelty has not been certified. The verifier checks the moment identities symbolically, compares Bessel and proper-time representations, supplies analytic lattice tails, and evaluates the Gaussian integral independently.
