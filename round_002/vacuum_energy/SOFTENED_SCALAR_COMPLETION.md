# Bounded continuation: scalar gravity constraints and a canonical compact scalar

**PC-109, round 002 — 11 December 2026. A classical consistency test, not a cosmological-constant solution.**

This note extends Section 6 of PC109_Action_Compatibility.md. It examines one definite continuation rather than scanning additional spectra. The first calculation resolves the metric mixing at quadratic order in the multiplier-potential deformation. The second adds an ordinary kinetic term to the compact scalar and tests its benefit and cost.

The result is constructive but limited: \(K<0\) gives the expected positive-mass radius mode in the complete zero-Kaluza–Klein metric equations; an independent canonical compact-scalar term removes the degenerate scalar principal part on the homogeneous background. That term also changes the finite winding energy and spectrum. It therefore cannot be appended while silently retaining the old tiny residual potential or its quantum assumptions.

## 1. Complete linear metric identities in the softened vacuum

Start from the Einstein–Hilbert point, the original global einbein and top-form sectors, and

\[
 S_\Xi=\int\sqrt{-\gamma}
       \left[\Xi(Q-1)-\frac{\Xi^2}{2K}\right],
 \qquad Q=\eta X,\qquad K\ne0.
\]

On the homogeneous flat vacuum,

\[
 \Xi=V,\qquad Q_0=1+\frac VK>0,\qquad
 \rho_f=-V-\frac{V^2}{2K}.
\]

Take normal coordinates with \(N_0=1\) and a constant einbein. Let \(s=h_{55}\), and use unitary gauge \(Y=y\). After the background vacuum and flux cancel, the quadratic non-Einstein term is

\[
 \mathcal L_{\rm soft}^{(2)}
 =\frac{KQ_0^2}{8}s^2.
\tag{S1}
\]

The linear source is purely normal:

\[
 G^{(1)}_{55}=\frac{\kappa_5^2KQ_0^2}{2}s,\qquad
 G^{(1)}_{\mu\nu}=0,\qquad G^{(1)}_{\mu5}=0.
\tag{S2}
\]

Here the last two expressions denote the full five-dimensional linear Einstein components, including their dependence on \(s\). They do not say that the intrinsic four-dimensional Einstein tensor vanishes separately.

For an arbitrary zero mode, \(\partial_y h_{ab}=0\), direct expansion gives

\[
\begin{split}
 G^{(1)}_{\mu\nu}
 &=G^{(1,4)}_{\mu\nu}
   +\frac12(\eta_{\mu\nu}\Box-\partial_\mu\partial_\nu)s,\\
 G^{(1)}_{55}&=-\frac12R_4^{(1)},\\
 G^{(1)}_{\mu5}&=-\frac12\partial^\nu F_{\nu\mu},
 \qquad F_{\mu\nu}=2\partial_{[\mu}h_{\nu]5}.
\end{split}
\tag{S3}
\]

The four-dimensional trace of the first equation yields

\[
 R_4^{(1)}=\frac32\Box s.
\]

Using the normal equation,

\[
 (\Box-m_s^2)s=0,\qquad
 m_s^2=-\frac23\kappa_5^2KQ_0^2.
\tag{S4}
\]

This agrees with the fixed-einbein radius Hessian calculation in the main note. The circle Einstein–Hilbert kinetic term has the usual positive sign. For \(K<0\), the local radius fluctuation is therefore a positive-mass scalar at this order. The zero-mode mixed metric component has its standard Maxwell quadratic operator.

In the local perturbation sector with the einbein held fixed, the full five-dimensional linear Bianchi identity applied to (S2) also gives

\[
 KQ_0^2\,\partial_y s=0.
\tag{S5}
\]

For \(KQ_0^2\ne0\), a nonzero Fourier mode of \(s\) is constrained to zero in unitary gauge. This is the same condition obtained by varying the khoron at this order. It prevents treating every \(h_{55}\) Fourier coefficient as an additional independent scalar. Spacetime-independent global variations of \(\eta(y)\) and the flux belong to a separate sector and are not included in this local assertion.

The script verifies these statements directly for an arbitrary symmetric five-by-five perturbation matrix in Fourier space, including every Einstein component and all five Bianchi identities. It does not merely substitute a conformal scalar ansatz.

### What remains degenerate

At this order the khoron zero mode has no quadratic operator. The Maxwell form of the zero-mode shift has an accidental gauge symmetry even after unitary gauge was used for the khoron. Counting only the propagating quadratic metric fields therefore does not determine the nonlinear degree-of-freedom count. Nonlinear vector–radius interactions and the global constraints must still be analyzed. The positive result (S4) is not a proof of a complete nonlinear theory.

The original projectable model's own quadratic tensor analysis is likewise distinct from its unresolved nonlinear constraint problem; see Khoury, Muntz and Padilla, Section IV and its footnote 11.[1]

## 2. A definite canonical repair

Add

\[
 S_Z=-\frac Z2\int\sqrt{-\gamma}\,
             \gamma^{ab}\partial_aY\partial_bY
     =-\frac Z2\int\sqrt{-\gamma}\,X^2,\qquad Z>0.
\tag{S6}
\]

Take \(Y\) to be a physical compact scalar with a fixed period and unit winding. This keeps spacetime diffeomorphism invariance and a constant shift symmetry of \(Y\), but breaks the arbitrary leaf-label reparameterization symmetry of the original khoron action. It is consequently a different physical theory, not a gauge choice within the original projectable theory. With dimensionless \(Y\), \(Z\) has mass dimension three.

The new term is independent of the leaf-space einbein and of \(\Xi\). The homogeneous einbein and multiplier equations are still

\[
 \Xi=V,\qquad Q_0=1+V/K.
\tag{S7}
\]

It does not undo the homogeneous cancellation of the extensive vacuum term. It does add a finite winding stress.

### 2.1 Local scalar principal part

Before metric mixing, the local scalar density in a vacuum is

\[
 F(X)=-V\eta X+\frac K2(\eta X-1)^2-\frac Z2X^2.
\tag{S8}
\]

For a circle of circumference \(L\) with unit coordinate period, \(X_0=1/L\) and \(\eta=LQ_0\). At the background,

\[
 F_X=-\frac ZL,\qquad F_{XX}=K\eta^2-Z.
\tag{S9}
\]

In an orthonormal normal coordinate \(z\), expanding \(Y=Y_0+\pi\) gives

\[
 \mathcal L_\pi^{(2)}
 =-\frac Z2\eta^{\mu\nu}\partial_\mu\pi\partial_\nu\pi
  -\frac{Z-K\eta^2}{2}(\partial_z\pi)^2.
\tag{S10}
\]

For \(Z>0,K<0\), the coefficient of \(\dot\pi^2\) is positive and the normal squared propagation speed is

\[
 c_y^2=1-\frac{K\eta^2}{Z}>0.
\tag{S11}
\]

The scalar principal part is now nondegenerate. In fact \(c_y>1\) relative to the five-dimensional metric on this branch. No claim about a Lorentz-invariant ultraviolet completion or global causal structure follows from local hyperbolicity.

Einstein gravity and this scalar contain no higher time derivatives. For the homogeneous background, the scalar's leading second-derivative operator is (S10); metric–scalar mixing occurs at lower derivative order in the local principal-symbol analysis. This is evidence for a healthy local scalar principal part, not an all-background or all-loop stability theorem.

### 2.2 The zero-mode vector eats the scalar

Use the ordinary Kaluza–Klein metric

\[
 ds_5^2=g^J_{\mu\nu}dx^\mu dx^\nu
       +L^2(dy+A_\mu dx^\mu)^2,\qquad
 Y=y+\pi(x).
\tag{S12}
\]

The invariant combination is \(B_\mu=A_\mu-\partial_\mu\pi\), with

\[
 X^2=L^{-2}+g_J^{\mu\nu}B_\mu B_\nu.
\tag{S13}
\]

For \(g^E_{\mu\nu}=(L/L_0)g^J_{\mu\nu}\), the new term is exactly

\[
 \mathcal L_{Z,E}
 =-\frac{ZL_0^2}{2L^3}
  -\frac{ZL_0}{2}g_E^{\mu\nu}B_\mu B_\nu.
\tag{S14}
\]

The second term is independent of the radius in this Einstein frame. The Einstein–Hilbert vector kinetic term is

\[
 \mathcal L_{A,E}=-\frac{L^3}{8\kappa_5^2}F_{\mu\nu}F^{\mu\nu}.
\tag{S15}
\]

At \(L=L_0\), canonical normalization yields

\[
 \boxed{m_A^2=\frac{2\kappa_5^2Z}{L_0^2}>0}.
\tag{S16}
\]

The zero-mode scalar is the longitudinal polarization of this massive graviphoton. It should not be counted again as an independent light scalar. The radius is a separate mode, with its mass determined by the complete potential.

## 3. Curvature cost and the positive-residual bound

The canonical scalar's classical winding contribution to the Jordan potential is

\[
 W_Z(L)=\frac{Z}{2L}.
\tag{S17}
\]

It is positive as an ordinary energy, but the global lapse/flux response is controlled by \(W'-W/L\). Therefore

\[
 \boxed{\Delta R_4=-\frac{4\kappa_5^2Z}{L^2}}.
\tag{S18}
\]

At the reference radius this is related to the positive vector mass by

\[
 \Delta R_4=-2m_A^2.
\tag{S19}
\]

The sign is not a contradiction: the global flux response changes together with the local winding stress. It would be a mistake to treat \(W_Z>0\) alone as evidence for a positive cosmological curvature in this theory.

Let \(W_C\) denote the old conditional Casimir-plus-two-loop function and evaluate at its old Einstein-frame stationary radius \(L_0W_C'=2W_C\). The softened background can still be placed at this radius by the corresponding flux relation. Its curvature is

\[
 R_4=\frac{4\kappa_5^2}{L_0}
                 \left(W_C-\frac Z{L_0}\right).
\tag{S20}
\]

For this specified radius to remain de Sitter,

\[
 Z<L_0W_C,\qquad
 m_A^2<6H_C^2,\qquad
 H_C^2\equiv\frac{\kappa_5^2W_C}{3L_0}.
\tag{S21}
\]

\(H_C\) is the curvature scale of the old residual at that radius, not automatically the final observed Hubble parameter. A near cancellation of \(W_C\) and \(Z/L_0\) could make the final curvature smaller; that cancellation would itself need an explanation.

Positive curvature is not the only background-domain condition. In addition
to \(Q_0=1+V/K>0\), the real-flux condition at this same radius is
\[
\rho_f=-V-\frac{V^2}{2K}-\frac{3Z}{2L_0^2}\geq0.
\tag{S21a}
\]
It follows from the main note's flux equation after adding \(W_Z\).
The curvature bound (S21) alone does not ensure this inequality.

This bound exhibits a tradeoff: a large ordinary scalar kinetic coefficient can overwhelm the assumed tiny residual. Choosing \(Z\) small restores positive curvature in this algebraic construction, but changes the spectrum, normalization and quantum problem. It is not a completed hierarchy mechanism.

## 4. A tempting interaction-scale estimate that fails

The zero-mode scalar is coupled to the radius. A large quartic interaction found by freezing the radius cannot by itself determine the physical longitudinal strong-coupling scale.

To see the cancellation explicitly, use the flat \(Z=0\) reference background, let

\[
 t=L/L_0=1+u,\qquad
 Q=\frac{Q_0}{t}\sqrt{1+L_0^2t^3 B^2}.
\]

After the constant vacuum and flux terms cancel, the Einstein-frame soft density is

\[
 \mathcal L_{{\rm soft},E}
 =\frac{KL_0}{2t}(Q-Q_0)^2.
\tag{S22}
\]

Count \(u\) and \(B^2\) as the same small order. The leading expression is

\[
 \mathcal L_{{\rm soft},E}
 =\frac{KL_0Q_0^2}{2}
       \left(-u+\frac{L_0^2}{2}B^2\right)^2+\cdots.
\tag{S23}
\]

Freezing \(u=0\) gives a term proportional to \(KQ_0^2L_0^5(B^2)^2\). But the leading local radius response is

\[
 u=\frac{L_0^2}{2}B^2,
\tag{S24}
\]

which cancels this entire leading contribution. This is the zero-derivative contact-plus-radius-exchange cancellation, also reproduced symbolically.

The radius kinetic term, finite momentum, nonzero \(Z\), curvature, vector interactions and any other potential terms determine what remains. No physical scattering cutoff is quoted here. In particular, the naive scale inferred only from the fixed-radius quartic term is not a valid obstruction to the canonical repair.

## 5. What this continuation establishes

This continuation gets farther than merely declaring the softened radius healthy:

- The full linear metric identities reproduce the positive radius mass for \(K<0\).
- The original scalar degeneracy is localized to an absent quadratic khoron operator, rather than misidentified as a negative radius kinetic term.
- A definite canonical compact-scalar term supplies a positive time kinetic and a positive-mass vector at the homogeneous quadratic level.
- The same term has a calculable negative curvature contribution, tied directly to that vector mass.
- A candidate interaction-scale objection was tested and found incomplete because radius exchange cancels the leading frozen-radius contact term.

It still does not solve PC-109. The canonical scalar changes the set of bulk propagating fields and their normal speed. Their winding determinants, mixing with the metric, and interactions must be included in any actual \(W(L)\). The old assumed residual cannot be copied unchanged into the completed quantum spectrum. The finite two-loop coefficient, general-matter threshold response, nonlinear constraints, physical scattering cutoff, global radius/flux data and observed small positive scale remain open.

The use of a compact scalar's winding stress and Casimir stabilization has close prior art. A recent example is Biswas, Juberi and Kamal, arXiv:2611.12765.[2] No priority claim is made for those ingredients, their combination here, or the calculations in this note.

## Reproduction

    python round_002/vacuum_energy/verify_softened_scalar.py

The script writes softened_scalar_results.json; the captured successful run is softened_scalar_output.txt. SymPy 1.14.0 verifies the polynomial and series identities. This is not a proof-assistant certificate or a complete theory verifier.

## Sources and relationship to the main note

1. J. Khoury, B. Muntz and A. Padilla, *A Lapse in the Cosmological Constant Problem with Bulk Dynamics*, arXiv:2608.12460v1, <https://arxiv.org/abs/2608.12460>, full PDF <https://arxiv.org/pdf/2608.12460>. The source action and limitations were read in full in the relevant sections. The nonlinear multiplier deformation and canonical-scalar addition analyzed here are modifications, not results claimed by that paper.
2. F. Biswas, Y. Juberi and A. R. Kamal, *Quality time in extra dimensions: axion quality and radion cosmology*, arXiv:2611.12765, <https://arxiv.org/abs/2611.12765>. Abstract-level prior-art context only; not used as a certificate of this model's stability or vacuum-energy protection.

