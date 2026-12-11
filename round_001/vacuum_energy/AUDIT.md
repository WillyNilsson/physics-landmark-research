# Independent mathematical and scope audit: PC-109 branch

**Date:** 11 December 2026. **Reviewer:** a separate ChatGPT research agent from the author of the vacuum-energy branch. This is an independent calculation and code review within the same AI session, not external expert peer review.

## Verdict

The finite massive winding kernel, its gravitating-source combination, the finite common-mass twist rigidity argument, and the fixed-\(M_5\) Einstein-frame scaling pass the audit under their stated assumptions. The two-threshold example really has a **positive strict local minimum** in the specified conditional one-modulus potential. An independent interval calculation strengthens the original floating-point root check to a numerical interval existence certificate.

This does not solve PC-109. The positive gravitational coefficient and the effective field content are assumed; a stable dynamical completion compatible with the projectable-lapse constraints has not been supplied; the cancellation of local counterterms, additional winding terms, and threshold corrections has not been demonstrated in that completion. The reported minimum is local and metastable in the one-dimensional potential, with a runaway direction towards zero energy at infinite radius. Its physical decay rate and other field directions are untested. Novelty is not established by this audit.

Reviewed files: `verify_vacuum_leads.py`, `results.json`, and `PC109_Exploration.md`. I also checked equations (6.6)–(6.18) in the locally extracted text of the primary source [arXiv:2608.12460](https://arxiv.org/abs/2608.12460). I did not perform a second full literature search. No author-owned research file was edited by the reviewer.

## 1. Massive kernel and normalization

For circumference \(L\), Poisson resummation of the real bosonic determinant gives the nonzero-winding contribution

\[
U_C=-\frac{L}{32\pi^{5/2}}\sum_{n\geq1}\cos(n\theta)
\int_0^\infty ds\,s^{-7/2}
\exp\left[-m^2s-\frac{n^2L^2}{4s}\right].
\]

The integral at zero mass yields the coefficient \(-3/(4\pi^2L^4n^5)\). The half-integer Bessel function at finite mass adds
\(e^{-nx}[1+nx+(nx)^2/3]\), where \(x=mL\). Thus the normalization and the complete mass dependence in the report are correct:

\[
U_C=-\frac{3}{4\pi^2L^4}C(x,\theta),\qquad
C=\sum_{n\geq1}\frac{\cos(n\theta)}{n^5}
e^{-nx}\left(1+nx+\frac{n^2x^2}{3}\right).
\]

The direct derivative is

\[
C_x=-\frac{x}{3}\operatorname{Re}
\left[\operatorname{Li}_3(z)+x\operatorname{Li}_2(z)\right],
\quad z=e^{-x+i\theta}.
\]

The source in the cited paper is proportional to \(U/L-U'\). Therefore the report's normalized combination \(U-LU'\) has kernel

\[
S=5C-xC_x
=\sum_{n\geq1}\frac{\cos(n\theta)}{n^5}e^{-nx}
\left(5+5nx+2n^2x^2+\frac{n^3x^3}{3}\right).
\]

This agrees with the symbolic checker. A positive value of the stripped kernel \(S\) has a **negative** bosonic physical prefactor; the report retains that sign correctly. Multiplication by \(L\) alone does not derive a dynamical potential or identify the lapse theory with an ordinary radion theory.

Two physical qualifications were raised in review and are present in the report:

- An isolated real scalar allows only the real one-component twists. A general phase twist needs a suitable multiplet, for example a complex scalar with two real degrees of freedom. The kernel can be stated per real determinant component after that multiplicity is accounted for.
- Removing the zero-winding term isolates a finite calculation. It does not by itself solve the local cosmological-counterterm problem. Compatibility of the proposed cancellation with the same radion completion must be shown rather than imposed as a subtraction convention.

## 2. Threshold and twist statements

The massless-root obstruction is valid. From \(C(0,\theta)=0\),
\(|\cos\theta|\leq\zeta(5)-1<0.037\). Isolating the first two cosine terms gives

\[
\operatorname{Re}\operatorname{Li}_3(e^{i\theta})
\leq0.037+\frac{0.037^2}{4}+1.203-1.25
=-\frac{38631}{4000000}<0.
\]

The finite-sum plus integral-tail rational bounds used for the two zeta inequalities are legitimate. The small-mass coefficients \(-\operatorname{Re}\operatorname{Li}_3/6\) for \(C\) and \(-\operatorname{Re}\operatorname{Li}_3/2\) for \(S\) follow by expansion. This result rules out simultaneous cancellation of these two terms at a massless zero of a single twist kernel; it is not a no-go theorem for arbitrary field spectra.

The all-mass rigidity proof also passes. For finitely many fixed twists with signed real weights and **one common variable mass**, set \(c_n=\sum_jw_j\cos(n\theta_j)\). Analyticity on \(x>0\) extends an identity on an open interval to the whole positive axis. If \(n_0\) is the first nonzero cosine moment, multiplication by \(e^{n_0x}/x^3\) gives the nonzero large-\(x\) limit \(c_{n_0}/(3n_0^2)\), a contradiction. All cosine moments therefore vanish. A finite even atomic measure with these vanishing moments must vanish: its rational generating function has distinct simple poles, whose residues force each combined atomic weight to be zero. The finiteness assumption prevents replacing that measure by a nonzero uniform measure.

The result is confined to the stated fixed-twist, common-mass, common-speed free determinant. Unequal correlated mass trajectories, infinite spectra, interactions, and alternative backgrounds are not covered. The report states these limitations.

The equally spaced twist identity

\[
\sum_{j=0}^{N-1}C(x,2\pi j/N)=N^{-4}C(Nx,0)
\]

is an exact root-of-unity projection. It is finite suppression and spectral unfolding, not exact cancellation at finite \(N\). The report does not misidentify it as a new physical cancellation mechanism.

## 3. Fixed-\(M_5\) radion scaling

In ordinary five-dimensional Einstein gravity reduced on a circle, the Jordan-frame coefficient of \(R_4\) is proportional to \(M_5^3L\). Fixing the reference Planck coefficient \(M_5^3L_{\rm ref}\) requires

\[
g^E_{\mu\nu}=\frac{L}{L_{\rm ref}}g^J_{\mu\nu},\qquad
V_E=\left(\frac{L_{\rm ref}}{L}\right)^2U_J.
\]

Consequently \(A/L^7\) becomes \(AL_{\rm ref}^2/L^9\), and a Casimir term \(BC(mL)/L^4\) becomes \(BL_{\rm ref}^2C(mL)/L^6\). With \(x=mL\) the correct reduced normalization is

\[
\frac{V_E}{BL_{\rm ref}^2m^6}
=\frac{a}{x^9}+\frac{2C(rx)-C(x)}{x^6},
\qquad a=\frac{Am^3}{B}.
\]

The latest script and report contain the required \(L_{\rm ref}^2\) factor. Holding \(M_4^2=M_5^3L\) artificially fixed while varying \(L\) would give incorrect powers; that error is absent in the audited version.

A positive \(v''(x)\) at a stationary point preserves its sign under a regular monotone canonical radion redefinition with positive kinetic term. It does not establish that the projectable-lapse theory actually supplies such a radion or has no additional unstable modes. The conditional scope in the report is necessary.

For the one-threshold potential, differentiating gives

\[
a=H(x)=\frac{x^3}{9}(6C-xC'),\qquad
H'(x)=\frac{x^2}{9}(18C+2xC'-x^2C''),
\]

and the stationary energy is \(-(3C+xC')/(9x^6)\). These formulas agree with the implementation. The stated endpoint values and branch behavior are numerical diagnostics. A global statement that these are the only stationary branches requires an additional uniqueness argument; no such global proof was supplied. The small-\(a\) small-\(x\) stable branch is indeed negative by the leading \(C(x)\to\zeta(5)\) asymptotics.

## 4. Independent interval verification of the two-threshold minimum

The independent script is `audit_two_threshold.py`; its successful output is `audit_interval_results.json`. It does not import the author's checker, use polylogarithms, or differentiate numerically. It evaluates analytic first-winding formulas in `mpmath.iv` at 60 decimal digits and adds a rigorous analytic enclosure of every omitted winding. `mpmath` version 1.3.0 was used.

The audited parameters are the **exact finite decimal inputs**

\[
a=10^{-40},\quad
r=1.00649800458406713214808965898563177187581488.
\]

For \(P(u)=e^{-u}(1+u+u^2/3)\),

\[
P'(u)=-e^{-u}(u+u^2)/3,\qquad
P''(u)=e^{-u}(u^2-u-1)/3.
\]

Since \(C^{(k)}(y)=\sum_{n\geq1}P^{(k)}(ny)/n^{5-k}\), bounding reciprocal powers for \(n\geq2\) and summing the geometric series yields

\[
\begin{aligned}
|R_0(y)|&\leq\frac{(1+y+y^2/3)e^{-2y}}{8(1-e^{-y})},\\
|R_1(y)|&\leq\frac{(y+y^2)e^{-2y}}{12(1-e^{-y})},\\
|R_2(y)|&\leq\frac{(y^2+y+1)e^{-2y}}{6(1-e^{-y})}.
\end{aligned}
\]

On \(109\leq y\leq111\), interval evaluation bounds these tails above by \(1.112\times10^{-92}\), \(2.184\times10^{-92}\), and \(4.368\times10^{-92}\). Both \(x\) and \(rx\) lie in this range for the whole candidate bracket. The verifier uses the deliberately wider enclosure \([-10^{-80},10^{-80}]\) for each tail, so no omitted winding is numerically discarded without an error bound.

The following are outward-widened readable summaries of the full intervals saved in the JSON file:

| Quantity | Certified enclosure or sign |
| --- | --- |
| \(v'(109.69660)\) | between \(-3.071\times10^{-64}\) and \(-3.070\times10^{-64}\) |
| \(v'(109.69662)\) | between \(3.536\times10^{-64}\) and \(3.537\times10^{-64}\) |
| \(v(x)\) for every \(x\in[109.69660,109.69662]\) | between \(6.249\times10^{-60}\) and \(6.471\times10^{-60}\) |
| \(v''(x)\) throughout the same bracket | between \(3.291\times10^{-59}\) and \(3.316\times10^{-59}\) |

Continuity and the derivative sign change prove a stationary point exists in that bracket. Strictly positive curvature throughout makes it unique within the bracket and a strict local minimum. The energy enclosure proves that its energy is positive. These conclusions are conditional on the specified analytic potential and on the correct implementation of the interval arithmetic; this is a **numerical interval certificate**, not a formal proof-assistant certificate or a complete gravitational solution.

A separate 90-digit calculation using eight explicitly summed windings and analytic derivatives reproduces

\[
\begin{aligned}
x_{\min}&=109.6966092950723560453960483159916717241\ldots,\\
v(x_{\min})&=6.36012434948224313224561570459\ldots\times10^{-60},\\
v''(x_{\min})&=3.30355845209330198555074612719\ldots\times10^{-59}.
\end{aligned}
\]

This point estimate is independent corroboration, not the basis for the interval sign conclusions. It agrees with the author's reported precision after accounting for the rounding of the displayed parameter \(r\).

The minimum is **not global**. For \(r>1\), the winding terms are exponentially suppressed at large \(x\), whereas \(a/x^9>0\); hence \(v(x)\to0^+\). Explicitly, the independent direct sum gives \(v(x_{\min}+100)\simeq1.27549\times10^{-61}\), below the positive local minimum. There is therefore an outward barrier and a runaway direction in this assumed potential. The existence of a finite neighborhood of positive local minima follows from the strict inequalities, but it does not establish protection against changing the effective action.

## 5. Spectral filter and claim discipline

The spectral-filter Jensen inequality and variance identity are correct for a normalized positive measure. They require neither numerical experiments nor a discretized linear program for their proof. The discrete optimization is a useful check of sharpness because the saturating single-mass point was included explicitly in its grid.

This scalar Euclidean response result is not a no-go theorem for general gravitational degravitation, tensor amplitudes, or finite-age cosmology. The report accurately narrows the claim. Likewise, the finite twist results and the numerical potential construction should be presented as reproducible diagnostics and a conditional lead. This review found no basis for claiming a full landmark solution or priority over the existing Casimir and radius-stabilization literature.

## Reproduction

Run from this directory:

```bash
python audit_two_threshold.py
```

All assertions must pass, and the script writes `audit_interval_results.json`. The original checker is separate and remains the source of the other exploration results. The interval audit should accompany any description that upgrades the positive-minimum example from a high-precision numerical observation to a numerically certified local existence statement.
