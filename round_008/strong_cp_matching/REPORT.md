# Strong-CP matching: completed scalar coefficient and a mixed-singlet cancellation

**12 December 2026. Willy Nilsson directed; ChatGPT performed the research, derivation, implementation and internal review.**

The completed new calculation is the MSbar zero-momentum quark mass-phase contribution from the four real SM Higgs components, retaining the exact three-up/six-down fermion spectrum. It gives

\[
\Delta\theta^{(2)}_{\mathrm{mass},H}=+6.21659143580856\times10^{-27}.
\]

The result uses actual two-loop functions and all relevant scalar-Yukawa self-energy topologies. The one-loop determinant product vanishes by a Hermiticity identity. Diagonal scalar-insertion terms have real inverse-mass traces; both scalar-cubic terms are retained explicitly. The quark masses are the original common-scale tree parameters, and the Higgs mass parameter is125 GeV.

The full calculation passes 50-, 80- and 110-decimal-digit repetition, CP conjugation, independent mass-state rephasings, real-weak-matrix, unitary-reference and up-degeneracy tests, as well as an explicit renormalization-scale check. Thirteen recorded master-integral fixtures were actually evaluated using a separately compiled official TSIL library. The derivation and convention audit are in [GAUGELESS_MASS_PHASE.md](GAUGELESS_MASS_PHASE.md).

A further calculation adds all eight real singlet fluctuations in the theory with both new gauge couplings also set to zero. It includes the two physical massless global Goldstones, six massive singlet modes, all mixed charged-Higgs/singlet M/V self-energy terms and their one-loop determinant cross term. Its complete kernel sums tend to zero with increased precision. The crossed topology and determinant product have exact support zeros. The nested cancellation now has an exact polynomial/Frechet proof and an independent comparison of nonzero coefficient arrays; see [MIXED_SINGLET_SCALARS.md](MIXED_SINGLET_SCALARS.md) and its linked symbolic certificate.

These are results for a specified radiative **mass phase**. Finite-gauge vector/Goldstone contributions and direct topological matching remain outside the calculation. Neither a complete physical strong-angle bound nor a full landmark solution is claimed.

## Reproduction

Run `python verify_gaugeless_mass_phase.py` for the completed scalar coefficient and `python verify_singlet_mass_phase.py` for the mixed-singlet numerical calculation. The scripts use local inputs and no network. The output files are `gaugeless_mass_phase_results.json` and `singlet_mass_phase_results.json`. The latter retains the numerical evidence and links the separate exact proof. Run `python verify_mixed_kernel_map.py` for the independent nonzero-component comparison, producing `mixed_kernel_map_results.json`.
