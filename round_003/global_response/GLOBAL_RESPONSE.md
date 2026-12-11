# PC-109: global variation, threshold response, and the choice of fixed data

**Round 003, 11 December 2026. These are reduced-action theorems and explicitly bounded quantum diagnostics. PC-109 remains unresolved.**

Willy Nilsson directed this investigation. ChatGPT (GPT-6 Astra Pro) derived the results, wrote the checker, and performed internal cross-review. The calculations are not a formal proof-assistant certificate or external expert review.

The coupled-spectrum calculation in [the adjacent note](../vacuum_quantum/QUANTUM_SPECTRUM.md) gives much more information about the modified action than the original assumed vacuum potential did. It also makes the next question precise: what happens when the finite quantum functional and the global variables are varied together? A determinant evaluated only on a classical solution cannot answer every part of that question. This note derives the required variational identity, identifies a restricted criterion for insensitivity to a vacuum-energy shift, and separates two choices of fixed global data.

## 1. Assumptions and exact background equations

Consider constant product backgrounds and the reduced action

\[
S_{\rm red}=\int d^4x\sqrt{-g}\left[
\frac{L}{2\kappa_5^2}R-\rho_f L
-L\mathcal F(q,V)-W(L,\eta,R;V)\right],
\qquad q=\eta/L.
\tag{1}
\]

Here \(L>0\) is the proper circle circumference, \(\eta\) is the homogeneous einbein variable, \(V\) is the vacuum-energy parameter, and \(\rho_f\) denotes the flux density with the sign convention used in round 002. \(\mathcal F\) is an arbitrary differentiable non-derivative potential of \(q,V\). The function \(W\) denotes additional reduced terms, including a specified finite quantum functional. Partial derivatives below hold its other independent arguments fixed. Any explicit dependence on \(V\) is allowed.

The assumptions of (1) matter. The reduction must correctly implement the global constraints and boundary data. The background metric is Einstein, with constant scalar curvature. No unlisted metric-dependent boundary functional, curvature invariant, global measure or nonlocal response is being absorbed into a radius-only ansatz. Those terms need their own variations in a more complete model. A local mode calculation on normalizable Euclidean AdS fluctuations does not by itself define the global integration contour.

The auxiliary and radius equations are

\[
\mathcal F_q+W_\eta=0,
\tag{2}
\]

\[
\frac{R}{2\kappa_5^2}
=\rho_f+\mathcal F-q\mathcal F_q+W_L.
\tag{3}
\]

For a constant-curvature metric, the trace of the metric equation for a density \(f(R)\) is \(R f_R-2f=0\). Applied to (1), this gives

\[
\frac{R}{4\kappa_5^2}
=\rho_f+\mathcal F+\frac WL-\frac{R}{2L}W_R.
\tag{4}
\]

Combining (2)–(4) yields two exact identities for this reduced system:

\[
\boxed{\frac{R}{4\kappa_5^2}
=W_L+qW_\eta-\frac WL+\frac{R}{2L}W_R,}
\tag{5}
\]

\[
\boxed{\rho_f=-\mathcal F+W_L+qW_\eta
-\frac{2W}{L}+\frac RLW_R.}
\tag{6}
\]

These are equations for jointly determined variables; they are not prescriptions to hold every quantity on the right fixed independently.

**Homogeneous-potential statement.** Every term of the form \(L\mathcal F(\eta/L,V)\) disappears from the explicit curvature identity after using the auxiliary equation. This remains true for an arbitrary differentiable correction to that potential. It does not mean that these terms cease to influence physics: they select \(q\), constrain the flux through (6), and can change the coefficients and spectrum entering \(W\). The distinction is directly relevant to radiative protection.

For example, the canonical winding term is \(W_Z=Z/(2L)\). Equations (5)–(6) then give

\[
R_0=-\frac{4\kappa_5^2 Z}{L^2},\qquad
\rho_f=-\mathcal F(q_0,V)-\frac{3Z}{2L^2},
\tag{7}
\]

in agreement with the exact classical spectrum calculation. This term creates the negative-curvature background; it does not disappear in the cancellation of \(L\mathcal F\).

## 2. Why an on-shell determinant is insufficient for quantum backreaction

The physical Gaussian determinants in the adjacent note were calculated after using the classical field equations. In particular,

\[
\eta_0(L,V)=Lq_0(V),\qquad R_0(L)=-4\kappa_5^2Z/L^2.
\]

If the unknown off-shell loop functional is \(W_1(L,\eta,R;V)\), its value on that family is

\[
w_{\rm on}(L,V)=W_1(L,Lq_0(V),R_0(L);V).
\]

At fixed \(V\), the chain rule gives

\[
\partial_L w_{\rm on}
=W_{1,L}+q_0W_{1,\eta}
-\frac{2R_0}{L}W_{1,R}.
\tag{8}
\]

The explicit one-loop source in (5), evaluated on that family, is instead

\[
W_{1,L}+q_0W_{1,\eta}-W_1/L
+\frac{R_0}{2L}W_{1,R}
=\partial_L w_{\rm on}-w_{\rm on}/L
+\frac{5R_0}{2L}W_{1,R}.
\tag{9}
\]

Thus knowing \(w_{\rm on}\) alone does not determine the source. It also does not determine the independent auxiliary correction, which uses \(W_{1,\eta}\). A global choice of fixed flux may additionally move the selected radius. These are specific missing quantities, not a lack of numerical precision in the on-shell determinant.

An off-shell addition proportional to \(R-R_0(L)\) provides a simple illustration. It vanishes identically on the classical curve while changing the derivatives that appear in (9). Such additions are not arbitrary physical freedoms once a microscopic action and a gauge prescription have been fixed; they show why restricting a calculation to the curve loses information.

## 3. A restricted vacuum-shift criterion

The softened local potential is

\[
\mathcal F(q,V)=Vq-\frac K2(q-1)^2,\qquad K<0.
\tag{10}
\]

At zeroth loop order,

\[
q_0=1+V/K,\qquad
f_0(V)\equiv\mathcal F(q_0,V)=V+V^2/(2K).
\tag{11}
\]

Take a flat leading-loop calculation with no independent curvature dependence and define

\[
w(L,V)=W_1(L,Lq_0(V);V).
\]

At a prescribed radius, with the flux allowed to follow the background through (6), the explicit first-order curvature contribution is

\[
R_1=4\kappa_5^2(\partial_L-1/L)w.
\tag{12}
\]

**Theorem.** On a product of connected intervals in \(L>0\) and \(V\), with the indicated derivatives continuous,

\[
\partial_V R_1=0
\quad\Longleftrightarrow\quad
w(L,V)=W_0(L)+L\,G(V).
\tag{13}
\]

**Proof.** Vanishing of \(\partial_V R_1\) is equivalent to

\[
\partial_L\left[\frac{\partial_V w}{L}\right]=0.
\]

Hence \(\partial_Vw=Lh(V)\). Integrating in \(V\) gives (13). Conversely, \((\partial_L-1/L)[LG(V)]=0\), so every function in (13) has the required insensitivity. \(\square\)

Equation (13) tests a stated leading response at fixed \(L\). It is not an all-loop criterion for arbitrary gravity, nor a statement about a physical ensemble in which \(\rho_f\) is fixed. Curvature-dependent terms require (9), and changes in the spectrum can violate (13) even when all local homogeneous vacuum terms satisfy the cancellation in Section 1.

One possible formal repair is to introduce an additional global variable \(\Lambda\) so that microscopic dependence occurs only through \(V-\Lambda\), with a simultaneous shift of both variables. That is a direction already developed in vacuum-energy sequestering. Writing such a compensator does not select its physical boundary data or prove that the quantum measure and all operators respect the symmetry. Existing sequestering papers explicitly distinguish matter-loop and graviton-loop protection, and other work analyzes the corresponding global path-integral variables.[1–3] No new full sequestering mechanism is claimed here.

## 4. The fixed-flux question is different

The same action gives a useful exact example of why specifying the fixed data matters. Suppose

\[
W=A(V)L^{-p},\qquad p\geq0,
\tag{14}
\]

with **no independent \(\eta\) or curvature dependence**. This assumption is essential. The actual scalar determinant in Section 5 is not a generic member of this class before variation.

Equation (2) still gives (11), and (5)–(6) give

\[
R=-4\kappa_5^2(p+1)A(V)L^{-p-1},
\]

\[
\rho_f+f_0(V)=-(p+2)A(V)L^{-p-1}.
\]

Eliminating the radius yields

\[
\boxed{R=4\kappa_5^2\frac{p+1}{p+2}
\left[\rho_f+V+\frac{V^2}{2K}\right].}
\tag{15}
\]

Where a differentiable branch of radius solutions exists, holding \(\rho_f\) fixed therefore gives

\[
\boxed{\left.\frac{dR}{dV}\right|_{\rho_f}
=4\kappa_5^2\frac{p+1}{p+2}q_0.}
\tag{16}
\]

There is no small coefficient \(A\) left in this sensitivity. An adjustment of the radius in this ensemble does not suppress the response. Conversely, fixing the radius and allowing the flux to vary is a different question. Equations (15)–(16) do not assume that every sequestering theory uses a fixed-flux ensemble, and they do not prove a general no-go theorem for mixed or nonlocal potentials. They are an exact diagnostic for (10), (14) and the explicitly stated choice of fixed data.

## 5. Off-shell fixed-metric scalar winding term

There is one useful quantum response that can be calculated before imposing the auxiliary equation. For the compact scalar of the modified action, the quadratic kinetic coefficients at constant \(L,\eta\) are

\[
T=Z-K\eta^2+\eta L(K+V),\qquad
N=Z-K\eta^2.
\tag{17}
\]

In the fixed-metric stable domain \(T,N>0\), the scalar normal speed is \(c^2=N/T\). Subtracting the uncompactified local contribution, the flat, massless periodic Gaussian determinant gives

\[
W_\pi=-\frac C{L^4}\left(\frac NT\right)^2,
\qquad C=\frac{3\zeta(5)}{4\pi^2}.
\tag{18}
\]

The normal-speed enhancement is established in anisotropic compactification literature; the independent coupled-spectrum note supplies the actual physical scalar pole and the limitation of the flat approximation.[4] Equation (18) is an exact fixed-metric Gaussian result. It is not the complete off-shell determinant of gravity, constraints and auxiliary fields.

Differentiate (18) in its independent arguments first. Then insert \(\eta=Lq_0\) and define

\[
a=-Kq_0^2/Z>0,\qquad b=aL^2=c_y^2-1.
\tag{19}
\]

On that path,

\[
w=-C(L^{-4}+2aL^{-2}+a^2),
\]

\[
\boxed{R_\pi^{(1)}=\frac{4\kappa_5^2 C}{L^5}
(b^2+6b+5),}
\tag{20}
\]

\[
\boxed{\partial_V R_\pi^{(1)}
=-\frac{16\kappa_5^2Cq_0}{ZL^3}(b+3),}
\tag{21}
\]

\[
\boxed{\frac{\delta q}{q_0}
=-\frac{2C}{ZL^3}(b^2-1).}
\tag{22}
\]

For (22), expand (2): \(-K\delta q+W_{1,\eta}=0\). This supplies the auxiliary displacement that would be missed by treating the speed in (18) as an externally fixed constant. Equations (20)–(22) are first-order sources on the classical branch; using them as small corrections requires an actual perturbative regime. A large value of (22) invalidates that expansion.

The corresponding correction to (6), at fixed background \(L\), is

\[
\delta\rho_f=\frac{2C}{L^5}(b+1)(b+3),
\quad
\frac{R_\pi^{(1)}/(4\kappa_5^2)}{\delta\rho_f}
=\frac{b+5}{2(b+3)}.
\tag{23}
\]

The last ratio lies between \(1/2\) and \(5/6\) for \(b\geq0\). It shows directly that the positive curvature source and the required shift in global flux are comparable in this diagnostic. It does not establish a physical fixed-flux response for the full loop functional.

## 6. The earlier tiny-positive benchmark is outside the required cutoff

The checker reads the recorded round-002 example, with \(K=-2\), \(V=-1\), \(\kappa_5^2=1\), \(q_0=1.5\),

\[
L\simeq109.696609295072356,\qquad
W_C\simeq7.65335774780714\times10^{-56}.
\]

Keeping the earlier assumed positive-curvature contribution requires \(0<Z<LW_C\). Even at the upper boundary, which minimizes \(c_y\), the derived scalar spectrum obeys

\[
\frac{c_y}{L M_5}>7.3212\times10^{26},
\qquad M_5^3=1/\kappa_5^2.
\tag{24}
\]

The characteristic winding momentum is \(c_y/L\). If the local effective-theory cutoff is at or below \(M_5\), no allowed \(Z\) under this bound places that momentum below the cutoff. The formal free-tower winding value and auxiliary displacement become enormous. The JSON labels them `valid_EFT_prediction: false` because they cannot be interpreted as physical predictions of this low-energy model.

This finding rejects that particular attempted completion of the old assumed positive minimum. It does not reject the existence of all controlled parameter regions. The adjacent spectrum note constructs a semiclassical AdS example with winding momenta and elementary interaction-expansion parameters well within a stated window. It does not construct an observed positive-curvature vacuum.

## 7. What would close the next physical gap

The remaining calculation is now concrete. It needs the complete off-shell background functional, including independent \(\eta\) and curvature derivatives, a defined global measure and boundary ensemble, and a regime in which the quantum and higher-derivative expansion is controlled. Those ingredients must then give a stable small positive solution and preserve it under heavy-matter threshold changes. Equations (5), (9), (13) and (16) identify distinct tests that a proposed repair must pass.

The available on-shell Gaussian spectrum supplies valuable input to that calculation. It cannot determine the missing derivatives by itself. Importing its finite value into an assumed radius potential would repeat the unresolved step rather than complete it.

## Verification

Run `python verify_global_response.py`. SymPy verifies the reduced variational identities, the monomial elimination, and the scalar-response formulas. The necessary-and-sufficient criterion (13) is proved above; the script checks its constructive direction. mpmath at 90 decimal digits evaluates the old benchmark against the prior round's recorded values. These numerical evaluations are not interval certificates.

An initial checker development run contained the wrong sign in an assertion expressing the difference of two equation residuals. The displayed flux formula was unchanged. The assertion was corrected to `(rho - flux) = (curvature - metric)` and the complete script passed. This is recorded as a code-audit correction, not hidden as a successful first run.

The claim is limited to the equations and domains stated here. No full cosmological-constant solution, novelty certification or external acceptance is claimed.

## Primary context

1. N. Kaloper and A. Padilla, *Sequestering the Standard Model Vacuum Energy*, [arXiv:1309.6562](https://arxiv.org/abs/1309.6562), and *Vacuum Energy Sequestering: The Framework and Its Cosmological Consequences*, [arXiv:1406.0711](https://arxiv.org/abs/1406.0711). Abstracts and specified global-constraint context inspected; not a fresh independent audit of their complete constructions.
2. N. Kaloper and A. Padilla, *Vacuum Energy Sequestering and Graviton Loops*, [arXiv:1606.04958](https://arxiv.org/abs/1606.04958). Primary abstract inspected for the distinction between matter-only and graviton-loop protection. None of our reduced equations is attributed to this source.
3. R. Bufalo, J. Klusoň and M. Oksanen, *Canonical formulation and path integral for local vacuum energy sequestering*, [arXiv:1606.01282](https://arxiv.org/abs/1606.01282). Primary abstract inspected for the treatment of global gravitational and cosmological variables.
4. S. M. Carroll and H. Tam, *Aether Compactification*, [arXiv:0802.0521](https://arxiv.org/abs/0802.0521); R. K. Obousy and G. Cleaver, *Radius Destabilization in Five Dimensional Orbifolds Due to an Enhanced Casimir Effect*, [arXiv:0805.0019](https://arxiv.org/abs/0805.0019). Full relevant sections were inspected by the spectrum workstream; see its source manifest and normalization discussion.
