# A scoped zero for a neutral-scalar/up two-loop class

**Result:** in the unbroken-electroweak, one-external-Higgs Yukawa vertex, a class with exactly two up-type Yukawa vertices, one down-type Higgs Yukawa vertex and two neutral-scalar Yukawa vertices has no independent mixed contribution to the mass-determinant phase. Its neutral-scalar correction is separated from the up correction by a fermion bridge. Keeping the full heavy/light mass block, including that bridge, gives a common left factor whose determinant is real near the identity. The associated mixed log-det term cancels exactly.

This is a diagram-topology and determinant statement for a specified coupling monomial. It is not a theorem eliminating every two-loop contribution to strong CP.

## 1. Hypotheses

The assumptions are:

* The gauge symmetry is unbroken, with one external Higgs-doublet field and no additional Higgs-background vev insertions. The light up and doublet fermions are massless before this external field is inserted.
* The relevant Yukawa vertices are one `Y` connecting `Q_L` to any down-type right-handed singlet, two up vertices `U,Udag`, and two neutral-scalar vertices `S`. Heavy singlet masses and singlet mixing are retained exactly in propagators or full matrix blocks.
* The neutral scalars couple to down-type singlet fermions and do not couple directly to `Q_L` or `u_R`. This holds for the renormalizable `X,eta` vertices of the stated UV model.
* No scalar-Higgs connecting portal, gauge line, additional down-Higgs Yukawa vertex, or higher-dimensional coupling is included in this monomial. Scalar/Higgs interaction vertices are separate graph classes.
* One uses a common regulator and includes counterterm insertions, the lower-order products in the logarithm of the full determinant, and the same infrared subtraction in the full and effective descriptions.

The final determinant identity is algebraic; it does not require the heavy masses to be degenerate, an expansion in `f/MF`, or diagonal scalar couplings.

## 2. Open-chain topology

Combine all down-type singlet states into a species `D`, with their chiral mass/mixing propagators left implicit. Along the open fermion chain, the allowed species transitions are

$$
U:Q\to u,\qquad U^\dagger:u\to Q,\qquad
Y:Q\to D,\qquad S:D\to D.
$$

With both neutral-scalar vertices on this chain, the only allowed word from an external `Q` to an external `D` is

$$
\boxed{U,\ U^\dagger,\ Y,\ S,\ S.}
$$

The conjugate orientation is the reversed description of the same chain. A neutral scalar cannot be inserted between the up vertices, and after the single `Y` vertex no vertex can return to `Q`.

The up vertex supplies an `H*` leg; the conjugate up and down vertices supply `H` legs. The external `H` can therefore be at `Y` or at `Udag`. In the first placement the Higgs chord joins `U` to `Udag`, producing the ordinary left-leg up correction. In the second it joins `U` to `Y`, producing the ordinary up correction to the down Yukawa vertex. In both placements the neutral-scalar chord joins the final two vertices, entirely to the right of `Y`.

Cutting the fermion line immediately after `Y` disconnects the neutral-scalar subgraph. No Higgs or neutral-scalar line crosses that cut. The momentum on the bridge is the external right-fermion momentum, not an independently integrated scalar-loop momentum. Thus retaining a heavy propagator on the bridge does not turn the two subgraphs into a linked two-loop integral.

If one neutral-scalar Yukawa lies on a closed singlet tadpole loop, the open word is `U,Udag,Y,S`; the same bridge separates the tadpole-induced singlet mass correction. If both up vertices instead form a closed up/doublet loop, their flavor factor is `Tr(Yu Yu†)`, and their Higgs two-point correction is real. They do not generate the nontraced `Hu` flavor structure under discussion. A closed scalar component with neither scalar vertex on the open component would be disconnected in the absence of an additional connecting interaction.

## 3. Why retaining the heavy bridge gives zero

Let $\mathcal M_S$ denote the full down-type mass matrix including the scalar-only correction at the chosen order, and keep the three `Q_L` rows and all heavy-singlet rows. The up correction multiplies every down-Higgs column by the same left matrix. Its form is

$$
\mathcal M_{uS}=\mathcal L_u\mathcal M_S,\qquad
\mathcal L_u=\begin{pmatrix}1+cH_u&0\\0&1_{\rm heavy}\end{pmatrix},
\qquad H_u=Y_uY_u^\dagger.
$$

The coefficient $c$ is the common regulated up-vertex/normalization coefficient appropriate to the selected subgraphs. It is real for Euclidean subtraction; `Hu` is Hermitian. To the perturbative order at issue, $\arg\det\mathcal L_u=0$. Therefore

$$
\arg\det\mathcal M_{uS}=\arg\det\mathcal M_S,
$$

and the mixed up/scalar determinant phase vanishes. An auxiliary nonzero Higgs background may be used solely to define an invertible mass determinant and then expanded to first order; this is not the addition of internal vev insertions to the graph class.

The mixed cancellation can also be displayed directly. Write

$$
\mathcal M=\mathcal M_0+s\Sigma+uL\mathcal M_0+usL\Sigma.
$$

Then the coefficient of `us` in `log det M` is

$$
\begin{split}
&\operatorname{Tr}(\mathcal M_0^{-1}L\Sigma)\\
&-\frac12\operatorname{Tr}\left[
(\mathcal M_0^{-1}L\mathcal M_0)(\mathcal M_0^{-1}\Sigma)
+(\mathcal M_0^{-1}\Sigma)(\mathcal M_0^{-1}L\mathcal M_0)
\right]=0,
\end{split}
$$

by trace cyclicity. This is valid for an arbitrary invertible full matrix and arbitrary `Sigma`. It does not discard off-diagonal heavy/light mass corrections. For a strict scalar mass insertion confined to heavy-left rows, `L Sigma=0` and both expressions already vanish; retaining normalization corrections gives the more general product identity above.

The cancellation must be implemented with identical regulated subgraphs. Calling a heavy-line-reducible graph “irrelevant” and dropping its corresponding determinant term would be an invalid shortcut. Likewise, an isolated inverse-Yukawa contraction can be complex even though the full mixed phase is zero.

## 4. How this zero is evaded

Two additional down-Higgs vertices permit return from the singlet sector to `Q` and hence a genuinely linked topology. For example,

$$
U,\ U^\dagger,\ Y,\ S,\ Y^\dagger,\ Y,\ S
$$

has an allowed singlet/doublet path. With an external Higgs at `Udag`, Higgs chords from the first up vertex to the later down vertex and from the earlier down vertex to the conjugate down vertex can overlap the neutral-scalar chord. This is a permitted connected topology, not a calculated nonzero amplitude.

For trilinear Yukawa vertices with one external Higgs, the initial five-vertex graph has four internal fermion propagators and two boson propagators, so $L=6-5+1=2$. Adding a down-Yukawa pair adds two vertices, two internal fermion propagators and one Higgs propagator, giving three loops. Replacing two Higgs legs by background vevs instead removes that extra propagator and permits a two-loop but vev-suppressed graph. Such graphs are explicitly outside this zero.

Scalar-Higgs portal vertices also connect the two sectors without that additional down-Yukawa pair. They include the massive-Higgs kernel studied in this directory. New-vector graphs, internal Higgs vevs, additional Yukawa pairs, higher-dimensional operators and their topological matching all require separate analysis.

The result removes one proposed independent leading class from the next-step list. It does not establish that the portal, vev-suppressed or higher-loop contributions are harmless.

## Verification

`verify_neutral_factorization.py` enumerates the allowed fermion words and checks the bridge in both external-Higgs placements. It also checks the exact block determinant identity symbolically and supplies an exact complex-matrix example in which the isolated mixed trace is complex but its log-det subtraction cancels. The source of the proof is the explicit field-content assumptions above and elementary matrix algebra; no universal literature cancellation is imported.
