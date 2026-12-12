# The leading neutral-SM new-vector/up-Higgs class has zero mass phase

**Completed statement.** For the neutral-SM re-embedding, the unbroken-electroweak Yukawa sector with one external Higgs, two up Yukawas, one down-Higgs Yukawa and one new-vector exchange has no independent mixed logarithmic-determinant phase. The statement includes the associated new Goldstone, longitudinal, counterterm and singlet-tadpole contributions. It is valid for exact heavy masses and mixing and arbitrary real mixing between the two new vectors. It assumes zero tree/leading-order hypercharge–new mixing and no additional Higgs-connecting scalar interaction in this monomial.

The result removes a leading class that was genuinely allowed in the old charged-SM gauging. It does not claim that its old coefficient vanishes. New-gauge/up-Higgs contributions in charged-SM Nelson–Barr models are known prior work [1]. The all-momentum charge invariant found in round006 remains an allowed downstream invariant even after this charge change; the missing upstream gauge endpoint is what matters here.

## 1. Precise coupling and background order

Use the original interaction basis before electroweak breaking. Heavy singlet mixing is exact, and all down-type singlet propagators are grouped into species D. Retain one external down-Higgs vertex and no additional internal electroweak-vev insertions. The relevant transitions are

$$
U:Q\to u,\qquad U^\dagger:u\to Q,
\qquad Y:Q\to D,
\qquad V:D\to D.
$$

In this basis Q, u and H have zero new charge. There are no tree vertices `V Q Q`, `V u u`, `V H H`, or `V V H H`. Two different new-vector endpoint matrices and mixed new-vector propagators are allowed. There is no assumption of universal charge within D.

The vector propagator may be evaluated in any consistent Rξ gauge. The proof never chooses a special numerator or discards its longitudinal part.

## 2. Exhaustive open-chain topology

The only allowed fermion word from an external Q to an external D is

$$
U,\ U^\dagger,\ Y,\ V_1,\ V_2,
$$

up to interchange of the two vector labels. The external H can sit at Y or at the conjugate up vertex. The internal Higgs chord then joins U to `Udag` or to Y, respectively. In either case both ends of the vector chord are strictly after Y.

The fermion line immediately after Y is therefore a bridge: cutting it separates the complete new-vector correction from the up/Higgs subgraph. No boson chord crosses the cut. The bridge carries the external right-fermion momentum; its possible heavy mass does not turn it into a linked two-loop momentum integration.

This is the same determinant-factorization structure established for singlet-only neutral scalar exchange in round005 [2], now justified for a complete new gauge multiplet by its changed endpoint charges. It is not inferred from a selected flavor invariant.

## 3. Goldstone, longitudinal and one-point completeness

For a physical new vector r, let `Q_L^r,Q_R^r` include its real gauge coupling and generator coefficients. Its eaten-Goldstone Yukawa matrix is proportional to

$$
Y_{G_r}=\frac{i}{m_r}(Q_L^r\mathcal M-\mathcal M Q_R^r).
$$

For both original generators, the first three Q rows of the mismatch are exactly zero in the full six-state matrix. The up block is also zero. This follows directly from zero Q/up charges and the fact that the only nonzero original Q-row masses are to the neutral original dR states. Every real physical vector/Goldstone linear combination has the same property. Thus new Goldstone exchange also lies entirely on the singlet side of the bridge.

Longitudinal numerator tensors cannot change this endpoint restriction. Abelian ghosts have no fermion vertex. Gauge/Goldstone/ghost one-point subgraphs that shift a singlet vacuum or mass can be kept as general singlet corrections on that same side. With no H–singlet portal in the specified monomial, no ghost or scalar-gauge vertex can connect them to the up/Higgs component. In a tadpole-free scheme their equivalent one-point contributions are included through the counterterms.

The proof consequently covers the full set of gauge-fixing partners of this class, rather than just a transverse vector graph. It does not include unrelated physical-scalar portal graphs or gauge effects with additional internal electroweak vevs.

## 4. The 1PI mass coefficient and its determinant product

First use the full-theory 1PI mass/self-energy convention, before canonical field normalization. A one-loop new-vector mass self-energy has zero original-Q rows because its external left gauge vertex is zero. Its Goldstone counterpart has the same row support because the original-Q rows of the Goldstone Yukawa vanish. Singlet tadpole-induced mass shifts likewise have no Q row. Therefore the full new-sector chirality-changing correction obeys

$$
\Sigma_{\rm new}=\begin{pmatrix}0&0\\ *&*\end{pmatrix}
$$

in the original Q/heavy-left block decomposition. The up correction multiplies the Q rows by a common matrix

$$
L_u=\operatorname{diag}(cH_u,0_{\rm heavy}),
\qquad H_u=Y_uY_u^\dagger,
$$

where c is the real Euclidean up vertex/normalization coefficient. Hence

$$
L_u\Sigma_{\rm new}=0.
$$

The graph classification above gives no mixed 1PI two-loop mass vertex at this monomial: the allowed diagram has a fermion bridge. It would be incorrect to insert its reducible product as an independent 1PI mass correction. The actual lower-order logarithmic-determinant product is separately zero:

$$
\begin{split}
-\frac12\operatorname{Tr}\big[
(\mathcal M_0^{-1}L_u\mathcal M_0)(\mathcal M_0^{-1}\Sigma_{\rm new})
+(\mathcal M_0^{-1}\Sigma_{\rm new})(\mathcal M_0^{-1}L_u\mathcal M_0)
\big]
=-\operatorname{Tr}(\mathcal M_0^{-1}L_u\Sigma_{\rm new})=0.
\end{split}
$$

Thus absence of a linked 1PI graph and the required product subtraction both have explicit justifications. Placing the external H at the conjugate up vertex does not evade this argument: the internal Higgs still ends at Y, the bridge remains immediately after Y, and no new-sector vertex can supply an external Q row.

Canonical normalization should be handled separately. Its left and right Hermitian positive field matrices have real positive determinants, so they cannot introduce a mass phase. If they are expanded into a mass coefficient, their actual cross products must be retained.

### Auxiliary identity for a factorizable/reducible convention

Some amputated matching conventions retain a full reducible/common-left coefficient. If that coefficient actually has the form

$$
\mathcal M=\mathcal M_0+s\Sigma+uL_u\mathcal M_0+usL_u\Sigma.
$$

then the coefficient of `us` in the logarithm is

$$
\begin{split}
&\operatorname{Tr}(\mathcal M_0^{-1}L_u\Sigma)\\
&-\frac12\operatorname{Tr}\left[
(\mathcal M_0^{-1}L_u\mathcal M_0)(\mathcal M_0^{-1}\Sigma)
+(\mathcal M_0^{-1}\Sigma)(\mathcal M_0^{-1}L_u\mathcal M_0)
\right]=0.
\end{split}
$$

Trace cyclicity proves this auxiliary identity for arbitrary invertible `M0` and arbitrary Σ. Equivalently,

$$
\det\mathcal M=\det(1+uL_u)\det(\mathcal M_0+s\Sigma)
$$

to the specified mixed order. The first determinant is real and positive near the perturbative identity. This is a useful check on a convention that actually produces the common-left coefficient. It is not a license to add `Lu Sigma` to a 1PI matrix. No inverse-Yukawa imaginary contraction may be retained while dropping its product subtraction.

An auxiliary nonzero Higgs value can define the invertible full determinant, followed by expansion to first order in the external Higgs. That procedure does not insert additional vevs into internal propagators. The same regulated up subgraph must be used on both sides, including dimensional terms multiplying poles, UV counterterms and matching EFT infrared terms. Nothing here requires calling a scaleless integral zero.

The verifier checks the primary row-supported 1PI statement separately. It also gives an auxiliary arbitrary-matrix example in which both the direct mixed trace and its subtraction are `−15/13+49i/13`, while the complete factorizable coefficient is exactly zero.

## 5. Adjacent flavor classes at this leading order

If the up Yukawas lie on a closed loop, the factor is `Tr(Hu)`, which is real. It cannot supply the untraced mixed spurion. Gauge-only and down-Higgs-only corrections remain within the pure-down CP′ sector of the aligned benchmark: the same vectorial rephasing that makes the full down matrix real commutes with the new gauge charges. They therefore do not create an angle by themselves.

An up-mass correction with one external Yu and a down-Higgs/new-vector subgraph has the form `F_down Yu` at that Yukawa degree. Its determinant trace removes the single Yu. In the real-down basis the remaining coefficient is CP even, so its trace cannot give a mass phase. Extra unpaired up spurions would be a different Yukawa/loop order. This observation does not remove the ordinary broken-electroweak charged-current contributions with internal fermion masses.

## 6. Direct topological matching is a separate argument

Use the same light-field basis above and below threshold, before any anomalous light rephasing, and define hard Wilson coefficients by an expansion analytic in light Yukawas and extra Higgs backgrounds. A hard pure-gluon coefficient must close every light-flavor index.

At zero down-Yukawa degree, the two-up-vertex component cannot connect to the CP-violating singlet component: no new-vector endpoint exists on Q, u or H. At the single-down-spurion order of the mass-phase class, the Q-to-D transition cannot be closed. An additional conjugate down spurion is required; the analytic hard coefficient cannot provide an inverse light Yukawa to replace it.

Thus a separate direct hard pure-gluon coefficient at the exact mixed-up, single-down-spurion monomial is absent. This is a closed-path/flavor-index argument, not an inference from the mass determinant. Direct terms with extra down pairs or external Higgs backgrounds, dipole operators and their later threshold matching are not covered. The distinction matters because a chosen loop-corrected mass determinant does not generally exhaust the topological matching [3].

## 7. What regenerates a linked contribution

The one-loop mixed-current polarization is nonzero. Its full-theory Weyl charge traces are `YA′=2` and `YT=−4`, and the finite mass-splitting threshold is calculated in the companion note. A leading-order zero mixing boundary is consistent as a renormalized condition at one scale, but not stable as an exact zero under running.

An induced upstream gauge/Higgs coupling through this one-loop polarization restores the linked mixed-up graph with one additional radiative order. A one-loop graph containing a mixing counterterm but no up pair is still pure-down CP′ even; it does not circumvent this counting. We make no numerical strong-angle estimate by inserting a guessed logarithm into the old charged-SM formula.

Additional down-Higgs pairs can return a singlet fermion to Q. Their Higgs legs add another loop when quantum, or preserve two loops when replaced by internal vevs. The latter are precisely among the remaining broken-electroweak terms. Higher-dimensional scalar-potential terms can also shift the aligned vacuum and invalidate pure-down CP′; the companion quality work treats that independent issue.

## Sources, checks and limits

1. J. Schwichtenberg, P. Tremper, R. Ziegler, *A grand-unified Nelson–Barr model*, EPJC 78 (2018) 910, section 4.2, equation (4.11). https://doi.org/10.1140/epjc/s10052-018-6388-6 . Their estimate has an explicit upstream `g_qq`; it is not used as a coefficient for this model.
2. `../../round_005/strong_cp_electroweak/NEUTRAL_EXCHANGE_ZERO.md`. The present result supplies the charge/anomaly and Goldstone requirements needed to apply that algebraic structure to new gauge fields.
3. T. Banno, J. Hisano, T. Kitahara, N. Osamura, *Closer look at the matching condition for radiative QCD theta parameter*, JHEP 02 (2024) 195. https://arxiv.org/html/2311.07817v2 .

Run `python verify_gauge_factorization.py`. It checks every allowed word and external-Higgs placement, both Goldstone mismatch matrices, the common real-down gauge basis, the exact determinant identity and the separate closed-path condition. These checks do not compute the omitted broken-EW or higher-loop coefficients. The full physical angle remains unbounded by this result alone.
