# The finite-radius one-loop vacuum gap is closed for the stated truncation

The new result combines the complete renormalizable one-loop effective potential with every classical higher-dimension potential operator in the previous coefficient box. It proves a unique nearby local minimum over the entire coherent parameter interval 0.1 <= delta <= 1. The certificate uses exact rational intervals and inequalities, including enclosures of its central spectral calculation. It therefore supplies the previously missing uniform neighborhood argument rather than relying on positivity at a single point.

The weighted contraction is below **0.371497**, and the self-map radius is below **0.524435**, in an anisotropic seven-coordinate box. The maximum relative Higgs displacement is below **5.242218e-6**; the X displacement is below **6.251174e-10**, chi below **7.841046e-12**, and either eta modulus below **1.148361e-9**. The all-degree tree-quality angle bound over this vacuum remains below **1.125219e-11**.

The key mathematical ingredient is a relative third-derivative bound for the trace function Tr[A²(log A-cI)]. If -rA <= G <= rA, the third derivative in Hermitian directions E,F,G is bounded by 2r||E||F||F||F. Its proof uses the standard operator convexity of x log x and a homogeneity identity. The absence of an inverse smallest-mass factor makes a rigorous bound feasible despite very light fermions and heavy messenger states.

The up mass matrix is now the literal rational O diag(yu) O^T used by the physical weak-flavor branch. No exact orthogonality of the rounded O is assumed. The finite renormalization conditions are the same functional conditions as before, reevaluated for this exact input. The independent audit explicitly corrects the older nominal up-singular-value specification before comparing.

The full twelve-real-scalar implementation from round006 independently reproduces the new block calculation at two off-shell complex scalar points to below 6.242e-34 in MF^4 units. Its independent center derivative calculation agrees with the decimal JSON display to below 2.087e-18. These numerical audits check implementation and normalization; the existence and curvature result follows from the rational certificate and the written inequalities.

## Exact boundary of the result

The certified potential is V0 + V1 evaluated with renormalizable tree fluctuation matrices + its declared finite one-loop counterterms + the classical all-degree quality potential. It excludes quality insertions inside V1. It also excludes the full two-loop vacuum, total radiative theta, generic ultraviolet renormalizable alignment-breaking boundaries, pole masses, running/refitting and global vacuum selection. The result uses background-field R-xi with xi=1 and zero hypercharge/new mixing at one scale, not a renormalization-group invariant zero-mixing claim.

## Reproduction

Run `python verify_quantum_basin.py` first. It writes `quantum_basin_results.json`, including exact fractional upper bounds for the contraction, self-map and coordinate envelope. Then run `python audit_quantum_basin.py`, which reads that fresh output and writes `quantum_basin_audit_results.json`. The audit must run after the proof program in automated reproduction.

The complete derivation, all assumptions and exact-error chain are in [ONE_LOOP_QUALITY_BASIN.md](ONE_LOOP_QUALITY_BASIN.md). The source list and specific uses are in [sources.json](sources.json).

**Credit:** Willy Nilsson directed the research. ChatGPT performed the derivation, implementation and research. Internal independent-agent review is distinct from external acceptance. No full landmark solution or historical novelty certification is claimed.

## Additional exact mixed-class zero

The peer audit of the parallel scalar-Yukawa calculation led to a separate exact result: every mixed charged-Higgs/new-singlet nested fermion-insertion contribution vanishes at the aligned all-gauge-zero point. The proof reduces the outer X vertex to a quadratic polynomial in the real down mass-square matrix times the D projector; all remaining chi/eta outer vertices vanish by their matrix support. The resulting trace annihilates every divided-difference kernel. The associated one-loop determinant cross term also vanishes by projector support. See [MIXED_NESTED_ZERO.md](MIXED_NESTED_ZERO.md) and run `python verify_nested_resolvent_zero.py`. This scoped zero excludes quality-induced misalignment and finite-gauge matching.
