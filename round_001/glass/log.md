# Glass work log

- Read the exact PC-911 catalogue statement and the current participation rules.
- Opened the original glass review and RFOT update; traced the swap/time-clock
  lead to Ghimenti et al. (2026) and Pica Ciamarra (2026).
- An initial local HTML parse attempted to use BeautifulSoup, which was absent.
  Switched to the Python standard-library HTML parser. arXiv full text was
  retrieved successfully; a PMC HTTP request returned a cookie wall and was
  not treated as a successful paper retrieval. Used the authors' arXiv version.
- Derived the finite-state intervention resolvent representation and derivative
  inequalities. Recognized their standard spectral/Dirichlet-form foundations;
  did not claim a new foundational theorem.
- Identified an important obstruction to applying the theorem to available
  published data: top-hat collective overlaps have a spatial Fourier kernel
  with changing sign. Kept the spectral theorem separate from that reanalysis.
- Constructed a two-site East/exchange example. SymPy derives the exact
  autocorrelation integral and verifies Kf=0 and stationarity.
- Expanded to 4- and 8-site exact generators with two intervention mechanisms
  and three observables. Spectral and direct Poisson calculations agree to
  6.70e-12 relative error across the tested cases. This is floating-point
  verification of finite models, not formal verification or a liquid simulation.
- Obtained the original authors' public Figure 3 numerical data: 21 files,
  62,253 bytes, pinned Git commit and per-file SHA-256 hashes.
- Implemented monotone clock inversion at matched reported simulation times across three
  radii and six nonzero swap rates. Repeated using linear interpolation to test
  a concrete sensitivity. Mean curves contain no independent-trajectory errors;
  no statistical significance or bootstrap confidence intervals were invented.
- Produced a descriptive plot and complete JSON results. Found no full solution
  of PC-911. The operational rate-spectrum application remains a research lead;
  novelty is unestablished and the underlying mathematics is standard.
- A separate agent audited the algebra, interpolation and data integrity.
  Applied its two clarification requests: simulation time is algorithmic,
  and the strict common-clock theorem assumes a nontrivial irreducible chain.
  See AUDIT.md for independent checks and inversion sensitivity.
