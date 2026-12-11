# PC-579 / PC-2802: sharp periodic bounds at and below the one-band threshold
Directed by Willy Nilsson; derivation by ChatGPT (GPT-6.2), 11 December 2026. Restricted results; no full challenge solution or verified novelty.

Let U be bounded, real, nonnegative, periodic under a full-rank lattice in R^3. Set M=ess sup U, m=<U>, v=<U²>-m², G=shortest nonzero reciprocal lattice vector (2π convention), T=negative spectral trace per volume. Bloch trace is integrated with dk/(2π)^3. Normalize M=1 by scaling (M=0 trivial).

**Theorem A:** if G>=2 sqrt(M), then
```
<U^(5/2)>/(15π²)-T >= sqrt(m)*v/(640π²).
```
This includes the endpoint, arbitrary bounded measurable profiles and arbitrary full-rank lattices. It improves the previous 1+sqrt(3) sufficient threshold and supplies a strict variance deficit.

**Theorem B:** in M=1 units take R>1 and sqrt(3) R<g0<2R, G>=g0. Define
```
C(g0,R)= (1/(4g0)) ∫_{g0-R}^{g0+R} q(R²-(q-g0)²)/max(q²-1,R²-1) dq
         +(R-g0/2)/2.
```
If C<=sqrt(m)/5 then the sharp inequality holds, with deficit >=v(sqrt(m)/5-C)/(2π²). The exact sufficient examples (g0,R,m_min) are (1.995,1.001,0.67), (1.99,1.003,0.75), (1.98,1.005,0.90), (1.975,1.007,0.98). In original units use G/sqrt(M), m/M.

## Moment inequality
For x>=0,
```
x^5-[1+(5/2)(x²-1)+(3/2)(x²-1)²]=x²(x-1)²(2x+1)/2>=0.
```
Substitute x=sqrt(U/m) and average to obtain <U^(5/2)> >= m^(5/2)+(3/2)sqrt(m)v. Also 0<=v<=m(1-m) in normalized units. Constant U is the exact free equality case.

## Proof A: directional denominators
In the reciprocal Voronoi zone, |k|>=1 implies H(k)>=0. For |k|<1 let P be the constant Fourier mode and Q its orthogonal complement. The Q block is >=D=diag(|k+g|²-1), strictly positive for each such k. The scalar P block is |k|²-m. Completing squares yields H>=diag(|k|²-m-S(k),0), with
```
S(k)=sum_{g!=0} |Uhat_g|²/(|k+g|²-1).
```
The negative trace is at most (m-|k|²+S(k))_+. No truncation. For v>0 Parseval and positive-part convexity bound this by the weighted sum of (m-|k|²+v/(|k+g|²-1))_+, weights |Uhat_g|²/v. Integrate over the ball (contained in the zone); rotational invariance and monotonicity of g²+r²+2grt-1 for g>=2 allow replacement by a vector of length 2. Tonelli for nonnegative terms. Boundary degeneracy is measure zero; integrability follows below.

Use normalized dk/(4π), so physical trace multiplies by 1/(2π²). Free integral=(2/15)m^(5/2). Let I be correction after subtracting (m-r²)_+. The directional average of the denominator reciprocal is
```
f(r)=[log((1+r)/(1-r))+log((3+r)/(3-r))]/(8r).
J=∫_0^1 r² f(r)dr=(1-log 2)/2<5/32.
```
The atanh expansion proves f increasing, and log 2>2*(1/3+1/81)>11/16. Positive part is nondecreasing and 1-Lipschitz. Thus I<=vJ. If sqrt(m)>=4/5, I<=25/128 sqrt(m)v.

Otherwise set R0=m^(1/4) and A=sqrt(m)(1+sqrt(m)). The inner correction over r<=R0 is <=v R0³ J by increasing f. For r>=R0 the free part vanishes, and s=r²-m>=sqrt(m)-m implies v/s<=A. At each r, u=3+r²+4rt with t uniform on [-1,1], lower endpoint u0=(1-r)(3-r)>=2(1-r). The outer integrand is <=v(1/u-1/A)_+. Including r² dr the angular integral is <=v r/8 * [log(A/u0)-1+u0/A] for u0<A, zero otherwise. Replace r by 1 and u0 by 2(1-r) (bracket decreasing for u0<=A), enlarge to 1-A/2<r<1; integral <=v A/32 since ∫_0^(A/2)[log(A/(2s))-1+2s/A]ds=A/4. Hence I/(sqrt(m)v)<=J*m^(1/4)+(1+sqrt(m))/32 <= (5/32)(9/10)+(9/5)/32=63/320. The high-mean bound is smaller. Comparing the physical trace to the moment inequality leaves at least (1/5-63/320)sqrt(m)v/(2π²)=sqrt(m)v/(640π²). Scaling proves A.

## Proof B: two-band cutoff
For each k let P span all plane waves with |p=k+g|<=R. There are at most two: three such momenta have sum squared pair distances <=9R² by the centroid identity, but >=3g0²>9R². For Q, H_Q>=D=diag(|p|²-1)>0. Write A=PHP, B=QHP, E=B*D^(-1)B>=0. Completion of squares and the variational trace characterization give Tr H_-<=Tr(A-E)_-<=Tr A_-+Tr E. In the last step use Tr(E Gamma)<=Tr E for 0<=Gamma<=I.

The diagonal E for each low momentum p equals sum_{h!=0,|p+h|>R}|Uhat_h|²/(|p+h|²-1). Integrating all fibers and low momenta unfolds to |p|<=R. Bound this integral by v times the largest shifted-ball integral of F(q)=1/max(q²-1,R²-1). This radial nonincreasing kernel has decreasing shifted-ball integral with distance of centers, by layer cake and monotonicity of ball intersection volumes (slice along center line). Replace |h| by g0. Spherical coordinates give exactly the integral term in C above.

For a double P block, diagonals a=|p|²-m,c=|p+h|²-m and offdiag b=|Uhat_h|, set s=|a|+|c|, d=sqrt((a-c)²+4b²). The excess over the two free negative parts is (max(|a+c|,d)-s)/2 <= b²/s for s>0, using d²<=s²+4b² and |a+c|<=s. Singular set has measure zero. A fixed h of length g in [g0,2R] unfolds to the lens |p|,|p+h|<=R. Let z be midpoint axial coordinate, y=perpendicular radius squared, l=R-g/2. Then |z|<=l, 0<=y<=L(z)=R²-(g/2+|z|)²<=2Rl. Also s=2 max(|y+z²+g²/4-m|,g|z|). The normalized volume measure is dy dz/4. For fixed z!=0 the integral of 1/max(|y+b0|,g|z|) in y is maximized on a centered interval, hence <=2[1+log_+(L/(2g|z|))]<=2[1+log(l/|z|)] since R/g<1. Including the 1/2 factor and both signs of z, ∫lens dp/(4π s)<=l. For g>=2R there is no lens of positive volume. Each unordered pair is counted twice on unfolding over p,h; Parseval yields total correction <=v*(R-g0/2)/2. Sum the free diagonal term, Q term, and pair term. Free integral=(2/15)m^(5/2), since R>1. This proves T<=[(2/15)m^(5/2)+v C]/(2π²), implying B.

## Exact certificates
For g=g0, lo=g-R>0, hi=g+R, A=(R²-(g-1)²)/2>=0, B=(R²-(g+1)²)/2<0 for the listed choices. The first segment (lo to R) has constant denominator R²-1 with numerator antiderivative P(q)=(R²-g²)q²/2+2g q³/3-q⁴/4. Second segment antiderivative=-q²/2+2gq+A log(q-1)+B log(q+1). Bound log((hi-1)/(R-1)) above by n*7/10 where 2^n>=argument; log 2<7/10 by cubic exponential truncation. Bound log((hi+1)/(R+1)) below by five positive atanh terms. Exact fractional checks give upper bounds on C <0.163160, 0.172395, 0.188416, 0.197634 respectively, with (5*C_upper)^2 < m_min. An alternative formalized certificate for g0=1.99,R=1.01 uses log 200<6, three atanh terms for log(400/201) and C<9/50, giving m>=0.81. Proofs003.lean checks the polynomial, discriminant, geometry, and rational arithmetic, not the spectral and integral bridges.

## Scope
Frank, Gontier, Lewin showed periodic and finite-system optimal constants agree, https://arxiv.org/abs/2010.02981 (2021 publication https://ems.press/books/ecr/187/3521). Periodic repetition of a finite localized potential with increasing spacing need not obey these conditions. PC-579 and PC-2802 are not solved. Novelty unconfirmed. The two-band proof pays for all Q corrections even where the low block stays positive; retaining the actual energy dependence is a promising next improvement.
