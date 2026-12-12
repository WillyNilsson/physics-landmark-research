# A finite ordinary-electroweak crossed mass-phase calculation

## Result and what it means

For the literal benchmark fermion inputs, tree v=246 GeV, g2=.65, gY=.36, mh=125 GeV, and Feynman gauge, the sum of the crossed one-open-fermion-line diagrams with the four real Higgs components and ordinary electroweak vectors gives

\[
\boxed{\Delta\theta^{(2)}_{\rm mass,crossed}(p=0,\xi=1)
=-2.01511020238841767020041096575236096564235\ldots\times10^{-26}.}
\tag{1}
\]

The convention is theta minus arg det M. This is a finite **crossed-topology mass-phase contribution**, not direct gluonic matching and not a total physical theta. It is calculated in the same aligned renormalizable model as the finite-new-vector zero. The new vectors and new singlet scalars do not supply a crossed charged-weak graph because they have no up endpoint. Their separate nested contributions are covered in `FINITE_NEW_GAUGE_ZERO.md`.

The finite-gauge scalar part of (1) already includes the finite charged and neutral Goldstone masses. The earlier gaugeless scalar number must not be added to it. Setting those masses back to zero in this independent four-component calculation reproduces the round008 value +6.21659143580855995300752838888135670728e-27, fixing the common scalar/mass-phase convention.

The remaining sections provide the massive-vector numerator calculation, the pole and evanescent audit, and explicit boundaries. Other mass-phase graph placements have additional zero arguments and a numerical coupling audit below; equation(1) is deliberately labeled by the topology actually evaluated. Neither its small size nor those zero tests substitute for the independent direct topological matching problem.

## 1. Vertices and momentum routing

Let U and d be the positive up and down mass matrices, with dimensions3 and6. The charged matrix V obeys

\[
VV^\dagger=I_3,\qquad Z=V^\dagger V,\qquad Z^2=Z.
\]

The actual benchmark Z is real after the common down-sector rephasing. The following UV identities need only the projector relations, not that extra reality. Write calD=diag(U,d). The four scalar Yukawa matrices are

\[
C_h=\frac1v\begin{pmatrix}U&0\\0&Zd\end{pmatrix},\quad
C_0=\frac1v\begin{pmatrix}-iU&0\\0&iZd\end{pmatrix},
\]

\[
C_1=\frac1v\begin{pmatrix}0&Vd\\-V^\dagger U&0\end{pmatrix},\quad
C_2=\frac1v\begin{pmatrix}0&iVd\\iV^\dagger U&0\end{pmatrix}.
\tag{2}
\]

A scalar vertex has chiral matrix C^dagger PL+C PR. A vector vertex has gamma^mu(L PL+R PR). The two real W fields have only left vertices, g2/2 times the Hermitian off-diagonal matrices with upper blocks V and -iV. The neutral Z has

\[
L_Z=g_Z\operatorname{diag}\left[
(1/2-2s_W^2/3)I_3,\;-Z/2+s_W^2 I_6/3\right],
\]

\[
R_Z=g_Z\operatorname{diag}[-2s_W^2 I_3/3,\;s_W^2 I_6/3].
\tag{3}
\]

The photon has L=R=e diag(2/3 I3,-1/3 I6). The scalar masses are mh, mZ, mW, mW, with mW=g2 v/2 and mZ=gZ v/2. All fermion masses and singular vectors are recomputed from the earlier literal rounded input, rather than substituting nominal eigenvalues.

The crossed chain is

\[
\Gamma_A S(k)\Gamma_B S(k+q)\Gamma_A S(q)\Gamma_B.
\tag{4}
\]

The A boson carries k; the B boson carries q. The external inverse-mass trace is taken on the chirality-flip block. Both real charged scalar modes and both real charged vector modes are retained before any equal-mass grouping.

## 2. Clifford reduction in arbitrary dimension

In Euclidean notation a fermion numerator is calD-i slash(k). A chirality-flip block requires either zero or two slash numerators. The choices110,101,011 denote which of the three internal numerators contribute a slash. For a fixed starting chirality, the vertex chiralities are uniquely determined. No flavor matrices are commuted through one another.

With n=4-2epsilon, the normalized spin factors are:

| Boson types A,B | 000 | 110 | 101 | 011 |
| --- | --- | --- | --- | --- |
| SS | 1 | -(k²+k·q) | -k·q | -(q²+k·q) |
| SV | n | (n-2)(k²+k·q) | (n-2)k·q | -n(q²+k·q) |
| VS | n | -n(k²+k·q) | (n-2)k·q | (n-2)(q²+k·q) |
| VV | -n(n-2) | -(n-2)²(k²+k·q) | (n²-6n+4)k·q | -(n-2)²(q²+k·q) |

The program derives this table in two different ways. A four-dimensional matrix calculation includes the full chiral projectors and gamma matrices. A separate pairing recursion evaluates Tr(gamma1...gamma2r)/Tr(I), with every closed metric cycle contributing n. The second method retains the dimension symbolically and reproduces the first at n=4. An independent full8x8 spinor/flavor calculation with noncommuting complex two-flavor couplings agrees with the reduced formula at unrelated three-dimensional Euclidean momenta.

The calculation uses anticommuting gamma5 on the open fermion line, with Tr(I)=4. No anomalous trace is being evaluated. The potentially gamma5-dependent epsilon trace vanishes: the only independent external tensors in the vacuum integral are k,q and pairs of contracted vector indices. A nonzero Levi-Civita contraction cannot be formed. This is not a prescription for the separate direct G-tilde-G calculation, where external gluon tensors are present.

## 3. Massive vacuum kernels

For squared masses x=mA², u=mB², z=ma², y=mc², v0=mb², the denominator is

\[
\mathcal D_E=(k^2+x)(k^2+z)(q^2+y)(q^2+u)((k+q)^2+v_0).
\]

Let M be the finite five-propagator master, and define the finite numerator integrals P,Q,T for k²,q²,k·q. Exact numerator cancellation gives

\[
P=U(y,u,z,v_0)-xM,\qquad
Q=U(x,z,u,v_0)-yM,
\]

\[
T=\frac{B(x,z)B(y,u)-v_0M-P-Q}{2}.
\tag{5}
\]

These are vacuum identities, valid for arbitrary finite vector masses. M is a double divided difference of the sunset I; U is a single divided difference. Coincident masses use derivatives. The scalar A,B,I,U,M implementation is the high-precision implementation already audited against primary formulas and independently compiled TSIL fixtures in round008. The new work is the four-component vector/flavor numerator and its dimensional audit, not a substitution of a vector mass into Martin's massless-vector fermion functions.

## 4. UV poles, finite B_epsilon terms, and evanescent numerators

This step is necessary: a four-dimensional numerator multiplied by a finite master is not automatically a dimensionally renormalized diagram. The standard bare and finite basis relations [1, equations18–20] give

\[
\mathbf B=\frac1\epsilon+B+\epsilon B_\epsilon+\cdots,
\qquad
\mathbf M=M+O(\epsilon),
\]

\[
\mathbf U(a,b,c,e)=\frac1{2\epsilon^2}
+\frac{B(a,b)+1/2}{\epsilon}
+U(a,b,c,e)+B_\epsilon(a,b)+O(\epsilon).
\tag{6}
\]

Consequently the bare P and Q have these U poles, with the remaining pairs(y,u) and(x,z), respectively. The bare T has no double pole, has single pole -1/(2epsilon), and has finite part exactly T in (5). Indeed the B_epsilon terms in the product boldB(x,z)boldB(y,u) cancel those in boldP+boldQ. The only possible leftover finite B_epsilon coefficients are therefore precisely the independent coefficients multiplying the P and Q bubble groups.

The CP-odd coefficients of **every such independent bubble group and every constant pole vanish for arbitrary n** in the complete four-Higgs/SM-vector crossed set. This also removes the finite effects of the O(epsilon) and O(epsilon²) numerator pieces multiplying poles. It is stronger than observing that the final subtraction-scale dependence happens to cancel.

### A compact algebraic proof of the pole statement

For any block matrix X, define the two scalar completeness maps

\[
F(X)=\sum_{a=h,0,1,2}C_a X C_a,
\qquad K(X)=\sum_a C_a^\dagger X C_a.
\]

Straight block multiplication of (2) gives

\[
F(X)=\frac2{v^2}\begin{pmatrix}
-Vd X_{dd}V^\dagger U&U X_{ud} Z d\\
Zd X_{du}U&-V^\dagger U X_{uu}Vd
\end{pmatrix},
\tag{7}
\]

\[
K(X)=\frac2{v^2}\operatorname{diag}\left[
U(X_{uu}+VX_{dd}V^\dagger)U,
d(ZX_{dd}Z+V^\dagger X_{uu}V)d\right].
\tag{8}
\]

These identities hold for arbitrary rectangular isometric V. The potentially nonlocal P and Q coefficients are the imaginary parts of the diagonal entries of the following matrices, before shared real spin coefficients:

| Sector | P bubble group | Q bubble group |
| --- | --- | --- |
| SS | calD C_B calD^-1 F(C_B^dagger) | calD F(C_A^dagger) calD^-1 C_A |
| SV | R_B C_A R_B C_A^dagger | calD L_B C_A R_B calD^-1 C_A |
| VS | calD C_B calD^-1 L_A C_B R_A | calD K(L_A) calD^-1 L_A |
| VV | R_B L_A L_B L_A | R_B R_A R_B L_A |

The sums implicit in F,K are exactly the hard scalar sums whose masses have disappeared from the subloop pole. No unequal remaining masses are combined. Right-handed SM gauge vertices are real diagonal with a constant on each electric-charge block. Neutral left vertices have the form diag(ell_u I,ell_0 I+ell_1 Z); charged right vertices vanish.

For SV and VV the displayed diagonals are real by diagonal right charges and Hermiticity. For VS, a charged A makes the P term zero. For neutral A the remaining block products contain only real diagonal masses and Hermitian projectors; substituting (8) makes the Q term equally explicit. In particular K(L_A)=0 for a charged A, whereas for a neutral A it is

\[
K(L_A)=\frac{2(\ell_u+\ell_0+\ell_1)}{v^2}
\operatorname{diag}(U^2,dZd).
\tag{9}
\]

For SS use (7). For a neutral C_B=diag(s_u U,s_d Zd)/v, where(s_u,s_d)=(1,1) or(-i,i),

\[
F(C_B^\dagger)=-\frac2{v^3}
\operatorname{diag}(s_d^*Vd^2V^\dagger U,
s_u^*V^\dagger U^2 Vd).
\tag{10}
\]

For either charged C_B, F(C_B^dagger)=2 C_h C_B^dagger C_h. Substitution into the SS table, with VZ=V and ZV^dagger=V^dagger, leaves real diagonal entries of Hermitian products. This proves each independent remaining-mass bubble group is CP even.

The k·q constant pole also has a real coefficient. The110 and011 pieces already have the P/Q reality just proved. For the central-mass101 piece, use (7)–(8). For example, the scalar sum reduces exactly to

\[
\sum_{A,B\in S}\operatorname{Tr}
(\mathrm{calD}^{-1}C_A C_B^\dagger\mathrm{calD} C_A^\dagger C_B)
=\frac4{v^4}\left[\operatorname{Tr}U^4+
\operatorname{Tr}(Zd^2Zd^2)\right],
\tag{11}
\]

which is real. For SV, every neutral right charge produces a real multiple of Tr(U²)+Tr(Zd²), and a charged right vertex is zero. For VS, (7) gives the same real trace combination, with coefficient -2ell_u(ell_0+ell_1)/v² for a neutral left vertex or +2|kappa|²/v² for a charged left vertex. For VV only neutral right vertices survive, and the remaining neutral left polynomials commute in each charge block. Their trace is real.

All spin coefficients in the table are real polynomials in n, so these reality arguments hold separately at every power of n-4. Thus no CP-odd UV pole, finite B_epsilon remainder, or evanescent-times-pole correction is omitted by evaluating (5) with the n=4 numerator. The MS-bar subtractions do not introduce a CP-odd crossed counterterm here.

The numerical verifier checks125,96 and20 independent bubble/constant groups for the coefficients of(n-4)^0,(n-4)^1,(n-4)^2 on the actual benchmark. A separate exact symbolic fixture retains arbitrary positive fermion masses and arbitrary n, with a dense complex isometry whose CP quartet is176/4107. It verifies160 independent bubble coefficients and all constant coefficients. This fixture is an independent nontrivial test of the general algebra above; it is not misrepresented as its all-isometry proof.

## 5. Wick signs and the mass-phase convention

Take Minkowski scalar propagator +i/(k²-ms²) and Feynman-gauge vector propagator -i g_munu/(k²-mV²). Each exchanged vector therefore supplies one minus sign relative to a scalar exchange. The four fermion-boson vertices have the same squared i-factor counting for either species; changing the convention for the sign of a real gauge coupling does not change it. The two loop measures and three fermion propagators are common.

On Wick rotation, gamma_E0=gamma_M0 and gamma_Ej=i gamma_Mj turn the metric contraction into the Euclidean delta contraction. This does not remove the propagator's explicit minus sign. Reversing all routed fermion momenta replaces i slash(k_E) by -i slash(k_E), which changes none of the zero/two-slash mass blocks. Therefore the raw Euclidean numerator sectors enter the physical crossed mass phase with signs

\[
SS-SV-VS+VV.
\tag{12}
\]

The common overall mass-phase normalization is independently fixed by reproducing the source-audited gaugeless scalar answer. In the present finite-gauge calculation the raw sectors are

| Sector | Raw numerator result |
| --- | ---: |
| SS | -2.15264887093556709840975e-26 |
| SV | -2.32447829174709475928478e-28 |
| VS | -1.37538668547149428209339e-27 |
| VV | -2.32447829174709475928478e-28 |

Equation(12) gives (1). The sums of absolute individual terms can reach about9.8e-12, so double-precision summation is inadequate. No coefficient cutoff is used.

## 6. Other mass-phase placements: what is checked

The companion finite-new note proves the new-sector nested/crossed/one-loop-product closure. For ordinary SM bosons, several additional reductions help isolate the crossed calculation:

- An outer W has no chirality-flip block at zero external momentum. A neutral Z, photon, or neutral Higgs outer loop reduces to the projector traces discussed in the companion note. Charged-Higgs outer sums give diagonal up weights or Z times down weights; VZ=V and VV-dagger=I remove the remaining nested CP trace.
- The charged-Higgs one-loop left factor is Hermitian and supported on Z. A neutral-Z left factor need not itself be Hermitian, but its product with that supported factor reduces to the trace of two Hermitian matrices. Thus the relevant one-loop logarithmic-determinant products have real trace. Canonical field normalization has a real positive determinant.
- Cubic SSS, SSV, SVV and VVV connector diagrams have only two internal fermion masses. The external inverse-mass trace either leaves entirely real neutral down matrices, or collapses a charged pair by VV-dagger=I, V-dagger-V=Z, or VZ=V. With an external right gauge vertex the diagonal right charge fixes the corresponding external flavor; its mass cancels the inverse mass. No unresolved charged bilinear remains. The code audits15714 coupling components for the complete SM cubic species list, comparing the original and CP-conjugated flavor data before any Lorentz kernel. The differences vanish at working precision.
- A one-loop boson two-point insertion has only two fermion vertices. Its charged flavor pair is proportional to |V_ia|² and its neutral down pair is CP-prime real. It cannot provide an extra CKM CP source at this order. A scalar-vector insertion has the same paired flavor restriction. Tadpole shifts obey the full colored tree-determinant identity, including the exotic E, discussed in the companion/root notes.

These observations support a fuller aligned, zero-momentum mass-sector closure, but equation(1) and the result JSON retain their explicit **crossed** label. This branch does not claim that a general off-shell self-energy phase is a gauge-independent observable, and it has not computed the full direct gluonic coefficient with two additional boson exchanges. Quality-induced changes of the texture or vertices, nonzero leading Y/new kinetic mixing, and higher orders are separate from this calculation.

## 7. Verification

Run `python verify_ew_crossed.py` and `python verify_crossed_uv_fixture.py`. The first writes `ew_crossed_results.json`; the second writes `crossed_uv_fixture_results.json`.

The crossed value is stable across65,85 and110 decimal digits. CP conjugation reverses its sign, eigenstate rephasing leaves it unchanged, and real mixing, the unitary light reference, and degenerate up masses give zero. Explicit subtraction scales1 TeV,100 TeV and1000 TeV agree. The full-spinor comparison errors are below4.1e-90 at85 digits. The symbolic fixture has arbitrary mass symbols and dimension, and a nonzero CP quartet.

High-precision digits describe reproducibility of the declared literal input. They are not a claim of equivalent experimental precision. All checks are internal mathematical/computational review; no external acceptance or landmark solution is implied.

## Primary conventions and sources

1. M. D. Goodsell and S. Passehr, *All two-loop scalar self-energies and tadpoles in general renormalisable field theories*, EPJC80 (2020)417, https://doi.org/10.1140/epjc/s10052-020-7657-8 , equations18–20. Used for the bare-to-finite U/B relations and the finite B_epsilon terms. Their scalar result is not imported as a massive fermion self-energy.
2. S. P. Martin, *Fermion self-energies and pole masses at two-loop order in a general renormalizable theory with massless gauge bosons*, https://arxiv.org/abs/hep-ph/0509115 , no-vector sectionIV.1. Used for the independent scalar normalization check and inherited scalar master conventions. The finite-vector numerator is derived here.
3. A. Valenti and L. Vecchi, *The CKM Phase and theta-bar in Nelson–Barr Models*, https://arxiv.org/html/2105.09122v2 , AppendixB.2. Used to keep the surviving direct and mass matching questions distinct; no assumed value of their unknown loop functions is used.
