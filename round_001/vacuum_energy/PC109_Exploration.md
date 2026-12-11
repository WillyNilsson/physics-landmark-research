# PC-109: vacuum energy, finite thresholds, and compactification spectra

**Date:** 11 December 2026. **Status:** exploratory results and a conditional positive candidate. **Full Physics Commons solution:** not obtained. **Novelty:** not established. **Formal proof assistant:** none used for this branch. The numerical checker supplied here is our research code, not an official Physics Commons verifier.

Willy Nilsson directed the research. ChatGPT performed the derivations, literature checks, and computations. This note does not claim that a physically complete model or an accepted result has been produced.

## 1. Target and evidence boundary

PC-109 asks for a physical mechanism that explains the small gravitating vacuum-energy sum and preserves that smallness under quantum corrections and heavy-particle thresholds. It is an expert-reviewed landmark in the catalogue downloaded on this date. A subtraction convention, a cancellation at one parameter value, or a positive minimum of an assumed effective potential does not meet that target.

The investigation took three concrete directions: a positive spectral gravitational filter; spectral control of finite compactification energies; and a conditional stabilized potential combining a suppressed gravitational contribution with two massive winding contributions. The second and third directions were motivated by a newer primary paper that is absent from the catalogue's source list.

The April proposal by Khoury, Muntz, and Padilla uses a projectable extra-dimensional lapse and global constraints to remove matter vacuum-energy shifts in a specified semiclassical construction. Their August follow-up includes bulk dynamics. It identifies a condition on the quadratic gravitational spectrum and shows that finite winding contributions remain; the full quantum constraint/gravity sector is left open. This matters because cancelling an extensive local vacuum term does not automatically cancel every finite contribution to the effective potential. See [R4–R5].

## 2. Positive spectral filters: an exact limitation

Consider only the scalar response class

\[
F(x)=\int_{(0,\infty)}\frac{x}{x+t}\,d\mu(t),\qquad
\mu\geq0,\quad \mu((0,\infty))=1,\quad x>0.
\]

Here \(x\) is a positive Euclidean momentum squared and \(t\) a mass squared. This is a useful mathematical part of a positive spectral propagator; it is not the complete tensor amplitude or a nonlinear cosmological solution. The physical degravitation idea and important consistency obstructions already exist in [R2–R3].

### Proposition 1: the sharp two-scale bound

For \(b>a>0\), set \(r=b/a\). Then

\[
F(b)\leq \frac{rF(a)}{1+(r-1)F(a)}.
\]

If \(F(a)\leq\epsilon\) and \(F(b)\geq1-\delta\), where \(0<\epsilon,\delta<1\), necessarily

\[
\frac ba\geq
\frac{(1-\epsilon)(1-\delta)}{\epsilon\delta}.
\]

**Proof.** Put \(U=a/(a+t)\). The response at \(b\) is the expectation of
\(\phi(U)=rU/[1+(r-1)U]\). Since
\(\phi''(u)=-2r(r-1)/[1+(r-1)u]^3<0\), Jensen's inequality gives the first result. Solving that inequality for \(r\) gives the second. A single spectral mass saturates the bound, so the bound is sharp.

The differential identity behind this result is

\[
xF'(x)=F(x)[1-F(x)]-
\operatorname{Var}_{\mu}\!\left(\frac{x}{x+t}\right).
\]

The nonnegative variance shows why adding positive spectral components broadens the transition. A deliberately sharp combination of poles requires leaving this positive-mixture class.

**Checks.** Ten thousand random positive mixtures showed no violation, with the largest numerical residual in the variance identity \(3.58\times10^{-16}\). An independent linear program over 5,001 candidate masses obtained \(F(100)=0.5025125628140703\) under \(F(1)\leq0.01\); this equals the analytic bound.

These are mathematical checks. In particular, substituting a cosmological Hubble scale for \(x^{1/2}\) is not justified by this calculation. A constant source has exactly zero momentum; its finite-age cosmological response, tensor structure, and nonlinear completion require additional analysis. No general degravitation no-go theorem is claimed here.

## 3. Finite winding energy and threshold sensitivity

Work temporarily on flat four-dimensional spacetime times a circle of **circumference** \(L\), with common propagation speed one. A field with twist \(\theta\) has momenta

\[
k_n=\frac{2\pi n+\theta}{L}.
\]

For one real bosonic physical degree of freedom, subtract the zero-winding part of its one-loop determinant. Starting from the proper-time representation,

\[
U=-\frac12\int_0^\infty\frac{ds}{s}
\frac1{(4\pi s)^2}\sum_{n\in\mathbb Z}
e^{-s[m^2+(2\pi n+\theta)^2/L^2]},
\]

Poisson resummation gives a zero-winding local term and finite nonzero windings. The latter evaluate to

\[
U_C(m,L,\theta)=-\frac{3}{4\pi^2L^4}C(mL,\theta),
\]

\[
C(x,\theta)=\sum_{n\geq1}\frac{\cos(n\theta)}{n^5}
e^{-nx}\left(1+nx+\frac{n^2x^2}{3}\right).
\]

Equivalently, with \(z=e^{-x+i\theta}\),

\[
C=\operatorname{Re}\left[\operatorname{Li}_5(z)
+x\operatorname{Li}_4(z)+\frac{x^2}{3}\operatorname{Li}_3(z)\right].
\]

Fermionic physical degrees of freedom have the opposite determinant sign. Multiplicity and gauge constraints must be handled before combining spectra. An arbitrary twist for a charged complex scalar represents two real degrees of freedom, not one independently twisted real scalar; our normalization is per real component of the determinant.

The lapse mechanism's source in [R5, equation (6.17)] is proportional to \(U/L-U'\). Multiplying by \(L\), the associated four-dimensional energy combination is

\[
U-LU'=-\frac{3}{4\pi^2L^4}S(x,\theta),\qquad
S=5C-xC_x.
\]

This multiplication is only a convenient normalization; it does not supply a missing dynamical action. For each winding, the kernel of \(S\) is

\[
\frac{\cos(n\theta)}{n^5}e^{-nx}
\left(5+5nx+2n^2x^2+\frac{n^3x^3}{3}\right).
\]

### Proposition 2: one twist cannot cancel both the massless energy and its leading mass correction

Near \(x=0\), for a nontrivial twist,

\[
C(x,\theta)=\operatorname{Re}\operatorname{Li}_5(e^{i\theta})
-\frac{x^2}{6}\operatorname{Re}\operatorname{Li}_3(e^{i\theta})+O(x^4).
\]

If the first term vanishes, then

\[
\operatorname{Re}\operatorname{Li}_3(e^{i\theta})
<-\frac{38631}{4000000}<0.
\]

**Proof.** A zero of the fifth-order sum implies
\(|\cos\theta|\leq\zeta(5)-1<0.037\). Isolating the first two terms of the third-order sum gives

\[
\operatorname{Re}\operatorname{Li}_3(e^{i\theta})
\leq 0.037+\frac{0.037^2}{4}+1.203-1.25
=-\frac{38631}{4000000}.
\]

The needed bounds \(\zeta(3)<1.203\) and \(\zeta(5)<1.037\) are certified by rational finite sums plus the integral-test tail. The reproduction script checks these inequalities using exact fractions.

**Numerical example.** The massless zero is at
\(\theta=1.540127104929490346\ldots\), or
\(\alpha=\theta/(2\pi)=0.245118841739338552\ldots\). At that twist,

\[
S(x,\theta)=0.0422201556925157305\ldots\,x^2+O(x^4).
\]

At \(mL=0.1\), the source kernel is approximately \(0.0004208259572\), despite its massless value being zero. The potential kernel and the gravitational-source kernel are both included in the output, so cancellation of one is not silently substituted for the other.

### Proposition 3: finite twist spectra cancelling throughout a mass interval must match

Let \(w_j\) be finitely many real signed degeneracies and \(\theta_j\) fixed twists. All fields in this statement have a **common variable mass** and a common speed. If

\[
\sum_jw_j S(x,\theta_j)=0
\]

for every \(x\) in any nonempty open subinterval of \((0,\infty)\), then

\[
\sum_jw_j\cos(n\theta_j)=0\quad\text{for every }n\geq1.
\]

Consequently, the signed weights cancel separately in each twist class modulo \(\theta\leftrightarrow-\theta\).

**Proof.** The winding sum is analytic for \(x>0\); vanishing on an interval extends to all \(x>0\). If some cosine moment is nonzero, let \(n_0\) be the smallest such index. Multiply the sum by \(e^{n_0x}/x^3\) and take \(x\to\infty\). All later windings disappear, leaving the nonzero limit \(c_{n_0}/(3n_0^2)\), a contradiction. To obtain the last statement, combine equal atoms in the finite even twist measure. Its generating function is a finite sum of terms \(a_j\zeta_j z/(1-\zeta_jz)\), with distinct \(\zeta_j\) on the unit circle. A vanishing rational function has zero residue at each distinct pole, so each combined weight is zero.

This does not prove that supersymmetry is required. It does not cover infinite string spectra, correlated unequal mass functions, different propagation speeds, nonflat backgrounds, or interactions. It says that a finite twist trick cannot provide exact cancellation throughout an arbitrary common-mass interval unless its free winding spectrum already cancels degree by degree in the stated sense.

### Proposition 4: uniformly spaced twists reproduce a larger circle

For \(N\) equally spaced twists,

\[
\sum_{j=0}^{N-1} C\left(x,\frac{2\pi j}{N}\right)
=N^{-4}C(Nx,0).
\]

This follows from \(\sum_je^{2\pi ijn/N}=N\) when \(N\mid n\), and zero otherwise. The momentum spectra also satisfy the direct identity

\[
\bigcup_{j=0}^{N-1}\left\{\frac{2\pi(n+j/N)}L:n\in\mathbb Z\right\}
=\left\{\frac{2\pi k}{NL}:k\in\mathbb Z\right\}.
\]

Thus this free-determinant suppression has the same spectrum as an unfolded circle of circumference \(NL\). Interactions and gravitational couplings still need their own comparison; this is not an equivalence theorem for two complete gravitational theories.

The checks used \(N=2,3,7,16\) and \(x=0,0.1,1\), agreeing to at least 60 decimal places. A separate mass-splitting check shows that a formerly matched periodic boson/fermion pair with a splitting \(mL=0.1\) leaves about \(0.00115599\) of one uncancelled massless source. This is a sensitivity test, not a cosmological measurement.

## 4. A positive lead: suppressed bulk energy with two massive thresholds

Rejecting the finite-twist shortcut does not rule out a protected low-energy spectrum. One possible direction is a massless bulk spectrum with equal bosonic and fermionic physical degeneracy. For illustration, a five-dimensional graviton has five physical polarizations, an Abelian vector has three, and two Dirac fermions contribute eight fermionic degrees of freedom. This balances the free periodic one-loop determinant. It neither proves a symmetry protecting the masses nor includes all modes of the projectable-lapse construction.

If gravity were the only relevant interaction and the other sectors were controlled, dimensional analysis permits a leading residual of the form

\[
U_{\rm J}(L)\sim\frac{c_g}{M_5^3L^7}
=\frac{c_g}{M_4^2L^6},\qquad M_4^2=M_5^3L.
\]

The coefficient \(c_g\), including its sign, **has not been calculated here**. Counting degrees of freedom does not determine it. Similar one-loop versus higher-loop strategies and spectral conditions have prior art [R6–R8].

Setting \(c_g=1\) and matching \(10^{-47}\,\mathrm{GeV}^4\) would give \(1/L\simeq19.75\) MeV. This is solely a dimensional illustration using an assumed coefficient and a freely chosen length. It is not a predicted scale, a fit, or a physical solution.

### 4.1 The single power cannot stabilize a radius

In a **standard dynamical-radion completion** at fixed \(M_5\), the Einstein-frame potential is
\(V_E=(L_{\rm ref}/L)^2U_J\). A lone \(L^{-7}\) term therefore gives \(V_E\propto L^{-9}\), which has no finite stationary radius. The actual projectable-lapse constraint may not provide this standard radion. Applying its constraint and an ordinary radion potential together without deriving both from one action would be unjustified.

### 4.2 One massive winding term does not repair it in controlled EFT

Assume a positive gravitational term and add one negative bosonic winding term,

\[
U_J=\frac{A}{L^7}-\frac{B}{L^4}C(mL,0),\quad A,B>0.
\]

With \(x=mL\) and \(a=Am^3/B\),

\[
\frac{V_E}{BL_{\rm ref}^2m^6}=\frac a{x^9}-\frac{C(x,0)}{x^6}.
\]

Stationarity requires
\(a=x^3(6C-xC')/9\). A zero-energy stationary point occurs numerically at \(x=4.4611858828\ldots\), with \(a=12.4156909874\ldots\). Positive minima appear only on a narrow unsuppressed-amplitude branch, ending near \(a=12.7398\). The small-\(a\) stable branch is negative. Because a controlled gravitational coefficient scales parametrically as \((m/M_5)^3\), this one-threshold attempt does not provide the desired positive stabilized vacuum.

### 4.3 Two massive winding terms survive the potential test

A second threshold changes the conclusion. Consider the conditional potential

\[
U_J(L)=\frac A{L^7}+\frac B{L^4}
\left[2C(rmL,0)-C(mL,0)\right],\qquad A,B>0.
\]

The lighter tower has a bosonic sign, the slightly heavier tower a fermionic sign and twice its effective degeneracy. For example, a massive five-dimensional vector contributes four physical bosonic degrees and two Dirac fermions eight fermionic degrees. This is an example of determinant weights, not a constructed complete matter sector.

The reduced Einstein-frame potential is

\[
v(x)=\frac{V_E}{BL_{\rm ref}^2m^6}
=\frac a{x^9}+\frac{2C(rx,0)-C(x,0)}{x^6}.
\]

At the explicitly chosen \(a=10^{-40}\), the following point passes the positive-minimum test:

| Quantity | Value |
| --- | ---: |
| Mass ratio \(r\) | 1.006498004584067132… |
| \(x=mL\) | 109.696609295072356… |
| \(v(x)\) | \(6.36012434948224\times10^{-60}\) |
| \(v''(x)\) | \(3.30355845209330\times10^{-59}\) |
| Fraction of the positive power contribution remaining | 0.1462865646… |

The zero-energy stationary endpoint is at \(r\simeq1.006508004584\). A numerically located saddle endpoint is at \(r\simeq1.006405822769\). Explicit perturbations of the displayed mass ratio by \(\pm10^{-6}\) retain positive local minima. Strict positivity of the energy and second derivative guarantees a nonzero open neighborhood around the displayed point by continuity. The endpoint numbers are numerical branch diagnostics, not a proof of global uniqueness.

This is the constructive result of the branch: an exponentially small pair of calculable winding terms can stabilize a positive assumed power contribution in a standard one-modulus EFT potential, even when that contribution's coefficient is very small. A single threshold did not do so in controlled EFT. The construction has a finite parameter neighborhood and does not rely on an exact zero-energy cancellation.

### 4.4 Why this remains far short of PC-109

The required potential has not been derived from a complete, stable realization of the projectable-lapse mechanism. Its positive two-loop coefficient is an assumption. Its field content omits possible khoron, constraint, and mixed quantum contributions. Its masses and common propagation laws need a protective symmetry and a threshold-matching analysis. Local bulk cosmological counterterms and any allowed boundary tensions have been assumed absent from the residual potential through the proposed cancellation mechanism; this cancellation must be demonstrated in the same dynamical completion and cannot be imposed by a subtraction choice. A standard radion is being used as a conditional extension and may not coexist with the lapse constraint in the assumed form. No cosmological history, stability outside the one-modulus potential, observational likelihood, or ultraviolet completion has been calculated.

The next decisive calculation is therefore a quantum effective action for a specified stable completion, including the complete gravity/constraint spectrum, rather than a more precise fit of this potential. If it produces the wrong sign, an additional unsuppressed winding term, or a different modulus constraint, the positive candidate above fails. The root problem remains open in this investigation.

## 5. Novelty audit and discarded rediscoveries

The degravitation mechanism is established prior art. Our positive-mixture inequality is an elementary, independently derived diagnostic within that class; a limited search did not establish its novelty. The April lapse proposal is existing work. An initially noticed real-flux condition, \(Q^2=-2\kappa^2V\) for a pure vacuum, is explicitly acknowledged in the August follow-up. It is not a new criticism.

Massive Casimir potentials, twist sums, and radius stabilization are established subjects. The exact finite-mass diagnostic and finite-twist rigidity proof may be useful for auditing a proposed spectrum, but no claim of first publication is made. Nonsupersymmetric one-loop degree balance and higher-loop suppression also have prior art. Combining those ideas with the August lapse mechanism and the two-threshold potential is a proposed research direction whose physical consistency and novelty remain unsettled.

No public solution issue was prepared because a full result was not obtained and the novelty of a useful partial result has not been established.

## 6. Reproduction and sources

Run `python verify_vacuum_leads.py` in this directory. The script writes `results.json`; `check_output.txt` is a captured successful run. Dependencies and versions are recorded in the results. The exact rational certificate and symbolic identities are stronger than the floating-point diagnostics. High-precision root calculations are not interval-certified existence proofs, although the displayed potential minimum is numerically well separated from zero and the analytical construction specifies precisely what must be checked.

The following primary works were actually opened. Full source PDFs used for research should not be included automatically in a public submission package; links are sufficient.

- **[R1]** Steven Weinberg, *The cosmological constant problem*, Rev. Mod. Phys. 61, 1 (1989), DOI [10.1103/RevModPhys.61.1](https://doi.org/10.1103/RevModPhys.61.1). Original paper opened; the scanned adjustment argument on printed page 10 was visually read from a public copy. Its assumptions do not by themselves exclude all nonlocal or global mechanisms.
- **[R2]** Dvali, Hofmann, Khoury, *Degravitation of the Cosmological Constant and Graviton Width*, [hep-th/0703027](https://arxiv.org/abs/hep-th/0703027). Full PDF obtained and relevant spectral/response sections reviewed.
- **[R3]** Niedermann and Padilla, *Gravitational Mechanisms to Self-Tune the Cosmological Constant: Obstructions and Ways Forward*, [1706.04778](https://arxiv.org/abs/1706.04778). Abstract and full PDF obtained; this is prior art for general spectral obstructions.
- **[R4]** Khoury, Muntz, Padilla, *A Lapse in the Cosmological Constant Problem*, [2604.08659](https://arxiv.org/abs/2604.08659). Full HTML read, especially equations (14)–(22).
- **[R5]** Khoury, Muntz, Padilla, *A Lapse in the Cosmological Constant Problem with Bulk Dynamics*, [2608.12460](https://arxiv.org/abs/2608.12460), submitted 12 August 2026. The PDF at [arxiv.org/pdf/2608.12460](https://arxiv.org/pdf/2608.12460) was fetched successfully even though the web-reader open operation failed. Sections VI–VII and the real-flux condition in Section III were read directly from the extracted full text.
- **[R6]** D'Amico et al., *An Etude on Global Vacuum Energy Sequester*, [1705.08950](https://arxiv.org/abs/1705.08950). Abstract and full PDF obtained; global-variable cancellation must survive the loop expansion rather than only a classical elimination.
- **[R7]** Ponton and Poppitz, *Casimir Energy and Radius Stabilization in Five and Six Dimensional Orbifolds*, [hep-ph/0105021](https://arxiv.org/abs/hep-ph/0105021). Primary abstract read; used to identify prior art, not as an unverified detailed theorem.
- **[R8]** Abel and Stewart, *Exponential suppression of the cosmological constant in nonsupersymmetric string vacua at two loops and beyond*, Phys. Rev. D 96, 106013 (2017), [publisher article](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.96.106013), [1701.06629](https://arxiv.org/abs/1701.06629). Publisher abstract and accessible publisher PDF excerpt read; evidence of prior spectral/higher-loop approaches, not a claim that its string conditions apply to our EFT.

The logarithmic comparison to normalized actions was also checked against the primary abstract and introduction of *Dark energy and inflation with a volume normalized action*, [Phys. Rev. D 98, 024047](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.98.024047). No claim from that article is needed to validate the calculations above.
