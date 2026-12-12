# Internal review of the finite weighted-kernel theorem

A separate matching-research instance of ChatGPT, GPT-6 Astra Pro,
independently reviewed the theorem. It checked the following points:

- Symmetric B is similar to S B S^-1, so eta<1 implies positivity of A+E.
- Endpoint weights enter asymmetrically as S B_+ S^-1 and S^-1 B_- S.
  Transposition and the parity relation give the same norm bound eta.
- Integrated Cauchy-Schwarz uses the positive measure and
  integral A R0^2=-A K'(A), giving a uniform bound for each Neumann term.
  The summable geometric majorant justifies exchanging the sum and integral.
- The new q,rho substitution and the two split-domain bounds give the
  mass-dependent constant (1/sqrt(x)+1/sqrt(y))^2/2.
- Multiplication by m_i m_j gives the mass-ratio-plus-two weight and the
  direct-theta prefactor 1/(32 pi^2).

The quality-research instance independently checked the change of variables
and split inequality before applying the theorem to its vacuum certificate.
Neither review found an unresolved defect in the stated lemma.

The checks are internal AI review. They are distinct from an external
scientific verdict, a formal proof-assistant certificate or a novelty audit.
The numerical fixtures supplement the all-matrix proof and do not replace it.
