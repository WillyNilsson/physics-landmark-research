# PC-2802 / PC-579: coherent momentum channels and the covariance-defect identity

Research direction: Willy Nilsson. Mathematical derivation and computational checks: ChatGPT (GPT-6.2), 12 December 2026. A restricted sharp theorem, an exact identity for a larger class, and explicit obstructions. No claim of priority, independent review, or a full challenge solution.

## 1. Coherent matrix-valued occupation class

Let F(p) be a measurable r by r Hermitian matrix with 0 <= F(p) <= I_r a.e. on R^3, and finite integral of (1+|p|^2) tr F(p) against dnu=dp/(2 pi)^3. Let a(x) be a C^1 periodic complex r-vector with |a(x)|<=1. Define the multiplication contraction W from scalar functions to r-component functions by (Wu)(x)=a(x)u(x), and set
    Gamma = W^* F(-i grad) W.
This is a periodic positive contraction: the Fourier multiplier and W are contractions. The kernel is
    Gamma(x,x')=int e^(ip.(x-x')) a(x)^* F(p) a(x') dnu.
In particular it need not be a scalar Fourier multiplier or a diagonal mixture of channels in a fixed basis. Boundedness of a and its derivatives, and the moment hypothesis, justify the following local density, current and kinetic tensor formulas by differentiating the integral in the sense of quadratic forms (or first imposing a compact momentum cutoff). For an example with noncommuting matrices, use F(p)=P_{e1} on |p|<1 and F(p)=P_{(e1+e2)/sqrt(2)} on 1<=|p|<2, zero elsewhere, with a(x)=(cos x_1,sin x_1). The two projections do not commute. The first moments vanish by parity. No claim that this example cannot be represented in some other way as a mixture.

Write M0=int F, Mi=int p_i F, all integrals with dnu. Restrict the channel space to the support of M0: if v is in its kernel then F(p)v=0 a.e. by positivity. Projecting a onto that support preserves |a|<=1 and does not change Gamma. Assume M0 positive definite after this reduction. Define at each x
    g(p)=a^*F(p)a, rho=a^*M0 a=int g,
    mu_i=(a^*Mi a)/rho,
    C_ij=int (p_i-mu_i)(p_j-mu_j)g(p) dnu,
    d_i=(Mi-mu_i M0)a,
    D_ij=Re d_i^* M0^(-1) d_j.
Here C is the unnormalized momentum covariance and D is the internal-channel first-moment defect tensor. Both are positive semidefinite. At rho=0 use the zero values for C, D, mu and the expressions divided by rho. On a zero-density set the gradient of sqrt(rho) vanishes a.e.; the following bounds hold a.e. there by nonnegativity of the kinetic tensor. In the formulas on rho>0 define b_i=partial_i a and
    j_i=rho mu_i-Im(a^*M0 b_i),
    Q_ij=(partial_i rho)(partial_j rho)/(4 rho),
    J_ij=j_i j_j/rho.

## 2. Exact local identity

Let k be the real symmetric local kinetic tensor; then for a real direction e, writing p_e=e.p and b_e=partial_e a,
    k_ee=int (b_e-i p_e a)^* F(p) (b_e-i p_e a) dnu.
This follows directly by differentiating the orbitals e^(ip.x) a(x)^*F(p)^(1/2)e_j, and summing their squared directional derivatives. Put
    z_e=b_e-i mu_e a, q_e=z_e-i M0^(-1)d_e.
Expansion gives
    k_ee=C_ee + z_e^*M0 z_e + 2 Im(z_e^*d_e)
        = C_ee-D_ee+q_e^*M0 q_e.                         (1)
The sign of the shift follows from |z-i d|^2=|z|^2+|d|^2+2 Im(z^*d) in whitened coordinates. By construction a^*d_e=0. Thus
    a^*M0 q_e=(partial_e rho)/2-i j_e.
Project q_e onto a in the M0 inner product, with orthogonal remainder r_e=q_e-a(a^*M0 q_e)/rho. The exact orthogonal decomposition is
    q_e^*M0 q_e=Q_ee+J_ee+r_e^*M0 r_e.
All quantities are real quadratic forms in e. Polarization yields
    k = C-D+Q+J+R,     R_ij=Re r_i^* M0 r_j >= 0.          (2)
Also C-D>=0: in (1), replace the derivative z_e by i M0^(-1)d_e, which is an allowed arbitrary channel vector in the integrated nonnegative square. Its value is precisely C_ee-D_ee. This is the matrix Schur-complement inequality for the first two moments. The local expressions are integrable: D<=C<=the uncentered second-moment tensor, and Q+J<=k follows from (2) and C-D>=0. Define R=k on the zero set where all other quantities vanish; identity (2) remains true a.e.

## 3. Sharp determinant with an explicit correction

For each x with rho>0, the scalar momentum occupation g satisfies 0<=g<=|a|^2<=1. For a real positive definite 3 by 3 matrix A with det A=1, shift by mu and transform p by A^(1/2), which preserves momentum volume. The ball of radius k_F=(6 pi^2 rho)^(1/3) has the same mass against dnu. Integrating
    (|q|^2-k_F^2)(g_shifted(q)-1_{|q|<=k_F})>=0
gives
    tr(A C)>=K_cl rho^(5/3),   K_cl=(3/5)(6 pi^2)^(2/3).
This is the classical Fermi-ball (bathtub) comparison, not a quantum local occupation claim for arbitrary states.

Let angle brackets denote normalized cell average, K=<k>, and write Qbar,Jbar,Dbar,Rbar for the averages. Equation (2) and R>=0 give
    K-Qbar-Jbar+Dbar >= <C> >=0,
    tr[A(K-Qbar-Jbar+Dbar)] >= K_cl <rho^(5/3)>.
The elementary identity inf_{A>0,det A=1} tr(A S)=3(det S)^(1/3) for a positive semidefinite S follows from arithmetic-geometric mean (and a limit if singular). Therefore
    3 det(K-Qbar-Jbar+Dbar)^(1/3) >= K_cl <rho^(5/3)>.       (3)
In particular the sharp determinant inequality holds if Dbar <= Qbar+Jbar, and the scalar sharp inequality follows if tr Dbar <= tr(Qbar+Jbar). If Mi=mu_i^0 M0 for a common fixed vector mu^0 then mu(x)=mu^0 and D=0: (3) proves the stronger gradient AND current inequality. An even matrix occupation F(-p)=F(p) is a special case, including the noncommuting example above. More generally if a is real and all Mi are real symmetric, the derivative cross terms vanish before centering, and the same sharp kinetic-plus-gradient bound follows using the uncentered occupation moments. No general cancellation of D is asserted.

## 4. Explicit obstruction to a universal pointwise local Pauli bound

Take four channels. Let v(p)=(1,p_1,p_2,p_3)^T/sqrt(1+|p|^2) and F(p)=1_{|p|<=1} v(p)v(p)^*. This is a compactly supported matrix occupation with 0<=F<=I. On the 2 pi cubic torus choose
    a(x)=(1,i sin x_1,i sin x_2,i sin x_3)^T/sqrt(1+sum_j sin^2 x_j).
It is smooth and of unit norm. At x=0, a=e_0 and b_j=i e_j, hence v(p)^*(b_j-i p_j a)=0 for every p in the ball. Thus k(0)=0 as a matrix, while
    rho(0)=int_{|p|<=1} [1/(1+|p|^2)] dnu
           =(1-pi/4)/(2 pi^2)>0.
Parity and the imaginary derivatives give mu(0)=0, grad rho(0)=0 and j(0)=0. Moreover Mi a=M0 e_i (by direct integration of the real rank-one matrix), so D(0)=C(0), as the identity requires. Since k,rho are continuous, the proposed pointwise bound tr k>=K_cl rho^(5/3) fails on a whole neighborhood, not just at a null set. The example is an admissible periodic positive contraction, but is NOT a counterexample to the integrated sharp Lieb-Thirring inequality. It demonstrates that a purely pointwise classical phase-space proof for all channel states is impossible without accounting for internal interference or spatial compensation.

## 5. Relation to the full problem

The companion reconstruction theorem realizes Fejer-smoothed versions of every finite-kinetic periodic positive contraction by precisely this matrix occupation construction. Hence the unsolved issue is global cancellation of the first-moment defect, not density of the unrestricted channel class. In particular define for det A=1 the nonnegative classical excess
    E_A=<tr(A C)-K_cl rho^(5/3)>.
Equation (2) gives the exact equivalence, on this class,
    tr(A K)>=K_cl <rho^(5/3)>
    iff <tr(A D)> <= E_A+<tr[A(Q+J+R)]>.
To solve the full problem by this approach one must establish the right inequality for the universal plane-wave-channel reconstructions (or another dense subclass). The companion note also proves that D alone can diverge under this representation even for a fixed uniform Fermi ball; one must retain E_A and its cancellation with D, not simply seek a bound by the physical gradients.

The Pauli contraction, classical rearrangement, Schur complements, and gradient/current decompositions are standard ingredients. No novelty priority is claimed for the identity or its combination with the reconstruction. General gradient-corrected kinetic bounds are studied in Seiringer-Solovej, JFA 285 (2023) 110129, arXiv:2303.04504; the periodic/finite-system equivalence is Frank-Gontier-Lewin, arXiv:2010.02981. The continuum proof is written mathematics; the finite algebraic lemmas and numerical diagnostics are separate evidence. Neither PC-579 nor PC-2802 is fully solved or externally verified.
