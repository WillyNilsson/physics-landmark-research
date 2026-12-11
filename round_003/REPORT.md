# Physics landmark research, round 003

**11 December 2026. No full Physics Commons landmark solution has been obtained.** This round closes several specific mathematical and model-building gaps, replaces an illustrative strong-CP example with a realistic flavor benchmark, and rules out the simplest positive-curvature continuation of the vacuum model under an explicit leading-potential assumption.

Willy Nilsson directed the investigation. ChatGPT (GPT-6 Astra Pro) performed the research, derivations, code and internal cross-review. The public record distinguishes proofs under stated assumptions, numerical checks, known mechanisms and unresolved physical questions. Internal AI review is not external expert validation.

## The outcome

| Landmark | What this continuation completes | Remaining obstacle to the full problem |
|---|---|---|
| PC-308, quantum measurement | Exact conditioning-bias minimax theorem; finite apparatus accepting arbitrary independent qubits; autonomous finite-clock stochastic model with a pointer and Born limiting records | The collapse observable and rate are chosen for the device. A universal physical rule, microscopic implementation, environmental scope and relativistic viability are not derived. |
| PC-109, cosmological constant | Coupled local gravity–scalar spectrum and positive scalar residue; finite on-shell winding integrals; exact reduced global-response identities; instability theorem for a specified leading positive-curvature ansatz | A complete off-shell quantum functional, protected small positive background, admissible global selection, and heavy-threshold stability are missing. |
| PC-2, strong CP | Common-scale fit to six quark Yukawas and four CKM inputs; protected renormalizable down/scalar sector; exact coefficient bound for specified quality operators; finite flavor-reflection theorem | Mixed scalar/up-quark thresholds, full running and matching, ultraviolet realization of the assumed spurion rule, and phenomenological/cosmological completion are missing. |

These are the same three landmark investigations carried forward from [round 002](../round_002/REPORT.md). No smaller catalogue problem is being substituted for the user's landmark objective. The relevant Physics Commons records are expert-reviewed problems; our scripts are research checkers, not official acceptance checkers.

## 1. Quantum measurement: an ordinary-input apparatus is now explicit

The earlier energy-shell construction worked on a specially correlated preparation. The new finite construction accepts an arbitrary unknown qubit independently prepared beside a fixed reference qubit and work ladder. An energy-preserving swap moves the required energy information into the retained ladder. A relational readout has the two effects

\[
E_\pm=\frac{I\pm\eta X}{2},\qquad 0\leq\eta<1.
\]

Every such \(\eta\) can be realized using a finite symmetric ladder state. The known sine state gives \(\eta=\cos[\pi/(N+1)]\). That finite-reference strategy and the sine optimization have prior literature; they are credited in the [full measurement note](measurement/RESEARCH_NOTE.md).

The device preserves every total-energy spectral probability when its outcomes are ignored. Conditioning on an outcome can nevertheless change the conditional mean. For an input energy operator \(G=g_0I-\omega Z/2\), define

\[
F(\rho)=\operatorname{tr}(A\rho)
-\operatorname{tr}(E_+\rho)\operatorname{tr}(G\rho),
\]

where \(A\) is the outcome's output-energy effect. We prove the exact optimization

\[
\boxed{\inf_A\sup_\rho |F(\rho)|=\omega\eta/8.}
\]

The unique optimum is \(A=\{E_+,G\}/2\). Four tilted pure states prove the lower bound, and the explicit finite apparatus attains it. An attaining output energy spectrum must have span at least \(\omega/\sqrt{1-\eta^2}\). At the sharp endpoint, an exact binary \(X\) instrument conserving the complete output mean has no finite feasible realization under the stated assumptions. The separate unrestricted sharp-instrument minimax value is \(3\sqrt3\omega/16\); it must not be represented as a conserving endpoint.

The interpretation was strengthened during review. \(F\) compares a conditional final mean with an unconditional initial mean. It is a **conditioning bias**, not a violation of energy conservation. Mohammady and Romito's existing conditional-work definition conditions both endpoints and gives zero full work for a conserved measurement. Our optimal effect is consistent with that distinction. The [novelty and obligations ledger](measurement/NOVELTY_AND_OBLIGATIONS.md) makes this explicit.

We then included the preparation clock and pointer in a single time-independent, bounded-below Hamiltonian. For an energy-preserving gate \(U\), a finite controlled unitary \(\mathcal C\) conjugates a simple clock–pointer Hamiltonian. The chosen stochastic observable is conjugated by the same \(\mathcal C\), so it commutes with the complete Hamiltonian. The initial system state genuinely factors from every apparatus component. Under the specified informative stochastic equation, branch weights converge to zero or one with Born probabilities, and the two pointer velocity supports separate asymptotically. The full ensemble energy distribution is conserved throughout.

This completes a precisely stated device-specific stochastic model, including its initial preparation and energy accounting. It still postulates the collapse observable and rate, and the resulting observable generally spans the device jointly. Complete positivity does not establish relativistic non-signalling between all its internal components. A local-instrument argument only covers an untouched external spectator. A universal rule selecting the preferred record dynamics is the outstanding physical step in PC-308.

## 2. Vacuum energy: the new spectrum changes the viable directions

The modified action contains a canonical compact scalar, a softened multiplier and gravity. The exact classical product background of its minimal version is AdS, with negative four-dimensional curvature. The calculation now treats the scalar and gravitational fluctuations together. It yields

\[
M_{s,n}^2=m_{\rm rad}^2+c_y^2(2\pi n/L)^2,
\qquad c_y^2=1+3m_{s0}^2/m_A^2,
\]

and the positive scalar kinetic coefficient

\[
\mathcal Z_{s,n}=
\frac{L m_A^2}{8\kappa_5^2[(2\pi n/L)^2+m_A^2/3]}.
\]

Here \(m_A\) is the graviphoton mass and \(m_{\rm rad}^2=m_{s0}^2+m_A^2\). Nonzero Fourier levels contain a five-polarization massive spin-2 mode and this scalar. At the zero level, two graviton, three vector and one radius polarizations give the same total count. A specific ghost/Proca cancellation on the exact AdS background lets the canonical physical winding determinants be expressed uniformly. The [spectrum note](vacuum_quantum/QUANTUM_SPECTRUM.md) gives the derivation and convergent curved-space integrals.

One tempting repair fails for an exact reason. The actual scalar winding argument obeys

\[
\frac{m_A L}{\sqrt3}\leq\frac{m_{\rm rad}L}{c_y}\leq m_A L.
\]

Raising the radius mass also raises the compact propagation speed. When the vector is light, this does not exponentially suppress the scalar winding contribution. The familiar anisotropic enhancement is prior art; the coupled spectrum and its application to this specified action are the calculation made here.

The previous illustrative tiny-positive-residual parameter choice also fails a basic effective-theory test. Preserving its assumed positive residual forces the characteristic scalar winding momentum above \(7.32\times10^{26}M_5\). The enormous formal loop value in that region is not a physical prediction of the low-energy model. The JSON labels it accordingly. This rejects that attempted embedding of the old assumed potential. It does not imply that every parameter choice is invalid: a separate semiclassical AdS example has a stated perturbative window and a finite propagating winding value of approximately \(-4.25200509698\) in its chosen units.

### A complete negative result for the leading positive-curvature ansatz

The next experiment retained the leading massless fixed-metric scalar determinant and the five leading tensor polarizations, then solved the auxiliary equation nonlinearly rather than expanding only around the classical value. The chosen finite functional is

\[
W=-\frac C{L^4}\left[5+\left(\frac NT\right)^2\right],
\quad
N=Z-K\eta^2,\quad
T=N+\eta L(K+V),\quad
C=\frac{3\zeta(5)}{4\pi^2}.
\]

For \(K<0\), \(Z,L,\eta>0\), \(q_0=1+V/K>0\), and positive fixed-metric kinetic coefficient \(T>0\), **every stationary point with nonnegative curvature has a negative fixed-einbein radius Hessian** in this reduced model. Requiring real nonnegative flux does not evade the result. The proof reduces the sign to explicit positive polynomials; the implementation independently differentiates the Einstein-frame potential.

The [full conditional proof and checker](vacuum_quantum/LEADING_RADIATIVE_BRANCH.md) close the simplest attempted radiative uplift under that functional. It is a conditional instability theorem, not a no-go theorem for the cosmological constant problem. The displayed \(W\) is not a complete off-shell gravity determinant. Additional fields, curvature terms and protected spectral relations can change the question. The point of the theorem is to identify exactly which candidate has failed, so future work does not repeat the same attempted uplift.

### The missing quantum information is now explicit

For the constant-product reduced action, the [global-response note](global_response/GLOBAL_RESPONSE.md) derives

\[
\boxed{\frac R{4\kappa_5^2}
=W_L+\frac\eta L W_\eta-\frac WL+\frac R{2L}W_R.}
\]

The independent einbein and curvature derivatives are essential. An on-shell determinant is a value along a classical solution curve; it does not determine all these derivatives. We also prove a restricted vacuum-shift criterion for flat leading response at fixed radius, and an exact fixed-flux sensitivity theorem for radius monomials with no independent einbein dependence. The assumptions differ, so neither result is substituted for the other.

The resulting research direction is narrower and better defined: derive a symmetry-protected complete off-shell functional and its global ensemble, then test its stable positive background and heavy-threshold response. Reusing the old radius potential or adding an arbitrary cancellation at one parameter point would leave the original physical gap intact.

## 3. Strong CP: a realistic benchmark and a quantitative quality test

The aligned Nelson–Barr construction now reproduces six running quark Yukawa eigenvalues and four CKM inputs taken at a common scale of 3 TeV. Its real down Yukawa matrix is approximately

\[
Y_0=\operatorname{diag}(7.46209\times10^{-5},\ 3.49008\times10^{-4},\ 0.01321),
\]

with

\[
B=5.61986566\,\widehat M(1,-i,0),\qquad
\widehat M=374.5153\ {\rm GeV}.
\]

The associated heavy mass is 3 TeV. A fully specified real up matrix produces \(J=3.25608\times10^{-5}\). The effective matching reproduces the selected CKM moduli to floating-point precision. Direct diagonalization of the full four-by-four mass matrix shifts them by approximately \(1.02\times10^{-10}\), far below the input precision. This is a constructive parameter fit, not a prediction of the ten measured flavor parameters or a full collider likelihood. [Full derivation, sources and benchmark](strong_cp/REPORT.md).

The aligned renormalizable down/scalar sector has an exact generalized CP symmetry. We corrected its transformation during review to include the right-handed up spectator when discussing the Standard Model gauge sector, so the colored reflection is vectorlike. The generic real up Yukawa matrix breaks that symmetry and supplies weak CP violation. The protection statement excludes the admitted higher-dimensional operators and does not establish nonperturbative ultraviolet protection.

A previously overlooked danger was the allowed upper-right mass-block operator. Its phase contains inverse light Yukawa couplings through the exact Schur complement. Merely shrinking the scalar Yukawas raises the scalar vacuum value needed for fixed mixing and can worsen this correction. The plain parity-only benchmark would have a worst-case coefficient sensitivity of approximately \(8.02\times10^{-7}\).

Applying the **existing** Murai–Nakayama approximate-discrete selection rule changes the counting. With \(\epsilon=10^{-4}\), scalar vacuum values approximately \(2.10\times10^7\) GeV, a cutoff of \(2.4\times10^{18}\) GeV and explicitly unit-bounded operator coefficients, the exact leading mass-block phase bound is

\[
\boxed{|\delta\bar\theta|_{\text{specified dim-5 operators}}
\leq4.93006\times10^{-11}.}
\]

This includes both allowed quadratic spurion monomials and possible negative real denominator shifts. The note also counts the allowed dimension-six gluonic operator and inverse-Yukawa light-mass corrections. These are coefficient bounds under an assumed effective-theory rule. **They are not a bound on the total physical strong angle.** Mixed scalar/up-quark finite thresholds have not been computed; the small known mediator invariant does not control every mass-dependent loop function.

The exact algebra also explains a limit on making the alignment fully protective. In the one-mediator, three-generation class, six cross-contractions of the two real mixing vectors with \(I,A,C,A^2,C^2,AC+CA\) certify a common flavor reflection. If all six vanish, weak CP violation vanishes as well. A deliberately delayed example leaves only the \(C^2\) contraction nonzero; its first overlap in a specified one-loop running subsystem appears at fourth iterated-log order. Direct higher-loop and threshold effects are not excluded by that calculation.

For this candidate, complete mixed two-loop matching and running is the next decisive calculation. The realistic fit and explicit operator bounds make that calculation concrete. The mechanism used to suppress quality operators remains prior art, and a complete ultraviolet and cosmological realization has not been supplied.

## 4. Review, reproduction and publication status

The [claim registry](claim_registry.json) records the exact scope of each result. The [internal review](REVIEW.md) records independent derivations and corrections, including the conditioning/work distinction, the scalar residue, the direct radius Hessian, a running-sign correction, and the generalized-CP spectator transformation. The [work log](log.md) records successful and rejected leads. It is a partial scientific work log, not an exported full conversation or tool trajectory.

All six scripts passed the local unified run on 11 December 2026. Six scripts reproduce this round. They use the repository's pinned dependencies and download no papers or input data. The runner captures actual stdout, hashes the scripts and outputs, and copies generated result files into its verification directory. Run:

```bash
python -m pip install -r requirements.txt
python round_003/run_all.py
```

The repository workflow also reruns the ten round-001 and eight round-002 scripts. Actual local and GitHub Actions outcomes are recorded separately; no official Physics Commons verdict, Lean certificate or external acceptance follows from a successful calculation run.

This round is published as research with explicit unresolved obligations. A full-solution issue is not justified by these results. The platform also requires a redacted AI trajectory for landmark submissions, and a complete session export is not available in this record. The user's publication authorization is already in place; missing scientific evidence and provenance, rather than a permission request, determine the current submission status.
