# Additional prior-art check for the covariance-graph calculation

11 December 2026. This supplements `REPORT.md`; it does not change the mathematical calculation or the status **PC-308 not solved**.

## Directly relevant existing structures

Two primary sources provide closer analogues than generic collective dephasing:

1. Salman Beigi and Marc-Olivier Renou, *Covariance Decomposition as a Universal Limit on Correlations in Networks*, IEEE Transactions on Information Theory 68, 384–394 (2022), [arXiv:2103.14840v2](https://arxiv.org/html/2103.14840v2). Their Definition 1 and Theorem 3 connect independent physical sources to decompositions of covariance matrices into positive semidefinite terms supported on the parties connected to each source. Bipartite-source networks are included. This is a direct physical precedent for distinguishing a sparse covariance pattern from realizability by independent sources with small supports. Their result is broader than linear Gaussian noise in several respects. The paper does not need to be reinterpreted as a result about the particular spin Hamiltonian used here.

2. Nathaniel Johnston, Shirin Moein, Rajesh Pereira and Sarah Plosker, *Absolutely k-Incoherent Quantum States and Spectral Inequalities for Factor Width of a Matrix*, Phys. Rev. A 106, 052417 (2022), [arXiv:2205.05110v2](https://arxiv.org/html/2205.05110v2). Sections 2.1–2.2 explicitly identify decompositions into vectors of support at most k with factor width and multilevel coherence, and characterize the dual witness cone by positivity of all k-by-k principal submatrices. Our elementary bound `1^T C 1 <= k Tr C` is the witness `kI-J` in that established language. For `C/Tr C`, its failure detects factor width greater than k. It should not be advertised as a new general locality witness.

The original Lovász paper already supplies the theta optimization and the pentagon value sqrt(5), as cited in the main report. These three bodies of work account for most of the abstract mathematics behind the calculation. The remaining candidate application is the exact identification of the objective with a noise-only cat-coherence coefficient divided by an attainable energy-disturbance rate for the specified transverse-field-plus-diagonal Hamiltonian.

## Consequence for claims

The most defensible description is **a model-specific synthesis and diagnostic with a complete elementary proof**, whose novelty as a physical application is not established. The bounded searches found no direct source deriving the same spin-energy normalization and complement-graph formula, but absence of a match is not evidence that no prior derivation exists. A publication claim would require a deeper review of correlated-noise metrology, open-system control and covariance-network witnesses.

In particular, the five-cycle example does not discover a way to generate its covariance from independent edge sources. Existing covariance-decomposition theory supports the opposite conclusion. The matrix is a valid Gaussian covariance and a valid Lindblad coefficient matrix; the physical architecture producing it must have sources beyond the restricted edge-supported class.

A recent primary paper, Ghosh et al., *Optimal phase estimation in the presence of correlated dephasing*, Quantum 10, 2251 (2026), [article](https://quantum-journal.org/papers/q-2026-10-28-2251/), was also opened. Its abstract concerns optimal metrological protocols and bounds under correlated noise, rather than the energy-disturbance optimization here. Only the abstract was used, so it cannot exclude a closer relation elsewhere in that work.

## Search record

Targeted searches included combinations of Kossakowski/Lovász, dephasing/theta number, correlated dephasing/energy/optimization, and quantum noise/factor width. The source definitions and network theorem above were read in the full primary papers. No new claim of originality is made on the strength of the search.
