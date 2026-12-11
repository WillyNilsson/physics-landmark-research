# PC-1038: an extensive-moment and imaginary-axis obstruction, with a local constrained realization

Research direction: Willy Nilsson. Mathematical derivation and code: ChatGPT (GPT-6.2), 2026-12-11. Scope: a fully specified information model and a family of classical constrained lattice ensembles. **This does not prove hardness of physical fixed-action SU(3) lattice QCD.** It extends the prior sign-oracle result by targeting other common information sources and giving a local statistical-mechanical realization. Novelty is unconfirmed.

## The theorem

For every integer r >= 1, set m=4r, T=0.05 GeV, V=400r GeV^-3, q=m/V=0.01 GeV^3, and z=mu/T. There exist two charge-conjugation-symmetric grand partition functions F_A,F_B with strictly positive rational canonical coefficients at every integer charge from -m to m. They have identical F_A(0)=F_B(0)=K, and the normalized functions Z_j=F_j/K have:

1. Identical Taylor coefficients through order 2r+1, including those of log Z_j at zero.
2. Positive values on the entire imaginary axis and uniform difference |Z_A(i theta)-Z_B(i theta)| <= 2^(-72r).
3. For real chemical potential mu=1.5 GeV, with p=(T/V)log Z and n=(1/V)d(log Z)/dz, p_A-p_B>0.0075 GeV^4 and n_A-n_B>0.0098 GeV^3.
4. Even an oracle providing all the common Taylor coefficients exactly and any adaptively chosen imaginary-axis values to absolute error >=2^(-72r-1) cannot distinguish the two models uniformly. With additional independent equilibrium charge samples at mu=0, at least 2^(72r+1)/3 samples are required for worst-case success probability 2/3 (even with the common adversarial imaginary-axis oracle). The pressure or density can therefore not be recovered uniformly to additive error 0.001 in its respective units in these models.
5. The unnormalized F_A,F_B arise from a finite-alphabet nearest-neighbor classical chain of 300r sites, with on-site charge in {-1,0,1}, dimensionless finite on-site energy magnitude <1, and exact local hard constraints. The bulk weights and constraints are identical, and the two ensembles differ only in which labels are allowed at one boundary. The hard constraints are essential to this boundary-only construction; this is not a family of uniformly finite-energy, unconstrained boundary perturbations.

## 1. Algebraic construction

Let P(X) = sum_{d=0}^{2r} binom(5r,d)(X-1)^d = sum_{k=0}^{2r} c_k X^k. By the binomial theorem,

    X^(5r) - P(X) = (X-1)^(2r+1) Q(X),
    Q(X) = sum_{j=0}^{3r-1} binom(5r,2r+1+j)(X-1)^j.

The coefficients are

    c_k = (-1)^k a_k,
    a_k = binom(5r,k) binom(5r-k-1,2r-k) > 0.

Indeed binom(5r,d)binom(d,k)=binom(5r,k)binom(5r-k,d-k), and the alternating partial binomial sum equals (-1)^L binom(N-1,L) for L<N, by Pascal telescoping. In particular sum c_k=P(1)=1. Expansion and the triangle inequality give

    sum a_k <= sum_{d=0}^{2r} binom(5r,d) 2^d <= 2^(7r).

Define C_e(z)=sum_{k even} a_k cosh((k-r)z) and C_o analogously for odd k. The even entire function

    G(z) = cosh(4r z) - C_e(z) + C_o(z)

is the average at z and -z of exp(-rz)[exp(5rz)-P(exp z)]. The latter vanishes through degree 2r, and evenness removes the possible degree 2r+1 term. Thus G(z)=O(z^(2r+2)). No asymptotic approximation is made to any of these coefficients.

Choose delta=2^(-80r), epsilon=2^(-240r), B(z)=epsilon sum_{j=0}^{4r} cosh(jz), and put

    F_A(z)=1+B(z)+delta[C_o(z)+cosh(4r z)],
    F_B(z)=1+B(z)+delta C_e(z).

The common background ensures strictly positive coefficients even at sectors not otherwise occupied. F_A-F_B=delta G; hence the common normalization K>=1 and exact Taylor matching follow. Since Z_j(0)=1, analytic logarithms near zero agree through the same order (use log(1+w)=w+O(w^2) on the quotient).

## 2. Uniform indistinguishability

On the imaginary axis |cosh(i t)|<=1, so |F_A-F_B| <= delta(1+2^(7r)) <= 2^(-72r). Dividing by K cannot enlarge it. Each F_j(i theta) is real and at least 1-delta(1+2^(7r))-epsilon(4r+1)>0. Thus there is no zero or sign ambiguity along this axis. The midpoint (Z_A+Z_B)/2 is an admissible answer to every requested imaginary-axis query under either hypothesis whenever the allowed absolute error is 2^(-72r-1) or larger. This is true even for arbitrarily many adaptive queries and exact knowledge of the first 2r+1 Taylor derivatives. Exact all-axis values or sufficient precision are NOT covered by this argument.

The normalized canonical coefficients are probability masses for the integer charge at zero chemical potential. Their l1 difference is at most delta(1+sum a_k)/K <=2^(-72r): each cosh has nonnegative coefficients summing to one. Hence total variation <=2^(-72r-1). The total variation between N independent charge draws is at most N times this distance, by coupling (or telescoping product probability measures). Any test with success >=2/3 under each model requires total variation >=1/3. Therefore N>=2^(72r+1)/3. A randomized adaptive procedure that uses the common midpoint responses and at most N independent samples is a randomized function of these N samples (pad unused draws); it obeys the same bound. This is a sample bound, not a bit-complexity lower bound for deterministic exponentially precise computation.

## 3. Real-density separation

At z=30, use 0.69<ln 2<0.70 and 4r+1<=5^r<exp(2r). The lower-charge parts obey

    delta C_e(30), delta C_o(30) <= exp((30-73 ln 2)r) < exp(-20r).
    B(30) <= (4r+1) exp((120-240 ln 2)r) < exp(-43r).
    H := delta cosh(120r) >= exp((120-80 ln 2)r)/2 > exp(64r)/2.

Thus F_B<1+2 exp(-20r)<2, F_A>exp(64r)/2. Since T/V=1/(8000r), p_A-p_B>(64r-2 ln 2)/(8000r)>0.0075 GeV^4. All terms have nonnegative derivative at z>0. The contribution H satisfies H'/(4r H)=tanh(120r). Every nonconstant contribution to F_B has derivative <=4r times the term, so

    n_A/q >= tanh(120r) H/[H+1+2 exp(-20r)] > 0.99,
    n_B/q <= 2 exp(-20r) < 0.01.

The stated strict density separation follows. A midpoint threshold converts any estimator with the specified additive errors into a hypothesis test. The limits are p_A -> (120-80 ln2)/8000 GeV^4, p_B -> 0, n_A -> 0.01 GeV^3, n_B -> 0. The pressure here is zero-mu-subtracted, as opposed to a QCD vacuum subtraction; a common additive normalization leaves the difference unchanged.

## 4. A local constrained lattice realization

This addresses the lack of a local realization in the previous arbitrary sign-map construction, but does not embed the family in QCD. Use a one-dimensional chain of length L=300r. A site has a branch label and one bit b in {0,1}. There are nine labels: neutral, low-even +/- , low-odd +/- , high +/- , background +/- . Nearest-neighbor hard constraints enforce constant label along the chain. For low and background branches, hard constraints enforce nonincreasing bits, with sentinel bits b_0=1,b_(L+1)=0. Thus a configuration is specified by its unique wall position t (b_i=1 exactly for i<=t). Extra local constraints restrict which edges may host a wall. The two boundary conditions differ only in the labels allowed on the first site: A admits neutral, low-odd +/-, high +/-, background +/-; B admits neutral, low-even +/-, background +/-. All other rules are shared.

Low branches: a_k>0 as above. Write R_k=a_(k+1)/a_k for 0<=k<2r. Allocate successive blocks of length l_k=max(1,ceil(2|ln R_k|)). A wall is permitted only at t_k=sum_{j<k} l_j, including t_0=0 and t_(2r), with k's parity fixed by its label. Each site has base factor (delta a_0/2)^(1/L); sites in block k acquire an extra factor R_k^(1/l_k) if their bit is 1. The rest of the chain has no extra factor. A wall at t_k therefore gives weight delta a_k/2, since the ratios telescope. Mark the first site of each of the 2r blocks as charge-bearing: it contributes b-1 for the first r blocks, and b for the last r, multiplied by the sign in the branch label. Every other site is neutral. Its total charge is +/- (k-r). Thus the low branch contributes exactly delta C_e or delta C_o.

There is enough room with bounded finite on-site energies: a_k = binom(5r,2r)binom(2r,k)*3r/(5r-k). Since binom(2r,k) is unimodal and binom(2r,r)<=2^(2r),

    sum_{k=0}^{2r-1}|ln R_k| <= 2 ln binom(2r,r)+ln(5/3) <= 4r ln2+1.

Consequently sum l_k <= 2r+2(4r ln2+1)<10r for all r>=1. The common base factor contributes log magnitude at most (80r+1)ln2/L <0.19; here a_0>=1 and delta a_0/2<1. The extra factor contributes at most 1/2 to log magnitude per site. The dimensionless finite on-site energy magnitude is <1.

High branches: force all bits zero, give each site factor (delta/2)^(1/L), and assign the sign's unit charge to the first 4r sites. These two configurations contribute delta cosh(4rz). Background branches: allow walls at positions 0,...,4r and no others, give each site factor (epsilon/2)^(1/L), and assign charge +/- b at the first 4r sites. The contributions sum to B(z). These weights have log magnitudes at most (240r+1)ln2/L <0.57. The neutral branch forces all bits zero, all weights one and all charges zero, contributing 1. The construction uses at most 18 local states and only on-site energies and nearest-neighbor exact constraints. With charge fugacity, the local factor is multiplied by exp(z times site charge). The total partition function is exactly F_A or F_B, with extensive volume V=400r.

The hard constraints allow a boundary label to select a global sector. If two ordinary finite-energy Hamiltonians on the SAME configuration space differed only by a boundary perturbation of uniform norm C, then exp(-C/T) Z_B <= Z_A <= exp(C/T) Z_B. Their pressure difference would be <= C/V and could not remain macroscopic. Thus this construction's exact hard constraints are not innocuous; the theorem makes them explicit rather than claiming a conventional unconstrained, uniformly bounded local Hamiltonian. This is a local constrained countermodel to a uniform inference assertion, not a reduction from the fixed QCD action or evidence that QCD has these two sectors.

## 5. Interpretation and related literature

PC-1038 explicitly allows deriving an obstruction in a specified computational model, but requires cold physical lattice QCD and controlled limits. These examples show positivity of the canonical weights, extensive exact cumulants and global low-density information do not alone suffice for stable real-density inference; a local constrained realization makes the issue less abstract. The specific QCD determinant, gauge-field integration, continuum limit, positivity restrictions beyond those imposed here, extra observables, and exact-computation algorithms are not captured. Do not claim full resolution of PC-1038.

Sources opened/consulted:
- Official statement: https://openrsi.foundation/openrsi-physics/#commons/p/PC-1038 (catalog https://github.com/OpenRSI-Foundation/openrsi-physics/blob/main/data/commons_founding.json).
- Di Renzo, Aliberti, Dimopoulos (2025), *Confronting analytic continuation from imaginary to real chemical potential in Lattice QCD*, https://www.sciencedirect.com/science/article/pii/S3050480525000263.
- *Lattice QCD Equation of State for Nonvanishing Chemical Potential by Resumming Taylor Expansions*, https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.128.022001.
- *Apparent convergence of Padé approximants for the crossover line in finite density QCD*, https://journals.aps.org/prd/abstract/10.1103/PhysRevD.103.034511 (already recognizes ill-posedness; no novelty claim for the general phenomenon).
- *Sign problem in finite density lattice QCD*, https://academic.oup.com/ptep/article/2017/3/031D01/3096763.

The companion exact arithmetic script checks coefficient formulas, moments, charge distributions, and a compressed local-chain enumeration. The real-axis diagnostics use high precision, and the uniform inequalities above are analytic. Lean verification concerns an algebraic identity, not all of this paper.
