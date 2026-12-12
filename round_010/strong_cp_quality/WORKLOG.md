# Worklog: finite scalar quality at the one-loop vacuum

Date: 12 December 2026. Research directed by Willy Nilsson. Work by
ChatGPT, GPT-6 Astra Pro. This records the substantive local derivation
and checks; it is not a complete conversation or tool transcript.

1. Read the frozen round009 report, continuation obligations, reference
   scalar-theta proof and verifier, and scalar-quality one-loop vacuum
   proof and verifier. Retained all earlier rounds unchanged.
2. Identified an exact vectorial rephasing of the two light/F pairs and
   constant rotations of the two eta fluctuation planes. These make the
   shifted renormalizable mass matrix real and return the neutral
   Yukawa vertices to their reference real/imaginary parity.
3. Derived the positive two-sided diagonal factorization of the real
   shifted mass matrix. Derived the paired singular-vector equations
   and an eight-dimensional positive majorant for each eigenvector
   column. This avoids a crude estimate using a heavy absolute error
   divided by the smallest light squared-mass gap.
4. Implemented the full moved scalar matrix and finite-insertion
   majorant using the root branch's weighted resolvent theorem. The
   first valid coarse bound was about 3.55e-8. Kept it as a failed
   precision route rather than describing it as a physical amplitude.
5. Recomputed the old derivative envelope and derived a coherent bound
   for delta squared times the vacuum shift. Applied the correct
   delta exponents before maximizing individual classical and loop
   sources. This reduced the old-kernel broad-interval estimate to
   about 2.26e-10.
6. Used the exact off-diagonal-block operator norm identity to remove
   a square-root-two Frobenius loss. The old-kernel broad result became
   about 1.60e-10, with a successful restricted interval.
7. Checked the root branch's stronger positive-kernel inequality and
   updated the mass-ratio sum to include its +2 term. The complete
   broad-interval upper bound became 4.064928835308836...e-11. The
   restricted interval and endpoint were retained as diagnostics.
8. Reopened Banno et al.'s primary source and checked equations 3.28
   and 3.5. Added a separate exact moving-frame and singular-vector
   audit, fraction comparison gates, source hashes and scope notes.
9. Root independently checked the paired singular-vector elimination,
   source powers and scalar rotation enclosure. Its review emphasized
   that the result applies to vacua obeying both enclosures, not every
   arbitrary point of the original Cartesian box. The proof and output
   scope explicitly retain that distinction.

The final reproduction results and freeze status are reported to the
coordinating root. Publication and integration are handled there; this
branch performs no external writes.

Final verification: the main exact verifier and independent symbolic
audit both pass with mpmath 1.3.0 and SymPy 1.14.0. All recorded input
hashes, including the frozen sibling kernel proof, were checked against
the current files. The main verifier also reproduces the coarse failed
majorant. No tracked artifact in rounds001–009 was modified. The branch
is frozen for root integration and review.
