# Round 008: a certified quantum vacuum, an explicit mass-phase calculation, and state-dependent gravitational decoupling

**12 December 2026. Willy Nilsson directed the project. ChatGPT (GPT-6 Astra Pro)
performed the research, derivations, code and internal review.**

The strongest advance is a proof that the stated strong-CP benchmark retains a
nearby stable vacuum after its complete renormalizable one-loop potential and
every classical higher-dimension scalar-potential perturbation in the declared
coefficient box are included together. A separate calculation evaluates the
finite two-loop mass phase from the four real Higgs components. A positive
resolvent identity certifies a previously cancellation-sensitive radiative
coefficient. On the vacuum-energy branch, a specified unitary quantum model
leads to a general theorem linking finite heavy-particle effects to the state's
probability of very small spatial volumes.

**PC-2 and PC-109 remain unresolved as full landmark problems.** The results
below have narrower, explicit mathematical and physical scopes. PC-308 was
revisited in the catalogue but received no new research in this round.

## 1. The one-loop vacuum exists throughout a finite neighborhood

Earlier work controlled a classical vacuum and the complete local one-loop
curvature at a selected point. A positive Hessian at one point does not prove
that a stable minimum survives every allowed perturbation in a neighborhood.
Round 008 supplies that missing neighborhood argument for a specified
truncation.

We study

\[
V_{\mathrm{cert}}=
V_{0,\delta}
+V_{1,\delta}[\text{renormalizable tree fluctuation matrices}]
+V_{\mathrm{fin},\delta}
+\Delta V_{\mathrm{quality}}.
\]

The tree family is the prior mass-preserving deformation
$0.1\leq\delta\leq1$, with the 100 TeV messenger scale. The one-loop determinant
includes the declared scalar, vector, longitudinal, ghost and fermion sectors.
It uses background-field $R_\xi$ gauge with $\xi=1$ and the specified
hypercharge/new-gauge mixing boundary at one renormalization scale.
The finite renormalization conditions fix five modulus tadpoles and the Higgs
radial curvature. These are stated conditions on the model parameters, not
predictions of an ultraviolet theory.

The quality potential includes every ordinary-CP-even, gauge-invariant,
derivative-free scalar-potential monomial of dimension at least five, with
absolute real coefficient at most one in the stated monomial/conjugate-pair
basis and cutoff $2.4\times10^{18}$ GeV. These operators enter classically in
this theorem. Their insertion inside loop fluctuation matrices is a separate
calculation.

In the seven-coordinate gauge slice used by the earlier model, the proof gives
a unique nearby local minimum in an anisotropic box. Its certified bounds are:

| Quantity | Upper bound |
| --- | ---: |
| Weighted contraction factor | 0.371497 |
| Weighted self-map radius | 0.524435 |
| Relative Higgs-coordinate displacement | $5.242218\times10^{-6}$ |
| Relative X-coordinate displacement | $6.251174\times10^{-10}$ |
| Relative chi-coordinate displacement | $7.841046\times10^{-12}$ |
| Either eta modulus displacement | $1.148361\times10^{-9}$ |
| All-degree tree-quality angle over the enclosed vacuum | $1.125219\times10^{-11}$ |

The last row bounds the previously specified tree-quality contribution,
evaluated over the enlarged vacuum enclosure. It is not a bound on the total
physical strong angle.

### Why the proof can accommodate very light fermions

For a positive Hermitian matrix $A$, define

\[
\Phi_c(A)=\operatorname{Tr}\!\left[A^2(\log A-cI)\right].
\]

The useful estimate is

\[
-rA\preceq G\preceq rA
\quad\Longrightarrow\quad
|D^3\Phi_c(A)[E,F,G]|
\leq 2r\,\|E\|_F\,\|F\|_F.
\tag{1}
\]

The proof uses a positive resolvent integral for the second derivative of the
gradient function and an exact homogeneity identity. The third direction is
controlled relative to $A$. This avoids a crude inverse-smallest-mass bound
that would be unusable across the light-quark/heavy-messenger hierarchy.
General operator-convex trace methods are established mathematics; the note
provides a self-contained derivation of the bound used here.

The program proposes a spectral basis numerically, then treats every printed
entry as an exact rational number. It encloses its nonorthogonality, residuals,
eigenvalues, logarithms, square roots and pi with explicit error bounds.
Relative matrix inequalities are accepted using rational positive-definiteness
checks. The finite-radius chain rule supplies a Hessian envelope. An exact
weighted contraction and self-map argument then proves the stated existence,
uniqueness and positive curvature.

Two internal reviewers independently caught an inherited input inconsistency:
the printed real up-quark rotation was not exactly orthogonal, so its nominal
eigenvalues could not be substituted as exact data. The final calculation uses
the literal rational Yukawa matrix. The full older twelve-real-scalar
implementation, corrected to the same input, independently agrees with the
new determinant at two nontrivial off-shell points to below
$6.242\times10^{-34}$ in messenger-mass fourth-power units. Those numerical
comparisons check implementation; the finite-radius proof uses the rational
certificate.

**Evidence:** [full theorem and error chain](strong_cp_quantum_vacuum/ONE_LOOP_QUALITY_BASIN.md),
[branch report](strong_cp_quantum_vacuum/REPORT.md),
[exact certificate output](strong_cp_quantum_vacuum/quantum_basin_results.json),
[independent transfer audit](strong_cp_quantum_vacuum/quantum_basin_audit_results.json).

## 2. A finite two-loop mass-phase contribution is now calculated

Using the published general two-loop chirality-flip self-energy formulas of
Martin, we calculate the $p=0$ mass-phase contribution from all four real Higgs
components in the specified gaugeless scalar-Yukawa sector. It includes the
actual broken-phase light/heavy fermion masses and mixing matrices.

In the stated convention $\bar\theta=\theta-\arg\det M_{\mathrm{Dirac}}$,

\[
\boxed{
\Delta\theta^{(2)}_{\mathrm{mass,\;four\ Higgs}}
=6.2165914358085599530075283888813567\ldots
\times10^{-27}.
}
\tag{2}
\]

The nonzero crossed contributions are approximately
$7.313888168132123\times10^{-27}$ and
$-1.097296732323563\times10^{-27}$. All nonzero numerical coupling
coefficients are retained; there is no small-coefficient cutoff selecting the
answer.

The verification uses 50, 80 and 110 decimal digits; CP conjugation,
vectorial rephasing, real-coupling, degenerate-up and unitary reference tests;
and thirteen independently evaluated official TSIL master-integral fixtures.
The complete verifier was rerun by a separate internal reviewer.
The code records actual precision differences and tolerances.

One-loop mass corrections have an exact Hermiticity structure. The neutral
down correction is proportional to a matrix of the form
$Z f(D_d^2)Z$, while charged corrections involve
$V f(D_d^2)V^\dagger$ and $V^\dagger f(D_u^2)V$ with real diagonal $f$.
Consequently their sum $L$ is Hermitian and
$\operatorname{Im}\operatorname{Tr}L^2=0$. This closes the one-loop-product
term in the second-order log determinant analytically. Scalar cubic and
two-point insertion structures are checked explicitly and scoped in the branch
derivation; ultraviolet counterterms already included in the published
renormalized master functions are not counted twice.

Equation (2) is encouraging because this particular contribution is small.
It is a mass-phase calculation in a declared subsector. New vector fields,
physical weak gauge diagrams, the full CP-breaking scalar sector, direct
topological matching, radiative quality insertions, and higher orders must
still be controlled before a total strong-angle bound is available.
The literature explicitly gives circumstances where mass-phase matching alone
misses contributions to the topological coefficient [Banno et al.,
arXiv:2311.07817](https://arxiv.org/abs/2311.07817).

**Evidence:** [calculation and verifiers](strong_cp_matching/),
[actual base result](strong_cp_matching/gaugeless_mass_phase_results.json),
[independent master-integral fixtures](strong_cp_matching/tsil_master_audit.json),
[peer-review record](strong_cp_quantum_vacuum/REVIEW.md).

### A numerical cancellation becomes an exact scoped theorem

The exploration then added all eight real new-singlet fluctuations in the
theory with both new gauge couplings also set to zero. This includes six
massive modes and two physical massless global Goldstones. Individual
mixed charged-Higgs/new-singlet nested coefficients are nonzero, but their
complete kernel sums approach zero as precision rises:
approximately $-2.73\times10^{-74}$ at 65 digits,
$-1.74\times10^{-94}$ at 85 digits and
$1.25\times10^{-119}$ at 110 digits.

An independent investigation extracted the reason. In the active five-state
real mass basis, write $H=MM^T$, let $P$ project onto the D messenger, and
let $E$ be the antisymmetric CP direction supported on the two light families.
The mass texture obeys

\[
PE=PHE=EP=0.
\]

For the relevant X-scalar coupling $C$, the outer inverse-mass contraction
has the exact form

\[
J=C M^{-1}C M^T=Pp(H),
\]

where $p$ is an explicitly given polynomial of degree at most two.
The remaining chi/eta outer vertices satisfy $C M^{-1}C=0$.
For every applicable real spectral kernel $f$, the polynomial identity and
the support conditions imply

\[
\operatorname{Tr}\!\left[J\,Df(H)[E]\right]=0,
\qquad
\operatorname{Tr}\!\left[HJ\,Df(H)[E]\right]=0.
\]

The three nested loop contractions reduce precisely to these two traces.
An independent symbolic Weyl-index calculation checks the mapping for
arbitrary complex charged-current entries and arbitrary real outer matrix
entries. This proves the nested cancellation without expanding in the
electroweak vev or replacing the mass-dependent kernels by constants.
The separate crossed-topology and one-loop determinant-product zeros follow
from their vertex support.

This closes a further specified scalar matching class. The theorem uses the
aligned tree benchmark, zero tree Higgs/singlet portals and vanishing gauge
couplings. Quality-induced misalignment and finite-gauge matching remain
separate obligations.

**Evidence:** [exact nested theorem](strong_cp_quantum_vacuum/MIXED_NESTED_ZERO.md),
[symbolic certificate](strong_cp_quantum_vacuum/nested_resolvent_zero_results.json),
[independent numerical exploration](strong_cp_matching/singlet_mass_phase_results.json).

## 3. A positive integral controls radiative communication between light families

After the stated vectorial rephasing and spectator reduction, the active
squared down-quark mass matrix is a five-site chain. The unique path between
its endpoints gives

\[
[(H+tI)^{-1}]_{15}=\frac{\mathcal P}{\det(H+tI)},
\qquad
\mathcal P=m_1m_2f^2u^2M_F^2>0.
\]

The first four endpoint moments vanish. The particular matrix function needed
for an up-Yukawa insertion into the one-loop scalar potential therefore obeys

\[
F_{12}
=\left[H^2\!\left(\log(H/\mu^2)-I\right)\right]_{15}
=-\mathcal P\int_0^\infty
\frac{t^2}{\det(H+tI)}\,dt<0.
\tag{3}
\]

This fixes the sign and removes cancellation between large spectral terms.
A Schur-complement sandwich bounds the integral by functions of only the
three heavy-block eigenvalues and the endpoint masses. The two bounds become
equal in the chiral limit. Directed interval evaluation certifies

\[
21252.6973<-F_{12}<21252.6975\quad \mathrm{GeV}^4.
\]

The upper analytic bound exceeds the independently evaluated center value by
less than one part in a billion. A separate uniform bound over the **previous
classical-quality vacuum box** gives
$-F_{12}<21252.94\ \mathrm{GeV}^4$ and a bound
$5.25388\times10^{-4}\ \mathrm{GeV}^4$ on the stated beta-insertion sine
coefficient. That uniform box is not silently replaced by the larger quantum
vacuum box of section 1.

The derived coefficient belongs to the radiative scalar potential and its
renormalization-group consistency check. It is not a calculated physical
strong angle. General path-sum methods are prior art; the specific identity,
comparison bounds and rational/interval benchmark certificate are written out.

**Evidence:** [derivation](strong_cp_resolvent/POSITIVE_RESOLVENT_CERTIFICATE.md),
[certificate](strong_cp_resolvent/resolvent_certificate_results.json).

## 4. A unitary gravity model clarifies what constant-shift cancellation achieves

The vacuum-energy investigation adopts an explicit new prescription: a
four-dimensional flat-FLRW cubic torus, with physical volume $v>0$ and a
prescribed four-volume time $dT=Nv\,dt$. The reduced action is varied at fixed
volume time. This is not the earlier five-dimensional compactification, and
one must not impose a second lapse constraint after this choice.

For $\alpha=3/(4M^2)$, the Hilbert space and Hamiltonian are

\[
\mathcal H=L^2(\mathbb R_+,dv),\qquad
H_B=-\alpha K_D+B,\qquad K_D=-\partial_v^2
\]

with the Dirichlet self-adjoint half-line operator. The Hamiltonian is
self-adjoint and unbounded below. It generates unitary Lorentzian evolution
with a positive Hilbert norm; no positive Euclidean gravity measure is
inferred.

A constant vacuum-energy shift multiplies the entire state by a common phase:

\[
e^{-iH_BT}=e^{-iBT}e^{i\alpha K_DT}.
\]

At unchanged initial geometry state, this leaves all geometric expectation
values unchanged. Unimodular Schrödinger evolution and its dependence on a
state/domain prescription have established prior work, cited in the branch.
This construction makes the assumptions concrete.

It also exposes the missing state-selection mechanism. The sharp inequality

\[
\boxed{
\langle\rho\rangle\,\langle v^2\rangle
\geq \frac{27}{16M^2},
\qquad \rho=\alpha K_D
}
\tag{4}
\]

is saturated by
$\psi_b(v)=2b^{3/4}\pi^{-1/4}v\,e^{-bv^2/2}$.
Here $\langle v^2\rangle$ is an uncentered second moment.
There is no normalizable zero-curvature endpoint and no normal state invariant
under all volume dilations. Choosing a broad packet can lower mean curvature,
but the model does not select the observed curvature. Different boundary
extensions can change the inequality or add a scale, so the boundary domain
is genuine physical input.

**Evidence:** [action, Hilbert space and proofs](vacuum_quantum/VOLUME_TIME_HILBERT.md),
[checks](vacuum_quantum/unimodular_hilbert_results.json).

## 5. Finite thresholds survive, and their decoupling depends on the state

A massive periodic scalar on the static cubic torus has the finite,
infinite-volume-subtracted energy density

\[
U_m(v)=
-\frac{m^2}{4\pi^2v^{2/3}}
\sum_{\boldsymbol n\in\mathbb Z^3\setminus\{0\}}
\frac{K_2(mv^{1/3}|\boldsymbol n|)}{|\boldsymbol n|^2}.
\tag{5}
\]

This is the established torus Casimir determinant, rederived and checked
against an independent proper-time representation. Its incorporation into
the quantum Hamiltonian is the zero-derivative adiabatic approximation.
The time-dependent matter determinant and matter-geometry entanglement have
not been calculated.

The potential has $U_m<0$ and $U_m'>0$ and admits a controlled self-adjoint
form sum on the stated Dirichlet domain. For a common initial state supported
inside $v>0$ and a suitable volume observable $F$,

\[
\left.
\Delta\frac{d^2}{dT^2}\langle F(v)\rangle
\right|_{T=0}
=2\alpha\langle F'(v)U_m'(v)\rangle.
\tag{6}
\]

Taking $F=v/(1+v)$ gives a strictly positive response. Constant-shift
invariance therefore does not extend to universal exact invariance under
finite particle thresholds. This does not by itself rule out approximate
radiative stability.

### A general small-volume-tail theorem

Let a fixed normalized volume probability density satisfy
$p(v)\sim c v^s$ as $v\downarrow0$, with $c>0$ and $s>1/3$. Then

\[
\boxed{
-\langle U_m\rangle
\sim
\frac{3c\,2^{3s-1}}{4\pi^2}
\Gamma\!\left(\frac{3s+3}{2}\right)
\Gamma\!\left(\frac{3s-1}{2}\right)
Z_{3s+3}\,m^{1-3s},
}
\tag{7}
\]

where $Z_r=\sum_{\boldsymbol n\ne0}|\boldsymbol n|^{-r}$.
The proof separates the small-volume part from a uniformly suppressed
positive-volume remainder, then uses positivity and dominated convergence.
For $s\leq1/3$ with the same positive leading asymptotic coefficient, the
expectation diverges at zero volume. Kinetic form-domain membership remains
an additional requirement on a physical state.

For the regular Dirichlet Gaussian packet, $s=2$, so the mean threshold
decays as $m^{-5}$. Explicit positive constants satisfy the global bounds

\[
\frac{C_b}{m^5}-\frac{D_b}{m^{11}}
\leq-\langle U_m\rangle
\leq\frac{C_b}{m^5},
\qquad
C_b=\frac{945b^{3/2}}{2\pi^{3/2}}Z_9.
\tag{8}
\]

The lower bound may be replaced by zero when its displayed expression is
negative. For $b=0.7$, the coefficient is approximately $329.42978$ in the
declared units. Independent finite-cube calculations of
$m^5[-\langle U_m\rangle]$ approach it:

| Mass parameter | Scaled finite-cube expectation |
| ---: | ---: |
| 20 | 328.15416846 |
| 40 | 329.40890382 |
| 80 | 329.42945449 |

The notes bound the omitted lattice tails separately. These decimal quadratures
are not directed-rounding interval certificates.

At any fixed positive volume, heavy-particle Casimir effects are exponentially
suppressed. A quantum state that assigns weight to volumes of order $m^{-3}$
can instead produce the power law in (7). A state supported at
$v\geq v_{\min}>0$ retains an explicit exponential bound. The distinction
comes from the state, not from a failure of heavy-particle decoupling.
The formal large-mass limit is a theorem within this effective truncation;
it is not a claim about trans-Planckian physics.

**Evidence:** [threshold and decoupling proofs](vacuum_quantum/CASIMIR_RESPONSE.md),
[threshold checks](vacuum_quantum/casimir_threshold_results.json),
[decoupling checks](vacuum_quantum/quantum_decoupling_results.json).

## 6. What remains on the route to a full landmark solution

For PC-2, the next essential tasks are complete gauge and scalar matching,
direct topological matching where required, quantum insertions of quality
operators, and consistency of the allowed renormalized boundary conditions
under running. Pole spectra, phenomenology, cosmological selection and a
complete physical angle must refer to the same model. The present tree-quality
bound, quantum vacuum theorem and scalar mass-phase result cannot be added
and declared a total angle while those terms are uncomputed.

For PC-109, the unitary model needs a justified physical state and boundary
prescription, observed-curvature selection, the full time-dependent matter
response, and an extension beyond homogeneous minisuperspace. The finite
threshold calculation identifies a concrete surviving effect, and the tail
theorem tells us which state property controls it.

The repository includes analytic derivations, actual computational outputs,
independent internal reviews and precise exclusions. The combined runner
records fresh local outputs; the CI record separately identifies the tested
public commit and actual remote outcome. A passing calculation is not an
external assessment of the physical theory, a historical novelty determination,
or a full Physics Commons verdict. No Lean certificate is claimed.

See [claim registry](claim_registry.json), [internal review](REVIEW.md),
[provenance](PROVENANCE.md) and [research log](log.md).
