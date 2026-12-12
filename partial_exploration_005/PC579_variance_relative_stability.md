# Variance-relative uniform local stability of the sharp periodic Lieb–Thirring inequality

Research direction: Willy Nilsson. Mathematical derivation, implementation and internal checks: ChatGPT (GPT-6.2), 12 December 2026. **Written mathematical candidate, not an independent referee verdict or a solution of PC-579 or PC-2802.**

## 1. Statement

Fix a full-rank reciprocal lattice Lambda in R^3 (2*pi Fourier convention), a bounded fundamental cell B, background m>0, and let G be the shortest nonzero reciprocal-vector length. For any bounded, real, periodic W with mean zero and ||W||_infinity<=1 set v=<W^2>, U=m+eps W, and T(U)=Tr_vol(-Delta-U)_-. Let N bound the number of free Fourier modes satisfying |k+h|^2<=m+1 in each fiber (e.g. the number of h for which this is possible for some k in B). Define

    A=4*pi*sqrt(m+1),
    S=sum_{h in Lambda, 0<|h|<=2*sqrt(m+1)} 1/|h|,
    D=4*pi*S.

For 0<eps<=min(1/16,m/2), the following variance-relative remainder estimate holds:

    |T(U)-T(m)-eps^2 Q(W)|
      <= [2*N*v*eps^3/(2*pi)^3] * [|B|+A+D*(17+3*log(1/eps))],                 (1)
    Q(W)=sqrt(m)/(8*pi^2) sum_{h!=0}|W_hat(h)|^2 F(|h|/(2*sqrt(m))),
    F(x)=1/2+(1-x^2)/(4*x)*log|(1+x)/(1-x)|, F(1)=1/2.

Thus the sharp inequality T(U)<=<U^(5/2)>/(15*pi^2) follows, strictly for v>0, if

    eps * {2*N/(2*pi)^3*[|B|+A+D*(17+3*log(1/eps))]
                     +sqrt(2/m)/(48*pi^2)}
      < sqrt(m)/(24*pi^2)*min(G^2/(4*m),1).                                  (2)

Every fixed reciprocal lattice and m>0 therefore has a uniform positive L-infinity radius about the constant potential, without a lower bound on v. The earlier round 004 estimate was O(eps^(7/3) log(1/eps)) without the variance factor. This is an improvement of the stated previous bound, not a claim about the best result in the entire literature.

## 2. Finite-fiber definitions and coarse bound

In a Fourier Galerkin subspace containing all modes with e_h=|k+h|^2-m<=1, write H(s)=H0+s B0, B0=-W compressed to that subspace. The diagonal of B0 is zero, ||B0||<=1, and every squared row norm is <=v by Parseval. The subspace can be enlarged to include at least two modes. Let delta be the least |e_h| and eta the second least (counting multiplicity); define theta=min(1,eta). Define these clipped quantities from the full fiber: finite cutoffs containing all e_h<=1 preserve them whenever they are <1. We work off the measure-zero free Fermi shells. Set

    q(k)=sum_{e_i<0<e_j}|(B0)_ij|^2/(e_j-e_i).

The same notation for the finite compression denotes the truncated nonnegative sum. Each denominator is >=theta, hence 0<=q(k)<=Nv/theta.

For any positive contraction Gamma, write x_i=Gamma_ii. Gamma^2<=Gamma gives sum_{j!=i}|Gamma_ij|^2<=x_i(1-x_i). Subtract the free negative trace, partition into low e_i<=1 and high e_j>1, and use H_high>=diag(e_j-eps). The low diagonal energy loss relative to the free projector is |e_i|*t_i with t_i=x_i for e_i>0 and t_i=1-x_i for e_i<0. Both t_i and x_i for high modes dominate the appropriate squared row budget. Group each low-low pair and each low-high pair and apply 2*b*z-d*z^2<=b^2/d (d>0) as in round 004. With T_k the fiber negative trace this gives

    0 <= T_k(eps)-T_k(0)
      <= eps^2 sum_{i<j low}|B0_ij|^2/(|e_i|+|e_j|)
        +eps^2 sum_{i low,j high}|B0_ij|^2/(|e_i|+e_j-eps)
      <= Nv eps^2 [1/(2*theta)+1/(1-eps)].

The lower bound uses the free negative projector as a trial contraction; Tr B0 P=0. In particular, as eps<=1/16, the absolute difference between the nonnegative T_k(eps)-T_k(0) and eps^2 q(k) obeys

    |T_k(eps)-T_k(0)-eps^2 q(k)| <= 2*N*v*eps^2/theta.                        (3)

This works without any spectral gap hypothesis other than being off the free Fermi shells. It already replaces the norm-only bad-region estimate by a variance-relative bound.

## 3. Shift the contour away from a single near-zero mode

On the good region delta>eps, theta>=8*eps, the signs of the perturbed eigenvalues at zero remain fixed by min-max. There exists a threshold c enclosing exactly the same negative free cluster, at distance Delta>=theta/2 from the entire free spectrum. If delta>=theta/2, take c=0. Otherwise the unique central free eigenvalue a has |a|<theta/2 and all others have |e|>=theta. If a>0 take c=a-theta/2; if a<0 take c=a+theta/2. These choices separate the same occupied and unoccupied clusters; all eigenvalues remain on their respective sides of c for 0<=s<=eps because eps<=Delta/4.

Write P for the occupied free projector, Q=I-P, n=rank P<=N, S_n(s) for the sum of the n lowest eigenvalues, and P_s for their projector. Then S_n'(s)=Tr(B0 P_s). The first derivative at zero vanishes. We prove a trace estimate at finite cutoff before passing to the fiber limit, so no infinite-dimensional trace integral is assumed.

Put R=(c+iy-H0)^(-1), R_Q=QRQ (extended by zero on P), and r=(Delta^2+y^2)^(-1/2). The projection difference is the integral of the resolvent difference over y with factor 1/(2*pi), since the scalar integral of (iy-lambda)^(-1) is -pi sign(lambda). Resolvent expansion in s gives the derivative difference as the integrated series with terms

    s^(l-1) Tr[(B0 R)^l], l>=2.

The series is absolutely integrable term-by-term at each finite cutoff. Subtract the all-Q series Tr[(B0 R_Q)^l]: its entire integrated contribution is zero, because the compressed Q Hamiltonian QH(s)Q stays above c and its below-c projection is identically zero. This subtraction is essential, not a pointwise deletion of same-sign pairs.

For each l, telescope the difference of the l products. There are l terms, each with a single distinguished R_P=PRP and all other resolvents either R or R_Q. Cycle the trace to that R_P. The two adjacent B0 factors can be bounded in Hilbert–Schmidt norm using ||B0 P||_2^2=||P B0||_2^2<=n*v, while all other B0 factors have norm <=1. Therefore the absolute trace difference is <=l*n*v*r^l. This also covers l=2. The integrated l=2 term is -2*s*q(k): integrating R_i R_j gives zero for same-sign pairs (relative to c), and 1/(e_i-e_j) for the occupied-unoccupied orientation. The cluster relative to c is exactly the free negative cluster, so q(k) has the original energy denominators.

For l>=3, since |s|*r<=1/4,

    sum_{l>=3} l |s|^(l-1) r^l <= (40/9)*s^2*r^3,
    int_R r^3 dy = 2/Delta^2.

Consequently |S_n'(s)+2*s*q(k)|<=(40/(9*pi))*n*v*s^2/Delta^2. Integrate from 0 to eps and use T_k(s)=-S_n(s) on the good region. Since Delta>=theta/2 and 160/(27*pi)<2,

    |T_k(eps)-T_k(0)-eps^2 q(k)| <= 2*N*v*eps^3/theta^2.                    (4)

In contrast to expanding around the zero-energy threshold, the shifted contour costs the second nearest energy, not the nearest. The cancellation of the all-unoccupied block is what introduces the variance factor. At finite cutoff this argument also allows arbitrary internal degeneracy within a cluster.

## 4. Fermi-shell geometry and global integration

Individual shells give meas{delta<t}<=A*t for t<=1: unfold the sum over lattice modes into R^3 and integrate the spherical shell of squared-radius width at most 2t. For 0<t<=u<=1, a point satisfying delta<t, eta<u belongs to two distinct shells. For fixed reciprocal difference h!=0, the pair conditions

    ||p|^2-m|<t,  ||p+h|^2-m|<u

imply |2 p.h+|h|^2|<t+u, confining the axial coordinate to length <=2u/|h|. At each axial coordinate the first shell cross-section has area <=2*pi*t, so its pair volume is <=4*pi*t*u/|h|. Both momenta have length <=sqrt(m+1), so only |h|<=2*sqrt(m+1) occur. Unfold over p and sum over the actual differences h (not all possible pairs of indices in B). Thus

    meas{delta<t,eta<u}<=D*t*u,    meas{eta<u}<=D*u^2.

Layer-cake integration yields the following bounds (sets of equality may be ignored):

    int_{theta>=8 eps} theta^(-2) dk <= |B|+2*D*log(1/(8 eps));
    int_{delta<=eps} theta^(-1) dk <= A*eps+D*eps*(1+log(1/eps));
    int_{eta<8 eps} theta^(-1) dk <= 16*D*eps.

For the first bound use theta^(-2)=1+int_theta^1 2/u^3 du. For the second, split the layer-cake integral at eps, using D*u^2 below and D*eps*u above. For the third, on eta<8eps use 1/eta=1/(8eps)+int_eta^(8eps) du/u^2 and the quadratic shell bound. These also prove integrability of theta^(-1). Apply (4) on the good region and (3) on the union of the two bad regions. Dividing by (2*pi)^3 and dropping the negative term -2*D*log 8 yields (1), with q(k) in place of its integrated value Q(W).

Every bound is uniform in the Fourier cutoff, since the low rank and row variance are uniformly bounded. Increase cutoffs through the form core: each negative eigenvalue converges by min-max and their number is uniformly bounded by N, since H(s)>=H0-s. The nonnegative q(k) sums increase to their full values. The bounds above pass pointwise and in the integrated expression (dominated convergence for the finite negative traces, and Tonelli for q). Unfolding the second-order coefficient gives

    int q(k) dk/(2*pi)^3 = sum_{h!=0}|W_hat(h)|^2/(2*pi)^3
      * int_{|p|^2<m<|p+h|^2} dp/(|p+h|^2-|p|^2).

The final integral is pi*sqrt(m)*F(|h|/(2*sqrt(m))) by elementary Fermi-sphere integration (round 003). This is the classical static Lindhard response; it is prior art, not a new physics law.

## 5. Sharp comparison and exact cubic certificate

For x>0, 1-F(x)>=min(x^2,1)/3, from the positive atanh series below 1 and F<=1/2 above 1. Parseval and the shortest reciprocal length therefore give a quadratic margin >=sqrt(m)*v/(24*pi^2)*min(G^2/(4*m),1). The third derivative of t^(5/2) is 15/(8*sqrt(t)). Since |W|<=1, <|W|^3><=v. Taylor expansion on [m/2,3m/2] bounds the phase-space cubic remainder by sqrt(2/m)*eps^3*v/(48*pi^2). These establish (2). For v=0, W=0 almost everywhere and equality is exact; no division by zero is needed.

For Lambda=Z^3, B=[-1/2,1/2]^3, m=1, use N=27, |B|=1, G=1. The reciprocal differences of length <=2*sqrt(2) have squared-length counts 1:6, 2:12, 3:8, 4:6, 5:24, 6:24, 8:12. Rational upper bounds on the reciprocals of the square roots are respectively 1,.708,.578,.5,.448,.409,.354 (verified by squaring). Thus S<=46.936<47. Multiply (2) by pi^2, use pi>3, sqrt(2)<3/2, and log(10)<7/3 (the first eight nonnegative exponential-series terms at 7/3 already exceed 10). At eps=10^-7 the left side is less than

    27/10^7*(1/12+3/2+47*66)+(3/2)/(48*10^7)
      = 0.008379678125 < 1/96.

The expression eps*(17+3*log(1/eps)) increases for eps<=1/16, so the certificate holds for every 0<eps<=10^-7. It is conservative but variance-independent, for all bounded real zero-mean W in this fixed cubic lattice.

## 6. Failed simplification, scope and prior work

A finite-amplitude inequality retaining only the free occupied/unoccupied pairs cannot follow solely from zero diagonal, bounded perturbation and the Pauli constraint: take the two free energies both 1/4, perturbation B0=[[0,1],[1,0]], eps=1/2. The perturbed eigenvalues are -1/4 and 3/4 although the unperturbed occupied set and q are empty. This is a finite matrix obstruction to dropping same-sign contributions altogether, not a Schrödinger-potential counterexample. Our proof instead localizes their effects in near-crossing regions.

Relevant prior work: Frank, Gontier, Lewin, *The periodic Lieb–Thirring inequality*, arXiv:2010.02981; Frank, Lewin, Lieb, Seiringer, *A positive density analogue of the Lieb–Thirring inequality*, arXiv:1108.4246 (Duke Math. J. 2013). Classical Lindhard response and occupation/relative-energy estimates are established. The exact variance-relative remainder and its explicit radius are the derived claims here; novelty has not been independently established. The constants grow with the reciprocal density; this is not a uniform long-period or arbitrary-amplitude theorem. Only selected algebraic certificates are Lean proof candidates, not the complete spectral theorem. No official Physics Commons submission or expert verdict.
