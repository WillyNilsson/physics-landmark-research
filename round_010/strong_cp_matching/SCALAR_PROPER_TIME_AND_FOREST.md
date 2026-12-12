# Complete scalar background numerator and its vertex-subtraction obstruction

## Result

For one actual scalar crossed graph, with endpoints \((h,G^1,h,G^1)\),
the complete four-dimensional coefficient of \(F_{12}F_{34}\) can be
reduced to a six-parameter proper-time integral and an exact finite Gaussian
average. Spin-curvature, covariant endpoint and closed-loop phase terms are
all retained. The orbital terms change the result; a spin-only answer is
not its complete numerator.

An exact rational fixture has a nonzero logarithmic **subgraph** residue.
Consequently this standalone bare graph has no finite absolute integral,
despite cancellation of its leading simultaneous-UV term in the fixture.
One must supply local Yukawa-vertex forest subtractions, or demonstrate the
corresponding cancellation in a complete graph sum, before claiming a
finite absolute majorant. A divergent physical matching coefficient is
not claimed. This is a more precise obstruction than missing an unspecified
three-loop function.

The representation is a bare four-dimensional background calculation.
It does not fix a dimensionally continued anomalous-trace subtraction or
an MS-bar finite conversion, and it does not yield a renormalized theta
coefficient. The completed ordinary-EW mass-phase theorem is unaffected.

## 1. Complete mixed-field propagator

Use Euclidean Hermitian gamma matrices, \(\nabla_\mu=\partial_\mu+iA_\mu\),
and the symmetric gauge

\[
A_\mu(x)=-\tfrac12F_{\mu\nu}x^\nu,
\qquad F_{12}=f,\quad F_{34}=g.
\tag{1}
\]

The color generator and gauge coupling are factored out; they are restored
at quadratic order with \(\operatorname{tr}(T^aT^b)=\delta^{ab}/2\).
The two commuting plane components suffice to extract the local
\(G\widetilde G\) structure: a parity-even \(F_{\mu\nu}F_{\mu\nu}\) term
has no \(fg\) coefficient in this configuration.

The Schwinger phase is

\[
\Phi(x,y)=\exp\{\tfrac i2x^\mu F_{\mu\nu}y^\nu\}.
\tag{2}
\]

The need for this phase, and its symmetric-gauge form, are explicit in
primary constant-field propagator calculations [1, equation II.2; 2,
equation 3]. We independently fix its sign from
\((\partial_x+iA(x))\Phi=-\tfrac i2Fr\,\Phi\), where \(r=x-y\).

The scalar heat operator separates into the two orthogonal planes.
After removal of (2), its determinant and Gaussian-width corrections are
even functions of each plane field. They therefore start with \(f^2\) or
\(g^2\) and have **no** mixed \(fg\) term. The spin operator follows from

\[
\slashed\nabla^2=\nabla^2+\frac{i}{4}[\gamma_\mu,\gamma_\nu]F_{\mu\nu}
=\nabla^2+i(f\gamma_{12}+g\gamma_{34}),
\tag{3}
\]

where \(\gamma_{12}=\gamma_1\gamma_2\),
\(\gamma_{34}=\gamma_3\gamma_4\), and the two commute. Acting with
\(m-\slashed\nabla_x\) on this heat kernel gives the complete terms
needed for the mixed coefficient:

\[
\begin{split}
S_G(x,y)\doteq
\Phi(x,y)\int_0^\infty\frac{dt}{(4\pi t)^2}
e^{-m^2t-r^2/(4t)}
N(t,r;f,g),
\end{split}
\tag{4}
\]

with the polynomial

\[
N=\left[m+\frac{\gamma\cdot r}{2t}
 +\frac i2\gamma\cdot Fr\right]
\left[I+it f\gamma_{12}+it g\gamma_{34}
-t^2fg\gamma_{1234}\right].
\tag{5}
\]

The symbol in (4) means agreement in the coefficients of \(1,f,g,fg\).
The requested coefficient is taken *after* multiplying
the factors from all four segments, including the four phases. Keeping
only \(S^{[2]}\) on one segment would miss terms. Equation (5) includes
the covariant endpoint term \(i\gamma\cdot Fr/2\), whose sign follows
from (2), and all slash as well as mass numerators. Terms proportional to
\(f^2\) or \(g^2\) omitted in (5) cannot contribute to \(fg\) in the
four-segment product.

This derives the required mixed-field propagator directly; no strong-field
or lowest-Landau-level approximation from [1] or [2] is used.

## 2. The six proper times and the Gaussian measure

Label the fermion edges of the closed loop \(12,23,34,41\) by
\(t_1,t_2,t_3,t_4\). The neutral scalar chord \(13\) has time \(a\), and
the charged chord \(24\) has time \(b\). Fix \(x_4=0\) after factoring
the spacetime volume. The zero-field coordinate exponent is
\(-\tfrac14\sum_\mu x_\mu^TLx_\mu\), with

\[
L=\begin{pmatrix}
t_1^{-1}+t_4^{-1}+a^{-1}&-t_1^{-1}&-a^{-1}\\
-t_1^{-1}&t_1^{-1}+t_2^{-1}+b^{-1}&-t_2^{-1}\\
-a^{-1}&-t_2^{-1}&t_2^{-1}+t_3^{-1}+a^{-1}
\end{pmatrix}.
\tag{6}
\]

The normalized Gaussian moments obey

\[
\langle x_i^\mu x_j^\nu\rangle_L=2(L^{-1})_{ij}\delta^{\mu\nu}.
\tag{7}
\]

All higher moments follow by Wick pairings. Integrating the three
independent four-dimensional coordinates combines the six free heat
prefactors into

\[
\frac1{(4\pi)^6U^2},\quad
U=ab\sum_jt_j+a(t_1+t_4)(t_2+t_3)
+b(t_1+t_2)(t_3+t_4)+\sum_{i<j<k}t_it_jt_k.
\tag{8}
\]

Thus \(U=abt_1t_2t_3t_4\det L\), a positive degree-three polynomial
with sixteen monomials. This is the actual three-loop graph measure, not
an estimate based only on the number of loops.

The product of phases in (2) is

\[
\exp\left\{\frac i2[f\Omega_{12}+g\Omega_{34}]\right\},\qquad
\Omega_{\mu\nu}=x_1^\mu x_2^\nu-x_1^\nu x_2^\mu
+x_2^\mu x_3^\nu-x_2^\nu x_3^\mu.
\tag{9}
\]

Its mixed term \(-fg\Omega_{12}\Omega_{34}/4\), and its linear terms
times one background insertion in (5), are included in the Gaussian
average. They would be lost by setting every propagator phase to one.

For a flavor path \((\alpha_1,\alpha_2,\alpha_3,\alpha_4)\), the mass on
segment \(j\) is \(m_{\alpha_{j+1}}\), with cyclic indexing. The scalar
vertex is
\(\Gamma_{A,ij}=(C_A^\dagger)_{ij}P_L+(C_A)_{ij}P_R\).
The complete bare mixed-field integrand is proportional to

\[
\begin{split}
\frac{e^{-m_h^2a-m_G^2b-\sum_jt_jm_{\alpha_{j+1}}^2}}
 {(4\pi)^6U^2}
\operatorname{Im}\left\langle[fg]\,
e^{i(f\Omega_{12}+g\Omega_{34})/2}
\operatorname{tr}_{s}\prod_{j=1}^4
[\Gamma_{A_j,\alpha_j\alpha_{j+1}}N_j]\right\rangle_L,
\end{split}
\tag{10}
\]

summed over the flavor path, with \((A_1,A_2,A_3,A_4)=(h,G^1,h,G^1)\).
The charge, color and crossed graph factor \(1/4\) are common and are
not included in the diagnostic output. Equation (10) retains every
mixed-field insertion in this single graph. It excludes other graphs,
dimensional continuation and counterterms, so it is not itself a
renormalized matching prescription.

Below, \(\mathcal P\) denotes the sum of the Gaussian numerator in (10)
over flavors **with** its fermion weight
\(\exp[-\sum_jt_jm_{\alpha_{j+1}}^2]\). The boson exponential,
\((4\pi)^{-6}\), \(U^{-2}\), and charge/color/graph factors remain outside
\(\mathcal P\). This fixes which exponential factors enter the residue.

## 3. Exact Gaussian evaluation

`verify_scalar_proper_time.py` represents gamma products by the sixteen
Euclidean Clifford basis elements and independently checks all 256 basis
multiplications with explicit four-by-four matrices. In this basis
\(\gamma_{1234}=\operatorname{diag}(1,1,-1,-1)\), so \(P_L\) has
eigenvalue \(+1\) and \(P_R\) eigenvalue \(-1\). Each odd gamma factor
flips the required chirality at the next scalar endpoint; no commuting
of Yukawa matrices through masses is used.

The same rational flavor fixture as the preceding note has masses
\((2,3,5,7,11)\), \(v=20\), \(m_h=13\), \(m_G=6\), and real \(Z\)
with a nonzero weak CP invariant. At

\[
(t_1,t_2,t_3,t_4,a,b)=(1,2,3,4,5,7),\qquad U=672,
\tag{11}
\]

the Gaussian calculation reduces to 42 nonzero chirality/mass/category
coefficients after 4,144 nonzero intermediate Gaussian terms. All
flavor paths are summed. The result is a finite polynomial in \(e^{-1}\),
\(\sum_nc_ne^{-n}\), with exact rational \(c_n\) recorded in the JSON.
For example its first coefficient is

\[
c_{169}=-\frac{2769579}{170943500},
\tag{12}
\]

whereas dropping endpoint and phase terms gives
\(-119794302/3888964625\). These differ; the missing orbital pieces are
material. The common boson exponential and \((4\pi)^{-6}U^{-2}\) in (10)
are kept separate from these coefficients.

The leading all-short-time term, with four slash numerators and common
fermion exponent, cancels after the flavor sum at this fixture. This
check cannot establish convergence at the proper subgraph boundaries.

## 4. An exact vertex-corner residue

Consider the triangle formed by fermion edges \(12,23\) and scalar chord
\(13\). Set

\[
t_1=\rho,\quad t_2=u\rho,\quad a=v\rho,
\qquad(t_3,t_4,b)=(3,4,7),
\tag{13}
\]

and examine \((u,v)=(2,5)\). The short-time Jacobian is
\(dt_1dt_2da=\rho^2d\rho\,du\,dv\), and

\[
U=\rho(1+u+v)[b(t_3+t_4)+t_3t_4]+O(\rho^2)
=488\rho+O(\rho^2).
\tag{14}
\]

The two short displacements \(r_1,r_2\) have zero zeroth-order covariance.
The complete mixed-field numerator has at most two explicit factors
\(\rho^{-1}\). Consequently its candidate \(\rho^{-2}\) term vanishes,
and the Gaussian covariance through first order in \(\rho\) suffices to
determine its entire \(\rho^{-1}\) term. The verifier obtains both
covariance coefficients by exact rational inversion and differentiation
of (6); it does not fit a Laurent coefficient from small numerical samples.

Writing \(\mathcal P\) for the flavor-summed numerator in (10), it finds

\[
\lim_{\rho\downarrow0}\frac{\rho^3\mathcal P}{U^2}
=\sum_n r_ne^{-n},\qquad
r_{91}=\frac{11907}{94503427720}>0.
\tag{15}
\]

The other eleven exact coefficients are in
`exact_vertex_corner.radial_log_residue_CP_odd_exponential_coefficients`.
The remaining boson exponential is \(e^{-7m_G^2}\). A wholly rational
comparison, using \(e>2\), gives

\[
\sum_{n>91}|r_n|2^{-(n-91)}<\tfrac12r_{91},
\]

and therefore the complete residue, including that boson exponential,
satisfies

\[
R_\gamma>
\frac{11907}{189006855440}\,
e^{-91-7m_G^2}>0.
\tag{16}
\]

Common graph, charge, color and \((4\pi)^{-6}\) factors are omitted from
both sides. They do not remove the nonzero residue.

This is not only a measure-zero ray statement. The residue is continuous
in the positive short-time ratios \((u,v)\) and the remaining positive
times \((t_3,t_4,b)\), because its expression is a finite sum of rational
functions with positive graph denominators and positive mass
exponentials. Equation (16) therefore remains bounded away from zero in
an open neighborhood of these five parameters. In that open cone the
radial absolute integral has a positive multiple of
\(\int_0 d\rho/\rho\). Thus the standalone bare graph has a genuinely
divergent absolute integral.

The conclusion refers to this one unrenormalized graph. Other graph
classes and correlated counterterms can cancel its subgraph divergence.
No divergence of the physical strong angle follows from (16).
The residue displayed here is also unintegrated in the two short-time
ratios. We do not infer a nonzero *integrated* dimensional pole merely
from its value on one cone. An explicit angular or full-graph cancellation
could be performed before taking an absolute value; it has not been
established here.

## 5. The precise subtraction still needed

The four logarithmic vertex triangles of the crossed graph are

\[
\{t_1,t_2,a\},\quad\{t_2,t_3,b\},\quad
\{t_3,t_4,a\},\quad\{t_4,t_1,b\}.
\tag{17}
\]

Every pair overlaps in an edge, so they cannot all be treated as
independent disjoint subtractions. The local counterterm for the first
triangle is the corresponding one-loop Yukawa-vertex contraction at
vertices 1–3, inserted in the remaining one-boson background graph. Its
proper-time boundary coefficient is the function

\[
C_{123}(u,v;t_3,t_4,b)
=\lim_{\rho\downarrow0}
\frac{\rho^3\mathcal P(\rho,u\rho,t_3,t_4,v\rho,b)}
 {U(\rho,u\rho,t_3,t_4,v\rho,b)^2}.
\tag{18}
\]

Equation (15) evaluates this *complete* coefficient at one positive point.
The next calculation must retain its full dependence on the two short
ratios, integrate the local pole in the same regulator as the co-graph,
and do the same for the other three triangles. The **triangle and overall
portion** of a future forest organization has the schematic form

\[
\mathcal R_{\rm displayed} I=(1-T_{\Gamma})
\left[I-\sum_{\gamma\in(17)}T_\gamma I\right],
\tag{19}
\]

where \(T_\gamma\) is the local vertex subtraction and \(T_\Gamma\)
denotes any required overall subtraction. Equation (19) is **not the
complete forest operation**. Products of two overlapping triangle
subtractions are not included.

There are also four candidate proper five-edge subgraphs
\(\Gamma\setminus\{t_j\}\), \(j=1,2,3,4\), obtained by deleting one
fermion edge of the six-edge graph. Each leaves a two-loop fermion
self-energy subgraph whose external fermion legs are the ends of the
deleted edge. Its local mass and kinetic counterterm boundaries have not
been tested by the one-triangle calculation. Such subgraphs contain
triangles, so nested forest terms involving a five-edge self-energy
subgraph and one of its triangles also lie outside (19). These larger
subgraphs, and the remaining proper-subgraph classification with the
background insertions retained, must be handled before asserting a full
subtraction or an absolute bound. Their omission from the completed
triangle diagnostic does not alter its positive-residue proof.

For an MS-bar result, the dimensional poles and finite conversions of all
relevant local subtractions must match the anomalous
background prescription; a finite four-dimensional cutoff subtraction
is not automatically that scheme.

Alternatively the larger ordinary-EW graph sum may cancel the functions
in (18) through its gauge-related mass/vertex structure. That cancellation
must be demonstrated for the direct functional rather than imported from
the inverse-mass trace of the mass-phase theorem. Either route then needs
a bound on the joint remainder near overlapping boundaries before taking
absolute values and integrating. No finite renormalized majorant has been
proved in this round.

## Sources and scope

1. N. Sadooghi and A. Jafari Salim, *Axial anomaly of QED in a strong
   magnetic field and noncommutative anomaly*,
   https://arxiv.org/abs/hep-th/0608112 , equation II.2. Used for the
   symmetric-gauge Schwinger phase; no lowest-Landau-level result is used.
2. E. V. Gorbar, V. A. Miransky, I. A. Shovkovy and X. Wang, *Radiative
   corrections to chiral separation effect in QED*,
   https://arxiv.org/abs/1304.4606 , equations 2–4. Used for the
   phase/translation-invariant decomposition only; its finite-density
   calculation is not applied here.
3. T. Banno et al., https://arxiv.org/html/2311.07817v2 , section 2 and
   introduction. The direct-background extraction and anomaly convention
   remain distinct from the ordinary mass determinant.

The mixed-field expansion, graph Gaussian, Clifford contraction and
corner certificate above are project derivations. The checks are internal
exact algebra. They certify this numerator and its bare subgraph
obstruction, not a full three-loop threshold or a landmark solution.
