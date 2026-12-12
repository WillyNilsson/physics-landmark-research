# Scalar-vacuum quality and a calculated radiative phase force

## Completed results

**The classical scalar-potential quality gap is closed for a stated open local domain around the selected boundary.** Every ordinary-CP-even gauge-invariant derivative-free potential operator of dimension at least five is allowed with an independent unit coefficient bound. An exact rational contraction certificate proves a nearby unique local minimum uniformly for the coherent deformation interval $0.1\le\delta\le1$. The complete mass/topological tree-quality certificate is recomputed over that vacuum's magnitude envelope, giving

$$
|\Delta\bar\theta_{\rm tree}|\le1.125218308133\times10^{-11}.
$$

The certificate fixes the renormalizable boundary potential and does not include its nonlinear loop corrections. It is not a bound on the total physical angle.

**The physical up sector generates a nonzero two-loop force on the phases.** In the gaugeless, zero-tree-Higgs-portal theory, the complete CP′-odd two-loop scalar potential is

$$
V_{\rm odd}^{(2)}=A\sin(\beta-\alpha),\qquad
A=-0.00141431376106773287\ {\rm GeV}^4.
$$

This uses the full three-up/six-down mass sum and the actual renormalized sunset function. Its renormalization-scale derivative cancels the one-loop up-spurion beta insertion into the full one-loop down potential exactly. The leading two-loop response at $\delta=0.1$ is $\alpha=-\beta=-1.464323414\times10^{-23}$. The phase force is a potential calculation, not theta; W/gauge graphs remain outside its scope.

## Why the distinction matters

Gauge invariance permits CP′-odd renormalizable scalar terms already at dimensions two and three. Their absence in the selected boundary is not automatic. The full theory with a generic real up Yukawa does not possess the restricted down-sector CP′ symmetry. The calculated two-loop force demonstrates this directly, while also showing that this specific source is very small at the displayed point.

Higher-dimensional potential terms give different forces. For example,

$$
(\chi^*\eta_1\eta_2)|\chi|^2/\Lambda+\mathrm{h.c.}
$$

shifts both eta phases by approximately $-4.239692688\times10^{-10}$ at $\delta=0.1$. Its exact symmetric stationary solution has only second-order radial changes. The renormalizable colored determinant remains real for arbitrary eta phases, so neither this displacement nor the up-induced displacement is directly a strong-angle prediction.

## Quantitative domain

The seven-coordinate gauge-slice contraction uses radius $10^{-4}$, with derivative norm bound $0.00052526245805$. Its refined bounds allow a Higgs-vev fractional change below $5.244\times10^{-6}$, X below $4.097\times10^{-10}$, chi below $7.598\times10^{-12}$, and each eta modulus below $1.068\times10^{-9}$. All eta phases are still treated uniformly in the mass-quality calculation. The published fixed-magnitude bound is reproduced exactly when the envelope is set to zero.

The positive rational similarity weights from $\delta=0.1$ remain a valid mass-quality certificate for larger delta: the renormalizable inverse-matrix envelope is fixed and all singlet monomial weights decrease. The new neutral-SM gauge embedding changes no scalar charges, so the scalar catalogue, basin and mass-quality selection rules apply unchanged.

## Files and verification

- [POTENTIAL_QUALITY_BASIN.md](POTENTIAL_QUALITY_BASIN.md): coefficient convention, complete low-dimensional catalogue, infinite tail, local existence/uniqueness and positive curvature, magnitude envelope and enlarged tree-angle bound.
- [TWO_LOOP_PHASE_FORCE.md](TWO_LOOP_PHASE_FORCE.md): actual charged-Goldstone kernel, Weyl factors, exact phase dependence, GIM moments, RG-scale identity and the explicit potential-quality example.
- `verify_potential_quality.py` writes `potential_quality_results.json`.
- `verify_phase_forces.py` writes `phase_force_results.json`.

There are **two calculation scripts** in this directory. The gauge branch preserves a separate independent phase-force audit. The parent independently reviewed the rational basin and enlarged inverse-matrix treatment; the gauge agent independently reproduced the two-loop coefficient using a different sunset representation and physical-GeV mass construction. This is internal review, not external acceptance.

## Remaining physical obligations

The full nonlinear one-loop potential needs a uniform finite-radius bound before the classical basin can be promoted to a quantum-vacuum certificate. Gauge/W two-loop phase forces, higher-loop scalar alignment, arbitrary ultraviolet renormalizable CP′-odd terms, and quality-insertion loop matching remain. Pole masses, running/refitting, global vacuum selection and phenomenology are separate. No all-orders strong-angle bound, completed landmark solution or historical novelty certification is claimed.
