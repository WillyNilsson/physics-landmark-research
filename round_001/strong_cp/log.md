# PC-2 work log

Date: 2026-12-11. This is a structured research log, **not** a complete platform-exported AI trajectory. The chat/tool transcript must be exported separately before any landmark submission requiring a full trajectory.

1. Read the PC-2 catalogue entry and Physics Commons join instructions. Confirmed landmark, disputed, expert verification, no bundled checker.
2. Opened primary arguments on both sides of the claimed absence of strong CP: Ai et al. 2001.07152, Benabou et al. 2510.18951, Ai et al. 2511.04216, Aghaie-Sato 2601.18248, Ai review 2609.00620. Identified that the global/local susceptibility distinction is part of the dispute; did not treat a naive global variance calculation as a decisive QCD proof.
3. Proposed a more restricted, checkable experiment: hard sector windows in the exactly soluble dilute-instanton gas. Derived the Skellam characteristic function and an explicit Chernoff relative-error bound. Proved a negative finite-cutoff partition example using rational series bounds.
4. Ran `python explore_sector_cutoffs.py` with 160 decimal digits. Thirty-six cases passed the proved error bound. At x=100, K=60, the retained theta=0 mass is 0.9999999976928299677, but the theta=1 sum is negative. The theta=pi relative error is 4.7883450821e77. Therefore retaining almost all ordinary probability mass cannot justify discarding the tail for finite-theta observables.
5. Novelty search found Cai et al. (2016), which already emphasizes exponential volume sensitivity and failures of reconstruction from limiting sector energies. Did not label the basic insight new.
6. Pursued a constructive escape: positive Hermitian kinetic transport can preserve determinant phase while generating weak CP. Opened Hiller-Schmaltz, Harnik et al., Vecchi. The basic route is known, so no novelty claim.
7. Constructed an exact rational-complex 3x3 example. Ran `python explore_flavor_transport.py`. Positive Hermitian factor has principal minors 3,11,48; mass determinants are 10,1008; imaginary commutator determinant is 640120320.
8. Actively falsified unqualified radiative protection. Adding i*epsilon*E11 changes det Md to 1008+399*i*epsilon, giving a first-order phase slope 19/48.
9. Exhaustively checked cyclic word reversal for two and three Hermitian generators. Every binary word of lengths 1 to 5 is reversal-equivalent under cyclic rotation; length 6 has twelve exceptions. Three generators first admit exceptions at length 3. Concrete extra-spurion trace has imaginary part 282. This provides a model-screening diagnostic; word length is not loop order.
10. Wrote the exact proofs, interpretation limits, missing ultraviolet bridge, and reproduction commands. No full PC-2 solution, no official checker verdict, no Lean verification, no public submission.

## Execution notes

A first HTML-extraction attempt failed because `bs4` was unavailable. The extraction was rerun using the standard library. Primary-paper cache files were used for reading; only URL and hash metadata are retained in the deliverable to avoid reproducing entire papers. Tool outputs are preserved in generated result files where practical; this does not substitute for the full interaction transcript.

## Independent audit correction

A separate agent found a physical interpretation issue in the cubic spurion example: the right-handed kinetic source A was multiplied directly with left-handed Hu,Hd. The value 282 is now explicitly labeled algebraic and noninvariant under a left rephasing. The corrected common-left-space source T=Yd A Yd^dagger gives invariant 8112 and is checked under rephasing. Real CP-even coefficients are now an explicit requirement for the trace-word protection argument. The exact script was rerun successfully.
