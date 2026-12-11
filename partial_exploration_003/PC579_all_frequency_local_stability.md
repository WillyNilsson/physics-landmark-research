# PC-579: fixed-direction local stability at every periodic frequency

Directed by Willy Nilsson; derivation by ChatGPT (GPT-6.2), 11 December 2026. The static Lindhard response is classical prior art. This note supplies a zero-temperature perturbation proof including the crossing issue. Novelty unconfirmed.

Fix a full-rank lattice in R³, m>0 and nonzero real bounded periodic W with mean zero. Let U_eps=m+eps W, nonnegative for small |eps|. With the 2π reciprocal convention and normalized Fourier coefficients,
```
<U_eps^(5/2)>/(15π²)-T(U_eps)
 = eps² sqrt(m)/(8π²) sum_{g!=0}|W_hat(g)|²[1-F(|g|/(2sqrt(m)))] + o(eps²),
F(x)=1/2+(1-x²)/(4x) log |(1+x)/(1-x)|,
F(0)=1, F(1)=1/2.
```
Here T is the negative trace per volume. Since 1-F(x)>=min(x²,1)/3, the coefficient is strictly positive in every fixed nonconstant direction, even at arbitrary fixed lattice spacing. No uniform amplitude radius over varying lattices or directions is asserted.

## Control of crossings
In a bounded reciprocal fundamental cell the free fiber H0(k) has diagonal e_g=|k+g|²-m. Perturb by eps B, B=-W, bounded with zero diagonal. The number of eigenvalues below a fixed finite energy is uniformly bounded in k. Let eta(k) be the second smallest |e_g| counting multiplicity. For small delta, {eta<=delta} involves finitely many pairs of reciprocal momenta. For a distinct pair p,p+h, the simultaneous shell conditions |p²-m|<=delta and ||p+h|²-m|<=delta imply |2p.h+|h|²|<=2delta, confining the axial coordinate to length 2delta/|h|. At each axial coordinate the first shell cross-section has area at most 2πdelta (difference of disks). The pair volume is <=4πdelta²/|h|. Thus meas{eta<=delta}=O(delta²); 1/eta is integrable. The exact zero-energy sets have measure zero.

## Gap-dependent variational bound
Let S_n(H) be the sum of n lowest eigenvalues, S_0=0. When the nth and (n+1)th free eigenvalues are separated by D>0, take free and perturbed lowest-n projections P and Q. The variational characterization gives
```
0 >= S_n(H0+eps B)-S_n(H0)-eps Tr(BP)
  = Tr[H0(Q-P)] + eps Tr[B(Q-P)].
```
For t=Tr(Q(1-P))=Tr(P(1-Q)), the first term is >=Dt by subtracting the nth eigenvalue and using the gap. Since ||Q-P||_2²=2t and rank<=2n, ||Q-P||_1<=2sqrt(nt). Complete a square:
```
-n eps² ||B||²/D <= S_n(H0+eps B)-S_n(H0)-eps Tr(BP) <= 0.
```
All traces are finite-rank form traces. Tr(BP)=0 for the free Fourier cluster.

If |eps| ||B||<eta/4, either all energies have |e|>=eta/2, in which case the negative cluster has gap >=eta and signs fixed, or exactly one energy has |e|<eta/2. In the latter case apply the variational bound to the clusters below and including that central eigenvalue; both gaps >=eta/2 (empty cluster handled by S_0=0). All other signs are fixed, and the central eigenvalue shift is the difference of the two cluster-sum shifts; its negative part is 1-Lipschitz. Thus negative trace difference <=C eps²/eta, uniformly in k for small eps. If |eps| ||B||>=eta/4, the ordinary min-max Lipschitz bound C'|eps| for finitely many possibly negative eigenvalues is also <=C'' eps²/eta. This proves an integrable domination.

## Second order and evaluation
For fixed k outside the Fermi shells the negative cluster is isolated. The contour formula for its spectral projection P(eps) and differentiation of S_n'(eps)=Tr(B P(eps)) give P'(0)_{pq}=B_{pq}/(e_p-e_q) for occupied p, unoccupied q, and conjugate for reverse; within-cluster entries zero. Hence the negative trace difference is eps² sum_{e_p<0,e_q>0}|B_pq|²/(e_q-e_p)+o_k(eps²). The first derivative is zero. No simplicity within a cluster needed. Boundedness and the gap give convergence of the unoccupied sums. Dominated convergence using the previous section, then Tonelli and reciprocal-cell unfolding, give
```
T(U_eps)-T(m)=eps²/(2π)^3 sum_{g!=0}|W_hat(g)|² J(g)+o(eps²),
J(g)=∫_{|p|²<m,|p+g|²>m} dp/(|p+g|²-|p|²).
```
Align the coordinate s with g, q=|g|, kF=sqrt(m). If q<2kF the perpendicular cross sections give
```
J/π=kF-q/2+∫_{kF-q}^{kF}(kF²-s²)/(q²+2qs)ds.
```
For q>=2kF integrate over [-kF,kF] without first term. With x=q/(2kF) and s/kF=t, divide (1-t²)/(x+t)=-t+x+(1-x²)/(x+t). The elementary integral gives J=π kF F(x), including x=1 by continuity. For 0<x<1, the atanh series gives 1-F(x)=sum_{n>=1} x^(2n)/[(2n-1)(2n+1)]>=x²/3; x>=1 implies F<=1/2. F>=0 by its integral. The potential-side Taylor expansion has coefficient sqrt(m)<W²>/(8π²), and Parseval gives the stated result.

## Scope
Classical Lindhard response: https://qft.org/thermal/thermodynamic-susceptibilities/ and https://en.wikipedia.org/wiki/Lindhard_theory. Periodic Lieb–Thirring equivalence: https://arxiv.org/abs/2010.02981. The response itself is not new; the proof and restricted local consequence are supplied for checking, without priority claims. Full PC-579 and PC-2802 remain unresolved. The coefficient degenerates at long wavelength; finite-amplitude modulations and uniform long-period estimates remain open in this work.
