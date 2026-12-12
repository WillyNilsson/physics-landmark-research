# Quantitative affine and shape improvement for periodic Lieb–Thirring maximizing sequences

Research direction: Willy Nilsson. Mathematical derivation: ChatGPT (GPT-6.2), 12 December 2026. A structural reduction, not a sharp-constant proof. Novelty unconfirmed.

## 1. Definitions and statement

Let U>=0 be bounded periodic on a full-rank lattice in R^3, and normalize its cell average <U^(5/2)>=1. This restriction does not change the supremum L over periodic lattices and potentials: simultaneous rescaling U_a(x)=a^2 U(ax) multiplies the per-volume trace and the moment by a^5 and so preserves their ratio, and a can normalize any positive moment. Bounded periodic potentials suffice for the supremum by truncation, the positive-contraction variational formula and monotone convergence, with the original/periodic equivalence from Frank–Gontier–Lewin (arXiv:2010.02981).

Let Gamma be the negative spectral projector of H=-Delta-U, interpreted in Bloch fibers, and rho its spatial diagonal density. Put
    T=T_3(U)=<U rho>-tr K,  V=<U rho>, P=<rho^(5/3)>^(3/5),
    K_ij=Tr_vol(p_i p_j Gamma), p_i=-i partial_i,  k=tr K.
Assume T>0. The tensor is real symmetric positive definite: in the Bloch representation a zero directional kinetic trace forces the projector to be supported on modes with a given direction of momentum exactly zero; their union is a measure-zero set of quasimomenta. Nonzero T precludes Gamma=0. All traces are finite since H>=-Delta-M and the negative projector has finite rank in each fiber and finite kinetic energy density. The density is bounded for bounded U, for example by the local trace domination Gamma<=exp(-tH), t>0, and the Feynman–Kac diagonal heat kernel bound e^(tM)(4 pi t)^(-3/2). Thus P is finite and positive.

Define
    U_*=rho^(2/3)/P^(2/3),   <U_*^(5/2)>=1,   <U_* rho>=P.
Hölder gives V<=P. With no change of lattice the spectral variational principle yields T(U_*)>=T(U)+(P-V). This is the established self-consistency update, now combined with an optimal affine deformation.

For each invertible real matrix S of positive determinant let U'_S(x)=U_*(S^(-1)x). Its new period lattice is S Lambda; the normalized moment is still one. Unitarily transport Gamma by (D_S f)(x)=(det S)^(-1/2) f(S^(-1)x). Trace densities are divided by det S, and the momentum quadratic form changes by A=S^(-1) S^(-T). The positive-contraction variational formula gives
    T(U'_S) >= sqrt(det A)*(P-tr(AK)).                         (1)
We can realize every positive definite symmetric A by a choice S=A^(-1/2). For any A, set B=tr(AK). The eigenvalues of K^(1/2) A K^(1/2) are positive with sum B and product det K det A, hence
    sqrt(det A) <= (B/3)^(3/2)/sqrt(det K),
with equality precisely for A=(B/3) K^(-1). For positive trial value we need 0<B<P. The scalar function B^(3/2)*(P-B) is maximized at B=3P/5 (differentiate or use the polynomial gap below). Choosing A=(P/5)K^(-1) in (1) therefore proves
    L >= T(U'_S) >= 2 P^(5/2)/(5^(5/2) sqrt(det K)).           (2)
This is an exact constructive lower bound on the spectral supremum, not an upper bound on the unknown sharp constant.

## 2. Three independent deficits and quantitative constraints

Set x=k/V in (0,1), D=(k/3)^(3/2)/sqrt(det K)>=1 and H=P/V>=1. Divide the right side of (2) by T=V-k:
    L/T >= D H^(5/2) f(x),
    f(x)=(2/5)*(3/5)^(3/2)/[x^(3/2)*(1-x)] >= 1.              (3)
Each factor is at least one, so each individually is at most L/T. No existence of a maximizer or compactness of lattices is used.

Suppose T>=(1-delta)L, 0<=delta<1, and write r_i for the eigenvalues of K/k, nonnegative with sum one. Then
    V/P >= (1-delta)^(2/5);
    x^3(1-x)^2 >= (108/3125)*(1-delta)^2;
    r_1*r_2*r_3 >= (1-delta)^2/27.
Here the second follows by squaring f(x)<=1/(1-delta), and the third from D^2=1/(27 r_1 r_2 r_3). Exact gap identities:
    108-3125*x^3*(1-x)^2
      =(5x-3)^2*(12+40x+100x^2-125x^3)
      >= 12*(5x-3)^2    for 0<=x<=1,
because the remaining term equals x(40-25x)+125x^2(1-x)>=0. Also for any one r=r_i with other two s,t,
    r*s*t <= r*(1-r)^2/4,
    1/27-r*(1-r)^2/4=(3r-1)^2*(4-3r)/108
                            >=(3r-1)^2/108.
Consequently
    |k/V-3/5| <= (3/5)*sqrt(2delta-delta^2),
    |r_i-1/3| <= (2/3)*sqrt(2delta-delta^2) for each i.         (4)
Both constants are conservative quantitative bounds. These polynomial steps, including the joint sum/product inequality for the eigenvalues, are Lean targets.

For shape alignment, p=5/2. For a,b>=0 and p>=2, the Bregman inequality
    a^p-b^p-p*b^(p-1)*(a-b) >= |a-b|^p
follows by integrating p[(b+t)^(p-1)-b^(p-1)] for a>=b and p[b^(p-1)-(b-t)^(p-1)] for a<=b. The integrands are >=p*t^(p-1) by superadditivity of the power p-1>=1 on nonnegative arguments. Since U and U_* have unit p moment and U_*^(p-1)=rho/P, integration gives
    <|U-U_*|^(5/2)> <= (5/2)*(1-V/P)
                   <= (5/2)*[1-(1-delta)^(2/5)].            (5)
This norm is computed in the normalized measure on the actual cell, so no common cell across a sequence is required.

For every maximizing sequence with T_n/L ->1 and normalized moments, (4) and (5) imply:
- L^(5/2)-distance to the self-consistent density update tends to zero;
- k/V ->3/5, equivalently k/T ->3/2;
- K/k tends to I/3 in operator norm.
For an actual optimizer, all deficits vanish exactly. In particular these conditions strengthen the earlier fixed-shape scale condition to all affine deformations and near-maximizers.

## 3. Exact determinant reformulation

For an arbitrary nonzero positive contraction Gamma with periodic finite kinetic energy and density in L^(5/3), the same trial optimization in potential shape and lattice yields (2) with T(U) replaced by a trial trace; no projector assumption is needed. If rho is unbounded, take normalized truncations of U_* and pass to the limit in <U rho> by Hölder. Positive definiteness of K follows as above.

For arbitrary Gamma, set I=<rho^(5/3)>. Then P=I^(3/5) and
    L >= (2/5^(5/2))*I^(3/2)/sqrt(det K).
Conversely, an upper bound L_0 on this expression for every Gamma implies the corresponding kinetic-energy bound by arithmetic-geometric mean:
    tr K >= 3(det K)^(1/3) >= 3*(2/(5^(5/2)*L_0))^(2/3) I.
The usual variational duality implies T(U)<=L_0 <U^(5/2)>. For L_0=1/(15 pi^2), the kinetic constant is K_cl=(3/5)*(6 pi^2)^(2/3). Thus an exact, equivalent target for the three-dimensional conjecture is
    3(det K)^(1/3) >= K_cl <rho^(5/3)>
for every such periodic positive contraction. This equivalence is a geometric reformulation, not a strengthening of the conjecture. One may also obtain it immediately by volume-preserving affine normalization of K in the established kinetic duality. It identifies exactly what is needed beyond the scalar virial and isotropy identities.

## 4. Limits

The known optimizer self-consistency equation and the standard affine variational method are prior art; see Frank, Gontier, Lewin, *Optimizers for the finite-rank Lieb–Thirring inequality*, arXiv:2109.05984, published 2025, and *The periodic Lieb–Thirring inequality*, arXiv:2010.02981. The explicit product of three improvement factors and quantitative gap estimates are supplied here; no priority claim. None of the necessary conditions forces the unknown optimum to equal the semiclassical constant. The existence of a nonconstant periodic profile that obeys the self-consistency equation and is globally optimal is not decided by this argument. The full determinant bound and PC-579/PC-2802 remain unresolved. The Lean scalar declarations do not constitute an end-to-end formalization of the Bloch and functional-analytic steps.
