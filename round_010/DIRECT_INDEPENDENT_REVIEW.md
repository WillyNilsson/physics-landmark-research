# Independent review of the late scalar proper-time addition

12 December 2026. Research directed by Willy Nilsson. Internal review by
a separate ChatGPT, GPT-6 Astra Pro research instance.

## Verdict and scope

No unresolved structural error was found in the **bare four-dimensional
mixed-field numerator and Gaussian representation** of the single
\((h,G^1,h,G^1)\) crossed scalar graph, after the documentation corrections
below. The phase, endpoint, spin, graph-measure and chirality conventions
are mutually consistent.

The positive corner certificate is on the stated **rational two-up,
three-down flavor fixture**, with actual ordinary-EW vertex structure and
masses \((2,3,5,7,11)\). It is not an evaluated residue at the physical
100 TeV benchmark. It proves an obstruction to an absolute integral of
that standalone bare fixture graph. It does not determine an integrated
dimensional pole, a renormalized direct coefficient, or the physical
strong angle.

This supplements [INTEGRATION_AUDIT.md](INTEGRATION_AUDIT.md) for the late
addition. It is internal mathematical/code review, not external scientific
acceptance. The main verifier was not rerun by this reviewer; a separate
short exact spanning-tree calculation independently checked the graph
polynomial and triangle scaling.

## 1. Propagator and background phases

With \(D_\mu=\partial_\mu+iA_\mu\) and
\(A_\mu=-F_{\mu\nu}x^\nu/2\), direct differentiation gives

\[
\Phi(x,y)=e^{ixFy/2},\qquad
D_x\Phi=-\frac i2F(x-y)\Phi.
\]

Consequently \((m-\gamma\cdot D_x)\Phi K_0\) supplies
\(m+\gamma\cdot r/(2t)+i\gamma\cdot Fr/2\). The endpoint sign in
the code agrees with this independent derivation. Squaring the Dirac
operator gives the right-multiplying spin factor
\(\exp[it(f\gamma_{12}+g\gamma_{34})]\), and its mixed term is
\(-t^2fg\gamma_{1234}\).

For the disjoint planes \(F_{12}=f,F_{34}=g\), the scalar heat-kernel
determinant and width are even in each plane field. They have no mixed
fg term. Thus their omitted pure \(f^2\) and \(g^2\) corrections cannot
contribute to the requested coefficient. The propagator numerator does
retain the necessary mixed endpoint-spin terms and all slash terms.

The four phases combine into
\(\exp[i(f\Omega_{12}+g\Omega_{34})/2]\). Its linear-source products
and \(-fg\Omega_{12}\Omega_{34}/4\) term are present in `phase_terms`.
The code's common factor \(i^2=-1\) is consistent across spin,
endpoint and loop-phase allocations. The closed phase is invariant under
a common translation of all four vertices, so fixing the fourth vertex
after factoring the volume is legitimate here.

## 2. Graph determinant and Gaussian measure

The reduced Laplacian uses the cycle edges \(12,23,34,41\) and chords
\(13,24\), with positive conductance equal to inverse proper time.
The displacement rows in the code are the four oriented differences
\(x_1-x_2,x_2-x_3,x_3,-x_1\). Therefore the covariance of every linear
form is obtained from \(2L^{-1}\), exactly as implemented.

Six four-dimensional free heat kernels contribute
\((4\pi)^{-12}\prod_e\tau_e^{-2}\). The three coordinate Gaussian
integrals contribute \((4\pi)^6(\det L)^{-2}\). Their product is

\[
\frac{1}{(4\pi)^6U^2},\qquad
U=\left(\prod_e\tau_e\right)\det L.
\]

An independent enumeration of the sixteen spanning trees of the
four-vertex graph reproduced the complete sixteen-term cubic U in the
proof and code. It gives \(U(1,2,3,4,5,7)=672\). Independently expanding
the triangle scaling also gives

\[
U(\rho,u\rho,t_3,t_4,v\rho,b)
=\rho(1+u+v)[b(t_3+t_4)+t_3t_4]+O(\rho^2),
\]

including the stated coefficient 488 at the corner fixture. No missing
proper-time power or Gaussian normalization factor was found. The
unreported charge, color and crossed-graph factors must remain identified
as unreported when interpreting numerical coefficients.

## 3. Chirality and flavor ordering

The scalar trace is ordered as
\(\Gamma_1N_1\Gamma_2N_2\Gamma_3N_3\Gamma_4N_4\).
The code records the chirality at each vertex **before** its following
segment. An odd Clifford word flips the chirality required at the next
vertex. This is the correct projector relation for the ordered product.

With \(\gamma_{1234}=\operatorname{diag}(1,1,-1,-1)\), the positive
eigenspace uses \(C^\dagger P_L\), and the negative eigenspace uses
\(CP_R\). The code's reversed pair index implements precisely that
convention. The remaining Clifford trace is two times the product sign,
with an additional starting-chirality sign for the pseudoscalar basis
element. The explicit basis multiplication audit and the `word` logic
are consistent with this algebra.

For a flavor trace with vertex indices \(\alpha_j,\alpha_{j+1}\),
the diagonal propagator immediately after that vertex has mass
\(m_{\alpha_{j+1}}\). Both mass-subset factors and proper-time
exponentials use that index. Yukawa matrices are not commuted through
the mass weights. The contraction sums every path in the declared
fixture; it is not just the previously isolated mass-numerator word.

## 4. What the vertex-corner calculation establishes

In the triangle limit, only the two short slash denominators can produce
two explicit inverse powers of rho. Their zeroth-order displacement
covariances vanish. Thus there is no rho-to-minus-two numerator, and the
covariance through first order suffices for the complete rho-to-minus-one
numerator. Short-time fermion exponential corrections cannot restore a
missing leading numerator term.

Together with \(U\sim488\rho\) and the short-time Jacobian
\(\rho^2d\rho\,du\,dv\), a nonzero coefficient gives a logarithmic
radial absolute integral. The exact leading coefficient and the rational
\(e>2\) tail comparison establish positivity at the specified fixture.
The proof now explicitly extends that strict positivity to an open
neighborhood of the short ratios and soft times by continuity. This
open-cone step is necessary: a nonzero value on a single ray alone would
not establish divergence of the full integral.

The coefficient remains **unintegrated in the short ratios**. A positive
cone proves failure of absolute integrability, but does not by itself
prove a nonzero integrated dimensional pole or exclude cancellations in
a larger graph sum. The final note makes this distinction explicit.

The simultaneous all-short-time cancellation is only the recorded
fixture check. It cannot establish convergence at the proper subgraph
boundaries, and the final text does not use it to do so.

## 5. Corrections requested and applied before refreeze

The reviewer requested three documentation corrections; the matching
branch applied them, and the coordinating instance independently reached
the substantive forest correction as well.

1. Make the open-neighborhood argument explicit before concluding bare
   absolute divergence from the displayed corner residue.
2. Label the four-triangle subtraction expression as only the
   **triangle/overall portion** of a forest organization. Removing any
   one fermion edge leaves a proper five-edge, two-loop fermion
   self-energy subgraph. Its mass/kinetic subtraction and nested forest
   terms cannot be omitted from a claimed complete BPHZ operation.
   The final note now lists these four subgraphs and leaves the full
   proper-subgraph classification and subtraction problem open. The
   one-triangle obstruction itself is unaffected.
3. Repair the malformed fraction in the squared-Dirac-operator equation
   and the redundant equality symbol in the propagator display.

No scientific code or result changed in response to these corrections.

## 6. Remaining boundary before a matching claim

The reviewed representation is four-dimensional and bare. It does not
fix a dimensionally continued anomalous-trace prescription, evanescent
terms, an MS-bar finite conversion or a complete forest subtraction.
Those distinctions matter precisely because the new diagnostic exposes
a subdivergence. A finite cutoff subtraction cannot be called the
existing MS-bar matching scheme without proving the conversion.

The next step is to classify and subtract all relevant proper subgraphs,
including nested two-loop mass/kinetic terms, or demonstrate the required
cancellations in a complete direct graph sum. The joint remainder then
needs control near overlapping boundaries before taking absolute values
and integrating. Other direct topologies and normalization still remain.

The result JSON correctly retains
`forest_subtracted_absolute_majorant_completed: false` and
`matching_coefficient_completed: false`. Neither the positive fixture
corner nor the full fg numerator changes the separate scalar-quality
bound or promotes the ordinary-EW mass phase to direct matching.

## Reviewed frozen artifacts

| Artifact | SHA-256 at review |
| --- | --- |
| `strong_cp_matching/verify_scalar_proper_time.py` | `2f26343bb253081f0599ee5b1e768593dd1a637790b7ce54c94e5ae08d9d3e87` |
| `strong_cp_matching/scalar_proper_time_results.json` | `ccb294ac8f988bf63f5c6fa88f3731b38d51fbd004363ab60ef5864ec1ca7595` |
| `strong_cp_matching/SCALAR_PROPER_TIME_AND_FOREST.md` | `276c7dc684f3072ca65e987ee19bdc7c32e882dbe8f56cf1c7a27304429c3e9e` |

The branch reported its final reproduction and byte-stability check.
This reviewer checked the recorded files and the structural arguments
above, and did not duplicate that full verification run.
