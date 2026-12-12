# Direct matching with two additional bosons: a concrete representation

## Status

This note constructs the two-chord, single-colored-fermion-loop term of the
background-field effective action, gives all placements of two external
field-strength insertions, and exhibits a nonzero component of its actual
scalar Dirac numerator. It does **not** evaluate or bound the summed
three-loop coefficient of \(G\widetilde G\).

A subsequent bounded step in this same round evaluates the **complete**
mixed-field numerator of one scalar crossed graph, including orbital
terms, and proves a nonzero logarithmic vertex-corner residue. See
[SCALAR_PROPER_TIME_AND_FOREST.md](SCALAR_PROPER_TIME_AND_FOREST.md).
That result identifies the local subtraction needed before an absolute
kernel bound; it still does not evaluate the renormalized direct angle.

There are two additional exchanged bosons and one colored fermion loop:
three Feynman loops in the convention of rounds005–010. This is the direct
order corresponding to a two-loop mass-phase question. The nonzero
arbitrary flavor word in round009 already excluded a universal flavor-zero
shortcut. The present diagnostic goes further in one restricted respect:
it uses the actual Higgs/charged-Goldstone vertices, four routed fermion
propagators and a specific spin-curvature numerator term. It still cannot
replace a complete amplitude.

Banno et al. use a background-field method precisely to retain direct
contributions beyond the mass determinant [1]. Valenti–Vecchi separately
identify ordinary weak direct flavor structures without evaluating all
their kernels [2]. The later functional matching work of Alves–Nishi also
keeps higher-dimensional operators and their threshold contributions [3].
None of these sources supplies the missing three-loop kernel for the
present model.

## 1. Start from the background functional, before choosing a momentum basis

Let \(\mathscr D_G\) be the Euclidean colored Dirac operator with a
classical gluon background, positive flavor-diagonal masses, and an
anomaly-consistent regulator. Let \(S_G=\mathscr D_G^{-1}\), and let the
ordinary colorless boson fluctuation enter as
\(\mathscr V=\sum_A\Gamma_A\phi_A\). Boson Lorentz indices are included in
the label \(A\). Real scalar vertices are
\(\Gamma_A=C_A^\dagger P_L+C_AP_R\); vector vertices carry their actual
Euclidean gauge factors. No extra sign is imported from the open-line
mass-phase formula.

Integrating out the colored fermion produces

\[
-\operatorname{Tr}\log(\mathscr D_G+\mathscr V)
=-\operatorname{Tr}\log\mathscr D_G
+\sum_{n\ge1}\frac{(-1)^n}{n}
\operatorname{Tr}(S_G\mathscr V)^n.
\tag{1}
\]

Gaussian contraction of the \(n=4\) term gives three Wick pairings. Cyclic
rotation of the trace and exchange of the dummy species identify two
adjacent pairings and one crossed pairing. Define

\[
\begin{split}
\mathcal T_G[A_1,A_2,A_3,A_4]&=
\int\prod_{j=1}^4d^nx_j\,
\operatorname{tr}_{f,c,s}\big[
\Gamma_{A_1}S_G(x_1,x_2)
\Gamma_{A_2}S_G(x_2,x_3)\\
&\hspace{35mm}\Gamma_{A_3}S_G(x_3,x_4)
\Gamma_{A_4}S_G(x_4,x_1)\big].
\end{split}
\tag{2}
\]

The propagator factors must be kept *inside* the same coordinate integral.
With this convention the single-fermion-loop two-chord functional is

\[
\begin{split}
\Gamma_{\rm two\ chord}[G]
=\sum_{A,B}\int\prod_{j=1}^4d^nx_j\,
\bigg\{&\frac12\Delta_A(x_1-x_2)\Delta_B(x_3-x_4)
\operatorname{tr}\big[\Gamma_AS_{12}\Gamma_AS_{23}
\Gamma_BS_{34}\Gamma_BS_{41}\big]\\
&+\frac14\Delta_A(x_1-x_3)\Delta_B(x_2-x_4)
\operatorname{tr}\big[\Gamma_AS_{12}\Gamma_BS_{23}
\Gamma_AS_{34}\Gamma_BS_{41}\big]\bigg\}.
\end{split}
\tag{3}
\]

Here \(S_{ij}=S_G(x_i,x_j)\). The weights \(1/2,1/4\) follow from the
\(+1/4\) in the Euclidean minus-log-determinant and the Wick multiplicities;
they do not yet include a topological projection or its Minkowski sign.
Vector signs remain in the explicitly chosen \(\Gamma,\Delta\).

Equation (3) is a genuine graph functional with all fermion momenta and
boson propagators. It has no external \(M^{-1}\) insertion. Consequently
the scalar and vector endpoint collapses that closed the zero-momentum
mass-phase calculation cannot be imposed on it.

The full effective action also contains the connected cumulants of lower
fermion-loop terms, boson cubic connectors, bosonic two-point insertions,
one-point terms and counterterms. Equation (3) is only the two-chord
single-fermion-loop part. For example, the cumulant of two \(n=2\) terms
has two colored loops. It is not hidden in the coefficients in (3).

## 2. A background expansion retaining every placement

For the local \(G^2\) projection one can use fixed-point gauge about an
origin, with the linear field-strength term

\[
A_\mu^a(x)=\tfrac12x^\nu G^a_{\nu\mu}(0)+\cdots.
\tag{4}
\]

For the two-gluon color-singlet coefficient the background strengths may
be chosen in a common commuting color direction. The final normalization
still uses \(\operatorname{tr}(T^aT^b)=\delta^{ab}/2\).
Let \(\mathscr W_G\) denote the Dirac perturbation from (4). In operator
notation, or equivalently with all intermediate coordinates integrated,

\[
S_G=S_0-S_0\mathscr W_GS_0
+S_0\mathscr W_GS_0\mathscr W_GS_0+O(G^3)
\equiv S^{[0]}+S^{[1]}+S^{[2]}+\cdots.
\tag{5}
\]

For each four-segment trace in (3), its coefficient of \(G^2\) has four
terms with one segment \(S^{[2]}\), and six terms with two distinct
segments \(S^{[1]}\). For two independent source components, the ordered
forms are eight same-segment and twelve different-segment terms: twenty
ordered placements. This is an insertion expansion, not a claim that the
physical amplitude has twenty independent diagrams after all symmetries.

Coordinates in \(\mathscr W_G\) must be retained until derivatives of
momentum-conservation distributions have acted on the complete graph.
Replacing each segment by a separately translation-invariant function and
discarding the connecting background phases is not equation (5). This
point matters because the topological term is a total derivative, and a
naive translation-invariant two-gluon vacuum polarization does not extract
its coefficient [1, introduction and section 2].

The executable checks preserve noncommuting matrix order in (5) and compare
the twenty-placement sum with an independent bivariate series product.
This is an exact algebraic check of the representation. It is not yet a
regulated anomalous-Dirac-trace calculation.

## 3. A nonzero term in an actual scalar spin-curvature numerator

Squaring the background Dirac operator separates its mass numerator from
its orbital and spin-curvature parts. Up to the convention-dependent sign
of \(X=(g_s/2)\sigma\cdot G\), the mass-numerator part is

\[
D\,[P^2+D^2-X]^{-1}.
\tag{6}
\]

The piece with two spin-curvature insertions on the same segment has
mass/flavor factor \(DR^3\), where \(R=(p^2+D^2)^{-1}\); the other three
mass-numerator segments have \(DR\). Its spin trace contains
\(\operatorname{tr}(P_R\sigma^{\mu\nu}\sigma^{\rho\sigma})\), whose odd
part can project onto the Levi-Civita tensor. The related two-spin trace
and anomaly normalization occur explicitly in [1, equations 2.9–2.11].

Take the crossed scalar endpoints \((h,G^1,h,G^1)\), with the matrices in
the companion note, and the actual momentum routing

\[
p_1=p,\quad p_2=p+k,\quad p_3=p+k+q,\quad p_4=p+q.
\tag{7}
\]

The neutral boson carries \(q\), the charged boson carries \(k\).
The CP-odd flavor coefficient of the selected spin-curvature term is

\[
\mathcal N_{hG}^{[2,0,0,0]}=
\operatorname{Im}\operatorname{Tr}\left[
C_hDR_1^3C_1DR_2C_hDR_3C_1DR_4\right].
\tag{8}
\]

This retains each physical fermion denominator. It is not a trace of an
arbitrary polynomial word with the momentum dependence omitted.

The exact fixture uses a dense rational isometry with real \(Z\),
fermion masses \((2,3,5,7,11)\), \(v=20\), and
\(p=(1,2),\ k=(3,1),\ q=(-2,4)\), with other Euclidean components zero.
The fermion momentum squares are \((5,25,53,37)\). These values are an
algebra fixture, not the physical reference benchmark. The chosen
\(g=3/5\) gives \(m_G=m_W=6\), and \(m_h=13\) is compatible with a real
positive single-doublet quartic. The code proves that (8) is nonzero and
records its exact rational value; complex conjugation reverses its sign
and an independent mass-eigenstate rephasing leaves it unchanged.

Equation (8) is still only one component. The slash numerators, orbital
background terms, all source placements, orientation/order sums,
counterterms and momentum integrations remain. They can cancel it.
Neither its sign nor its numerical size is a prediction for theta. This
is the same logical boundary retained for the round009 polynomial word,
now tested on a physically derived numerator component.

## 4. Exact next equations and the obstruction

The next step for this subfamily is to insert (5) in (3), evaluate its full
Dirac/color traces in an anomaly-consistent prescription, and reduce the
result to scalar three-loop vacuum integrals:

\[
\mathcal P_{G\widetilde G}\,
\mathcal R_{\overline{\rm MS}}
\left[\Gamma_{\rm two\ chord}^{[2]}+
\Gamma_{\rm connectors}^{[2]}+
\Gamma_{\rm boson\ insertions}^{[2]}+
\Gamma_{\rm multi\ fermion}^{[2]}+
\Gamma_{\rm one\ point+CT}^{[2]}\right].
\tag{9}
\]

Here \(\mathcal P\) extracts the parity-odd local two-field-strength term
before taking the translation-invariant limit; \(\mathcal R\) is the
joint ultraviolet subtraction. Its convention must reproduce the
one-fermion mass-phase anomaly \(-\arg m\) [1]. The finite direct part
cannot be obtained by assigning a guessed bound to the missing kernels.

The currently unresolved ingredients are concrete: anomalous trace and
background-coordinate derivative reduction, the three-loop scalar master
integrals with these masses, all remaining direct topology classes, and
their common counterterm prescription. No expression here supplies the
sum or a uniform bound. The mass-phase closure and the direct functional
representation are therefore kept as separate results.

## Verification

Run `python round_010/strong_cp_matching/verify_direct_representation.py`.
It writes stable `direct_representation_results.json` with the Wick
weights, ordered insertion checks and exact numerator diagnostic. Every
entry labels whether it is an algebra check or a physical matching claim;
the matching-completed flag is false.

## Sources

1. T. Banno, J. Hisano, T. Kitahara and N. Osamura,
   https://arxiv.org/html/2311.07817v2 , sections 1–3, equations 2.9–2.11
   and conclusion. Used for direct-versus-mass distinction, background
   extraction and anomaly normalization.
2. A. Valenti and L. Vecchi,
   https://arxiv.org/html/2105.09122v2 , Appendix B.2, equations 61–68.
   Used only as prior discussion of independent weak direct kernels.
3. G. H. S. Alves and C. C. Nishi,
   https://arxiv.org/html/2506.03257v2 , abstract and sections III–VI.
   Prior functional EFT matching with higher-dimensional threshold
   operators; no three-loop formula is imported.
