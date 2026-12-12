# A rank-independent Fourier criterion for the sharp periodic three-dimensional Lieb–Thirring inequality

Research direction: Willy Nilsson. Mathematical derivation, implementation and internal checks: ChatGPT (GPT-6.2), 12 December 2026.

**Status.** Written analytical theorem with exact rational certificates for eight explicit parameter ranges. Component Lean proofs are in `Proofs004.lean`; see `VERIFICATION.md` for the actual CI evidence. The full spectral theorem is not formalized. This is a restricted result, not a resolution of PC-579 or PC-2802. Mathematical priority and external review are unconfirmed.

## 1. Statement

Let U be a real, bounded, nonnegative function periodic under any full-rank lattice in R^3. Let M = ess sup U > 0. Scale spatial and energy units to M=1 (the scaling is U_norm(y) = U(y/sqrt(M))/M). Use reciprocal lattice convention exp(i h.x). Denote the normalized mean by m, the Fourier coefficients by u_h and the variance by v = sum_{h!=0}|u_h|^2. The trace per unit volume is T = Tr_vol(-Delta-U)_-, with the negative part a positive operator. We use 0<m<=1 (m=0 or v=0 is trivial).

For g>0 define the domain

    D_g = {(s,t): s,t>=0, |sqrt(s)-sqrt(t)|<=g<=sqrt(s)+sqrt(t)}.

Define two nonnegative integrals:

    C_LL(g,m) = 1/(16g) int_{D_g, 0<=s,t<=1} ds dt / (|s-m|+|t-m|),
    C_LH(g,m) = 1/(8g) int_{D_g, 0<=s<=1<t} ds dt / (|s-m|+t-1),
    C(g,m) = C_LL(g,m)+C_LH(g,m).

The singularities at individual points are interpreted almost everywhere; all integrals are finite for every g>0. Our main claim is

    T <= [ (2/15)m^(5/2) + sum_{h!=0}|u_h|^2 C(|h|,m) ]/(2*pi^2).    (1)

In particular the sharp Lieb–Thirring inequality

    T <= <U^(5/2)>/(15*pi^2)                                          (2)

holds if

    sum_{h!=0}|u_h|^2 C(|h|,m) <= sqrt(m)*v/5.                         (3)

There is no bound on the number of low-energy modes in a Bloch fiber, and no separability, smoothness, or perturbative assumption. The criterion is sufficient, not necessary. It uses the actual Fourier weights, so a small fundamental reciprocal vector need not violate it.

## 2. Finite-dimensional variational proof

Work in a fixed Bloch fiber at momentum k. Plane waves have p=k+h and diagonal kinetic energy |p|^2. Split the Fourier modes into L (|p|^2<=1) and H (|p|^2>1). For rigor begin with a finite Fourier Galerkin subspace containing L. The H-block of the full Hamiltonian is bounded below by the diagonal matrix D_j=|p_j|^2-1>0, because U<=1 as an operator of multiplication. In L the diagonal energy is a_i=|p_i|^2-m and the off-diagonal entries are -u_{p_i-p_j}; L-H entries have the same formula.

Let Gamma be any positive contraction (0<=Gamma<=I) in this finite subspace and x_i=Gamma_ii. By Gamma^2<=Gamma,

    sum_{j!=i}|Gamma_ij|^2 <= x_i(1-x_i) <= min(x_i,1-x_i).           (4)

For i in L put t_i=x_i when a_i>=0 and t_i=1-x_i otherwise. The free negative trace contribution on L is B0=sum_{i in L}(-a_i)_+. Subtract B0 from -Tr(Hamiltonian Gamma) and use the H-block lower bound. The resulting excess is at most

    -sum_{i in L}|a_i|t_i - sum_{j in H}D_j x_j
    + 2 sum_{i<j in L}|u_{p_i-p_j}||Gamma_ij|
    + 2 sum_{i in L,j in H}|u_{p_i-p_j}||Gamma_ij|.

The first penalty dominates sum_{i in L,j!=i}|a_i||Gamma_ij|^2 by (4). The second dominates sum_{j in H,i in L} D_j|Gamma_ij|^2. Group the two row contributions of each unordered L-L pair and the low/high row contributions of each L-H pair. Apply 2 b z - s z^2 <= b^2/s for s>0. Consequently the excess is at most

    sum_{i<j in L} |u_{p_i-p_j}|^2 / (|a_i|+|a_j|)
    + sum_{i in L,j in H} |u_{p_i-p_j}|^2 / (|a_i|+D_j).             (5)

This controls all pairs simultaneously: the row identity charges the energy once, not once per neighboring band. Exclude the measure-zero free Fermi shells to avoid zero L-L denominators. Taking the supremum over Gamma yields the negative spectral trace bound. For each k, increasing finite Fourier cutoffs converge in the form core of the fiber Hamiltonian (bounded potential perturbation). Min-max gives convergence of each eigenvalue and at most #L negative eigenvalues uniformly for each k, since the free kinetic operator minus 1 is a lower bound. The finite upper bounds extend to the full fibers by nonnegative monotone summation on the right. No bound on #L was used.

## 3. Unfolding the pair cost and the sharp constant

Integrate (5) over a reciprocal fundamental cell with dk/(2*pi)^3. A sum over all p=k+h unfolds to R^3. The unordered L-L pairs give factor 1/2 when summed over all directed differences h!=0; the L-H pairs are counted once. For fixed h of length g, let s=|p|^2 and t=|p+h|^2. Spherical integration around h gives dp/(4*pi) = ds dt/(8g) on D_g. Since dp/(2*pi)^3 = [dp/(4*pi)]/(2*pi^2), the free term integrates to (2/15)m^(5/2)/(2*pi^2) and the two pair terms give exactly (1). Tonelli applies because all pair contributions are nonnegative. Finiteness of the weighted sum follows from the uniform bounds below and the positive minimum length of a fixed reciprocal lattice.

For x>=0 the exact identity

    x^5 - [1+(5/2)(x^2-1)+(3/2)(x^2-1)^2] = x^2(x-1)^2(2x+1)/2

implies <U^(5/2)> >= m^(5/2)+(3/2)sqrt(m)*v, by substituting x=sqrt(U/m) and averaging. Combining with (1) gives (2) under (3). Strict inequality holds for v>0 and strict (3). In original units all frequencies are divided by sqrt(M), the mean is divided by M, and the trace and potential-side moment both scale by M^(5/2).

## 4. Exact uniform certificates below the two-band threshold

For g in [gL,gU] with 1<gL<=gU<=2, assume m>=m0>0. Set delta=1-m0 and L=max(2-gL^2/2,2*delta). Because sqrt(s)+sqrt(t)>=g, s+t>=g^2/2; the L-L integral is contained after u=1-s,w=1-t in the triangle u,w>=0,u+w<=L. Set d=1-m<=delta and shift a=u-d,b=w-d. The ++ quadrant has integral at most L-2d. The -- quadrant is bounded by the square [0,d]^2 in |a|,|b| with integral 2d log 2. Each mixed quadrant has integral at most int_0^d log(L/t) dt=d(1+log(L/d)), since the nonnegative coordinate is at most L-d. Hence the total integral is at most L+2d log(2L/d), continuous at d=0. As d<=delta<=L/2, this is increasing in d. Thus

    C_LL <= [L+2*delta*log(2L/delta)]/(16*gL).                       (6)

For the L-H term integrate t at fixed s. The exact inner integral (g>1) is

    log [(|s-m|+(g+sqrt(s))^2-1)/
         (|s-m|+max(1,(g-sqrt(s))^2)-1)].

Choose rational r0>0 with r0<=gL-1 and r0^2<m0. Set A=gU^2+m0-1, B=gL^2+m0-1. On 0<=s<=r0^2, |s-m|>=m0-s. The log ratio decreases as |s-m| increases; enlarging the interval of t with gU and gL gives upper bound log[(A+2gU sqrt(s))/(B-2gL sqrt(s))]. This is increasing in sqrt(s) and positive, so a right-endpoint sum on a rational r=sqrt(s) grid gives a rigorous upper integral J1 using weights r_i^2-r_{i-1}^2. On r0^2<=s<=m0, bound the log by log[(A+2gU)/(m0-s)]. Its integral is J2=(m0-r0^2)*(1+log((A+2gU)/(m0-r0^2))). On m0<=s<=1 bound the numerator by (gU+1)^2-1+delta and the denominator below by |s-m|. The largest integral of -log|s-m| over that interval occurs at its midpoint, giving J3=delta*[1+log(2*((gU+1)^2-1+delta)/delta)]. Thus

    C_LH <= (J1+J2+J3)/(8*gL).                                      (7)

For g>=2 there is no L-L overlap except measure-zero boundaries, and the L-H kernel in p decreases pointwise as g increases, since d/dg (|p+g e|^2)=2(g+p.e)>0 for |p|<=1. Thus the bound at g=2 controls all larger g.

The included Python script `verify_multiband.py` partitions g from g0 to 2 with step 1/200, uses 128 right endpoint bins in r, and bounds every logarithm by exact rational arithmetic. For x>=1 scale x=2^k y, 1<=y<=2. With z=(y-1)/(y+1), the upper bound on log y is

    2*sum_{i=0}^{N-1} z^(2i+1)/(2i+1) + 2*z^(2N+1)/[(2N+1)(1-z^2)],

using N=9, and the same bound on log 2. Rounding each bound upwards to a rational multiple of 10^-9 preserves rigor. All comparisons use Fraction; decimal outputs are for reading only. `multiband_certificates.json` contains exact maximum fractions. For each row, the maximum bound b satisfies (5b)^2<m0. All rows therefore establish (3) for every potential with m>=m0 and Fourier support lengths >=g0.

| g0 | m0 | Certified upper C (rounded UP) |
| --- | --- | --- |
| 1.710 | 0.99999 | 0.198355 |
| 1.730 | 0.999 | 0.195252 |
| 1.750 | 0.995 | 0.194160 |
| 1.780 | 0.990 | 0.190754 |
| 1.800 | 0.980 | 0.191349 |
| 1.850 | 0.950 | 0.189994 |
| 1.900 | 0.900 | 0.185821 |
| 1.950 | 0.850 | 0.181406 |

The 1.71 threshold is below sqrt(3), so in a triangular reciprocal plane with spacing g between 1.71 and sqrt(3), three momenta can fit inside the unit sphere; the proof does not rely on a two-band assumption. These thresholds do not dominate round 003's all-mean bound G>=2. No claim is made that the displayed sufficient boundaries are sharp.

## 5. Low-frequency estimates and arbitrary primitive periods

A coarse universal upper bound is C(g,m)<=3/(4g)+1/2. Indeed the full unit square L-L integral is bounded by four unit squares shifted to m, each integral 2 log 2<2. The L-H domain lies in 0<=s<=1, 0<t-1<g(g+2), and integrating t then s gives at most 2(1+log(1+g(g+2))) before the 1/(8g) factor. Use log(1+g)<=g.

For 0<g<=1 one can improve this to

    C(g,m) <= 2 + (1/2) log_+(1/(2g)).                              (8)

To see this, on the low-low region |s-t|<=2g. Where |s-m|>=2g, the t-section has length <=4g, so the integral before the 1/(16g) factor is <=8g log_+(1/(2g)). Where |s-m|<2g, |t-m|<4g; bound the four shifted quadrants by squares of side 4g, each of integral 8g log 2. Thus C_LL<= (1/2)log_+(1/(2g))+2 log 2. In the L-H region s lies in [(1-g)^2,1], of length <=2g, and t-1<=3g. The t integral is bounded by log(1+3g/|s-m|). This symmetric decreasing function of |s-m| has largest interval integral (of length at most 2g) on the centered interval; bound it by 2 int_0^g log(4g/a) da=2g(1+log 4). So C_LH<=(1+log 4)/4. Their constant sum is 1/4+(5/2)log 2<2. This also proves all the integrals in (1) are finite. The bounds are loose, especially at small g; (8) gives a logarithmic rather than inverse-linear loss.

As an explicit family in physical (unnormalized) units, for every positive integer N let

    U_N(x,y,z)=1 + A cos(2x) cos(2y) cos(2z)
               + B_N [cos(x/N)+cos(y/N)+cos(z/N)],
    A=19/1000,   B_N=A/(100 sqrt(1+log N)).

The maximum is M=1+A+3B_N<=1.02 and the potential is nonnegative. Its mean is 1, normalized mean >=0.98. The three fundamental harmonics at length 1/N enforce primitive translation lattice (2*pi*N Z)^3; the eight genuinely nonseparable high harmonics have length 2 sqrt(3), normalized length >1.8. The ratio of low to high Fourier variance is 12*(B_N/A)^2 = 0.0012/(1+log N). The high modes have C<0.192 by the uniform certificates. The normalized low frequency is g=1/(N sqrt(M))<=1; (8) gives C<=2.01+(1/2)log N using log M<=0.02. Thus

    sum |u_h|^2 C / v <= 0.192 + 0.0012*2.01 < sqrt(0.98)/5.

This is strictly below the required threshold. It holds for every N, even N arbitrarily large, with fixed high-mode amplitude and low-mode squared amplitude decaying as 1/(1+log N). It is not a uniform finite-amplitude low-frequency theorem: the long-wave modulation amplitude decreases. Nevertheless the earlier sufficient conditions based only on the shortest reciprocal vector do not apply for large N, and the new proof has an explicit, uniform certificate.

More generally, for normalized m>=0.98 and high frequencies |h|>=1.8, a sufficient condition is

    sum_{0<|h|<1.8} |u_h|^2 [B(|h|)-0.192] <= (sqrt(m)/5-0.192) v,

where B(g)=3/(4g)+1/2, or its minimum with the bound in (8) for g<=1. This gives a necessary weighted low-frequency condition for a hypothetical strict counterexample in that mean regime (reverse strict inequality).

## 6. What remains

The full conjecture (PC-579) is equivalent to the optimal periodic constant by Frank, Gontier, Lewin, *The periodic Lieb–Thirring inequality*, arXiv:2010.02981, published 2021, https://arxiv.org/abs/2010.02981. The dual kinetic-energy problem PC-2802 includes d=3 and other dimensions. Neither complete challenge is solved here. Long-period potentials with finite low-frequency Fourier power, and general finite localized potentials, remain outside this criterion. The pairwise bound overestimates corrections from pairs on the same side of the free Fermi surface; retaining cancellation from occupied-occupied and empty-empty couplings is a plausible next route. The occupation constraint (4), variational trace characterization, Bloch decomposition and elementary square completion are established techniques. The exact resulting criterion and explicit thresholds are derived here; priority has not been determined. A preliminary literature search found the periodic equivalence and sharp higher-exponent results, but does not establish novelty. No external expert review or official submission has occurred.
