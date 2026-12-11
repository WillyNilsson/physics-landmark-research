# A conditional obstruction to the minimal leading radiative branch

**PC-109, round 003 — 11 December 2026. A theorem about a specified reduced functional, not a theorem excluding a complete quantum theory.**

Two further tests close a natural continuation of `QUANTUM_SPECTRUM.md`. First, uplifting the original real-flux AdS branch with its leading physical bosonic winding terms cannot produce a parametrically small shift of the global einbein. Second, if the leading fixed-metric winding function is nevertheless solved nonlinearly in that einbein, every nonnegative-curvature stationary point of that particular function has a negative local radius Hessian in the domain below.

The second statement allows arbitrarily large shifts; it is not inferred from the failure of first-order perturbation theory. Its proof differentiates the Einstein-frame potential with the einbein fixed and supplies an exact positive-polynomial certificate. A numerical stationary point with real flux and positive curvature checks the calculation independently and is unstable in the radius direction.

Neither statement supplies the missing complete off-shell gravity determinant. Additional species, different quantum operators, curvature terms or higher-loop effects are outside the theorem.

## 1. First-order uplift requires a finite auxiliary shift

On the classical minimal branch, let

\[
b=c_y^2-1=-\frac{K L^2q_0^2}{Z},\qquad
e=\frac{C}{ZL^3},\qquad C=\frac{3\zeta(5)}{4\pi^2}.
\]

The real-flux condition is \(b(1-q_0^{-2})\geq3\), so \(q_0>1\) and \(b>3\). The leading physical-sector winding value is \(-C[5+(1+b)^2]/L^4\), where the five ordinary-speed polarizations come from gravity and the remaining tower is the coupled scalar.

After the required off-shell einbein derivative, the first-order curvature and auxiliary shift are

\[
R_0+R_1=\frac{4\kappa_5^2 Z}{L^2}
\left[-1+e(b^2+6b+30)\right],
\]

\[
\frac{\delta q}{q_0}=-2e(b^2-1).
\tag{1}
\]

A positive first-order uplift therefore requires

\[
\left|\frac{\delta q}{q_0}\right|
>\frac{2(b^2-1)}{b^2+6b+30}>
\boxed{\frac{16}{57}\simeq0.28070}.
\tag{2}
\]

The second strict inequality follows from \(b>3\) and

\[
\frac{d}{db}\frac{2(b^2-1)}{b^2+6b+30}
=\frac{4(3b^2+31b+3)}{(b^2+6b+30)^2}>0.
\]

Thus this uplift cannot be made a parametrically small deformation of the classical auxiliary solution. A shift of this size does **not** by itself rule out a controlled Coleman–Weinberg branch, or prove that a perturbative expansion is numerically unusable. It requires solving the shifted stationary equations instead of extrapolating (1) outside its intended expansion.

## 2. A definite finite-shift functional to test

Consider precisely

\[
U(L,\eta)=\rho_f L+V\eta
-\frac K{2L}(\eta-L)^2+\frac Z{2L}+W(L,\eta),
\tag{3}
\]

\[
W=-\frac C{L^4}\left[5+\left(\frac NT\right)^2\right],\quad
N=Z-K\eta^2,\quad
T=N+\eta L(K+V).
\tag{4}
\]

The stationary equations are obtained from

\[
S_{\rm red}=\int\sqrt{-g}\left[\frac{L R_4}{2\kappa_5^2}-U\right],
\qquad
U_E=(L_{\rm ref}/L)^2U.
\]

Assume \(K<0\), \(Z>0\), \(L>0\), \(\eta>0\), \(q_0=1+V/K>0\), and \(T>0\). The last inequality is the positive scalar time-kinetic condition. Define

\[
n=\frac NZ>1,\qquad \tau=\frac TZ>0,\qquad
x=\frac n\tau,\qquad e=\frac C{ZL^3}>0.
\tag{5}
\]

Since

\[
n-\tau=-\frac{K\eta Lq_0}{Z}>0,
\]

we have \(x>1\). No upper bound on the auxiliary displacement is imposed. The real-flux condition \(\rho_f\geq0\) is not needed for the theorem; imposing it only restricts the allowed stationary points further.

The use of (4) away from the classical branch is an explicit hypothesis. Its scalar principal coefficients are known off shell, but a full off-shell gravitational effective action, curvature dependence, derivative corrections and all constraint measures have not been computed. The result below is a stringent test of this leading ansatz, not a derivation of the complete quantum functional.

## 3. Exact stationary equations and the radius Hessian

Differentiate (3)–(4) before inserting any global equation. The einbein equation \(U_\eta=0\) reduces to

\[
\boxed{1-\tau=
\frac{2e n(n-2)(n-\tau)}{\tau^3}}
=\frac{2e x(x-1)(x\tau-2)}{\tau}.
\tag{6}
\]

Eliminating the flux with the metric and radius equations, and then using (6), gives

\[
r\equiv\frac{R_4L^2}{4\kappa_5^2Z}
=-1+eS(x,\tau),
\qquad
S=25+5x^2-\frac{4x(x-1)}\tau.
\tag{7}
\]

For the local radius fluctuation, \(\eta\) must be held fixed. The positive Einstein–Hilbert kinetic normalization is

\[
\phi=\sqrt{\frac32}M_4\log(L/L_{\rm ref}),\qquad M_4^2=L/\kappa_5^2.
\]

At a radius stationary point, \(U_L=2U/L\). Consequently,

\[
U_E''\big|_{L=L_{\rm ref}}=U_{LL}-2U/L^2,
\]

\[
m_\phi^2=\frac{2\kappa_5^2L}{3}U_E''.
\]

Direct fixed-einbein differentiation yields

\[
U_{LL}=\frac Z{L^3}\left[n-eP(x)\right],
\]

\[
P(x)=100+42x^2-28x^3+6x^4
=100+6x^2(x-7/3)^2+\frac{28}{3}x^2>0.
\tag{8}
\]

Using the metric equation \(U/L=R_4/(4\kappa_5^2)\) and the einbein equation gives

\[
\boxed{m_\phi^2=\frac{2\kappa_5^2 Z}{3L^2}
\left[n-eP(x)-2r\right].}
\tag{9}
\]

The use of all stationary equations matters. If only the radius equation is imposed and \(r\) in (9) is replaced by the expression (7), the missing Hessian term is twice the dimensionless einbein residual,

\[
2\left[\tau-1+\frac{2e x(x-1)(x\tau-2)}\tau\right].
\]

The checker verifies this residual directly from \(U_E\), rather than presupposing (9).

## 4. Polynomial proof of the conditional instability

**Statement.** Every stationary point of (3)–(4) satisfying the domain in Section 2 and \(R_4\geq0\) has \(m_\phi^2<0\).

For \(r\geq0\), equation (7) implies \(S>0\) and \(e=(r+1)/S\). Since \(P>0\),

\[
n-eP-2r\leq n-P/S.
\]

It therefore suffices to show \(nS-P<0\) at every allowed nonnegative-curvature stationary point.

Let

\[
A=25+5x^2,\quad B=4x(x-1),\quad
H=25-4x+11x^2-2x^3.
\]

When \(n\ne2\), eliminate \(e\) using (6). Equation (7) becomes

\[
r=\frac{\tau(H-A\tau)}{2x(x-1)(x\tau-2)}.
\tag{10}
\]

There are three exhaustive cases.

### Case 1: \(n>2\)

Equation (6) implies \(\tau<1\), and therefore \(x>2\). The denominator in (10) is positive. Nonnegative curvature requires \(\tau\leq H/A\). As \(nS=xA\tau-xB\),

\[
nS-P\leq xH-xB-P=-Q(x),
\]

\[
Q(x)=8x^4-35x^3+42x^2-25x+100.
\]

Set \(y=x-2\geq0\). An exact positive-polynomial certificate is

\[
\boxed{Q(y+2)=8y^4+29y^3
+24(y-7/16)^2+\frac{1965}{32}>0.}
\tag{11}
\]

Thus \(nS-P<0\).

### Case 2: \(1<n<2\)

Equation (6) implies \(\tau>1\), hence \(1<x<2\) and \(\tau<2/x\). Therefore

\[
nS-P=xA\tau-xB-P
<2A-xB-P
\]

\[
\boxed{2A-xB-P
=-2\left[25+x^2\{3(x-2)^2+2\}\right]<0.}
\tag{12}
\]

### Case 3: \(n=2\)

Equation (6) forces \(\tau=1\) and \(x=2\). Directly, \(nS-P=-66<0\).

All three cases give a strictly negative bracket in (9), proving the statement. Because the radius kinetic term is positive in the stipulated reduced action, the negative Hessian is a radius instability of that action. The theorem does not rely on treating the global einbein as a local propagating scalar.

## 5. Independent stationary-point check

Take \(L=L_{\rm ref}=1\), retain \(C>0\) symbolically, and choose

\[
\eta=\sqrt{5/2},\quad q_0=\frac65\sqrt{5/2},\quad
Z=16C,\quad K=-8C,\quad V=K(q_0-1),\quad\rho_f=38C.
\tag{13}
\]

The original potential (3) then satisfies exactly

\[
U_\eta=0,\quad U_E'=0,\quad U_E=22C,
\quad T=12C>0,\quad N=36C>0,
\]

\[
U_E''=-216C<0.
\tag{14}
\]

Here \(n=9/4\), \(\tau=3/4\), \(x=3\), \(e=1/16\), \(r=11/8\), and \(\rho_f/Z=19/8>0\). It is a real-flux, positive-curvature stationary point of the leading ansatz, but its radius is unstable. With \(\kappa_5^2=10^{-6}\) and the stated \(C\),

\[
R_4=6.934141335\ldots\times10^{-6},\qquad
m_\phi^2=-1.134677673\ldots\times10^{-5}.
\]

This example checks the algebra and sign convention. It is not presented as a controlled solution of the underlying quantum theory. A finite grid on both finite-shift branches also reproduces the sign, but the grid is not used as the proof.

## 6. Scientific interpretation and remaining scope

The small-shift inequality alone leaves large-displacement radiative vacua open. The polynomial argument goes further only because it analyzes a **particular** finite function at all allowed auxiliary displacements. In that function, positive curvature and local radius stability are incompatible for \(q_0>0\). Merely minimizing that leading function more accurately will therefore not produce the missing stable uplift.

The calculation does not establish a general impossibility result. It does not cover added bosonic or fermionic species, massive threshold functions, an actual full off-shell gravitational determinant, curvature-dependent kinetic terms, higher-loop effects, or branches with \(q_0\leq0\). It also supplies no all-loop vacuum-shift Ward identity or global selection mechanism. The full scalar–gravity spectrum in `QUANTUM_SPECTRUM.md` is exact on its classical AdS background; using it on a radiatively shifted non-AdS solution still requires the appropriate quantum functional. No honest complete radiative branch can be extracted from the present inputs without those missing calculations.

The separate global-response identities were independently checked. Their general reduced-action curvature relation includes an independent \(R_4W_{R_4}/(2L)\) term. A derivative taken only along the on-shell AdS curve loses this term. The fixed-flux monomial theorem assumes a curvature-independent \(W=A(V)L^{-p}\) with no independent einbein dependence; the actual off-shell scalar determinant cannot be inserted into that class by first eliminating \(\eta\). Those qualifications remain necessary even after the conditional instability proof.

## Reproduction and evidence

Run `python verify_leading_branch.py`. It writes `leading_branch_results.json`; the successful output is captured in `leading_branch_output.txt`. Twenty symbolic and numerical checks include the fixed-einbein derivatives of the original potential, the residual before imposing the einbein equation, both positive-polynomial identities, the exact stationary point and a small branch grid. This is a symbolic algebra audit, not a proof-assistant certificate or an official Physics Commons verifier.

The standard spectral inputs and primary-source overlap audit are documented in `QUANTUM_SPECTRUM.md` and `SOURCES.json`. This additional theorem is presented as an internally checked conditional result, with no assertion of novelty or priority.
