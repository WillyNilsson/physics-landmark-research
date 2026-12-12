# Exact one-loop kinetic mixing for the neutral-SM re-embedding

**Calculated quantity.** This note gives the real, CP-even hypercharge/new-current vacuum polarization at unbroken electroweak symmetry, with exact heavy singlet mixing. Its zero-momentum heavy part is a local kinetic threshold. It is not a two-loop strong-angle coefficient or an upper bound on theta. In particular, its zero-momentum value must not be used as a constant inside a graph whose momentum reaches the heavier vector or messenger scales.

The calculation quantifies an actual limitation of the neutral-SM leading-class zero: kinetic mixing is regenerated at one loop, so the missing upstream gauge endpoint returns at an additional radiative order.

## 1. Normalization and one-loop kernel

Write the abelian kinetic Lagrangian as

$$
\mathcal L_{\rm kin}=-\frac14 K_{ab}F_a^{\mu\nu}F_{b\mu\nu},
\qquad
\mathcal L_{\rm int}=\sum_a g_a A_a^\mu J_{a\mu}.
$$

The off-diagonal entry appears twice in the symmetric sum, giving `−K_Ya F_Y F_a/2`. We use MSbar and define the polarization contribution so that local heavy matching is

$$
\Delta K_{Ya}=\Pi^{\rm heavy}_{Ya}(0).
$$

For a massive Dirac multiplet i with multiplicity `Nc`, vector hypercharge `Yi`, and diagonal new left/right charges `qLi,qRi`, the subtracted one-loop integral is

$$
\Pi_{Ya}(P)=\frac{g_Yg_a}{4\pi^2}
\sum_i N_cY_i(q_{Li}^a+q_{Ri}^a)
F(P,m_i^2;\mu^2),
$$

$$
F(P,m^2;\mu^2)=\int_0^1 dx\,x(1-x)
\log\frac{\mu^2}{m^2+Px(1-x)},\qquad P=-p^2\geq0.
\tag{1}
$$

A massless Weyl multiplet contributes its single chiral charge to the same weight. The normalization follows by taking the vector part of the new current, `(qL+qR)/2`, in the ordinary two-current fermion loop. The axial/vector two-point trace vanishes: there are too few independent external vectors to produce a nonzero epsilon tensor. Hypercharge conservation enforces transversality. Since hypercharge is the identity within the massive down-singlet representation, a single off-diagonal new-current insertion cannot close the flavor trace.

Useful exact checks are

$$
F(0,m^2;\mu^2)=\frac16\log\frac{\mu^2}{m^2},
\qquad
F(P,0;\mu^2)=\frac16\log\frac{\mu^2}{P}+\frac5{18},
$$

$$
F(P,m^2;\mu^2)=\frac16\log\frac{\mu^2}{m^2}
-\frac{P}{30m^2}+\frac{P^2}{280m^4}+O(P^3/m^6).
\tag{2}
$$

The scalar fields give no mixed Y/new contribution because none carries both types of charge. The unbroken SM fermions with zero new charge also give none, except that the massless right-down combinations inherit a new current through their exact singlet mixing. Those combinations must be retained.

## 2. Exact heavy and light projectors

At `H=0`, use the rectangular mass matrix

$$
C=\begin{pmatrix}
0&0&0&M_D&-u&iu\\
f&0&0&0&M_F&0\\
0&f&0&0&0&M_F
\end{pmatrix}.
$$

Let

$$
CC^\dagger=U_L\widehat m^2U_L^\dagger,
\qquad R=C^\dagger U_L\widehat m^{-1},
\qquad P_{R,\rm light}=1-RR^\dagger.
$$

Then the heavy diagonal charges used in (1) are

$$
q_{Li}^a=(U_L^\dagger Q_L^aU_L)_{ii},
\qquad q_{Ri}^a=(R^\dagger Q_R^aR)_{ii}.
$$

For the down singlets,

$$
Q_L^{A'}=\operatorname{diag}(1,-1,-1),
\quad Q_L^T=\operatorname{diag}(1,0,0),
$$

$$
Q_R^{A'}=\operatorname{diag}(0,0,0,0,-1,-1),
\quad Q_R^T=\operatorname{diag}(0,0,0,1,0,0).
$$

Their color/hypercharge weight is `Nc Y=−1`. The E fermion has `Nc Y=+1` and chiral charge sums `−1,−2`. The total massless right-down weights are

$$
w_{\rm light}^{A'}=0.0100552933754,
\qquad w_{\rm light}^{T}=-0.984415369084.
\tag{3}
$$

Adding these to the massive down and E weights reproduces exactly the full Weyl traces `2,−4`. The sizeable second number is not an original SM gauge charge: it is the current of a massless singlet mixture after spontaneous new-gauge breaking. The original Q and up rows remain neutral before extra EW vevs are inserted.

The local hard threshold omits the massless contribution because the identical light loop is subtracted in full/EFT matching. The full finite-momentum polarization includes it. Integrating out chiral matter also entails anomaly/Wess–Zumino matching for the lower EFT; this two-point calculation is not a substitute for that operator analysis. No anomalous light rephasing or theta redistribution is performed here.

## 3. Benchmark threshold

Take the round006 zero-Ymix boundary, with the neutral-SM charge modification and `delta=.1`:

$$
g_Y=.36,\qquad g_{A'}=g_T=.01,
\qquad K_{A'T}=.01,\qquad\mu=M_F=100000\ {\rm GeV}.
$$

The fermion masses remain fixed under the interaction scaling:

$$
m_{D_i}=(3002.53040881,100498.756211,105232.668363)\ {\rm GeV},
\qquad m_E=10000\ {\rm GeV}.
$$

The actual one-loop local thresholds are

$$
\boxed{\Delta K_{YA'}=-1.60047161319\times10^{-4},
\qquad \Delta K_{YT}=-2.38686141283\times10^{-4}.}
\tag{4}
$$

These are in the original charge basis, with the displayed nonzero `K_A′T`. Canonical normalization multiplies the mixing row by `K_new^(-1/2)`. In the verifier's chosen real vector-eigenstate signs, the corresponding row is

$$
(-1.42532124482\times10^{-4},\ -2.48022022456\times10^{-4}),
$$

and the tree vector masses are `634.875953872` and `63776.9163975 GeV`. Eigenvector signs are conventional; the charge-basis values in (4) avoid that ambiguity.

Equation (4) is dimension-four matching below all integrated fermion masses. The full kernel (1), rather than (4), is required at larger loop momentum. Displaying vector-basis projections does not make the local approximation valid at the heavier vector pole.

## 4. Running and the trace-free direction

At a zero Y/new-mixing boundary, the one-loop beta function in the kinetic convention above is

$$
\mu\frac{dK_{Ya}}{d\mu}
=-\frac{g_Yg_a}{12\pi^2}
\sum_{\rm Weyl}Yq_a.
\tag{5}
$$

This agrees with Luo–Xiao equations (22)–(23), with Weyl `kappa=1/2` and no mixed-charge scalars [1]. The explicit derivative of (1) has the opposite sign, so `K+Pi` is scale independent at this order, with couplings held at their tree values inside a one-loop expression. Numerically the beta functions are

$$
\beta_{K_{YA'}}=-6.07927101854\times10^{-5},
\qquad \beta_{K_{YT}}=1.21585420371\times10^{-4}.
$$

The total ultraviolet trace for `2A′+T` is zero. Nevertheless, its **full**, massless-plus-heavy Euclidean polarization at `P=M_F²` is

$$
2\Pi_{YA'}(M_F^2)+\Pi_{YT}(M_F^2)
=-2.12761073109\times10^{-4}\ne0.
\tag{6}
$$

The result is independent of the subtraction scale at this order; the verifier changes `mu²` by a factor of four and checks that cancellation. At `P=m_D1²` it is `−6.77846120017e−4`. Thus cancellation of a total beta-function trace is insufficient to cancel the physical split-mass current correlator.

The leading mixing is real and CP even. At fixed fermion masses, its values scale linearly with `delta` because the new gauge coupling does. An induced upstream hypercharge coupling followed by a native downstream new-gauge coupling carries two powers of `delta` and one extra loop compared with a freely chosen tree mixing. This is loop-order counting, not a bound on the resulting CP-odd amplitude.

## Verification and remaining task

Run `python match_kinetic_mixing.py`. It checks exact kernel moments, the heavy-right orthonormality and charge trace, the threshold/RG normalization, and the full trace-free correlator's scale independence. Finite-momentum integrals are independently evaluated with tanh–sinh and endpoint-resolved Gauss–Legendre quadrature. Their difference is required below `1e−60` at 70-digit working precision. `kinetic_mixing_results.json` contains the diagonal charges, weights and results.

The remaining calculation is not obtained by multiplying (4) by the round006 charge invariant. It requires the complete linked higher-order amplitude or a controlled effective-theory computation with its Goldstone, counterterm and topological partners. The ordinary broken-EW two-loop heavy-fermion sector remains as well. This note completes a one-loop current-correlator subcalculation and no larger strong-angle claim.

[1] M. Luo and Y. Xiao, *Renormalization Group Equations in Gauge Theories with Multiple U(1) Groups*, Phys. Lett. B 555 (2003) 279–286, arXiv:hep-ph/0212152v2, equations (22)–(23). https://arxiv.org/pdf/hep-ph/0212152 . The finite mixed-mass projection and benchmark above are calculated here.
