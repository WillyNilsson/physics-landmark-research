# Fixed-amplitude long-wavelength modulation on a rapidly varying periodic envelope

Research direction: Willy Nilsson. Derivation and arithmetic checks: ChatGPT (GPT-6.2), 12 December 2026. Restricted corollary; novelty unconfirmed.

## General envelope criterion

Write T(U)=Tr_vol(-Delta-U)_- and Lcl=1/(15*pi^2). Let chi be a periodic indicator of a measurable set occupying fraction f in each fast fundamental cell, 0<f<1, with shortest nonzero reciprocal vector G. Let U>=0 be periodic on a commensurate larger cell, supported where chi=1, and suppose U<=b chi and its average over that support is >=a>0. If

    G>2 sqrt(b), D=(G-sqrt(b))^2-b,
    b*f + b^2*f*(1-f)/D <= a*f^(2/5),                                      (1)

then T(U)<=Lcl*<U^(5/2)>; strict if the comparison in (1) is strict.

Proof: pointwise domination U<=V=b chi implies T(U)<=T(V) by the variational trace characterization in the common supercell. The trace per unit volume of a periodic operator is unchanged by replacing a fundamental cell by a finite-index supercell (Bloch unfolding). Apply the round 002 high-frequency bound to V on its fast cell. For clarity, in its reciprocal Voronoi zone only |k|<sqrt(b) can contribute. Split off the constant mode; the complementary kinetic energies minus b are >=D>0 because |k+h|>=G-|k|. The constant diagonal is |k|^2-b f, and the squared off-diagonal vector norm is b^2 f(1-f) by Parseval. Completing a square gives a rank-one lower form bound with diagonal |k|^2-b f-b^2 f(1-f)/D. By min-max the negative trace is at most the positive part of its negation. Integration over the zone, enlarged to R^3, gives

    T(V) <= Lcl * [b*f+b^2*f*(1-f)/D]^(5/2).

Jensen on the support in the common supercell gives <U^(5/2)> >= f*a^(5/2). Combining yields (1). This does not depend on the supercell's size, dimensionality of the modulation, smoothness or its smallest nonzero frequency. The fast envelope is still an essential restriction.

As G tends to infinity, the permitted ratio b/a approaches f^(-3/5) from below. In particular, every b/a<f^(-3/5) admits some finite fast frequency G for which the criterion holds. This is a consequence of the earlier Fourier gap method plus domination and Jensen; no priority claim for the method.

## Explicit example with nondecaying low Fourier power

Let chi(x,y,z)=1_{cos(12x) cos(12y) cos(12z)>0}. Its fast cubic lattice has period 2*pi/12 in each coordinate and f=1/2 by symmetry. For every integer N>=1 put

    U_N(x,y,z)=chi(x,y,z)*[1+(cos(x/N)+cos(y/N)+cos(z/N))/6].

This potential is bounded between 0 and 3/2, and on the occupied support the multiplicative modulation ranges between 1/2 and 3/2 (essential bounds may differ for individual N but the stated envelope is universal). The supercell [0,2*pi*N]^3 is commensurate. Its support average is exactly 1: each slow cosine has zero integral against chi because chi has Fourier support in 12 Z^3. Thus a=1,b=3/2,G=12,f=1/2. Since sqrt(3/2)<5/4,

    D > (12-5/4)^2-3/2 = 1825/16,
    b*f+b^2*f*(1-f)/D < 3/4+9/1825 < 151/200,
    (151/200)^5 < 1/4.

All comparisons can be checked using integers or fractions. Hence

    T(U_N)/(Lcl*<U_N^(5/2)>) <= 2*(151/200)^(5/2) < 0.991.

For each i, the Fourier coefficient at h=+e_i/N (and at its negative) is exactly 1/24: the constant Fourier component of chi is 1/2, the corresponding slow cosine coefficient is 1/12, and no other contribution can alias to that frequency because the nonzero fast reciprocal vectors have length >=12 while differences of slow harmonics have length <=2/N. These six coefficients force the primitive translation lattice to be (2*pi*N Z)^3; the other inclusion follows by periodicity. The sum of squared Fourier coefficients at these six increasingly small frequencies is exactly 1/96, independent of N. The full potential is genuinely three-dimensional and nonseparable. Unlike the round 004 long-period example, the low-frequency component does not decrease with N.

This proves a fixed-amplitude long-period family, not a general low-frequency theorem: the support has a fast carrier, and the envelope forces substantial unused phase-space margin. Smooth full-support potentials with solely slow variation, and arbitrary finite localized potentials, remain outside this argument. No official PC-579 or PC-2802 completion or novelty verdict.
