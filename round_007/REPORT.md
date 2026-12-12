# Round 007: controlling the vacuum shift and changing the strong-CP gauge sector

**12 December 2026. Project direction: Willy Nilsson. Research, derivations, code and internal review: ChatGPT.**

The strong-CP construction now has a rigorous classical vacuum enclosure that survives every higher-dimension scalar-potential term in the declared coefficient box. Its all-degree tree-quality bound remains below `1.125219e-11` over that enclosure. A different anomaly-free gauging removes a previously troublesome leading vector/Higgs class, while an explicit one-loop calculation shows how kinetic mixing restores the interaction at a higher radiative order. The remaining weak-current flavor structure has also been reduced exactly, including a rational bound on heavy-quark weak mixing.

For vacuum energy, positive canonical mixtures repair the earlier hard scalar-norm prescription on a fixed background and retain a stable family of leading homogeneous solutions. The required volume prescription presents a separate obstruction: a positive ensemble with fluctuating physical half-volumes cannot have both exact bulk-shift independence through fixed total volume and reflection positivity. We give the theorem, a complete finite counterexample, and the gravitational qualifications that limit its reach.

These are completed scoped results. **Neither the strong-CP landmark nor the cosmological-constant landmark is fully solved.** The current claims, assumptions and unresolved obligations are recorded individually in [claim_registry.json](claim_registry.json).

## 1. What this round resolves

| Question left by round 006 | Result of this round | Physical boundary of the result |
| --- | --- | --- |
| Does tree quality survive motion of the scalar vacuum? | Exact rational local basin for all dimension-five-and-higher potential terms; mass/topological bound enlarged over the whole basin | Specified renormalizable boundary and coefficient box; classical potential and tree angle |
| Can the leading new-gauge/up-Higgs obstruction be avoided while preserving the operator protection? | Anomaly-free neutral-SM gauging, unchanged all-degree colored-bilinear selection, and a completed leading-suborder zero | Changed theory; zero leading hypercharge mixing; no extra internal EW vevs |
| Is zero kinetic mixing stable? | Exact mixed-current projectors and one-loop momentum kernel; nonzero finite thresholds | CP-even two-point function, not a theta amplitude |
| Does the up sector move the aligned vacuum? | Explicit gaugeless two-loop phase force with independent numerical and scale checks | Zero tree Higgs portals; gauge/W vacuum graphs separate |
| Which weak-current terms can still contribute? | Exact rank-three projector and spectator reduction; rational heavy-mixing and quartet bounds | Actual loop kernels, further chirality classes and direct topological matching remain |
| Can a positive scalar mixture retain a radius minimum? | Revised source/Hessian equations and an interval-certified leading radius family | Supplied prior/volume data and a leading homogeneous gravity ansatz |
| Does scalar positivity repair fixed-volume gravity too? | Exact volume-response/reflection identity and a finite negative-norm counterexample | Positive measure and physical measurable half-volumes are essential hypotheses |

PC-308, quantum measurement, remains an earlier explored landmark. This round does not add a measurement claim or relabel established Bell dynamics as a new solution. The refreshed catalogue retains expert verification for all three continued targets; see [catalogue_check.json](catalogue_check.json).

## 2. A quality bound over the actual classical vacuum

The earlier bound held the scalar magnitudes fixed. That was a real premise: a higher-dimension operator in the scalar potential can move the vacuum, and its movement changes both the allowed mass corrections and the inverse mass matrix used to bound their determinant phase.

We now specify a seven-real-coordinate gauge slice through the aligned vacuum. The dimensionless coordinates describe the neutral Higgs magnitude, real X and chi, and the real and imaginary parts of the two eta fields. For every gauge-invariant scalar monomial of canonical dimension at least five, its coefficient is real with absolute value at most one. Non-self-conjugate terms use the declared basis `c(O+O*)`; self-conjugate terms use `c O`. The cutoff is `2.4e18 GeV`. The result measures quality corrections relative to the selected zero-angle renormalizable branch; it does not select the bare theta branch.

The verifier enumerates the seventeen degree-five and sixty-one degree-six potential terms, then bounds every higher degree by an absolutely convergent ordered-word series. The same tail bounds its first two derivatives. In a coordinate box of radius `1e-4`, the preconditioned gradient map has

$$
\|I-K_{\rm tree}^{-1}\nabla^2V\|_\infty
<0.000525263<1.
$$

An exact rational mapping bound places the map strictly inside the box. The contraction theorem gives a unique stationary point in this local box for every simultaneous choice of the coefficients. Since the preconditioned Hessian is similar to a symmetric matrix with positive eigenvalues, that point is a local minimum on the gauge quotient.

The resulting conservative relative envelopes are

| Field magnitude | Relative displacement bound |
| --- | ---: |
| Higgs | `5.2431e-6` |
| X | `4.0962e-10` |
| chi | `7.5975e-12` |
| Each eta | `1.0672e-9` |

The potential-basin bounds hold throughout the coherent parameter family `0.1 <= delta <= 1`. The all-degree mass/topological certificate is then evaluated over the enlarged vacuum box. The inverse entries are enlarged consistently, retaining an exact cancellation of X where it occurs. Positive operator weights decrease with increasing delta, so the endpoint certificate covers the same interval:

$$
\boxed{|\theta_{\rm tree,quality}|<1.125219\times10^{-11}.}
$$

The calculated envelope is approximately `1.12521830813275e-11`, compared with `1.12521830487618e-11` at fixed magnitudes. The small change shows that this particular vacuum-motion gap is controlled under the stated assumptions. The result includes independent simultaneous potential and colored mass/topological coefficient boxes; it does not depend on sampling favorable coefficients.

There are gauge-allowed CP-prime-odd operators below dimension five, including an eta mixing mass term and a chi–eta cubic. The chosen aligned renormalizable boundary remains an assumption. The proof does not cover arbitrary coefficients for those terms, a global minimum outside the local EFT basin, the full nonlinear one-loop potential, or quality insertions inside radiative theta matching.

Derivation and exact certificate: [potential-quality basin](strong_cp_vacuum_quality/POTENTIAL_QUALITY_BASIN.md), [verifier](strong_cp_vacuum_quality/verify_potential_quality.py), and [results](strong_cp_vacuum_quality/potential_quality_results.json).

## 3. An actual two-loop force on the vacuum

The up Yukawa sector breaks the auxiliary CP-prime symmetry used by the aligned down sector. We therefore computed its first scoped phase force rather than assuming that the scalar alignment persists through loops.

Write

$$
\eta_1=Ue^{i\alpha},\qquad
\eta_2=-iUe^{i\beta},\qquad \chi>0.
$$

At the zero-tree-Higgs-portal boundary, the CP-prime-odd part of the gaugeless two-loop potential comes from the charged-Goldstone fermion diagram. On the phase slice through the tree broken-Higgs stationary point, the charged-Goldstone potential mass is zero. Using [Martin's general two-loop potential](https://arxiv.org/html/hep-ph/0111209v2), its exact squared-mass kernel on this slice reduces to

$$
\mathcal K(x,y)=(x+y)J(x)J(y)+(x-y)^2I(0,x,y).
$$

The two-real-Goldstone Weyl counting and the relative chirality-flip sign were checked independently. The complete finite mass sum gives

$$
V^{(2)}_{\rm odd}=A\sin(\beta-\alpha),\qquad
A=-0.00141431376106773\ldots\ {\rm GeV}^4
$$

at `mu=MF=100 TeV`. Its leading tree-response displacement at `delta=.1` is

$$
\alpha=-\beta\simeq-1.46432\times10^{-23}.
$$

This calculation has several checks with different failure modes. A symbolic mass-path calculation proves four vanishing down-sector moments. Direct diagonalization at complex phase points reproduces the sine dependence. A second implementation uses physical-GeV masses and a complementary dilogarithm formula. The explicit two-loop scale derivative cancels the one-loop up-Yukawa insertion into the one-loop potential.

A separate allowed dimension-five potential term gives a much larger common eta-phase displacement, about `-4.23969e-10` at the same delta. It preserves their relative phase in that example. The renormalizable colored tree determinant remains real for arbitrary eta phases, so neither of these phase displacements is itself theta. Their role is to identify where a loop-zero argument relying on exact scalar CP-prime alignment needs further work.

Derivation: [two-loop phase force](strong_cp_vacuum_quality/TWO_LOOP_PHASE_FORCE.md). Reproduction: [phase-force verifier](strong_cp_vacuum_quality/verify_phase_forces.py) and [independent numerical audit](strong_cp_gauge_matching/audit_phase_force.py).

## 4. A changed gauging removes the leading vector/Higgs class

The previous model charged the Standard Model under a new abelian current. That permitted an upstream new-vector endpoint in a mixed up/Higgs graph. We explored a different physical gauging in which every original SM field is neutral under both new generators, while the singlet scalar charges remain unchanged.

The new colored charges under `(A',T)` are

| Field | A' | T |
| --- | ---: | ---: |
| D left | 1 | 1 |
| D right | 0 | 1 |
| E left | -1 | -1 |
| E right | 0 | -1 |
| Both messenger F chiralities | -1 | 0 |

All twenty perturbative anomaly coefficients vanish exactly. All thirty-six down-matrix left/right charge differences remain identical to the previous model. Because the scalar charges also remain identical, every scalar monomial obeys the same colored-bilinear selection equations at every degree. The relevant tree-quality protection transfers. The full lepton and multi-fermion catalogue does not transfer; for example, neutral right-handed neutrinos newly permit a bare Majorana mass.

At the declared zero-leading-order hypercharge/new-mixing boundary, with one external Higgs and the specified two-up-Yukawa order, both new-vector endpoints must lie after the down-Higgs vertex on the fermion line. A fermion bridge then separates the up/Higgs subgraph from the new-vector correction. There is no linked mixed 1PI vertex. The original-Q rows of the one-loop new-vector/Goldstone correction also vanish, so the lower-order logarithmic-determinant product is separately zero. The proof includes longitudinal and Goldstone endpoint structure and preserves the distinction between 1PI and reducible coefficients.

This is a completed leading-suborder zero. Extra internal electroweak vevs, additional Yukawa pairs, scalar portals and higher radiative orders have different graph connectivity and remain outside it. A separate closed-flavor-path argument treats direct analytic pure-gluon matching only at the exact stated monomial. The need to check other direct topological contributions is established in [Banno et al.](https://arxiv.org/html/2311.07817v2).

Chiral gauge protection of Nelson-Barr models is established prior work, including [Asadi et al.](https://arxiv.org/html/2212.03882v3). We make no historical-priority claim for neutral SM charges. The result here is the explicit consistent modification, its all-degree transfer, and its scoped graph calculation for this benchmark.

### Kinetic mixing returns

The new Weyl charge traces are `sum YA'=2` and `sum YT=-4`. A zero renormalized hypercharge-mixing boundary is therefore a one-scale condition. We calculated the exact one-loop mixed-current polarization, retaining heavy mixing and the massless right-down projector. At `delta=.1`, `gY=.36`, `gA'=gT=.01` and `mu=100 TeV`, its local heavy thresholds are

$$
\Delta K_{YA'}=-1.60047\times10^{-4},\qquad
\Delta K_{YT}=-2.38686\times10^{-4}.
$$

Even the ultraviolet-trace-free direction has a nonzero full Euclidean correlator:

$$
2\Pi_{YA'}(M_F^2)+\Pi_{YT}(M_F^2)
=-2.12761\times10^{-4}.
$$

Thus a vanishing beta-function trace does not remove split-mass finite effects. The computed coefficients are CP even. They restore the missing interaction with an extra radiative order, but they do not supply a strong-angle coefficient. The local threshold is used only below the integrated masses; the full momentum kernel is provided for subsequent matching. The running normalization was checked against [Luo and Xiao](https://arxiv.org/pdf/hep-ph/0212152).

Full details: [gauge report](strong_cp_gauge_matching/REPORT.md), [leading-class proof](strong_cp_gauge_matching/GAUGE_FACTORIZATION.md), and [kinetic matching](strong_cp_gauge_matching/KINETIC_MATCHING.md).

## 5. The surviving weak sector is now more constrained

The full six-state down matrix can be made real by a vectorial rephasing. If `RQ` contains the first three rows of its real left singular-vector matrix, then

$$
V=O^T\operatorname{diag}(1,i,1)R_Q,\qquad
Z=V^\dagger V=R_Q^TR_Q,\qquad
Y_h=Z\widehat m/v.
$$

The bottom state is an exact disconnected block. Mixed charged/neutral flavor tensors with a bottom external down index vanish individually, even when their remaining real kernels differ. The bottom remains in four-charged-current tensors, so its exclusion is not extended to that class.

The heavy states' total weak charged-current probability satisfies a separate exact rational inequality. Writing `Mr Mr^T=[[A,B],[B^T,C]]` and `a_max=max eig(A)`, interlacing and componentwise resolvent bounds give

$$
p\leq\operatorname{Tr}\!\left[B(C-a_{\max}I)^{-2}B^T\right]
<2.107879\times10^{-10}.
$$

This uses the full heavy mass structure. It is not a leading small-mixing expansion. It also bounds the distance of the light weak matrix from its unitary polar reference and yields a rational upper bound for the difference of the corresponding four-current CP tensors.

The exact matrices and numerical tensor norms now permit precise targets for the remaining kernel calculation. For example, with the normalization declared in the note, the mixed charged/Higgs contraction would be below `1e-11` if the complete corresponding real kernel had sup norm below approximately `298`. **That is a target, not a demonstrated property of the physical kernel.** Diagram multiplicities, chirality mass factors, counterterms and different coupling normalizations must be included before applying it.

[Valenti and Vecchi](https://arxiv.org/html/2105.09122v2) provide the established weak-loop and GIM context. Their estimates and single-mediator formulas are not treated as computed coefficients for this multi-mediator benchmark. The complete new reduction, rational inequalities and actual numerical norms are in [WEAK_FLAVOR_REDUCTION.md](strong_cp_irreducible/WEAK_FLAVOR_REDUCTION.md).

## 6. Positive mixtures and the vacuum-energy obstruction

The previous hard scalar-norm prescription failed a fixed-background reflection-positivity test. We now use a positive mixture of ordinary canonical scalar sectors, each with a positive kinetic coefficient N and the same reflected observable algebra. A positive mixture preserves their reflection positivity.

With a specified canonical oscillator measure, integrating the Gaussian fluctuations leaves

$$
G(K)=-\log\int \rho(N)e^{-NK/2}\,dN,
\qquad
G'(K)=\frac{\langle N\rangle}{2},\qquad
G''(K)=-\frac{\operatorname{Var}(N)}4.
$$

The negative variance term changes the radius Hessian. It cannot be replaced with the old hard-shell entropy contribution. Re-deriving the homogeneous equations gives, at fixed total volume and a stationary radius,

$$
LF'=B_{\rm local}+\frac{\tilde r}{2}
-\frac{\Phi_V}{L^2}\operatorname{Var}(N).
$$

For a declared weak-curvature reference, an outward-rounded interval certificate proves a unique stable leading homogeneous radius throughout `L in [.99,1.01]`, a lower-sector coefficient varying by `+/- .001`, a sector ratio in `[1.05,1.20]`, and prior odds in `[.5,2]`, with unchanged volume data. The canonical derivative exceeds `0.688446` and the local radion bracket exceeds `0.667834`. The finite mixture correction is below `1e-100` in this box. A positive continuously differentiable density on the stated compact support with `d(log rho)/dN <= 100` admits a controlled extension; its correction is algebraic in the large volume rather than exponentially small.

The small correction has a direct interpretation: the mixture overwhelmingly selects the supplied lower endpoint. It does not derive that endpoint or the observed cosmic curvature. Finite changes of the particle spectrum still move the stationary geometry. The compactification uses leading winding terms, not a complete off-shell gravity determinant.

### Why fixing total volume creates another test

Consider any positive, B-independent base measure with normalized weights proportional to `exp(-B V)`. Differentiation gives

$$
\frac{d\langle V\rangle}{dB}=-\operatorname{Var}(V).
$$

Suppose also that `V=V+ + Theta V+`, the measure is reflection invariant, and the half-volume is a physical positive-time observable. For its centered version F,

$$
\langle(\Theta F)F\rangle
=\tfrac12\operatorname{Var}(V)-\operatorname{Var}(V_+).
$$

Reflection positivity therefore requires

$$
\boxed{-\frac{d\langle V\rangle}{dB}
\geq2\operatorname{Var}(V_+).}
$$

Exact shift independence forces total volume to be deterministic. If the physical half-volume still fluctuates, its reflection norm is then negative. A complete two-cell model, including its scalar sectors, is positive before conditioning and gives exactly `-1/4` afterwards when its total volume is fixed to three. Its complete finite half-volume reflection matrix has eigenvalues `-1/2,+1/2`.

The hypotheses matter. A coordinate half-volume need not be a gravitational observable. A pointwise prescribed volume form makes coordinate half-volumes individually deterministic. A complex gravitational contour need not be a positive probability measure. An external evolution parameter is different from a fluctuating volume observable. The theorem does not exclude every unimodular or sequestering formulation; their boundary data and quantum measures require their own analysis. These distinctions have established primary precedents collected in the [volume note](vacuum_positive_mixture/VOLUME_SHIFT_POSITIVITY.md).

## 7. Research decision and remaining completion criteria

The strong-CP branch remains the more concrete route because it has an explicit field theory, a realistic weak-phase benchmark, exact operator restrictions and several completed matching subcalculations. The next decisive result must control the surviving physical weak/heavy kernels and direct topological terms. The all-degree classical basin is now available as input; its extension to the loop-corrected potential and quality-insertion matching is a separate calculation. Running/refitting, allowed renormalizable alignment-breaking boundaries, pole observables, phenomenology and cosmology also remain unresolved.

We checked a published alternative with vectorlike quark doublets. [Alves, Nishi and Vecchi](https://arxiv.org/html/2604.02506v1), section V, identify an accidental up/down spurionic exchange that forbids a previously estimated analytic two-loop contribution in their minimal theory. That is a useful alternative design principle and existing literature. Switching to it would require a new scalar protection and matching calculation; none is silently inherited from the singlet benchmark.

For vacuum energy, another homogeneous radius minimum would not resolve the central remaining issue. The necessary next construction must specify the physical gravitational measure or Hilbert space, its volume observables and boundary-state prescription, then show how the small curvature is selected and remains controlled under actual thresholds. The positive-mixture and volume results identify those requirements precisely.

Nine calculation programs, including an independent phase-force audit, are reproduced by [run_all.py](run_all.py). The runner sequences the audit after the result it checks, preserves actual outputs, and uses no network. Local results are in [verification_summary.json](verification_summary.json). Internal review is in [REVIEW.md](REVIEW.md); provenance and the incomplete AI-trajectory status are in [PROVENANCE.md](PROVENANCE.md). The repository's CI record reports the actual combined remote run after retrieval.
