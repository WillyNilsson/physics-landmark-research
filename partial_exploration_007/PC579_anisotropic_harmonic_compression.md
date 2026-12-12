# Anisotropic sharp periodic Lieb–Thirring bound by harmonic compression

Research direction: Willy Nilsson. Mathematical derivation: ChatGPT (GPT-6.2), 12 December 2026. A restricted theorem; novelty and independent review unconfirmed. Not a complete PC-579 or PC-2802 solution.

## 1. Theorem

Let U(x,y) be a bounded measurable real nonnegative potential on R x R^2, periodic under a product lattice a Z x Lambda, where Lambda is any full-rank planar lattice. All averages are normalized by their cell volumes. Write M=ess sup U>0, G=2 pi/a. Suppose G>2 sqrt(M), and choose A with M<A<=(G-sqrt(M))^2. Define
    W_A(y)=A-[<1/(A-U(x,y))>_x]^(-1).
Then
    T_3(U) <= (15 pi^2)^(-1) <W_A^(5/2)>_y.                 (1)
In particular the conjectured sharp inequality holds whenever
    <W_A^(5/2)>_y <= <U^(5/2)>_(x,y).
A simple sufficient condition, independent of the two remaining periods, is
    G >= (1+sqrt(7/3))*sqrt(M).                             (2)
If (2) holds and U is not almost everywhere independent of x, the inequality is strict. The case M=0 is trivial.

There is also a version with a fast subspace of dimension r=2: choose a product lattice in R^2 x R, let G be the shortest nonzero fast reciprocal vector, and use the average over the fast cell. Equations (1) and (2) are unchanged. Only the known transverse sharp trace exponent changes, from 3/2 to 2. The case r=3 recovers an all-fast sufficient bound, weaker than our Round 003 threshold of 2. If the slow coordinates are nonperiodic, with W_A in L^(5/2), the same proof bounds the trace per fast volume (integrated ordinary transverse spectral trace); no periodic equivalence is needed in the slow coordinates.

## 2. Form comparison

Use Bloch decomposition in the x coordinate and in y, with quasimomenta k in [-G/2,G/2] and eta in a planar reciprocal cell. Normalize the fast coordinate Hilbert space measure to have cell mass one, so its constant plane wave is normalized. Let P project onto that plane wave in the fast coordinate and Q=1-P. Write a(y)=<psi(x,y)>_x. For |k|>=sqrt(M), all fast kinetic eigenvalues |k+nG|^2 are >=M, so H(k,eta)>=0. For |k|<sqrt(M) all nonconstant fast modes have energy at least (G-|k|)^2 >= A. Thus, dropping the nonnegative transverse kinetic energy of Q psi, the fiber quadratic form is bounded below by
    ||(D_y+eta)a||^2+(k^2-A)||a||^2
       + int_y <(A-U)|psi|^2>_x.
Weighted Cauchy–Schwarz pointwise in y gives
    |a(y)|^2 <= <(A-U)|psi|^2>_x * <1/(A-U)>_x.
Since A>M, the weights are uniformly positive. Substitution yields the form comparison
    H(k,eta) >= [ (D_y+eta)^2+k^2-W_A(y) ] on P, direct sum 0 on Q.
It holds on the natural H^1 form domain; the bounded effective potential satisfies 0<=W_A<=M. The positive-contraction variational characterization of the negative trace, or min-max, shows
    Tr H(k,eta)_- <= Tr [ (D_y+eta)^2-W_A+k^2 ]_-.
For example, the compression P Gamma P of any positive contraction is a positive contraction on the P space, and the Q block of the lower form bound is zero. Although the lower operator has infinitely many zeros, its negative trace is finite on a compact transverse cell. One can first use finite-rank form-core trial contractions and then take their supremum. Integrate both sides, enlarge the k interval to R since the right side is nonnegative, and unfold the transverse quasimomenta. If -lambda is a negative transverse eigenvalue,
    int_R (lambda-k^2)_+ dk/(2 pi)= (2/(3 pi))*lambda^(3/2).
Consequently
    T_3(U) <= (2/(3 pi))*Tr_vol,2(-Delta_y-W_A)_-^(3/2)
             <= (2/(3 pi))*(1/(10 pi))*<W_A^(5/2)>_y.
The last step is the established sharp Lieb–Thirring inequality at gamma=3/2 in two dimensions, transferred to the periodic setting. The product constant is exactly 1/(15 pi^2), proving (1). For r=2 use the fast reciprocal Voronoi zone and vector triangle inequality instead, followed by int_R^2 (lambda-|k|^2)_+ dk/(2 pi)^2=lambda^2/(8 pi), and the sharp gamma=2 one-dimensional constant 8/(15 pi). The product is again 1/(15 pi^2).

## 3. Harmonic mean versus power mean

Put p=5/2. For A>=7M/3 the function f(t)=1/(A-t^(1/p)) is concave on [0,M^p]. For t>0 put z=t^(1/p). The derivative f'(t) equals 1/[p z^(p-1)(A-z)^2]. Its logarithmic derivative with respect to z equals
    -(p-1)/z + 2/(A-z),
which is nonpositive exactly when (p+1) z <= (p-1) A, or 7z<=3A. By continuity concavity extends to t=0. It is strictly concave on this interval (the second derivative is strictly negative in the interior, even at A=7M/3). Jensen on each fast slice gives
    <1/(A-U)>_x <= 1/[A-(<U^p>_x)^(1/p)].
Taking reciprocals and subtracting from A yields
    W_A <= (<U^p>_x)^(1/p).
Integrating p-th powers proves the theorem, with strictness if the fast slice is nonconstant on a positive-measure set of y. Condition (2) allows A=(G-sqrt(M))^2>=7M/3>M. The sufficient condition is independent of the fast-slice mean, contrast, smoothness and slow frequencies.

The scalar inequality also has an algebraic tangent proof. Let b=sqrt((<U^p>_x)^(1/p)), c=sqrt(U), with 0<b,0<=c and b^2,c^2<=M. The tangent inequality is equivalent to
    0 <= 2(A-c^2)(c^5-b^5)-5b^3(A-b^2)(c^2-b^2).
It factors as (c-b)^2 Q where
    Q=A(3b^3+6b^2c+4bc^2+2c^3)
      -(5b^5+10b^4c+8b^3c^2+6b^2c^3+4bc^4+2c^5).
Three times Q is the sum of (3A-7M)(3b^3+6b^2c+4bc^2+2c^3) and
    15b^3(M-b^2)+6b^3(M-bc)
    +24b^2c(M-b^2)+18b^2c(M-bc)
    +6bc^2(M-b^2)+18bc^2(M-bc)+4bc^2(M-c^2)
    +8c^3(M-bc)+6c^3(M-c^2).
Every term is nonnegative, since bc<=M by (b-c)^2>=0. Integrate the tangent inequality; the fifth-power moment cancels. b=0 is the identically-zero slice. The finite weighted version is a Lean target. The integral extension follows directly from the pointwise tangent inequality, not from an unverified numerical approximation.

The cutoff A>=7M/3 is sharp for this scalar power-mean domination over every distribution in [0,M]. If M<A<7M/3, f'' is positive on a nonempty interval close enough to M^p; two distinct values of t in that interval have average f strictly exceeding f of their mean. Thus a two-point potential violates the harmonic-versus-power comparison. This is a limitation of the comparison method, NOT a counterexample to Lieb–Thirring.

## 4. Explicit nonseparable full-support family

For every real N>=1 let
    U_N(x,y,z)=1+(cos(y/N)+cos(z/N))/3
                  +cos(7x/2)*cos((y+z)/N)/4.
Its maximum is M=23/12, attained at the origin, and U_N>=1/12. Its primitive translation lattice is (4 pi/7) Z x (2 pi N) Z^2: the y,z single harmonics force the latter two components, and the mixed harmonic then forces the x component. The exact frequency condition G=7/2 is certified by
    G^2-(10/3)M = 211/36 > 0,
    [G^2-(10/3)M]^2-(28/3) M^2 = 85/1296 > 0.
Hence G>(1+sqrt(7/3))*sqrt(M). The sum of squared Fourier coefficients of the four pure slow harmonics is 1/9, independently of N. The fast mixed harmonic genuinely couples x,y,z and its variance is 1/64. Thus the family is strictly positive and nonseparable, with fixed finite slow modulation and no support mask, and the sharp trace inequality holds for every N, strictly. The new result does not require the *smallest* reciprocal vector of the full lattice to be large. It does require one entire short translation direction.

## 5. Sources and remaining gap

Laptev–Weidl's sharp higher-dimensional theorem for gamma>=3/2 is prior art: Frank, Laptev, Weidl, *Schrodinger Operators: Eigenvalues and Lieb–Thirring Inequalities*, Ch. 6 (2022), https://doi.org/10.1017/9781009218436.011. Periodic equivalence: Frank, Gontier, Lewin, https://arxiv.org/abs/2010.02981 (2020/2021). The harmonic compression follows from weighted Cauchy–Schwarz; its use with this power-mean criterion is supplied explicitly here, with no priority claim. Full operator formalization and external review remain outstanding. Profiles with no short translation direction, including general intermediate-scale shapes, are not covered. Neither complete grand challenge is solved.


## 6. Skew lattices and a cell-volume exclusion

The one-fast-direction theorem actually holds for every full-rank lattice having a nonzero translation vector of length a satisfying (2), without assuming a product lattice. Replace the vector by its primitive generator if necessary (which can only reduce a). Rotate coordinates so it is (a,0), and complete it to a lattice basis (a,0),(s_2,b_2),(s_3,b_3) with b_2,b_3 independent in R^2. The prism [0,a) times a transverse projected cell is a measurable fundamental domain, and cell volume is a times projected cell area. For the gauge-periodic Bloch functions, expand in x Fourier modes exp(i nG x). Their coefficients satisfy
    psi_n(y+b_j)=exp(-i nG s_j) psi_n(y).
In particular n=0 is periodic on the projected lattice. The transverse kinetic energy remains orthogonally split by n and is nonnegative on Q. The averages defining W_A are periodic in y since an x shift does not affect a full fast-period average. The weighted Cauchy–Schwarz argument is unchanged. For quasimomenta, a rectangle [-G/2,G/2) times any transverse reciprocal fundamental cell is a valid measurable representative of the full reciprocal torus: reduce the x component modulo G using the skew reciprocal generator, then the transverse components modulo the projected reciprocal lattice. Its integration measure is the product used in Section 2. Thus the same sharp inequality and strictness hold. This removes the product-lattice assumption of the initial presentation for the one-dimensional fast subspace.

As a simple geometric consequence, if a bounded potential is a strict counterexample and its lattice cell has volume Vcell, every nonzero translation length must exceed a0=2*pi/[(1+sqrt(7/3))*sqrt(M)]. A ball of radius a_min/2, where a_min is the shortest lattice translation, embeds without positive-measure overlap in the quotient torus. Thus Vcell >= pi*a_min^3/6, and a necessary condition for a strict counterexample is
    Vcell M^(3/2) > 4*pi^4/[3*(1+sqrt(7/3))^3].
This bound is only a necessary geometric condition; it does not ensure compactness of the remaining lattices or profiles.

For a separate stronger contrast-specific criterion, if each fast slice is binary, equal to B(y) on fraction f(y) and zero elsewhere, then W_A=A f B/[A-(1-f)B]. The power-mean domination holds exactly when A(1-f^(3/5)) >= (1-f)B (for 0<f<1, B>0). For example half-filled fast slices with arbitrary slow B and arbitrary dependence of their occupied fast regions on y obey the sharp inequality when G >= (9/4)*sqrt(M): A=25M/16 and (17/25)^5>1/8 give the comparison. This uses the full slice distribution rather than the universal concavity threshold. Neither this nor the skew-lattice extension supplies a general sharp bound for intermediate-scale profiles with no short translation.
