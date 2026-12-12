# Finite thresholds in volume time: an exact response and state-dependent decoupling

The construction in [VOLUME_TIME_HILBERT.md](VOLUME_TIME_HILBERT.md) makes a constant vacuum density B a scalar Hamiltonian term. This note calculates what that statement does and does not imply for a genuine free-field threshold. A periodic massive scalar on a cubic three-torus supplies a nonconstant Casimir density U(v). It produces a nonzero geometric response in the declared homogeneous quantum model. Its expectation in the specified Dirichlet packet decays algebraically with the mass, although the fixed-geometry potential decays exponentially.

These results test exact threshold independence and quantify decoupling within a defined approximation. A small nonzero finite response is compatible with approximate radiative stability. Nothing here proves that real heavy thresholds spoil observed small curvature. No full PC-109 solution or historical-priority claim is made.

## 1. An explicit finite threshold

For one real scalar of mass m>0 on static Minkowski time times a cubic three-torus of side a=v^(1/3), with periodic spatial boundary conditions, subtract the infinite-volume determinant. Poisson resummation gives the finite energy density

\[
 U_m(v)=-\frac1{32\pi^2}\sum_{n\in\mathbb Z^3\setminus\{0\}}
 \int_0^\infty ds\,s^{-3}
 e^{-m^2s-a^2|n|^2/(4s)}
 =-\frac{m^2}{4\pi^2a^2}
 \sum_{n\ne0}\frac{K_2(ma|n|)}{|n|^2}.
 \tag{1}
\]

The local infinite-volume contribution is absorbed into B. It is not discarded from some other equation. Finite three-torus Casimir determinants and their gravitational potentials are established calculations; Fornal and Wise give the massive periodic determinant and a general-torus representation [1]. Equation (1) is the directly derived cubic Poisson form used here.

The static determinant (1) is exact for the free scalar. When used in the volume Hamiltonian,

\[
 H_{B,m}=\alpha\frac{d^2}{dv^2}+B+U_m(v),\qquad
 \alpha=\frac3{4M^2},
 \tag{2}
\]

it defines the **zero-derivative adiabatic truncation**. A time-dependent determinant also generates derivative terms and matter-geometry correlations. Those have not been computed. Isotropy is imposed; no shape or inhomogeneous mode is integrated in (2). The reduced Hamiltonian change is the density U, not total Casimir energy vU, because dT=Nv dt.

Since \(K_\nu(x)>0\) for x>0,

\[
 U_m(v)<0,\qquad
 U_m'(v)=\frac{m^2}{12\pi^2 a^5}
 \sum_{n\ne0}\frac{4K_2(z_n)+z_nK_1(z_n)}{|n|^2}>0,
 \quad z_n=ma|n|.
 \tag{3}
\]

The Bessel derivative identity gives (3) directly. These strict signs hold for every positive v and m, rather than only at sampled radii.

### Self-adjointness survives on the declared Dirichlet form domain

Using \(x^2K_2(x)\leq2\),

\[
 0<-U_m(v)\leq\frac1{2\pi^2}v^{-4/3}\sum_{n\ne0}|n|^{-4}
 \leq\frac{13}{6}v^{-4/3}.
 \tag{4}
\]

For the last inequality, group the lattice by \(\max_i|n_i|=j\). A shell contains \(24j^2+2\leq26j^2\) points and \(|n|\geq j\), so the sum is at most \(26\zeta(2)\).

The singularity is infinitesimally form bounded relative to the Dirichlet Laplacian: on v<epsilon, \(v^{-4/3}\leq\epsilon^{2/3}v^{-2}\), and the half-line Hardy inequality bounds the latter by four times the kinetic form; on v>=epsilon the potential is bounded. Consequently

\[
 \mathcal K_m=\alpha K_D-U_m\geq0
 \tag{5}
\]

has a closed positive form and a self-adjoint Friedrichs operator. Define \(H_{B,m}=-\mathcal K_m+B\). Its unitary group exists, and a shift of B remains exactly a global phase. The potential alters the operator domain in the usual form-sum sense; the B shift itself leaves the domain unchanged. A free Neumann or Robin state with nonzero value at v=0 generally has divergent \(\langle-U_m\rangle\) and cannot be transferred into this form domain without a separate boundary prescription.

## 2. A fixed-state observable response

If two self-adjoint Hamiltonians give identical Heisenberg evolution for **every** bounded observable and state, for all times, their unitary groups differ by a scalar phase. The group property and strong continuity make that phase \(e^{-icT}\); their generators differ by c times the identity on the common domain. Thus a nonconstant multiplication operator U(v) cannot enjoy universal exact threshold independence. This assertion is about all states and observables, not about a restricted algebra or a special eigenstate.

There is a direct local test using an ordinary bounded geometric observable F(v). For a smooth common initial state with support away from v=0, differentiation in volume time gives

\[
 \boxed{\left.\Delta\frac{d^2\langle F\rangle}{dT^2}\right|_{T=0}
 =2\alpha\langle F'(v)U_m'(v)\rangle.}
 \tag{6}
\]

To prove it, \([U,F]=0\) and

\[
 [H_0,F]=\alpha(F''+2F'\partial_v),\qquad
 -[U,[H_0,F]]=2\alpha U'F'.
\]

The initial state is held fixed, as are the domain and observable. Compact support in the open half-line removes boundary-domain terms. Taking \(F=v/(1+v)\), its derivative is positive. Equation (3) then gives a strictly positive difference for every nonzero such state. A constant B gives zero in (6).

In dimensionless mathematical units, m=3, alpha=3/4, and the normalized initial packet proportional to \(((v-1.2)(2.4-v))^5\) on (1.2,2.4) give

\[
 \left.\Delta\frac{d^2\langle v/(1+v)\rangle}{dT^2}\right|_0
 \simeq0.00756579117549.
 \tag{7}
\]

The packet is sufficiently smooth for the differential calculation; it is zero outside that interval. A separate finite-interval unitary matrix illustration gives trace distance about 0.003906 after T=.35, whereas a scalar shift by B=17 changes the state only by its predicted phase to about 8e-14 in that implementation. The finite interval, grid and double-precision errors are explicitly reported; the continuum theorem is (6), not a claim that the finite matrix is exact gravity.

## 3. Quantum volume fluctuations change the decoupling rate

At each fixed a>0, the Bessel functions in (1) decay exponentially as m grows. It is not valid to assume a uniform lower bound on a when averaging over a quantum geometry state that reaches v=0.

For the normalized Dirichlet packet from the companion note,

\[
 |\psi_b(v)|^2=\frac{4b^{3/2}}{\sqrt\pi}v^2e^{-bv^2},\qquad b>0,
 \tag{8}
\]

the expectation of the **static adiabatic potential** has an exact rescaled representation. Set y=m v^(1/3), and \(C_b^{(0)}=4b^{3/2}/\sqrt\pi\). Then

\[
 -\langle U_m\rangle
 =\frac{3C_b^{(0)}}{4\pi^2 m^5}
 \sum_{n\ne0}\frac1{|n|^2}
 \int_0^\infty dy\,y^6e^{-b y^6/m^6}K_2(|n|y).
 \tag{9}
\]

Every term is positive. The exact Bessel moments are

\[
 \int_0^\infty y^6K_2(ry)dy=\frac{315\pi}{2r^7},\qquad
 \int_0^\infty y^{12}K_2(ry)dy=\frac{127702575\pi}{2r^{13}}.
 \tag{10}
\]

Write \(Z_s=\sum_{n\ne0}|n|^{-s}\). Tonelli's theorem, followed by dominated convergence, gives

\[
 \boxed{-\langle U_m\rangle\sim\frac{C_b}{m^5},\qquad
 C_b=\frac{945b^{3/2}}{2\pi^{3/2}}Z_9.}
 \tag{11}
\]

The domination is explicit: the y^6 moment sum is finite because Z_9 converges. Using \(1-x\leq e^{-x}\leq1\) yields a global two-sided bound for every m>0,

\[
 \boxed{\frac{C_b}{m^5}-\frac{D_b}{m^{11}}
 \leq-\langle U_m\rangle\leq\frac{C_b}{m^5},\qquad
 D_b=\frac{945b^{3/2}}{2\pi^{3/2}}\,405405b\,Z_{15}.}
 \tag{12}
\]

The lower bound may be negative at small m, where positivity provides the stronger lower bound zero. Equation (12) proves both decoupling and its algebraic leading coefficient. It is not an estimate obtained by fitting powers to data.

For b=.7, a cubic lattice sum through max|n_i|=20 plus an analytic positive tail gives approximately

\[
 329.42978097<C_b<329.42978434.
\]

Independent direct integration of (9) gives the following finite-cube values; the missing-lattice upper correction to the scaled quantity is below 3.365e-6:

| m | \(m^5[-\langle U_m\rangle]\), finite cube | Analytic lower bound for full scaled value | Analytic upper bound |
| ---: | ---: | ---: | ---: |
| 20 | 328.15416846 | 328.09247279 | 329.42978434 |
| 40 | 329.40890382 | 329.40888553 | 329.42978434 |
| 80 | 329.42945449 | 329.42945448 | 329.42978434 |

Decimal quadrature and these decimal displays are not directed-rounding interval certificates. The analytic tail formulas and inequalities supply the exact enclosure; the executable also reports floating quadrature error estimates and wide-margin checks. The values illustrate dimensionless mathematical parameters, not a cosmological fit or an unbounded trans-Planckian prediction. The limit m→infinity is a statement inside the declared effective minisuperspace. It does not justify omitting derivative corrections or matter-geometry entanglement in a fundamental theory.

The origin of the power is specific: volumes of order m^-3 still have probability weight of order m^-9 under (8), while the finite-size density there is of order m^4. Their product is m^-5.

### General state-tail theorem

Let p(v) be any fixed normalized nonnegative volume probability density with

\[
 p(v)\sim c v^s\quad(v\downarrow0),\qquad c>0,\quad s>\frac13.
\]

Then its expectation of (1) is finite and

\[
 \boxed{-\langle U_m\rangle\sim
 \frac{3c\,2^{3s-1}}{4\pi^2}
 \Gamma\!\left(\frac{3s+3}{2}\right)
 \Gamma\!\left(\frac{3s-1}{2}\right)
 Z_{3s+3}\ m^{1-3s}.}
 \tag{13}
\]

This statement needs a density near zero and an unchanged state as m varies. It applies to the volume marginal of a mixed normal state as well. It is an expectation theorem for the potential, not a criterion for that state to lie in the Hamiltonian's kinetic form domain.

**Proof.** Split the expectation at any fixed small epsilon>0. Monotonicity bounds the v>=epsilon part by -U_m(epsilon), which is exponentially small, including after multiplication by any fixed power of m. On 0<v<epsilon, the endpoint hypothesis bounds p(v) by a constant times v^s. With y=m v^(1/3), divide by m^(1-3s). The integrand converges pointwise to

\[
 \frac{3c}{4\pi^2}y^{3s}\sum_{n\ne0}\frac{K_2(|n|y)}{|n|^2}.
\]

The same expression with a larger constant dominates it. The integral is finite: the exact Bessel moment is

\[
 \int_0^\infty y^{3s}K_2(ry)dy
 =2^{3s-1}r^{-(3s+1)}
 \Gamma\!\left(\frac{3s+3}{2}\right)
 \Gamma\!\left(\frac{3s-1}{2}\right),
\]

valid for s>1/3. The subsequent lattice sum Z_(3s+3) converges. Tonelli and dominated convergence prove (13). If the same nonzero power-law endpoint hypothesis holds with s<=1/3, the expectation instead diverges at v=0: even one fixed nonzero lattice term has a positive multiple of v^-4/3 as its small-volume asymptotic. Thus the endpoint threshold has a direct integrability meaning.

The Gaussian Dirichlet packet has s=2 and c=4b^(3/2)/sqrt(pi), reproducing (11). A free Neumann packet with nonzero boundary value has s=0 and fails the finite-potential-energy condition; it cannot be used unchanged in the matter-corrected form domain. A regular Dirichlet packet with a nonzero first boundary derivative naturally has s=2. Other allowed boundary tails can give other powers, while the kinetic form condition remains an additional requirement.

### An actual lower-volume cutoff restores exponential decoupling

If a normalized geometry state is supported on v>=v_min>0, monotonicity gives

\[
 0\leq-\langle U_m\rangle\leq-U_m(v_{\min}).
\]

Let \(a_{\min}=v_{\min}^{1/3}\), z=m a_min. The elementary integral bound

\[
 K_\nu(x)\leq e^{-x}\sqrt{\frac\pi{2x}}e^{\nu^2/(2x)}
 \tag{14}
\]

and the same cubic-shell count give

\[
 -U_m(v_{\min})\leq
 \frac{26m^2}{4\pi^2a_{\min}^2}
 e^{2/z}\sqrt{\frac\pi{2z}}\frac{e^{-z}}{1-e^{-z}}.
 \tag{15}
\]

Thus the loss of uniform exponential suppression in (11) comes from the chosen small-volume state tail. It is not a failure of fixed-background heavy-field decoupling. A macroscopic topology scale or a sharply truncated state is additional state information. Equation (11) still tends to zero and by itself supplies no objection to approximate small-curvature stability.

## 4. Numerical truncation and independent checks

For a cube max|n_i|<=R, omitted shells start at J=R+1. The proof of (14) is immediate from

\[
 K_\nu(x)=\int_0^\infty e^{-x\cosh t}\cosh(\nu t)dt,
 \qquad \cosh t\geq1+t^2/2,
\]

followed by a Gaussian integral. It gives the explicit density tail

\[
 |\Delta U|\leq\frac{m^2}{4\pi^2a^2}\,
 26e^{2/(zJ)}\sqrt{\frac\pi{2z}}\,
 \frac{J^{-1/2}e^{-zJ}}{1-e^{-z}}.
 \tag{16}
\]

The derivative tail follows from (3), the analogous nu=1 bound, and \(\sqrt{J+k}\leq\sqrt J+k/(2\sqrt J)\). The implementation includes that expression. At m=3,v=1,R=14 the density truncation bound is about 3.49e-20 and the derivative bound about 5.54e-19. These bound lattice truncation only; ordinary double-precision evaluation has its own rounding error.

For (11)–(12), the positive Epstein tails have particularly simple bounds:

\[
 Z_9-Z_9^{(R)}\leq\frac{26}{6R^6},\qquad
 Z_{15}-Z_{15}^{(R)}\leq\frac{26}{12R^{12}}.
 \tag{17}
\]

[verify_casimir_threshold.py](verify_casimir_threshold.py) compares a Bessel sum against a proper-time integral evaluated using the product of three one-dimensional Gaussian sums. It checks the signs, derivative formula, lattice-tail bounds, finite unitary phase identity and convergence of the discrete double commutator to (6). The proper-time comparison uses the same finite cube; it does not disguise a finite lattice as the complete sum. Integration of log s from -12 to 5 leaves exponentially negligible tails for that test's m=3,a=1.25; the lattice error is separately bounded. [verify_quantum_decoupling.py](verify_quantum_decoupling.py) independently integrates the scaled expectation, verifies the exact moments and encloses the positive lattice coefficients.

## Research consequence

The volume-time construction supplies a consistent reduced Hilbert space and exact cancellation of an additive scalar Hamiltonian term. It neither dynamically selects a normalizable small-curvature state nor removes all finite massive-field effects. The new state-averaged estimate shows how to ask a sharper next question: what physical boundary-state mechanism controls support near small volumes, and do the full derivative corrections preserve the inferred suppression? No answer to that question, or to the complete cosmological-constant landmark, is presumed here.

[1] B. Fornal and M. B. Wise, [*Standard model with compactified spatial dimensions*](https://arxiv.org/abs/1106.0890), equations (11)–(14) and appendix. Their general torus determinant is established context; the actual Poisson form, response identity and Gaussian-state bounds are derived explicitly above.
