# PC-109: finite-energy scalar audit and a bounded moderate-species lead

**Round 005 — 11 December 2026. Finite-order and regulator-specific results; no full unitarity, ultraviolet or all-mode-stability claim.**

Read `CORRECTED_GLOBAL_SADDLE.md` first. The small fermion spectrum satisfies corrected leading stationary equations, but its global composite-operator response has no small loop hierarchy. This note records the independent local scattering calculation, the actual Gaussian winding support, the paired fermion audit, and the limited improvement available from a scaled spectrum.

## 1. A contact term that survives the dynamical-radius test

The local scalar density is

$$
F(X)=-\frac N2X^2+A X+\mathrm{constant},
\quad X_0=1/L,\quad T=N-AL>0,\quad x=N/T>0.
\tag{1}
$$

For the zero Kaluza–Klein modes, use the four-dimensional Einstein-frame metric

$$
ds_5^2=t^{-1}g^E_{\mu\nu}dx^\mu dx^\nu
+L^2t^2(dy+A_\mu dx^\mu)^2,
\quad Y=y+\pi(x),
\quad B_\mu=\partial_\mu\pi-A_\mu.
$$

Here $L$ is the reference circumference and $t=1$ at the saddle. The exact reduced scalar density is

$$
\mathcal L_E=
-\frac{N}{2Lt^3}-\frac{NL}{2}B^2
+\frac A{t^2}\sqrt{1+L^2t^3B^2}
+\hbox{terms independent of }B.
\tag{2}
$$

Its quadratic coefficient is $-L(N-ALt)B^2/2$, its quartic coefficient at the saddle is $-AL^4(B^2)^2/8$, and its radius–vector coupling is $+AL^2(t-1)B^2/2$. These follow by differentiation of (2); the radius has not been frozen before its exchange is assessed.

With $M_4^2=L/\kappa_5^2$, normalize

$$
\chi=\sqrt{LT}\,\pi,\qquad
\varphi=\sqrt{3/2}\,M_4\log t.
$$

For energies above the small graviphoton mass, the Goldstone description of the longitudinal mode gives

$$
\mathcal L_4=-\frac{(x-1)L}{8T}(\partial\chi)^4,
\qquad
\mathcal L_{\varphi\chi\chi}=
\frac{g_\varphi}{2}\varphi(\partial\chi)^2,
\quad
g_\varphi=\frac{x-1}{M_4}\sqrt{\frac23}.
\tag{3}
$$

The corresponding contact and scalar-exchange contributions to the massless external amplitude are

$$
\mathcal A_{\rm contact}
=-\frac{(x-1)L}{4T}(s^2+t^2+u^2),
$$

$$
\mathcal A_{\rm radius}
=-\frac{g_\varphi^2}{4}
\left[\frac{s^2}{s-m_\varphi^2}
+\frac{t^2}{t-m_\varphi^2}
+\frac{u^2}{u-m_\varphi^2}\right].
\tag{4}
$$

The exchange behaves differently in different limits. Below the radion mass it can cancel or substantially change a local quartic coefficient. That is why round 002's zero-momentum, $Z=0$ contact cancellation remains relevant. At fixed nonzero energy with $\kappa_5^2\to0$, however, $g_\varphi^2\to0$ while the contact in (4) remains finite. The new contact calculation is therefore a real leading decoupling amplitude, not the previously invalid inference from a frozen-radius potential.

Graviton exchange and corrections to the longitudinal equivalence limit are weak-gravity effects in this limit. A massless gravitational forward pole prevents interpreting an unregulated finite-$\kappa_5$ partial wave as the following scalar calculation. We take the decoupling limit and do not claim a complete finite-gravity scattering matrix.

The elastic scalar partial wave is

$$
a_0(s)=-\frac{5(x-1)Ls^2}{192\pi T}.
\tag{5}
$$

The scale at which this tree expression reaches $|\operatorname{Re}a_0|=1/2$ is

$$
E_{\rm elastic}=
\left[\frac{96\pi T}{5|x-1|L}\right]^{1/4}.
\tag{6}
$$

It is a necessary diagnostic of perturbation theory in this channel, not a proof of unitarity in every channel. For the original moderate round-004 values $x=5,TL^3\simeq370.346$, it is only about $8.64/L$; choosing a universal cutoff $100/L$ was not justified by this channel. For small $|x-1|$, the scale grows, but that alone does not control every vertex or the global source.

## 2. Why a tiny noncanonical coefficient is insufficient by itself

Writing $q=\pi_y/X_0$ and $s=(\partial_\mu\pi)^2/X_0^2$, the square root is

$$
\sqrt{(1+q)^2+s}
=(1+q)+\sum_{m\geq1}{1/2\choose m}s^m(1+q)^{1-2m}.
\tag{7}
$$

All these interaction vertices are linear in $A$, hence linear in $x-1$. In particular, the quartic is not proportional to $(x-1)^2$. There are arbitrarily high vertices, and the expansion about the nonzero gradient has its own field-amplitude domain. Smallness of the cubic squared or of one elastic partial wave does not establish a uniform high-order expansion.

The source calculation in the companion note makes this failure concrete. At the exactly Gaussian local point, differentiating with respect to the global multiplier inserts the whole nonlinear $X$, and its higher Wick contractions survive. Taking $x\to1$ does not make them vanish. The finite source parameter $C/(NL^3)$, its renormalized composite definition and the permitted foliation domain must also be controlled.

A hard, spherically symmetric five-dimensional Gaussian momentum cutoff gives the simple canonical-point diagnostic

$$
\frac{\langle(\partial\pi)^2\rangle_{\rm UV}}{X_0^2}
=\frac{(\Lambda L)^5}{60\pi^3NL^3}.
\tag{8}
$$

This is a positive ultraviolet variance, unlike the subtracted winding contractions used in the source calculation. Its regulator dependence is explicit. Smallness supports a local gradient expansion but does not by itself prove a full path integral restricted to a globally nonvanishing spacelike gradient. The foliation domain, global compensator fluctuations and ultraviolet matching remain separate requirements.

## 3. Winding support needs derivative bounds as well as a potential bound

For an ordinary-speed massless real polarization, write the winding proper-time integral with cutoff $s\geq\Lambda^{-2}$. With $r=\Lambda L$, the discarded fraction of the full massless potential is

$$
f_W(r)=\frac1{\Gamma(5/2)\zeta(5)}
\sum_{w\geq1}\frac{\Gamma(5/2,w^2r^2/4)}{w^5}.
\tag{9}
$$

The radius derivatives weight shorter proper times more strongly. In units in which the full massless pressure kernel is 5 and the Hessian kernel is 20, the discarded positive tails are

$$
f_Q(r)=\frac{2}{\Gamma(5/2)\zeta(5)}
\sum_{w\geq1}\frac{\Gamma(7/2,w^2r^2/4)}{w^5},
$$

$$
f_P(r)=\frac1{\Gamma(5/2)\zeta(5)}
\sum_{w\geq1}\frac{4\Gamma(9/2,w^2r^2/4)-6\Gamma(7/2,w^2r^2/4)}{w^5}.
\tag{10}
$$

The Hessian integrand is positive over the omitted range for $r\geq\sqrt6$. A positive mass contributes an extra $e^{-M^2s}\leq1$, so the same functions bound the absolute tails per massive polarization. For a signed spectrum one must sum absolute multiplicities when using a bound, rather than assuming the omitted parts cancel.

| $\Lambda L$ | Potential fraction $f_W$ | Pressure tail $f_Q$ | Hessian tail $f_P$ |
|---:|---:|---:|---:|
| 6 | 0.00284148 | 0.0577186 | 1.01408 |
| 7 | 0.000167779 | 0.00448541 | 0.107281 |
| 8 | $5.72968\times10^{-6}$ | 0.000195847 | 0.00613376 |
| 10 | $1.33645\times10^{-9}$ | $6.96522\times10^{-8}$ | $3.42711\times10^{-6}$ |

The energy is already accurately saturated at a cutoff where its second radius derivative is appreciably less accurate. The checker includes a positive bound on the uncomputed winding tail. These are exact diagnostics for the chosen proper-time truncation of the specified Gaussian operators. They are **not** regulator-independent bounds on an unknown ultraviolet completion. The broader ultraviolet sensitivity of compactification Casimir energies is established prior literature.[1]

For an anisotropic scalar the potential support uses $r=\Lambda L/\sqrt{x}$. Radius derivatives of $x(L,D)$ add further terms; (10) is not silently applied to those terms without differentiation. The near-canonical replicated examples use (10) for their many ordinary-speed free fields, while the single compact scalar remains subject to its separate error audit.

## 4. The paired fermion determinant and its limits

For a neutral parity pair of signed masses $+M,-M$, the parity-even effective action is

$$
\Gamma_F=-\operatorname{Tr}_{4}\log(-\nabla^2+R_5/4+M^2).
\tag{11}
$$

The trace is over one four-component five-dimensional spin bundle; the prefactor accounts for both Dirac fields. The Lichnerowicz operator and the standard Laplace heat coefficient give effective rank $-8$ and effective first coefficient $+2R_5/3$, using the convention that a real boson has prefactor $+1/2$.[2] On a slowly curved product, the pair consequently contributes

$$
W_F=\frac{8C}{L^4}c(ML)
-\frac{R_4}{12\pi^2L^2}\mathcal C_3(ML)
+O(R_4^2),
$$

$$
\mathcal C_3(z)=\sum_{w\geq1}\frac{e^{-wz}(1+wz)}{w^3}.
\tag{12}
$$

The dimensional-regularization local bulk vacuum term is

$$
\Delta B_F=-\frac{M^5}{15\pi^2}.
\tag{13}
$$

It shifts the bulk compensator in the fixed-sector construction. Curvature thresholds renormalize gravitational operators and are not canceled by an additive-vacuum identity. The corrected variational equations retain the independent $W_R$ derivative when such terms are kept.

For the parity audit, one may define the paired determinant with conjugate regulator choices. Up to a field-independent normalization, the two first-order determinants combine to the determinant of $\mathcal D^\dagger\mathcal D+M^2$; their parity-odd phases cancel in this specified pair. The periodic spin structure on the closed circle is part of the model. The fields have no additional gauge charges. Known five-dimensional gauge and mixed gauge/gravitational Chern–Simons terms induced by massive charged fermions are odd in the parity representation and proportional to the relevant charges; the primary computation explicitly displays these features.[3] This checks the proposed neutral paired Gaussian sector. It is not a classification of all global anomalies, charged ultraviolet states, membranes or boundary theories.

The equal physical masses can be maintained by a parity/flavor-exchange symmetry of the pair. Their chosen value relative to the radius is still a model input. Supersymmetric massive-spectrum Casimir stabilization and positive minima already have extensive primary prior art; no novelty claim is made for using a massive fermionic spectral function.[4,5]

## 5. A bounded scaled-spectrum lead

Consider the explicit family

$$
N_V=2(p-1),\qquad N_{\rm Dirac}=2p,
$$

with the Dirac fields arranged in parity pairs at $ML=2$. At $x=1$, the total bosonic/fermionic polarizations are $6p$ and $8p$, so $Q=pQ_0$, $P=pP_0$. Choosing $n=2,e=0.8/p$ retains the same leading local $r$ and radion bracket as the corrected small-spectrum example. Its **corrected** area factor is $1+0.8/p$, not one. Flux data must be chosen or solved with that quantum equation.

The known source terms scale as

$$
\Delta_1=\frac{0.8}{p},\qquad
\Delta_2=-\frac{1.76}{p^2},\qquad
\Delta_3=\frac{11.52}{p^3}.
\tag{14}
$$

The following finite diagnostics use $x=1.001$ for scattering and $\Lambda L=8$. The gradient variance and source columns are evaluated at the canonical reference point; they are not a claimed all-order calculation at the neighboring saddle.

| $p$ | Added Maxwell / Dirac fields | $|\Delta_2|/\Delta_1$ | $|a_0|$ at $E_{\rm cm}L=16$ | Gaussian ultraviolet gradient ratio (8) |
|---:|---:|---:|---:|---:|
| 1 | 0 / 2 | 2.2 | 2.76047 | 89.4127 |
| 100 | 198 / 200 | 0.022 | 0.0276047 | 0.894127 |
| 1000 | 1998 / 2000 | 0.0022 | 0.00276047 | 0.0894127 |

For the ordinary-speed spectra, the conservative absolute Hessian-tail bound at $\Lambda L=8$ is $14p f_P$. Multiplying by $e=0.8/p$ gives less than 0.069 in the dimensionless radion bracket, versus the displayed leading bracket 7.4787. This identifies a meaningful scale for a future calculation; it does not bound unknown matching operators or the single scalar's entire interacting determinant.

The gravitational species condition still has to hold:

$$
\kappa_5^2N_{\rm pol}\Lambda^3\ll1,
\qquad \Lambda<(\kappa_5^2N_{\rm pol})^{-1/3}.
$$

For example, $\kappa_5^2/L^3=10^{-12}$, $p=1000$, $\Lambda L=8$ gives the former parameter $7.168\times10^{-6}$. The same power counting bounds induced Einstein and curvature-squared terms at the chosen cutoff; it does not determine their finite matching coefficients.

This family suggests that a carefully matched calculation might reduce the earlier enormous multiplicity to hundreds or thousands of fields. **That improvement is not yet a certified controlled branch.** The moderate $p=100$ example has an order-one ultraviolet gradient-variance diagnostic, and neither example supplies the full square-root vertex analysis, its regulated spacelike domain, the complete off-shell gravity spectrum or matched composite constraints. The lead is retained with these measured quantities instead of being promoted to a full solution.

## Primary-source audit

1. Y. Asai and Y. Sakamura, *UV sensitivity of Casimir energy*, [arXiv:2112.04708](https://arxiv.org/abs/2112.04708). Primary abstract and journal discussion of cutoff profiles read. Supports the need to distinguish a particular cutoff diagnostic from a universal ultraviolet error bound.
2. D. V. Vassilevich, *Heat kernel expansion: user's manual*, [hep-th/0306138](https://arxiv.org/abs/hep-th/0306138). Full relevant spinor operator, equation (3.27), and Laplace coefficient (4.27) inspected. The explicit product coefficients above are derived here from those standard operator identities.
3. F. Bonetti, T. W. Grimm and S. Hohenegger, *One-loop Chern-Simons terms in five dimensions*, [arXiv:1302.2918](https://arxiv.org/abs/1302.2918). Full Section 2 and Tables 2.1–2.2 inspected for parity representations, charges and induced Chern–Simons terms. Their conclusions are not a complete ultraviolet consistency proof for this model.
4. E. Dudas and M. Quirós, *Five-dimensional Massive Vector Fields and Radion Stabilization*, [hep-th/0503157](https://arxiv.org/abs/hep-th/0503157). Relevant full Section 5 was audited in round 004 for pre-existing positive/zero Casimir minima.
5. G. von Gersdorff and A. Hebecker, *Radius Stabilization by Two-Loop Casimir Energy*, [hep-th/0504002](https://arxiv.org/abs/hep-th/0504002). Primary abstract read for prior two-loop stabilization and perturbative-control context; no full-paper or novelty audit claimed.

The global sequestering background sources remain those in the round-004 manifest. The correction here follows direct variation of the specified effective action and does not depend on importing another theory's measure.
