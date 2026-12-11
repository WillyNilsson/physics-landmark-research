# PC-308 second-pass log

Date: 11 December 2026. No full solution claimed. No public writes were made by this branch; root handles integration/publication.

## Scope and input

Read the exact PC-308 statement and join instructions from the previous research directory. Re-read the first-pass report and novelty audit. The task was to go beyond covariance examples and test autonomous apparatus dynamics, individual-history energy claims, repeatability, composition and thermodynamic limits.

## Work and actual verification

1. Derived the affine-instrument obstruction: exact preservation of the initial unconditional mean energy in each outcome, for every input and fixed apparatus preparation, forces scalar POVM effects when the effective initial energy operator is nonscalar. Derived the four-state lower bounds. This criterion is stronger than usual conservation and is explicitly not interpreted as an empirical violation of conservation.
2. Evaluated the first-pass uniform battery's full conditional total energies. Conclusive shifts stay finite; rare inconclusive shifts grow with M. Derived exact zero mean and variance M z^2/4, showing failure of uniform integrability in the ideal-battery limit.
3. Constructed a correlated encoding into resonant system–reservoir pairs. Exact relational measurement has Born probabilities and branch energy distributions independent of logical input, but the physical system marginal loses finite coherence. Identified the established universal-assignment obstruction that prevents hiding this change of input family.
4. Added an autonomous pointer Hamiltonian including kinetic and interaction energy. Momentum reflection proves equality of total-energy distributions in the two record branches. A postulated commuting-K collapse SSE gives pathwise spectral-distribution conservation precisely when the initial branch energy measures agree. The selecting law remains a postulate; a phase-only law gives the same density-matrix dynamics without selecting a branch.
5. Derived a strict-local-commutant obstruction for a proper interval of an open Ising chain. Pursued a constructive escape using the known strong edge zero mode. Its coherent source has exact exponentially small energy disturbance; independent sources with the same individual string coefficients have an N-independent lower bound. Read Fendley's primary Ising construction before describing this result.
6. Independently checked the root agent's five-cycle three-site source decomposition. It is exact with alpha=(3-sqrt(5))/25, beta=(sqrt(5)-1)/50.
7. Created and ran `verify_energy_outcomes.py` and `verify_zero_mode.py`. Both exited 0 with all exact assertions passing. Their stdout was redirected directly to `energy_outcome_stdout.txt` and `zero_mode_stdout.txt`; JSON results are saved alongside. These are actual outputs, not reconstructed transcripts.
8. Audited the root's odd-cycle source-span derivation algebraically, including no aliasing, the LDL factorization telescoping identity, n=3, and the m+2 containing-arc count. Root's independent files contain its own code and verification.

## Sources and evidence

The source list and reading extent are in the two notes. Primary PDFs were downloaded into `sources/` by `fetch_sources.py`; `sources/retrieval_results.json` records actual statuses and hashes for the initial six downloads. Fendley's two primary PDFs were subsequently downloaded directly and extracted. Tool search responses used in the novelty review are saved separately when available. Some full tool responses were truncated in chat; no complete exported agent trajectory is claimed.

The 2026 critique arXiv:2610.29804 did not open through the web abstract/HTML interface, but its primary PDF downloaded and extracted successfully. This was read as a critical contribution, not endorsed as a final resolution. Search results from secondary or generic summary sites were used only to locate primary sources.

Downloaded third-party PDFs and extracted source text are working inputs. Do not redistribute them as original deliverables. The written notes, exact-check scripts, JSON outputs, stdout and this log are the branch deliverables.

## Remaining gap

The selected stochastic law has not been derived as a universal physical law, no preferred record operator has been established from a universal principle, and no experimental or relativistic completion has been provided. The branch-energy theorems do not exclude alternative ontologies or conditional-energy definitions. PC-308 remains unresolved by this work.
