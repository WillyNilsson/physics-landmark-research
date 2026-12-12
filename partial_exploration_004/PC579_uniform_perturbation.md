# Uniform quantitative local stability on a fixed reciprocal lattice

Research direction: Willy Nilsson. Mathematical derivation: ChatGPT (GPT-6.2), 12 December 2026. A restricted analytical result; novelty unconfirmed. This extends the fixed-direction statement of round 003, using the classical Lindhard response (not new). The amplitude bounds obtained here are very conservative.

## Theorem

Fix a reciprocal lattice Lambda in R^3 (2*pi convention), a bounded fundamental cell B, and m>0. Let G>0 be its shortest nonzero vector length, and let N be the cardinality of the finite set of h in Lambda for which |k+h|^2<=m+1 for some k in B. Set A=4*pi*sqrt(m+1), D=4*pi*N^2/G. For every real bounded periodic W with mean zero and ||W||_infinity<=1, write v=<W^2> and U=m+eps W. If 0<eps<=min(1/8,m/2), define t=eps^(1/3). The integrated spectral response has a uniform remainder bound:

    | T(U)-T(m) - eps^2 Q(W) | <= eps^2 R(eps),
    R(eps)=N/(2*pi)^3 * [ (4/3)*|B|*t + 9*t*(A+D*(1+log(1/t))) ],
    Q(W)=sqrt(m)/(8*pi^2) sum_{h!=0}|W_hat(h)|^2 F(|h|/(2sqrt(m))),
    F(x)=1/2+(1-x^2)/(4x) log |(1+x)/(1-x)|, F(1)=1/2.

In particular the remainder tends to zero uniformly in W after division by eps^2, at a rate O(eps^(1/3) log(1/eps)). The sharp inequality follows whenever

    R(eps)+sqrt(2/m)*eps*v/(48*pi^2) < c*v,
    c=sqrt(m)/(24*pi^2) * min(G^2/(4*m),1).                         (1)

Thus for every fixed lattice and every nu>0 there is an explicit uniform positive amplitude range for the infinite-dimensional class of all W with mean zero, ||W||_infinity<=1, and v>=nu. The restriction v>=nu is essential to this particular comparison, because the error bound does not scale with v. This is stronger than a pointwise small-amplitude statement in each fixed direction but still does not address arbitrary amplitudes.

## 1. Fiber gap estimates and a quantitative Taylor remainder

Let H0(k) be diagonal with e_h=|k+h|^2-m and H_eps=H0+eps B0, B0=-W as a multiplication operator, with ||B0||<=1 and all diagonal entries zero. Let delta be the smallest |e_h| and eta the second smallest |e_h| counting multiplicities. Exclude the free Fermi shells, a set of zero Lebesgue measure. There are at most N negative eigenvalues for |eps|<=1, by the min-max principle.

For delta>=t and eps<=t/2, the signs of eigenvalues stay fixed; the negative cluster has rank n<=N. Write P_e for its projection at perturbation parameter e and S(e) for its eigenvalue sum. Standard isolated-cluster differentiation gives S'(e)=Tr B0 P_e (the derivative of the sum is valid even with internal degeneracies). The spectral projector difference is the norm-convergent integral of the resolvent difference on the imaginary axis,

    P_e-P_0=(1/(2*pi))*int_R [(iy-H_e)^(-1)-(iy-H0)^(-1)] dy.

This follows from the scalar sign-function integral via spectral calculus; the difference is norm-integrable by the resolvent identity. The resolvent expansion gives P_e-P_0=e P'_0+K_e, with

    ||K_e|| <= (2*e^2/(2*pi))*int_R (delta^2+y^2)^(-3/2) dy
             =2*e^2/(pi*delta^2) <= e^2/delta^2.

Here ||(iy-H_e)^(-1)||<=2/(delta^2+y^2)^(1/2). Since P'_0 is off-diagonal relative to P_0 (differentiate P_e^2=P_e), its rank is at most 2n; K_e has rank at most 4n. Therefore |Tr B0 K_e|<=4n e^2/delta^2. The first derivative of S at 0 vanishes, and direct evaluation of the resolvent linear term gives

    -S''(0)/2 = q(k)=sum_{e_p<0<e_q}|(B0)_pq|^2/(e_q-e_p).

Integrating the derivative error from 0 to eps gives the pointwise good-region estimate

    | Tr(H_eps)_- - Tr(H0)_- - eps^2 q(k) | <= (4/3)*N*eps^3/t^2.     (2)

In the bad region delta<t we use a coarser estimate independent of delta. For completeness, if the nth and (n+1)th free eigenvalues are separated by a gap d>0, the variational principle with their lowest-n projections P and Q gives

    0 >= S_n(e)-S_n(0)-e Tr(B0 P) >= -n e^2/d.

Indeed with z=Tr(Q(1-P))=Tr(P(1-Q)), the diagonal energy cost is >=d z; the off-diagonal perturbation is bounded in absolute value by 2 |e| sqrt(n z) using ||Q-P||_1<=2 sqrt(n z), and square completion proves the estimate. The linear term is zero for a free cluster of plane waves. If eta<=4eps, min-max Lipschitz continuity of eigenvalues gives |Tr(H_eps)_- - Tr(H0)_-|<=N eps<=4N eps^2/eta. Otherwise eta>4eps. When delta>=eta/2 the negative cluster is separated by gap >=eta and signs stay fixed. When delta<eta/2 there is exactly one central free eigenvalue, with gaps >=eta/2 on either side. Apply the cluster-sum estimate below and including this eigenvalue if it can affect the negative trace; the shift of the central eigenvalue is a difference of those sums. All other signs are fixed, and the negative part of the central eigenvalue is 1-Lipschitz. Empty clusters have sum zero. If the central free eigenvalue is positive and >1 it cannot affect the trace and the cluster below suffices. The ranks used are <=N. These cases imply |Tr(H_eps)_- - Tr(H0)_-|<=8N eps^2/eta. Also q(k)<=N/eta since each opposite-sign pair has energy gap >=eta and the sum of squared entries in any row of B0 is <=1. We obtain

    | Tr(H_eps)_- - Tr(H0)_- - eps^2 q(k) | <=9N eps^2/eta.           (3)

## 2. Integrating across intersecting Fermi shells

For 0<t<=1, measure{delta<t}<=A t. Unfold the individual shell volumes over translated cells: the volume of ||p|^2-m|<t is <=4*pi*sqrt(m+1)*t.

For 0<t<=u<=1, measure{delta<t,eta<u}<=D t u. For distinct modes p,p+h, simultaneous shell conditions ||p|^2-m|<t, ||p+h|^2-m|<u constrain the axial coordinate along h to an interval of length <=(t+u)/|h|. At each axial coordinate the first shell cross-sectional area is <=2*pi*t, so the pair volume is <=4*pi*t*u/G. Sum over at most N^2 ordered distinct pairs. For 0<u<t, use both shells of width u to get D u^2. Consequently the layer-cake formula yields

    int_{delta<t} (1/eta) dk
     <= measure{delta<t}+ int_0^1 measure{delta<t,eta<u} du/u^2
     <= A*t+D*t*(1+log(1/t)).

Combine (2),(3), integrate with dk/(2*pi)^3, and set t=eps^(1/3) (eps<=1/8 ensures eps<=t/2). The bound R(eps) follows. This argument makes the uniformity over all W explicit: all constants depend only on m and the fixed lattice and cell, not on Fourier support, derivatives, or profile.

## 3. Comparison with the sharp phase-space term

The second-order response integrates to Q(W) by Fourier unfolding. The calculation is the same classical Lindhard integral used in round 003: the p-integral for a Fourier difference of length g is pi sqrt(m) F(g/(2sqrt(m))). For 0<x<1, the atanh series gives 1-F(x)=sum_{n>=1} x^(2n)/[(2n-1)(2n+1)]>=x^2/3; for x>=1, F(x)<=1/2. Thus the difference between the second-order potential moment coefficient and Q(W) is >=c v. Taylor's theorem on U in [m/2,3m/2] bounds the cubic potential-moment error after multiplication by 1/(15*pi^2) by sqrt(2/m)*eps^3*v/(48*pi^2), since f'''(x)=15/(8 sqrt(x)) and |W|^3<=W^2. This proves (1).

## 4. Explicit example and limitations

For the cubic lattice with reciprocal spacing G=1, use B=[-1/2,1/2]^3 and m=1. The set used to define N has at most 27 elements, since each component of h is an integer of absolute value <=sqrt(2)+1/2<2. Take nu=1/8. The constants above rigorously imply the sharp inequality for every zero-mean W with ||W||_infinity<=1 and <W^2>>=1/8, for all 0<eps<=10^-30. This includes W=cos(x)cos(y)cos(z), an explicit nonseparable periodic direction, and infinitely many bounded nonsmooth directions. The included exact rational check uses 3<pi<22/7, sqrt(2)<3/2 and log(10)<3, and monotonicity of t(1+log(1/t)) on (0,1]. It is a mathematically positive but physically extremely conservative radius; it is not evidence that the actual stability radius is so small. In particular it does not materially address finite-amplitude low-frequency profiles. The constants diverge as G goes to zero; uniformity is only on a fixed lattice.

The preceding spectral and shell integration proof is written mathematics; it is not Lean formalized. The exact numerical certificate is separate from the proof. Neither PC-579 nor PC-2802 is fully solved. The prior second-order response is classical; priority of this uniform remainder estimate and its application has not been established. No official submission or external review.
