# A neutral-SM re-embedding of the benchmark gauge symmetry

**Result.** There is an anomaly-free modification of the gauged currents that leaves the scalar charges, colored mass texture, and derivative-free tree quality selection unchanged, while removing every original Standard Model endpoint of the two new gauge fields. At a zero-hypercharge-mixing renormalized boundary, this removes the leading linked new-vector/up-Higgs mass-phase class by a topology and determinant identity. It is a different physical gauging, not a basis relabeling of the old theory. It does not establish a total strong-angle bound.

The associated graph proof is in `GAUGE_FACTORIZATION.md`. One-loop regeneration of kinetic mixing is calculated separately in `KINETIC_MATCHING.md` and `match_kinetic_mixing.py`. The generic use of a chiral gauge symmetry in a Nelson–Barr construction is prior work, including Asadi, Homiller, Lu and Reece [1]. No claim of historical priority is made for neutral Standard Model charges or gauge-protected Nelson–Barr textures.

## 1. Charges and unchanged mass links

Keep the gauge group `SM × U(1)_A′ × U(1)_T`, the fermion representations, and all scalar fields of the previous benchmark. Use physical left/right charges, rather than charge-conjugated left-Weyl notation:

| Field | SM representation | A′ | T |
|---|---|---:|---:|
| All SM fermions, including the optional three νR | Usual | 0 | 0 |
| D_L | (3,1,−1/3) | 1 | 1 |
| D_R | (3,1,−1/3) | 0 | 1 |
| E_L | (3,1,+1/3) | −1 | −1 |
| E_R | (3,1,+1/3) | 0 | −1 |
| F_L,F_R, two families | (3,1,−1/3) | −1 | 0 |
| H | (1,2,+1/2) | 0 | 0 |
| X | (1,1,0) | 1 | 0 |
| χ | (1,1,0) | 4 | 2 |
| η1,η2 | (1,1,0) | 2 | 1 |

The old-to-new assignment can be written `A′=A−Btilde`, where `Btilde=3(B−L)` on the SM fields, `Btilde=1` on D,F, `Btilde=−1` on E, and zero on all scalars. This notation expresses the charge construction. `Btilde` was not an additional gauged generator in the old model, so the change alters interactions with physical gauge fields.

Every intended colored mass/Yukawa link remains gauge invariant:

$$
\bar Q_L H Y_d d_R,
\qquad
\bar Q_L\widetilde H Y_u u_R,
\qquad
\lambda_D X\bar D_LD_R,
\qquad
\lambda_E X^*\bar E_LE_R,
$$

$$
\bar D_L(G_a\eta_a)F_R,
\qquad
\bar F_L H_F X^*d_R,
\qquad
\bar F_LM_FF_R.
$$

The forbidden renormalizable colored links remain forbidden. In particular, there is no `Q_L H D_R`, `Q_L H F_R`, `D_L d_R` singlet Yukawa, or `F_L D_R` singlet Yukawa. The exhaustive one-scalar/bare-mass catalogue is checked in `verify_neutral_embedding.py`. The T charges and the parity left by the χ background are unchanged.

There is a genuine change outside the colored mass sector: neutral νR fields can now have a real bare Majorana mass. The full lepton-number-violating or multi-fermion operator catalogue is not claimed to be identical. No new colored mass term follows from this permission.

## 2. Anomaly cancellation

The SM fermions are neutral under both new generators. Their usual SM anomaly cancellation and the even number of SU(2) Weyl doublets are unchanged. The F fermions are vectorlike under the complete gauge group.

The D and E physical charge assignments are opposite under every abelian factor, including hypercharge, at each chirality. Their contributions therefore cancel pairwise for all cubic abelian anomalies, mixed abelian anomalies, mixed nonabelian/abelian anomalies and gravitational/abelian anomalies. This includes the potentially overlooked `Y A′ T`, `A′² T` and `A′ T²` sums.

The verifier does not rely only on this argument. It sums all twenty independent perturbative anomaly coefficients for the full old and new field content using exact rational arithmetic: ten abelian cubic coefficients, three gravitational, three SU(3) mixed, three SU(2) mixed and the SU(3) cubic coefficient. Every sum is zero. It also checks the twelve SU(2) Weyl doublets counted with color and generation multiplicity.

## 3. All-degree colored-bilinear selection is identical

For every left/right field entering the six-state down matrix, the change in A is the same, namely −1. Therefore each of its 36 bilinears obeys

$$
q_{A',L}-q_{A',R}=q_{A,L}-q_{A,R},
\qquad q_{T,L}-q_{T,R}\ \text{unchanged}.
$$

The Higgs and all singlet scalar charges are also unchanged. For an arbitrary scalar monomial

$$
X^{n_X}(X^*)^{\bar n_X}\chi^{n_\chi}(\chi^*)^{\bar n_\chi}
\eta_1^{n_1}(\eta_1^*)^{\bar n_1}
\eta_2^{n_2}(\eta_2^*)^{\bar n_2},
$$

the two gauge-invariance equations for a given down-matrix entry are exactly the same before and after the modification, for all nonnegative integer exponents. The up mass entries have the same property. In the isolated E block both chiral charges shift by +1, again preserving the difference.

No additional E/down or E/up mass operator is missed by this block argument. Such bilinears have hypercharge differences of 2/3 or 1/3, and Q/E has difference 1/6. A polynomial of the available singlets and Higgs doublet has hypercharge in half-integer units, so none can supply those differences. Colored Majorana bilinears cannot form an SU(3) singlet with these colorless scalars.

The scalar-only and scalar-times-`G Gtilde` charge lattices are literally unchanged. Thus the previous all-degree, derivative-free **fixed-background coefficient-box** quality certificate transfers without changing its inverse mass matrix, weights or tail bound. At the specified δ=.1 point the previously certified number was `1.12521830488e−11` [2]. This is a transfer of an existing tree result; no radiative angle or potential-shift contribution is added to it here.

Gauge invariance alone still permits terms such as `eta1†eta2` and `chi†eta1eta2`. The aligned renormalizable scalar boundary and its vulnerability to CP′-breaking potential operators remain independent questions. Changing the fermion charges does not protect that boundary.

## 4. Spectrum and deformation

At zero renormalized Y/new kinetic mixing, the tree gauge masses depend only on unchanged scalar charges and vevs. The scalar Hessian and all colored mass matrices are unchanged. Hold newly permitted lepton-sector parameters at the same specified boundary values, zero where absent in the original spectrum calculation. The complete one-loop constant-background potential of round006 then depends on the same scalar/gauge/ghost quadratic matrices and the same fermion masses; fermion gauge charges do not enter that one-loop scalar determinant separately. Consequently the prior zero-mixing one-loop local-curvature result and its exact δ continuation apply at the identical specified renormalized boundary and finite conditions [3]. This transfer was independently checked by the spectrum agent.

This does not transfer two-loop scalar potentials, gauge running, collider constraints, pole masses, or a full RG trajectory. Those depend on the changed currents. In particular, kinetic mixing is regenerated.

## 5. The unavoidable mixing qualification

Including multiplicities but no chirality sign in the product of two charges,

$$
\sum_{\rm Weyl}Y A'=2,
\qquad
\sum_{\rm Weyl}Y T=-4.
$$

The one-loop additive kinetic-mixing beta function therefore does not vanish. The direction `2A′+T` has zero total ultraviolet trace, but its split-mass finite threshold is nonzero; the other independent direction also remains. The explicit current-correlator calculation keeps the exact heavy mixing and the light right-handed projector. Setting the renormalized mixing to zero at one scale is a specified boundary condition, not an all-orders symmetry statement [4].

The important loop-order consequence is limited but useful: in this new gauging, the leading upstream Q/u/H endpoint is absent at tree level. Its reappearance through one-loop kinetic mixing has an additional radiative order. A freely chosen unsuppressed finite kinetic-mixing coefficient would invalidate that counting.

## Sources and verification

1. P. Asadi, S. Homiller, Q. Lu, M. Reece, *Chiral Nelson-Barr models: Quality and cosmology*, Phys. Rev. D 107 (2023) 115012. https://doi.org/10.1103/PhysRevD.107.115012 . General chiral gauged Nelson–Barr construction is prior art; its charge table is not presented as this benchmark's calculation.
2. `../../round_006/strong_cp_deformation/DILATION_QUALITY_WINDOW.md` and its checked all-degree coefficient-box output.
3. `../../round_006/strong_cp_spectrum/COUPLING_HOMOTHETY.md`, section 6. This is a local, truncated one-loop curvature result with tree masses inside loop functions and specified finite conditions.
4. M. Luo, Y. Xiao, *Renormalization Group Equations in Gauge Theories with Multiple U(1) Groups*, Phys. Lett. B 555 (2003) 279–286, equations (22)–(23). https://arxiv.org/pdf/hep-ph/0212152 .

Run `python verify_neutral_embedding.py`. The output is `neutral_embedding_results.json`.
