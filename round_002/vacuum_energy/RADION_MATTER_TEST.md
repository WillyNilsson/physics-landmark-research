# Ordinary-radion completion: light scalar and density-induced loss of the selected minimum

11 December 2026. Project direction: Willy Nilsson. Derivation and code: ChatGPT.

## Result and assumptions

The round-001 potential has a positive local minimum as an analytic function. If it is placed in an ordinary five-dimensional Einstein circle compactification with a positive radion kinetic term and massive matter minimally coupled to the Jordan metric, it gives an unscreened scalar of gravitational strength and a cosmological-scale range. That unscreened completion conflicts with the Cassini measurement of the post-Newtonian parameter gamma.

Adding the ordinary density coupling does not automatically supply a chameleon cure. The continuation of the selected minimum has a local saddle-node at a conserved matter density approximately 382.9467 times its vacuum energy. The stationary minimum and maximum meet, with the local curvature falling to zero. This fold is certified with interval arithmetic.

These are conditional tests of the exact 001 potential. They are **not** tests of a physical radion in the projectable-lapse theory: that theory does not permit the assumed local circumference field. They do not rule out different spectra, couplings, multiple fields, kinetic screening, or other stabilization potentials. No spatial stellar screening solution or cosmological evolution was computed.

## 1. Canonical field and matter coupling

For a circle of circumference L, the Jordan Einstein-Hilbert coefficient is proportional to \(M_5^3L\). At a reference circumference \(L_0\), write \(M_4^2=M_5^3L_0\). The Einstein metric is

\[
g^E_{\mu\nu}=\frac L{L_0}g^J_{\mu\nu}.
\]

Ordinary dimensional reduction gives the canonically normalized field

\[
\phi=\sqrt{\frac32}\,M_4\log\frac L{L_0}.
\]

A particle with fixed Jordan mass has Einstein mass \(m_E=m_J A(\phi)\), where

\[
A(\phi)=\left(\frac L{L_0}\right)^{-1/2}
=e^{-\phi/(\sqrt6M_4)},\qquad
\beta=M_4\frac{d\log A}{d\phi}=-\frac1{\sqrt6}.
\]

This coupling follows from the specified matter choice. Bulk matter with radius-dependent Jordan masses, nonminimal matter or screened multifield theories require their own calculation. The standard circle reduction and the light-radion problem are discussed in Cui and Ning [1]; our exact trial potential differs from theirs.

## 2. Mass and unscreened force

Let \(x=mL\) and \(V_E=K v(x)\), with \(K>0\) a fixed normalization. At a stationary point,

\[
m_\phi^2=\frac{2Kx_0^2}{3M_4^2}v''(x_0),
\qquad
H_{\rm DE}^2=\frac{K v(x_0)}{3M_4^2}.
\]

Consequently the unknown dimensional normalization cancels:

\[
\frac{m_\phi}{H_{\rm DE}}
=\sqrt{\frac{2x_0^2v''(x_0)}{v(x_0)}}
=353.5626627331849\ldots.
\]

The interval checker encloses this ratio between
353.5626627331849046211039468 and
353.5626627331849046211040209.

Taking \(H_{\rm DE}=70\ {\rm km\,s^{-1}\,Mpc^{-1}}\) solely as a unit-conversion benchmark gives
\(m_\phi\simeq5.27934\times10^{-31}\ {\rm eV}\) and Compton range about 12.1131 Mpc. This chosen normalization is not a new Hubble measurement or a prediction of the cosmological density.

For a canonical, unscreened scalar, exchange between two matter sources adds a force \(2\beta^2=1/3\) times the Einstein Newtonian force. In the weak-field limit the Jordan temporal and spatial potentials are proportional to \(1+2\beta^2\) and \(1-2\beta^2\). Thus

\[
\gamma_{\rm PPN}
=\frac{1-2\beta^2}{1+2\beta^2}
=\frac12.
\]

The Cassini result is \(\gamma-1=(2.1\pm2.3)\times10^{-5}\) [2]. The mass is negligible on solar-system distances at the displayed benchmark, so a Yukawa suppression does not repair this unscreened prediction. This excludes the stated simple matter coupling unless additional physics screens or suppresses the scalar.

## 3. Test the proposed density cure explicitly

For pressureless matter use the conserved Einstein-frame density \(\rho_*\), so its contribution to the effective potential is \(\rho_*A(\phi)\). This convention is the standard one in scalar-density screening calculations [3]. It must not be confused with holding the physical scalar-dependent mass density fixed while differentiating.

Normalize \(A(x_0)=1\), set \(v_0=v(x_0)>0\), and define \(R=\rho_*/(Kv_0)\). Then

\[
\frac{V_{\rm eff}}{Kv_0}
=\frac{v(x)}{v_0}+R\sqrt{\frac{x_0}{x}}.
\]

Stationarity is equivalent to

\[
R={\cal R}(x):=
\frac{2x^{3/2}v'(x)}{\sqrt{x_0}\,v_0}.
\]

At such a stationary point the curvature in x is

\[
\frac{V_{\rm eff}''}{Kv_0}
=\frac1{v_0}\left[v''(x)+\frac{3v'(x)}{2x}\right].
\]

The derivative of the density curve is

\[
{\cal R}'(x)=
\frac{2\sqrt{x}}{\sqrt{x_0}\,v_0}F(x),
\quad
F(x)=\frac32v'(x)+xv''(x).
\]

A simple maximum of \({\cal R}\) is therefore a nondegenerate saddle-node of the stationary points. The stable and unstable extrema meet there; density has not made this selected minimum arbitrarily stiff.

For the exact input decimals

\[
a=10^{-40},\quad
r=1.00649800458406713214808965898563177187581488,
\]

and

\[
v(x)=a/x^9+[2C(rx,0)-C(x,0)]/x^6,
\]

the fold is

\[
x_c=110.5900696916313303\ldots,\qquad
R_c=382.9467078044518945\ldots.
\]

The original barrier lies at \(x=113.6023522119342\ldots\), with energy \(4.51729688\ldots\) times \(v_0\).

| \(R\) | Stable stationary x | Unstable stationary x |
| ---: | ---: | ---: |
| 0 | 109.69660930 | 113.60235221 |
| 100 | 109.79407326 | 112.54525125 |
| 200 | 109.91994881 | 111.88448242 |
| 300 | 110.10731204 | 111.32007611 |
| 380 | 110.48606429 | 110.70211525 |
| \(R_c\) | 110.59006969 | 110.59006969 |

![Density response of the conditional ordinary-radion potential](radion_density_response.png)

The plot subtracts a field-independent matter offset. That subtraction does not alter stationary points or curvatures.

## 4. Interval certificate

The checker uses analytic derivatives of each winding. For derivative orders \(k=0,\ldots,4\),

\[
C^{(k)}(y)=
\sum_{n\ge1}e^{-ny}n^{k-5}p_k(ny),
\]

where \(p_0=1+y+y^2/3\) and \(p_{k+1}=p'_k-p_k\).
On \(109\le y\le116\), every omitted \(n\ge2\) tail is bounded by

\[
2(1+116+116^2)
\frac{q^2(2-q)}{(1-q)^2},
\qquad q=e^{-109}.
\]

This common bound is less than \(1.145\times10^{-90}\). The code deliberately adds the wider error interval \([-10^{-80},10^{-80}]\) to each derivative.

The original minimum is first enclosed in a width-\(2\times10^{-28}\) interval using opposite derivative signs and positive curvature. Its energy interval supplies the normalization \(v_0\), so a floating-point root is never silently treated as an exact normalization.

On the fold bracket
\([110.5900696916313,110.5900696916314]\),
the code certifies \(F>0\) at the left endpoint, \(F<0\) at the right endpoint, and \(F'<0\) throughout. It also certifies \(v'>0\), yielding a positive density. The density enclosure is

\[
382.9467077965 < R_c < 382.9467078124.
\]

This proves a local, nondegenerate maximum of the density curve and its associated saddle-node. Numerical continuation links it to the displayed 001 minimum. No global proof that the potential has only these branches is claimed.

## 5. What follows, and what does not

The elementary unscreened completion fails an actual gravity measurement. The homogeneous-density test also rules out asserting a chameleon cure merely because a matter term was added: on this selected branch, the minimum and barrier meet at a finite density.

A finite star or laboratory body has spatial gradients and boundary conditions. Loss of a homogeneous local minimum does not by itself prove instantaneous decompactification of that body, nor does it exclude every possible nonlinear profile. Screening must be tested by solving the corresponding boundary-value problem. The original paper on chameleon fields explicitly distinguishes the density minimum from the separate thin-shell condition [3].

The light-radion problem, density-induced changes and stabilization limits have substantial prior art [1,3,4]. Our contribution is the quantitative, interval-checked stress test of this specified trial potential. Novelty of this application has not been established.

In the original projectable-lapse theory, there is no local radion with this kinetic term and matter coupling. Its own constraint problem is addressed separately in this directory. The two theories cannot be combined by borrowing the cancellation mechanism from one and the local stabilization interpretation from the other.

## Sources actually opened

1. C. Cui and S. Ning, *Casimir Energy Stabilization of Standard Model Landscape in Dark Dimension*, arXiv:2310.19592v4, JHEP 02 (2026) 156. Full HTML retrieved; circle reduction, radion mass, solar-system discussion and screening caveats read. [Paper](https://arxiv.org/html/2310.19592v4).
2. B. Bertotti, L. Iess and P. Tortora, *A test of general relativity using radio links with the Cassini spacecraft*, Nature 425, 374–376 (2003), DOI 10.1038/nature01997. Journal abstract/search result and indexed primary-paper abstract read; full paywalled article not used. [Journal](https://www.nature.com/articles/nature01997), [abstract](https://pubmed.ncbi.nlm.nih.gov/14508481/).
3. J. Khoury and A. Weltman, *Chameleon Fields: Awaiting Surprises for Tests of Gravity in Space*, Physical Review Letters 93, 171104 (2004), arXiv:astro-ph/0309300v3. Full HTML retrieved; effective potential and thin-shell discussion read. [Paper](https://arxiv.org/html/astro-ph/0309300v3).
4. I. Navarro and J. Santiago, *Flux Compactifications: Stability and Implications for Cosmology*, arXiv:hep-th/0405173. Primary abstract and extracted opening section read for prior-art scope; no claim to a full-paper audit. [Abstract](https://arxiv.org/abs/hep-th/0405173).

## Reproduce

    python verify_radion_matter.py

The script writes radion_matter_results.json and radion_density_response.png. Its assertions passed. An initial exact equality comparison of a floating-point PPN value failed due to roundoff; it was replaced by the exact rational identity and a separate high-precision tolerance check. No physical formula was changed.
