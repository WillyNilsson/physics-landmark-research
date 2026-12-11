# PC-579 / PC-2802: high-frequency periodic exclusion

Research direction: Willy Nilsson. Derivation and numerical exploration: ChatGPT (GPT-6.2), 11 December 2026. A restricted result, not a full Lieb–Thirring solution; novelty unconfirmed.

## Theorem
Let U>=0 be bounded periodic on R^3, with mean m>0, essential supremum M, variance v=<U^2>-m^2, and shortest nonzero reciprocal lattice vector of length G (Fourier convention exp(i g.x)). Set D=(G-sqrt(M))^2-M, with G>2 sqrt(M). Then
```
Tr_per_vol(-laplacian-U)_- <= (15 pi^2)^(-1) (m+v/D)^(5/2).
```
In particular if D>=m+sqrt(m^2+v), the sharp periodic Lieb–Thirring inequality holds. The simple sufficient condition G>=(1+sqrt(3))*sqrt(M) works for every such bounded nonnegative U, with strict inequality unless U is constant. No separability or small-amplitude assumption.

## Proof
Use the reciprocal-lattice Voronoi zone. The free lowest fiber energy is |k|^2, so the fiber H(k)=(-i grad+k)^2-U has no negative spectrum for |k|>=sqrt(M). Inside this ball split into the constant Fourier mode P and Q=I-P. The P block is |k|^2-m; the Q block is >=D because every nonzero reciprocal vector satisfies |k+g|>=G-|k|. The off-diagonal vector Q U e_0 has squared norm v by Parseval. Completing a square shows for psi=alpha e_0+q:
```
<psi,H(k)psi> >= (|k|^2-m)|alpha|^2 - 2 sqrt(v)|alpha| ||q|| + D ||q||^2
               >= (|k|^2-m-v/D)|alpha|^2.
```
The rank-one lower bound and min-max give at most one negative eigenvalue with negative trace <=(m+v/D-|k|^2)_+. Integrate over the zone, enlarge to R^3, and obtain the displayed spectral bound from the elementary ball integral. Jensen gives <U^(5/2)> >= (m^2+v)^(5/4). For v>0 the required comparison (m+v/D)^2<=m^2+v is equivalent to D>=m+sqrt(m^2+v). Since U^2<=M U, this threshold is <=m+sqrt(m M)<=2M. The sufficient G condition implies D>=2M; for v>0 m<M and comparison is strict. Constant U is the semiclassical equality case. Q-block comparisons use quadratic forms and the min-max principle, so the infinite complement causes no finite-basis truncation error.

## Numerical screen and certified rejection
Screened 50 nonseparable three-dimensional trigonometric potentials
```
U=1+a/3 sum cos(G x_i)+b/3 sum_{i<j} cos(G x_i)cos(G x_j)+c prod cos(G x_i).
```
Refined three. A coarse 6^3 midpoint grid at (G,a,b,c)=(3.2,0,0.3,0) falsely appeared to violate the conjecture, with ratio 1.0294431951278875. Here m=1, M=13/10, min U=9/10, v=3/400. Since sqrt(M)<1141/1000, D>29/10. Taylor's inequality implies <U^(5/2)> >=1+(15/8)*(9/10)*v. Thus the exact ratio is at most
```
(1+v/(29/10))^3/(1+(15/8)*(9/10)*v)
=1573037747/1580651090 < 1.
```
This rejection does not rely on any numerical eigenvalue or integration estimate. The best floating-point integrated trial estimate among the 53 tested grids was 0.9937078724966604 (G=.8,b=.3,a=c=0, 343 modes, 9^3 momentum cells). Midpoint estimate 0.9985903566952912. No counterexample found. For exact cell-center trial eigenvectors, the mean energy in a cubic momentum cell of side h is its center energy plus h^2/4, since the linear displacement averages to zero. This yields an analytic integrated trial numerator lower bound. Eigensolver and denominator quadrature errors are not interval certified.

## Scope
The periodic and finite-system optimal constants are known to agree: Frank, Gontier, Lewin, *The periodic Lieb–Thirring inequality*, https://arxiv.org/abs/2010.02981 and https://ems.press/books/ecr/187/3521. This removes a broad high-frequency periodic class, but lower reciprocal wave numbers and general finite potentials remain unresolved; the scale-invariant G/sqrt(M) cannot be altered to meet the hypothesis by scaling. The full PC-579 and PC-2802 remain open in this work. The operator proof has not been Lean-formalized. The exact rational certificate and numerical code are supplied separately.
