# A charge modification removes the leading new-vector/up-Higgs obstruction

**Completed result:** an anomaly-free neutral-SM gauging preserves the benchmark's colored mass and derivative-free tree quality selection while removing the leading unbroken-electroweak new-vector/up-Higgs mass-phase class. The physical 1PI proof uses both an absent linked graph and a separately vanishing logarithmic-determinant product. A separate flavor-path argument excludes direct analytic pure-gluon matching at that exact mixed-up/single-down-spurion order. The associated one-loop kinetic-mixing regeneration is explicitly calculated.

**Limit:** this is a constructive model modification with a completed leading-suborder zero and a completed CP-even one-loop threshold. It is not an evaluation of the old charged-SM model's two-loop coefficient, a total physical theta bound, or a full Physics Commons solution. Broken-electroweak, higher-loop and quality-induced potential shifts remain independent obligations.

## 1. The model change

All original SM fields are made neutral under the two new generators. The new fermion charges are

$$
D_L:(1,1),\ D_R:(0,1),\quad
E_L:(-1,-1),\ E_R:(0,-1),\quad
F_L,F_R:(-1,0).
$$

The scalar charges are unchanged: `X(1,0)`, `chi(4,2)`, `eta_a(2,1)`, and `H(0,0)`. The exact anomaly audit gives zero for all twenty perturbative coefficients. The intended Yukawa/mass links and the forbidden upper-right Nelson–Barr links are unchanged.

Every down-matrix left and right A charge shifts by the same amount, so all 36 bilinear charge differences are identical. With unchanged scalar charges, this proves equality of the gauge-selection conditions for every nonnegative scalar exponent, not merely through a finite dimension. The same holds for the up and isolated exotic blocks. The old fixed-background tree quality certificate therefore transfers under its original assumptions. Scalar-potential operator selection is also unchanged, including its dangerous CP′-breaking operators.

The change is a new physical choice of gauged current. It is not a rotation among the old gauge fields. Neutral νR fields newly permit a real bare Majorana mass; the full lepton-number-violating/multi-fermion catalogue is not claimed unchanged. The broad use of chiral gauge symmetry in Nelson–Barr models is established prior work [1].

Details: [NEUTRAL_GAUGE_EMBEDDING.md](NEUTRAL_GAUGE_EMBEDDING.md).

## 2. Why the leading vector/Higgs class now vanishes

At the stated one-external-Higgs order, new-vector and new-Goldstone vertices act only on down-type singlet species. The only possible mixed-up open word is

$$
U,\ U^\dagger,\ Y,\ V_1,\ V_2.
$$

Both allowed external-Higgs placements leave a fermion bridge immediately after Y. There is therefore no full-theory mixed 1PI mass vertex in this class.

Absence of a 1PI graph alone would not complete a phase calculation. Here the remaining product is also controlled. In the original basis the new-sector 1PI mass correction has zero Q rows, whereas `Lu=diag(c Hu,0)` acts only on Q rows. Thus

$$
L_u\Sigma_{\rm new}=0,
\qquad
\operatorname{Tr}\big[(M^{-1}L_uM)(M^{-1}\Sigma_{\rm new})\big]=0.
$$

This proves the mixed logarithmic-determinant product vanishes separately. The statement includes the complete new Goldstone/longitudinal endpoint structure; no special transverse propagator was selected. Hermitian canonical field normalizations have real positive determinants and must be kept separate or expanded consistently.

The prior arbitrary common-left identity is retained only as an auxiliary check for a matching convention that actually includes that coefficient. It is not used to insert a reducible term artificially into a 1PI mass matrix. The parent identified this distinction during review, and both proof and verifier were revised to make the physical row-support argument primary.

Direct analytic pure-gluon matching at the exact single-down-spurion monomial is separately excluded by unclosed flavor indices. Extra down pairs, external Higgs backgrounds and derivative/dipole operators lie outside that exclusion. This separation is necessary because mass-phase and topological matching need not exhaust one another [2].

Details: [GAUGE_FACTORIZATION.md](GAUGE_FACTORIZATION.md). The old charged-SM gauge danger remains established prior context [3]; its downstream invariant was never an amplitude calculation.

## 3. Kinetic mixing returns at one loop

The exact full Weyl traces are `YA′=2` and `YT=−4`, so a zero renormalized hypercharge-mixing boundary is not an exact symmetry [4]. For the delta=.1, `gY=.36`, `gA′=gT=.01`, `mu=100 TeV` benchmark, the calculated local heavy thresholds are

| Coefficient | One-loop value |
|---|---:|
| ΔK_YA′ | −1.60047161319e−4 |
| ΔK_YT | −2.38686141283e−4 |
| Full Euclidean `2Pi_YA′+Pi_YT` at `P=MF²` | −2.12761073109e−4 |

The last result remains nonzero despite its zero total ultraviolet charge trace. It is independent of the renormalization scale at this order and demonstrates the finite effect of split masses.

This calculation keeps exact heavy singular vectors and includes the light right-handed projector in the full correlator. Its hard zero-momentum part subtracts those same light modes. The coefficients are real and CP even. They restore a mixed-up gauge endpoint with an extra radiative order, but they are **not theta coefficients or theta bounds**. The full momentum kernel is provided; the zero-momentum threshold is explicitly not inserted as a constant into a higher-scale vector graph.

Details: [KINETIC_MATCHING.md](KINETIC_MATCHING.md).

## 4. What is inherited and what remains

With zero leading-order Y/new mixing, the previous tree spectrum and one-loop constant-background potential are unchanged: scalar/gauge/ghost quadratic operators depend on unchanged scalar charges, and fermions enter the one-loop potential through unchanged mass matrices. The prior exact one-loop local-curvature continuation therefore transfers with its original finite conditions and tree-mass loop prescription. This was independently checked by the spectrum agent.

The modified gauge theory still requires quantitative control of:

- The ordinary SM/heavy-fermion broken-EW two-loop sector, which survives the interaction scaling.
- Extra internal EW-vev/Yukawa orders in the new gauge sector.
- The linked higher-order contribution regenerated by kinetic mixing and other genuine multi-loop classes.
- Direct topological, anomaly/Wess–Zumino, derivative and dipole matching beyond the exact excluded monomial.
- CP′-breaking scalar-potential operators and radiative quality insertions, which are not covered by the fixed-background colored-mass certificate.

No numerical sum of these missing terms is represented as an angle bound.

## Reproducibility

Run the following scripts from this directory or by their full paths:

```bash
python verify_neutral_embedding.py
python verify_gauge_factorization.py
python match_kinetic_mixing.py
```

They write `neutral_embedding_results.json`, `gauge_factorization_results.json`, and `kinetic_mixing_results.json`. The first two use exact symbolic/rational checks; the third uses exact kernel moments and 70-digit independent quadrature for the finite integrals. These are internal checks, not external peer review or official Physics Commons acceptance. Primary metadata and the prior project inputs are in `sources.json`; review decisions are in `REVIEW.md`.

The additional `python audit_phase_force.py` independently reproduces the sibling's charged-Goldstone potential coefficient and scale derivative using physical-GeV inputs and a complementary-dilogarithm implementation. It writes `phase_force_audit_results.json` and requires the companion weak-flavor verifier and phase-force result file. It is a cross-review of that scoped potential result, not an additional gauge or theta claim.

[1] Asadi et al., Phys. Rev. D 107 (2023) 115012, https://doi.org/10.1103/PhysRevD.107.115012 .

[2] Banno et al., JHEP 02 (2024) 195, https://arxiv.org/html/2311.07817v2 .

[3] Schwichtenberg, Tremper, Ziegler, EPJC 78 (2018) 910, section 4.2, https://doi.org/10.1140/epjc/s10052-018-6388-6 .

[4] Luo and Xiao, Phys. Lett. B 555 (2003) 279–286, equations (22)–(23), https://arxiv.org/pdf/hep-ph/0212152 .
