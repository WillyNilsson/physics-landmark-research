# PC-579: one-direction spectral separation without a short primitive period

Research direction: Willy Nilsson. Mathematical derivation, implementation and checks: ChatGPT (GPT-6.2), 12 December 2026. Written restricted theorem, not a full PC-579 or PC-2802 solution. No claim of priority or independent expert review.

## 1. Statement

Let V(x,y) be a bounded, real, nonnegative potential periodic under a product lattice a Z x Lambda in R x R^2. The period a may be arbitrarily large. Let M>0 be any upper bound for V. Use normalized cell averages and Fourier convention exp(i h x), h in (2 pi/a) Z. Write
    m(y)=<V>_x, W=V-m, v(y)=<W^2>_x.
Assume W_hat(h,y)=0 for 0<|h|<G, for a.e. y. Its mean is zero by construction. Choose R>sqrt(M), G>=2R, and D=(G-R)^2-M>0. Define
    beta(y)=sum_{0<|h|<2R} |(W^2)_hat(h,y)|,
    E(y)=m(y)+(v(y)+beta(y))/D.
(The finite sum beta is over the actual reciprocal lattice, not over a guessed smaller period.) Then
    T_3(V) := Tr_vol(-Delta-V)_- <= (15 pi^2)^(-1) <E(y)^(5/2)>_y.    (1)
In particular the sharp Lieb–Thirring inequality holds whenever the right-hand potential moment is at most <V^(5/2)>.

If beta=0 and D>=5M/3, the sharp inequality follows automatically. One can choose R arbitrarily close to sqrt(M); thus a sufficient strict gap condition is G>(1+sqrt(8/3))*sqrt(M), provided W^2 also has no nonzero x frequencies of magnitude <2R. For example, this additional property holds when the signed set of nonzero x harmonics of W has pairwise spacings >=2R: sums of two signed harmonics are differences of two signed harmonics, and their nonzero lengths are at least 2R. The result does not assume that the harmonics generate a lattice with a short primitive x period.

## 2. Fourier compression

Fix Bloch quasimomenta k in the x reciprocal cell and eta in a transverse reciprocal cell. Let P project onto all x plane waves with |k+h|<R, tensored with the entire transverse space, Q=I-P. The number of retained x modes may grow without bound as a grows. The compression of multiplication by W to P is zero: every difference of two retained momenta has magnitude <2R<=G, and the zero Fourier coefficient of W vanishes. Hence PHP on P equals
    P[(D_x+k)^2+(D_y+eta)^2-m(y)]P.
On Q the form of H=-Delta_{k,eta}-V is at least Q[(D_x+k)^2-M]Q, where the symbol on Q is strictly positive because R>sqrt(M). Transverse kinetic energy is nonnegative. Off-diagonal coupling from P to Q is solely -W. Every x momentum q in the support of QWP has |q|>=G-R, by the Fourier gap and triangle inequality. Complete the square in the Q variable against the positive diagonal symbol (q^2-M). For any form-domain psi=p+q with p=Ppsi, q=Qpsi, this gives
    <psi,H psi> >= <p,PHP p> - <QWPp, [(D_x+k)^2-M]^{-1}_Q QWPp>
                 >= <p,PHP p> - D^{-1} ||Wp||^2.
Here QWP=WP and the inverse is bounded by 1/D on its support. The argument can be performed first on finite Fourier sums and extended by the form core, since V and W are bounded.

For fixed y the quadratic form of P W^2 P is bounded by (v(y)+beta(y))P: its diagonal x entries are v(y); only nonzero Fourier differences <2R can contribute, and each individual restricted shift has operator norm at most one. Sum the absolute coefficients to bound the nonzero part. This is a pointwise-in-y form inequality; integration over y retains it. Therefore
    H >= P[(D_x+k)^2+(D_y+eta)^2-E(y)]P direct sum 0 on Q.
The lower form is independent of the x coordinate except for the free kinetic operator. The variational characterization of the negative trace using finite-rank positive contractions bounds Tr H_- by the negative trace of the compressed lower operator. Its negative trace is finite for a compact transverse cell and finite P rank. Enlarging the x momentum sum to all momenta, integrating k over its reciprocal cell and unfolding, the transverse negative eigenvalues -lambda contribute
    int_R (lambda-p_x^2)_+ dp_x/(2 pi) = 2 lambda^(3/2)/(3 pi).
The established sharp two-dimensional inequality at exponent 3/2 (constant 1/(10 pi)), with periodic extension, gives (1). This step uses a known theorem, not the unknown exponent-one inequality in three dimensions. The argument does not count or exclude interacting low x bands.

## 3. Exact power-mean/variance inequality

For any random variable X in [0,M], write m=E X, v=E X^2-m^2, B=(E X^(5/2))^(2/5). Then
    3 v <= 5 B(B-m) <= 5 M(B-m),                              (2)
and in fact 3[v+(B-m)^2] <= 5 B(B-m).
Proof: if B=0 the variable is zero a.e. Otherwise put b=sqrt(B), c=sqrt(X). The polynomial identity
    2c^5-2b^5-5b^3(c^2-b^2)-3b(c^2-b^2)^2
      = c^2(c-b)^2(2c+b) >= 0
holds pointwise. Average; E c^5=b^5, so the first two terms cancel. Divide by b>0 and expand the square to obtain the stronger inequality. In particular B>=m and B<=M, giving (2).
For beta=0 and D>=5M/3, apply (2) to each fast slice to conclude E<=B. Integrate their fifth-half powers to obtain the sharp inequality. More generally, if beta<=epsilon v slice by slice, D>=(5M/3)(1+epsilon) suffices. The exact slice criterion (1) can be used without such uniform bounds. This polynomial is closely related to our earlier moment minorant in Round 003; applying it at the power mean gives the stronger linear variance comparison used here.

## 4. Explicit full-support family with no short translation

For every integer N>=1 put
    m_N(y,z)=1+(cos(y/N)+cos(z/N))/12,
    W_N(x,y,z)=cos(8x)/2 + cos((20+1/N)x) cos(y/N) cos(z/N)/12,
    U_N=m_N+W_N+cos(x/N)/32.
This is smooth, positive, and genuinely nonseparable. The elementary bounds 7/32<=U_N<=57/32<2 hold. It has primitive translation lattice (2 pi N Z)^3: its pure slow coefficients at e_x/N,e_y/N,e_z/N are nonzero and force each translation coordinate to be an integer multiple of 2 pi N. Conversely all harmonics have these periods. Thus the shortest translation diverges with N. The sum of squared Fourier coefficients at these six slow vectors is exactly
    1/(2*32^2)+2/(2*12^2)=1/2048+1/144,
independent of N, and the mixed high harmonic couples all three coordinates. Even the fast part has no uniformly short primitive x period along every integer N: its two x harmonics in units 1/N are 8N and 20N+1, whose greatest common divisor divides 8.

Compare U_N pointwise to V_N=m_N+1/32+W_N (also bounded in [0,2]). Apply (1) to V_N with M=2,R=3/2,G=8. All nonzero x harmonics of W_N have magnitude >=8. The nonzero x harmonics of W_N^2 have lengths among 16, 2(20+1/N), (20+1/N)-8, (20+1/N)+8, all >3=2R; beta=0. The exact D is 161/4. Its slice variance v=(1/2)[1/4+cos(y/N)^2 cos(z/N)^2/144]>=1/8.
The x mean of U_N is m_N, and its slice variance is v+1/(2*32^2), since the pure slow x mode is distinct from both high modes. Define B=(<U_N^(5/2)>_x)^(2/5)<=2. Inequality (2) gives B>=m_N+3v/10. The effective potential for V_N obeys
    B-E >= (3/10-4/161)v-1/32
        >= (3/10-4/161)/8-1/32 = 81/25760 >0.
Since E>=0 and B<=2, E/B<=1-81/51520. Thus by monotonicity of the negative trace under pointwise potential domination,
    T_3(U_N) / [<U_N^(5/2)>/(15 pi^2)]
      <= (1-81/51520)^(5/2) < 9961/10000.
The final strict comparison follows by squaring and comparing positive rational numbers. The upper bound is exact and holds for all N. It is not a numerical estimate of the actual spectral ratio.

## 5. Scope

This proves a sufficient condition for potentials with separated x Fourier frequencies, even when the primitive period in every spatial direction is long. It combines partial Fourier compression with the known Laptev-Weidl bound for gamma>=3/2 (https://arxiv.org/abs/math-ph/9903007) and the periodic extension (Frank, Gontier, Lewin, https://ems.press/books/ecr/187/3521). The simple example uses pointwise domination by V_N; an arbitrary finite-amplitude slow profile does not satisfy the hypotheses. Close high carriers can generate low-frequency beats in W^2; beta measures precisely that obstacle. There is no universal upper bound with the sharp constant here, no full solution or official submission, and novelty of this particular compression criterion remains to be determined. The analytic operator and unfolding steps are written proofs; only scalar components and rational certificates are candidates for Lean checking.
