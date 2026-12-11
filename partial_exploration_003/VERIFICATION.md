# Round 003 verification record
Actual successful public run: https://github.com/WillyNilsson/physics-landmark-research/actions/runs/48828630549
Commit 2a62e55d58b3c59098ad550e528d1fd753741e16; job 150136638930; conclusion success.
Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. The retrieved log lists each of the following declarations as depending only on [propext, Classical.choice, Quot.sound]:

- PartialExploration003.moment_polynomial
- PartialExploration003.moment_minorant
- PartialExploration003.low_mean_margin
- PartialExploration003.high_mean_margin
- PartialExploration003.pair_discriminant_bound
- PartialExploration003.two_band_geometry
- PartialExploration003.chosen_geometry
- PartialExploration003.cap_certificate
- PartialExploration003.two_band_margin
- PartialExploration003.log_two_rational_seed

Log conclusion: PASS: all ten declarations compiled and audited.
The later manuscripts and Python diagnostics are separate analytic and local computational evidence; no claim that this CI run formalized or independently checked the full operator proofs. The local exact fraction checks, 399 scalar quadratures and 235 high-precision response integrals passed. The two public scripts reproduce the mathematical diagnostics, with shorter output handling than the local versions.
