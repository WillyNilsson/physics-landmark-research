# Measurement round 003: claims, prior art, and unsolved obligations

## Decision

**Do not submit this as a full solution of PC-308.** The package improves a controlled apparatus construction and proves an exact conditioning-bias optimization. It does not derive or validate a universal dynamics for outcomes. Any publication should explicitly retain that status.

## What this round establishes

| Claim | Exact scope | Verification | Novelty status |
|---|---|---|---|
| Optimal worst-state weighted conditioning bias is \(\omega\eta/8\) for \(E_+=(I+\eta X)/2\), \(G=g_0I-\omega Z/2\), \(0\leq\eta<1\) | Optimization over instruments/finite output energy functionals with fixed input energy and effect | Four-state lower bound; unique attaining energy effect; symbolic and matrix checks | Candidate mathematical result; no exhaustive novelty certification |
| Optimizer \(A^*=g_0E-\omega Z/4=\{E,G\}/2\) requires energy span at least \(\omega/\sqrt{1-\eta^2}\) | Necessary output range for attaining the above optimum | Generalized-eigenvalue proof and numerical compression checks | Candidate corollary; not asserted globally optimal apparatus resource bound |
| Exact sharp endpoint differs qualitatively | Unrestricted sharp-outcome bias optimum \(3\sqrt3\omega/16\); binary sharp instrument conserving the complete output mean is infeasible | Rank-one-effect argument and one-variable maximization | Related to established conservation-law measurement restrictions |
| Independent arbitrary qubit accepted by finite apparatus | Excited reference qubit, symmetric work state, conditional energy-preserving swap, relational projector instrument | Six finite ladders; all energy spectral projectors checked | Explicit new synthesis in this project; coherent batteries and sine states are prior art |
| Autonomous preparation gate | Engineered matrix-valued pure-gauge scattering coupling; exact scattering limit, positive momentum | Analytic unitary-conjugation and wave-operator proof | No novelty claim; microscopic locality not established |
| Autonomous chosen collapse dynamics through preparation | Conjugated collapse operator \(L=CK_0C^\dagger\) commuting with the complete scattering Hamiltonian | Exact conjugation proof | Engineered device-specific law; does not derive collapse |
| Finite-time product preparation and complete stochastic pointer model | Finite qubit clock, bounded-below pointer Hamiltonian, fixed dressed noise operator, asymptotic Born records | Exact factorization and commutation proof; 96-dimensional sampled-momentum regression; 40 full energy spectral groups | Device-specific completion, not a universal theory; noise is active immediately and generally nonlocal |
| General finite-dimensional shell code | Arbitrary physical energy gaps; relational operators within equal-energy blocks | Algebraic proof | Established reference-frame strategy; no general novelty claim |
| Strictly local Hermitian exact-energy noise obstruction | Finite interacting Ising chain, proper contiguous supports, preservation for every state | Prior-round proof; four additional commutant regression sizes | Already present in round 002; not a new result |
| Same-channel unravellings cannot be distinguished without additional accessible records under the stated process assumptions | Same CP maps under every intervention and fresh-environment Markov composition | Elementary composition argument | Established prior work, especially Wiseman–Diósi and Gaona-Reyes–Altamura–Bassi |

## Interpretive distinction that must remain prominent

The optimized \(F=p\Delta\) subtracts an **unconditional** initial mean from a **conditional** final mean. It measures a conditioning bias. It is not conditional work in the Mohammady–Romito definition, which conditions both sides and yields zero full work for a conserved measurement. The explicit apparatus realizes nonzero \(F\) while conserving the complete nonselective energy distribution. Calling \(F\) an energy-conservation defect would be incorrect.

The earlier branch-energy-equality condition was an optional research assumption, not a catalogue requirement for PC-308. The finite-clock model does not satisfy that extra condition for generic ordinary input states, and no such claim is made. Its exact conservation statement concerns the spectral distribution of the complete Hamiltonian averaged over the stochastic record.

## Primary prior art inspected

- Navascués–Popescu, *How energy conservation limits our measurements*, arXiv:1211.2101v3, especially the finite-spectrum battery result and energy-conserving channel characterization. Full PDF retrieved and relevant sections read.
- Pearle, *Problems and Aspects of Energy-Driven Wavefunction Collapse Models*, quant-ph/0310086. Full PDF retrieved; the common-spectrum branch obstruction inspected.
- Wiseman–Diósi, *Complete parameterization, and invariance, of diffusive quantum trajectories for Markovian open systems*, quant-ph/0012016. Full PDF retrieved; introductory and measurement-interpretation material inspected.
- Gaona-Reyes–Altamura–Bassi, *Theoretical limits of protocols for distinguishing different unravelings*, DOI 10.1103/6qnt-t3wl. Publisher abstract, references, and January 2026 correction notice inspected; the full corrected proof not independently audited.
- Mohammady–Romito, *Conditional work statistics of quantum measurements*, arXiv:1809.09010v6, Quantum 3, 175 (2019). Full PDF retrieved; Eqs. (14)–(15) and full-work conservation discussion inspected.
- Original GRW, CSL, and Bohm papers: primary publisher abstracts checked to acknowledge existing universal stochastic/extra-variable frameworks. This package does not claim their already-established model-building ideas as new.

Targeted searches did not locate the exact stated minimax theorem, but that is not proof of novelty. A specialist review would need to compare it with weak-value energy statistics, covariance bounds, minimax affine approximation, and finite reference-frame instrument dilations.

## What would be required for a landmark-level claim

The finite model has a fixed Hamiltonian and a fixed stochastic equation, accepts an arbitrary independent input, gives Born limiting probabilities, and supports distinct coarse pointer records. The remaining limitation is not a missing parameter calculation: the collapse observable and device decomposition were selected by hand to fit that apparatus. They may act jointly across isolated subsystems before the intended laboratory gate, and their rate has no universal justification.

A credible extension must specify what replaces those device-dependent choices for arbitrary matter and interactions; give one physically meaningful law covering apparatus and environment; quantify predictions beyond ordinary quantum mechanics; and demonstrate appropriate locality, causality, energy accounting, and experimental viability. Replacing the chosen operator by position or mass density invokes known collapse-theory choices and changes conservation properties. Replacing it by a function of total energy loses the ability to select the degenerate relational records. These are substantive alternatives requiring new physical work, not matters of wording.

## Reproducibility

Primary deliverables:

- `RESEARCH_NOTE.md`: definitions, proofs, constructions, scope, and references.
- `verify_measurement_003.py`: deterministic NumPy/SymPy checks.
- `RESULTS.json`: generated outputs.
- `sources/retrieval_manifest.json`: primary-source retrieval hashes.

The finite construction checks have maximum error approximately \(1.95\times10^{-14}\). The complete finite-clock spectral check has error approximately \(4.95\times10^{-14}\), with maximum direct matrix-identity error approximately \(8.04\times10^{-15}\). These tolerances reflect ordinary floating-point arithmetic; the general statements depend on the written proofs. The continuum clock and asymptotic pointer separation are not established by finite-matrix regression tests.

Downloaded source PDFs and extracted source text are working copies and should not be included in the public research submission. No external publication was performed by this child task.
