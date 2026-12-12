# A rank-three isotropic-stress obstruction to directionwise cumulative-mass tensorization

Research direction: Willy Nilsson. Mathematical derivation: ChatGPT (GPT-6.2), 12 December 2026. A no-go theorem for a specific proposed proof route, not a counterexample to the Lieb–Thirring conjecture. Novelty unconfirmed.

## Motivation and precise statement

Read–Schulz (arXiv:2609.10478v2, 14 September 2026) give the sharp one-dimensional kinetic inequality at exponent one, including vector-valued orthonormal families, with constant pi^2/4 multiplying the integral of the cube of the local density matrix. Their established dimension lifting gives L_{1,d} <= (2/sqrt(3)) L_{1,d}^cl. Here we test a different proposed extension: directly combine the kinetic inequality along every direction in R^3 to obtain the desired three-dimensional density integral.

For an orthonormal family u_1,...,u_N in H^1(R^3), define rho=sum |u_j|^2 and the real symmetric kinetic tensor K_ij=Re sum integral (partial_i u_j) conjugate(partial_j u_j), where the family index in this expression is understood as a separate summed index (equivalently K_ab=Re sum_j integral partial_a u_j conjugate(partial_b u_j)). For a unit direction e define the N x N Hermitian matrix
    Q_e(t)_ij = integral_{e^perp} u_i(te+z) conjugate(u_j(te+z)) dz.
The local Gram matrices are positive and integral Q_e(t) dt=I. The one-dimensional vector-valued result bounds integral sum_j |partial_e u_j|^2 below by (pi^2/4) integral tr Q_e(t)^3 dt.

**Theorem.** There is no positive universal c for
    average_{e in S^2} integral_R tr Q_e(t)^3 dt
             >= c integral_R^3 rho^(5/3) dx,
even if restricted to rank N=3, real smooth compactly supported orthonormal functions, and exactly isotropic kinetic tensor K=k I/3 with k>0. Here the average is normalized surface measure on the sphere.

This eliminates the proposed comparison of the angularly averaged one-dimensional density terms with the three-dimensional density moment, even after imposing the necessary affine isotropy condition. It does not rule out more sophisticated combinations of directional kinetic or local matrix information.

## Construction and proof

Choose a real radial u_0 in C_c^infinity(R^3) with L^2 norm one and support in the unit ball. Write rho_0=u_0^2. Let
    B=integral rho_0^(5/3) dx >0,
    q_0(t)=integral_{R^2} rho_0(t,z) dz,
    J=integral_R q_0(t)^3 dt >0,
    c0=(1/3) integral |grad u_0|^2 dx >0.
By radial symmetry the kinetic tensor of u_0 is c0 I. For 0<sigma<=1/2, let S_sigma=diag(1,sigma,sigma), and
    u_sigma(x)=sigma^(-1) u_0(S_sigma^(-1)x).
This is normalized because det S_sigma=sigma^2, supported in a unit ball and has kinetic tensor c0 diag(1,sigma^(-2),sigma^(-2)). Rotate three copies so that their long axes point respectively along the three coordinate axes, and translate them into three mutually disjoint unit balls. Call the resulting real functions u_1,u_2,u_3. They are exactly orthonormal and smooth with compact support. Their tensor is
    K=c0(1+2 sigma^(-2)) I,
which is exactly isotropic for each sigma. Disjoint supports imply
    integral rho^(5/3) dx = 3 B sigma^(-4/3).

For any e, off-diagonal entries of Q_e are zero, since u_i u_j=0 pointwise for i!=j. The diagonal entries are the one-dimensional marginal densities of the rotated and translated copies. Translations only shift the argument t and do not change the cubic integrals. For the unrotated copy the random variable e.x with density rho_sigma(x)=sigma^(-2) rho_0(S_sigma^(-1)x) is distributed as (S_sigma e).y for y with density rho_0. Radial symmetry shows its density is
    q_e(t)=|S_sigma e|^(-1) q_0(t/|S_sigma e|).
Consequently
    integral q_e^3 dt = J/[sigma^2+(1-sigma^2)e_1^2].
The normalized sphere average of a function of |e_1| is its integral over t in [0,1]. By rotational invariance each of the three copies gives the same average. For sigma<=1/2,
    int_0^1 dt/[sigma^2+(1-sigma^2)t^2]
        <= int_0^sigma dt/sigma^2 + int_sigma^1 2 dt/t^2
        <= 3/sigma.
Hence the quotient in the proposed inequality is bounded by
    [3 J * (3/sigma)]/[3 B sigma^(-4/3)]
       = (3 J/B) sigma^(1/3) ->0.
The exact average integral equals arctan(sqrt(1-sigma^2)/sigma)/(sigma sqrt(1-sigma^2)), with the continuous limit at sigma=1. The proof uses the elementary split bound and does not rely on numerical evaluation.

## Implication and limitation

This failure is not caused by an overall anisotropy of the kinetic-energy tensor, since that tensor is isotropic. The family has a large kinetic/density ratio proportional to sigma^(-2/3) as sigma decreases, so it is far from a counterexample to the actual kinetic Lieb–Thirring inequality. What fails is a lower bound involving only these angularly averaged slice Gram moments. The actual directional energy bounds can be very non-sharp here. Any successful generalization using cumulative-mass transforms must keep additional information, for example localization or correlations between directions; the theorem does not prove that such a generalization is impossible. The calculation does not improve the universal constant from Read–Schulz, nor does it decide PC-2802 or PC-579.

Reference: Larry Read and Marvin R. Schulz, *The sharp one-dimensional Lieb–Thirring inequality for the sum of eigenvalues*, arXiv:2609.10478v2, https://arxiv.org/html/2609.10478v2 (one-dimensional vector-valued extension and dimension lifting, Sections 2 and 2.1).
