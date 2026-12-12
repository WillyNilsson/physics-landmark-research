# PC-2802 / PC-579: exact finite-channel reconstruction of periodic density matrices

Research direction: Willy Nilsson. Mathematical derivation and computational checks: ChatGPT (GPT-6.2), 12 December 2026. A structural equivalence and exact obstruction; not a full conjecture proof. Novelty unconfirmed.

## 1. General periodic reconstruction

Let Lambda be a full-rank spatial lattice with reciprocal lattice Lambda* (2 pi convention) and fundamental reciprocal cell B. Let Gamma be a Lambda-periodic positive contraction on scalar L^2(R^3), with finite particle and kinetic trace per unit volume. Denote its Bloch matrices by G(k) on ell^2(Lambda*), in the plane-wave basis exp(i(k+h).x), h in Lambda*, k in B. For a finite nonempty subset J of Lambda* write n=|J| and define the unit-vector field
    a_j(x)=exp(-i j.x)/sqrt(n), j in J.
Define the matrix occupation for p=k+g, g in Lambda*, by
    F(p)_{jl}=G(k)_{g+j,g+l},  j,l in J.                  (1)
Boundaries of the measurable partition B+g may be discarded. Each matrix F(p) is a compression of the original Bloch contraction, so 0<=F(p)<=I_n. Moreover, writing dnu=dp/(2 pi)^3,
    int tr F dnu=n Tr_vol Gamma,
    int |p|^2 tr F dnu
      <=2 n Tr_vol((-Delta)Gamma)+2(sum_{j in J}|j|^2) Tr_vol Gamma.
These follow by summing the diagonal entries, relabeling h=g+j, and using |k+h-j|^2<=2|k+h|^2+2|j|^2. The matrix moment hypothesis of the companion coherent-channel theorem is therefore satisfied.

Put Gamma_J=W^* F(-i grad) W, (Wu)(x)=a(x)u(x). The Bloch matrix is exactly
    G_J(k)_{hh'} = w_J(h-h') G(k)_{hh'},
    w_J(d)=|J intersection (J+d)|/n.                     (2)
Indeed multiplication by a_j shifts momentum k+h to k+h-j in channel j with factor 1/sqrt(n). A pair h,h' contributes via a common multiplier momentum k+g if and only if h=g+j and h'=g+l with j,l in J. There are exactly |J intersection (J+(h-h'))| such g; each contributes G(k)_{hh'}/n. This argument is valid as a matrix element identity between the Fourier basis vectors, requiring no infinite-sum interchange. In particular w_J(0)=1 and every diagonal entry is unchanged.

Equation (2) also identifies Gamma_J as an average of spatial translates of Gamma by the nonnegative trigonometric kernel
    f_J(t)=|sum_{j in J} exp(i j.t)|^2/n
on the spatial torus with normalized Haar measure. Its integral is one by character orthogonality and its Fourier coefficients are w_J. The translate average is well-defined weakly as an operator since Gamma is bounded; its Bloch matrix is (2). Thus the density satisfies
    rho_J=f_J*rho.
The equality for densities can be obtained by testing against bounded compactly supported multiplication operators and using positivity and finite local trace. In particular, the density moment cannot increase, by Jensen.

## 2. A dense subclass preserving kinetic energy exactly

Choose a reciprocal basis b_1,b_2,b_3 and
    J_N={sum_i j_i b_i : -N<=j_i<=N},   n=(2N+1)^3.
The coefficient w_N(d), for d=sum_i d_i b_i, is
    w_N(d)=product_{i=1}^3 max(0,1-|d_i|/(2N+1)).
The one-dimensional count is elementary: for d>=0, the indices 0<=j<m with j+d<m are exactly range(max(m-d,0)); the negative shifts have the same count by translation. The three-dimensional count factors. Thus
    0<=1-w_N(d)<=sum_i |d_i|/(2N+1).
This follows from 1-product_i(1-x_i)<=sum_i x_i on [0,1], taking x_i=min(1,|d_i|/(2N+1)). These finite arithmetic facts are among the Lean targets.

The kernels f_{J_N} are products of the ordinary one-dimensional Fejer kernels (with the same convention after choice of basis), a positive approximate identity. For example, in each circle coordinate t, the normalized kernel equals sin^2((2N+1)t/2)/[(2N+1)sin^2(t/2)], so its mass outside every fixed neighborhood of zero tends to zero; the tensor-product statement follows by a union bound. Strong continuity of translations in L^p and the unit mass of the kernels imply convergence in L^p for 1<=p<infinity. Applied to rho in L^(5/3), this proves
    rho_{J_N} -> rho strongly in L^(5/3).
Finiteness of this norm for admissible finite-kinetic periodic contractions follows from the established nonsharp periodic Lieb-Thirring bound and ordinary kinetic/spectral duality; alternatively take membership in L^(5/3) as part of the target class. If rho is nonzero, rho_J for these boxes is strictly positive and is a trigonometric polynomial: the kernel has finite Fourier support and its zeros have measure zero, so its convolution against a nonzero nonnegative integrable density is positive at each point. For an absolutely summable weighted Fourier series of rho one additionally has the explicit sup norm estimate
    ||rho_J-rho||_infinity
      <= (sum_d |rho_hat(d)| sum_i |d_i|)/(2N+1).

Since every momentum diagonal entry is unchanged, the exact particle trace and entire kinetic-energy tensor are unchanged for every N:
    Tr_vol Gamma_{J_N}=Tr_vol Gamma,
    K(Gamma_{J_N})=K(Gamma).
This follows by the nonnegative diagonal trace formula for each directional squared momentum, and polarization for the tensor. No asymptotic energy estimate or numerical truncation is needed.

**Equivalence.** The full periodic sharp kinetic inequality is equivalent to its validity for the finite-channel states (1)-(2), or even for those with equal-modulus plane-wave fields a_j and arbitrary matrix occupations satisfying the finite moment hypothesis. The forward implication is inclusion. For the reverse, apply the hypothesized bound to Gamma_{J_N}, use exact preservation of K and convergence of the density moment, then take N to infinity. The argument works either for the scalar trace or the determinant formulation. By the established periodic/finite-system equivalence (Frank-Gontier-Lewin, arXiv:2010.02981) and kinetic/spectral duality, a proof on that subclass would settle the d=3 exponent-one conjecture. Any strict violation survives for all sufficiently large N. This is a new presentation of a dense subclass, not a proof of the required bound on it.

## 3. Why an isolated bound on the defect cannot work

In the homogeneous special case Gamma=f_0(-i grad), f_0(p)=1_{|p|<=k_F}, density rho0=k_F^3/(6 pi^2), the reconstruction (1) takes the particularly simple diagonal form
    F(p)_{jl}=delta_{jl} f_0(p+j).
Despite the added channel dimension, Gamma_J=Gamma exactly, since a_j has constant squared modulus 1/n and the momentum shifts compensate. For the symmetric cubic box with reciprocal basis b_i=e_i, M0=rho0 I_n and
    M_i=-rho0 diag(j_i),     mu_i=0.
Using the notation of the coherent-channel manuscript, one obtains pointwise
    D=rho0 (1/n) sum_{j in J_N} j j^T
      =rho0 [N(N+1)/3] I_3.
The second equality follows by symmetry and the elementary square sum sum_{j=1}^N j^2=N(N+1)(2N+1)/6. At the same time the scalar momentum covariance satisfies C=K+D, while Q=J_current=R=0. Indeed b_i=-i diag(j_i)a and the shifted derivative q_i vanishes exactly. This is precisely the cancellation C-D=K of the physical homogeneous Fermi ball.

Hence D grows quadratically with N even though the physical density and kinetic tensor are fixed. In particular no representation-independent estimate D<=Q+J_current or bound on D by a fixed multiple of the physical kinetic energy can hold for all of these reconstructions. The classical excess E_A in the companion note must be retained: for A=I the excess tr C-K_cl rho0^(5/3) equals tr D exactly. A successful universal proof must control the combined cancellation rather than bound the two large auxiliary terms independently.

## 4. A finite matrix target for further work

For an arbitrary matrix occupation F(p) and equal-modulus plane-wave field a_j, the normalized density is
    rho(x)=a(x)^* M0 a(x),
where M0=int F(p)dnu is a finite matrix. The trace kinetic energy equals
    tr K=(1/n) int sum_j |p+j|^2 F(p)_{jj} dnu,
because averaging over x removes off-diagonal characters. Hence the exact remaining equivalent target can be written as a finite-channel matrix occupation inequality
    (1/n) int tr[D(p) F(p)] dnu
       >= K_cl <(a(x)^* M0 a(x))^(5/3)>,
    D(p)=diag_j |p+j|^2,  0<=F(p)<=I_n.
Only the zeroth matrix moment enters the right side. For a constant Hermitian matrix H, the elementary pointwise variational trace bound gives
    n tr K >= tr(H M0) - int tr[(H-D(p))_+] dnu.
This follows by applying 0<=F<=I to the Hermitian matrix H-D(p). It does not claim existence of a dual optimizer or solve the finite-channel inequality. It provides a possible route for exact matrix bounds or certified counterexample searches.

The periodic equivalence and Fejer kernels themselves are established prior art; the explicit reconstruction, kinetic invariance, and its application to the covariance-defect identity are derived here without a priority claim. All continuum/operator steps are written mathematical arguments. The supporting arithmetic declarations and finite diagnostics do not constitute a formal proof of this full equivalence or of the sharp constant. No official challenge resolution or submission.
