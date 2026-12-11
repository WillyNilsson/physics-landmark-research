# The SM/heavy-fermion sector left by the interaction scaling

**Conclusion:** the proposed scaling suppresses new scalar and new gauge interactions while leaving an ordinary three-down-singlet Nelson–Barr sector intact. The published absence of analytic, nondecoupling two-loop terms does apply to that limiting sector. It does not remove its broken-electroweak two-loop terms or mixed three-loop invariants. A numerical total-angle bound has not been calculated here.

## 1. Which interactions remain

The transformation rescales new singlet vevs by `1/delta` and their Yukawa couplings by `delta`, with `MF` fixed. All products entering the colored mass matrices remain fixed. After exact mass diagonalization, the ordinary Higgs Yukawas `Yd,Yu,YB`, the SM gauge couplings and the induced weak mixing remain fixed as well. The lightest heavy down mass stays near 3 TeV; reducing `delta` does not raise it or reduce its SM Higgs coupling.

The exotic `E` remains a massive colored particle with its ordinary SM gauge interactions. Its real mass and absence of SM Higgs mixing introduce no new CP-odd flavor spurion, although its CP-even effects can modify running or higher-order coefficient functions. The new scalar fluctuation vertices do vanish in the stated scaling limit.

There is a necessary gauge-kinetic qualification. For two abelian fields with kinetic mixing `chi`, canonical normalization gives the massive field the current

$$
\frac{\delta g_A J_A-\chi g_YJ_Y}{\sqrt{1-\chi^2}}.
$$

Holding `chi` fixed would leave a hypercharge-like new-vector interaction as `delta` tends to zero. The parent homothety avoids this by scaling the hypercharge/new-vector mixing entries with `delta`; purely new/new kinetic mixing can remain fixed. The canonical vector mass is `m0/sqrt(1-chi^2)`, so the fixed mass bilinear and the physical canonical mass need not be exactly identical along this scaling. This distinction does not affect the fixed fermion matrices below.

The original label `epsilon=.1` describes the reference point. After rescaling, the vev ratio `f/MF` itself changes; the unchanged physical mixing is the product `HF f/MF`.

## 2. Exact mapping to the conventional multi-mediator theory

Before electroweak breaking, write the lower three rows of the down mass matrix as

$$
C=(\xi,\ m_\psi),\qquad
\xi=\begin{pmatrix}0&0&0\\f&0&0\\0&f&0\end{pmatrix},
\qquad
m_\psi=\begin{pmatrix}M_D&-u&iu\\0&M_F&0\\0&0&M_F\end{pmatrix}.
$$

The ordinary doublets couple through the real matrix `Y0` only to the original three down singlets. All three added down fermions have the same SM gauge representation. A biunitary rotation confined to their left and right fields makes `m_psi` positive diagonal, moving its complex phases into `xi` without changing the original real `Y0` or `Yu`. Since

$$
\det m_\psi=M_D M_F^2>0,
$$

the relative determinant phase of those rotations is zero; no net anomalous color phase is introduced. This is precisely a three-down-singlet Nelson–Barr fermion sector once the new interactions are removed. A complex off-diagonal entry in the original heavy-heavy block is therefore not an obstruction to applying the multi-mediator classification.

Valenti and Vecchi explicitly treat multiple mediators in section 2.3 and exclude analytic nondecoupling two-loop contributions; their leading analytic invariants are three-loop structures. Appendix B retains nonanalytic, vev-suppressed two-loop contributions involving ordinary weak and Higgs fields. Their loop functions and order-of-magnitude estimates are not a model-specific numerical certificate for the present benchmark. [1]

## 3. A further exact restriction of this particular texture

For the aligned vevs, rephase the second ordinary down family and `F2` by `i`, on both left and right. In the ordering `(d1,d2,d3,D,F1,F2)`, use

$$
P=\operatorname{diag}(1,i,1,1,1,i).
$$

Then `P† M_down P` is completely real: the `D,F2` entry `iu` becomes `-u`, while the real diagonal and `F2,d2` entries remain real. Extend the second-family rephasing vectorially to the up fields when viewing it as a full SM field change; the up Yukawa matrix generally becomes complex. The paired colored transformations have no anomalous phase.

Therefore every pure down/heavy CP-odd invariant is zero in this texture, including possible three-mediator structures built solely from heavy Yukawas and masses. This does not restore CP with the physical up Yukawa present. Mixed up/down/heavy invariants survive.

## 4. Reproducible finite-matrix diagnostics

Diagonalize `C C†=U M² U†` and form the orthonormal heavy right vectors

$$
R=C^\dagger U M^{-1},\qquad
Y_B=(Y_0,0)R.
$$

The light left Gram matrix is exactly

$$
H_d=(Y_0,0)(Y_0,0)^\dagger-Y_BY_B^\dagger.
$$

These formulas avoid a small-vev or small-messenger-mixing approximation. For the reference `MF=100000 GeV`, `epsilon=.1` input, the verifier obtains:

| Quantity | Value |
|---|---:|
| Heavy masses at `H=0`, GeV | `3002.5304088`, `100498.7562112`, `105232.6683630` |
| `||YB||_F²` | `6.39684999046e-8` |
| `||YB||_op` | `2.52711077458e-4` |
| Third `Q` row of `YB` | exactly zero |
| Leading left-heavy mixing norm squared, `(v²/2) Tr(M^-1 YB†YB M^-1)` | `2.10787584129e-10` |

These quantities are unchanged by the fixed-mass interaction scaling. The unbroken heavy masses are not assumed equal to a leading four-state effective pole mass.

To exhibit a surviving mixed invariant, define `H=YB†YB` and `HuB=YB†HuYB`. With the specifically chosen diagnostic weight `F=log(M²/MF²)`,

$$
\mathcal I_{\log}=\operatorname{Im}\operatorname{Tr}([H_{uB},H]F)
=3.58868555058\times10^{-21}.
$$

The same expression weighted by `M²/MF²` gives `5.15395733354e-22`. These nonzero numbers demonstrate that the remaining up/heavy sector violates CP and admits these mixed CP-odd flavor structures. They do not prove that the structures have nonzero coefficients in theta at any particular loop order. **They are not loop coefficients, predictions of theta or upper bounds.** In particular, the unknown physical loop kernel has not been replaced by the logarithm used for this diagnostic.

The exact down rephasing, heavy determinant and scaling identities, and the 85-digit finite-matrix calculation are in `verify_decoupling_residual.py`; outputs are in `decoupling_residual_results.json`. The residual weak two-loop matching and irreducible higher-loop coefficient functions remain the quantitative obstruction. Sending `delta` to zero does not eliminate that task.

[1] A. Valenti and L. Vecchi, *The CKM Phase and theta-bar in Nelson–Barr Models*, JHEP 07 (2021) 203, arXiv:2105.09122v2, sections 2.2–2.3 and appendix B, https://arxiv.org/html/2105.09122v2 . The model mapping, exact rephasing and numerical diagnostics above are calculations for the present texture, rather than numerical results quoted from that paper.
