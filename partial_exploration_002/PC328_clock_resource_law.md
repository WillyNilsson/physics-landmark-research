# PC-328: a sharp asymptotic two-clock synchronization resource law

Research direction: Willy Nilsson. Mathematical derivation and code: ChatGPT (GPT-6.2), 2026-12-11. Scope: a fully specified finite periodic constrained quantum model, including arbitrary mixed inputs and reference entanglement. This is not a quantization of spatially compact general relativity. Novelty is unconfirmed; Page-Wootters conditioning, numerical-radius bounds for truncated shifts, and dephasing are established ingredients.

## The theorem

Let the subsystem have energy levels 0,1,...,W, W>=1, in common frequency units. Let N>=1 be a clock-profile length. In the two-clock history encoding below the clocks have levels 0,...,M with M=N+W-1. Let e(N,W) be the infimum, over all normalized complex profiles f of length N and all fixed clock-origin offsets, of the worst-case trace distance between the two reduced-clock predictions, including arbitrary reference systems. Then

    (1-cos(pi/(ceil(N/W)+1)))/2 <= e(N,W)
       <= min(1, W^2 (1-cos(pi/(N+1)))/2).

Consequently e(N,W) is of order min(1,(W/N)^2), and, along every sequence with W/N -> 0,

    e(N,W) ~ pi^2 W^2/(4 N^2).

For W=1 the exact optimum is (1-cos(pi/(N+1)))/2. This is a minimax law for this encoding, not a universal bound on all conceivable clocks. N is the number of usable profile coefficients, and the individual clock dimensions are N+W. The same profile must work for every input; the clock-origin offset cannot depend on the input. The upper bound works even for entanglement with an arbitrary reference.

## 1. History encoding and exact channel

Let f_j, j=W,...,M, be normalized in l2. Define an isometry E_f from S to A,B,S by

    E_f |a> = sum_{j=W}^M f_j |j-a>_A |M-j>_B |a>_S,
             0<=a<=W.

All labels are valid and each term has total energy M. Orthogonality in S and normalization of f establish the isometry. It extends trivially over any reference R with zero Hamiltonian. For arbitrary density operator rho on S,R, the physical state E_f rho E_f^dagger is supported in the kernel of H_A+H_B+H_S-MI. Use the covariant phase POVMs |t><t| dt/(2pi) where |t>=sum_{e=0}^M exp(-iet)|e>. As in the previous round, all clock marginal time distributions are uniform. Conditioning on A yields a B factor independent of a, and the S,R state is exactly U(t)rho U(t)^dagger with U(t)=exp(-i H_S t) tensor I_R.

Conditioning on B and tracing out A instead gives U(t) D_f(rho) U(t)^dagger, where the completely positive trace preserving dephasing channel is

    D_f(rho)_(a,b) = rho_(a,b) r_(b-a),
    r_h = sum_j f_j conj(f_(j+h)),

with f extended by zero to all integer j and r_(-h)=conj(r_h). Entries rho_(a,b) can be reference operators. The overlap follows by setting j-a=k-b in the A trace. Equivalently D_f is a mixture of time rotations with the probability density |sum_j f_j exp(ij theta)|^2/(2pi), since its Fourier coefficient at h is r_h. Thus both descriptions have exact Schrödinger time evolution but may differ by dephasing. An origin offset alpha on B replaces D_f by U(alpha) D_f. The worst-case trace distance is independent of the comparison time by unitary invariance. The quantity in the theorem is the infimum over f and alpha of that worst-case error.

## 2. Lower bound: a truncated-shift numerical-radius problem

Use the input (|0>+|W>)/sqrt(2). The trace distance between the A and shifted B predictions is |1-exp(i W alpha)r_W|/2 >= (1-|r_W|)/2, regardless of origin convention (the sign of alpha is irrelevant). Split the N profile sites into residue classes modulo W. The h=W truncated shift is a direct sum of nilpotent one-step shifts on chains of lengths at most L=ceil(N/W). On a chain of length l, for any phase phi the Hermitian real part of exp(i phi) times the shift is unitarily equivalent by a diagonal phase change to the path matrix with off-diagonal entries 1/2. Its eigenvectors have components sin(j k pi/(l+1)) and eigenvalues cos(k pi/(l+1)), k=1,...,l; these follow from the sine addition formula and zero endpoints. Hence the largest possible absolute expectation of the shift is cos(pi/(l+1)), and the direct sum has numerical radius cos(pi/(L+1)). This proves the lower bound for all complex profiles, including N<=W where L=1 and r_W=0.

## 3. Exact worst-case formula for real profiles

For real f the coefficients r_h are real and at most one. Take zero origin offset. Define the symmetric matrix D_ab=1-r_(b-a), a,b in {0,...,W}; D has nonnegative entries (not necessarily positive semidefinite). For any pure input, including a reference, write |psi>=sum_a sqrt(p_a)|a>|eta_a>, with normalized reference vectors on nonzero p_a. These system-reference vectors are orthonormal since the system labels differ. In their span the difference of the pure input and its dephased state is the Hermitian matrix B=diag(sqrt(p)) D diag(sqrt(p)). The difference has trace zero and at most one strictly positive eigenvalue: on the orthogonal complement of the original pure state it is negative semidefinite, since the dephased state is positive. Thus half its trace norm is its largest eigenvalue (zero if B=0). Mixed inputs cannot increase the maximum by convexity.

The worst-case error for a real profile is exactly

    E_f = max_{p in probability simplex} p^T D p
        = 1 - min_{p in probability simplex} sum_{a,b} p_a p_b r_(b-a).

Proof: for a fixed p, the largest eigenvalue of B is the maximum of v^T B v over real unit v. Since B has nonnegative entries, absolute values of v cannot decrease this Rayleigh quotient, so use v>=0. Set y_a=sqrt(p_a)v_a. Cauchy-Schwarz gives sum y_a<=1. If this sum is nonzero, normalizing y to a probability vector shows y^T D y<=max_q q^T D q, using nonnegativity. The zero case is immediate. Conversely take v=sqrt(p) to obtain the value p^T D p. This proves equality and includes arbitrary references without a dimension factor. The correlation matrix (r_(b-a)) is a Gram matrix of shifted profiles, so the minimization in the second expression is convex. This yields a practical finite optimization for the worst-case error of any real profile.

## 4. Upper bound with a sine window

For a real zero-extended f, normalization implies

    1-r_h = (1/2) sum_{j in Z} (f_(j+h)-f_j)^2.

The difference telescopes into h one-step differences. Cauchy-Schwarz gives (f_(j+h)-f_j)^2 <= h sum_{k=0}^{h-1}(f_(j+k+1)-f_(j+k))^2. Sum over j; the sums are finite and shift-invariant. Thus 1-r_h <= h^2 (1-r_1). The finite telescoping inequality is independently Lean-compiled (see evidence).

Choose f_j=sqrt(2/(N+1)) sin(pi*(j-W+1)/(N+1)), j=W,...,M. The path matrix calculation gives r_1=cos(pi/(N+1)). The exact worst-case formula then yields

    E_f <= (1-r_1) max_p sum_{a,b} p_a p_b (a-b)^2
        = 2(1-r_1) max_p Var_p(a)
        <= W^2 (1-r_1)/2,

since Var(a)<=W^2/4 on [0,W] (from E[a^2]<=W E[a]). The universal trivial bound is 1. In particular for W=1 this upper equals the lower for every N, proving the exact optimum. For W<=N, the elementary inequality (1-cos x)/2 >= x^2/pi^2 for x in [0,pi] implies the lower bound >= 1/(ceil(N/W)+1)^2 >= (W/(3N))^2; for W>=N the lower is 1/2. The upper is <= min(1,pi^2 W^2/(4(N+1)^2)). As W/N->0, L~N/W and the upper and lower have the same leading coefficient pi^2/4. These claims are analytic, not fitted numerical scaling.

## 5. More general joint-clock consistency criterion

Consider any finite density operator commuting with H_A+H_B+H_S, with periodic phase clocks as above and integer subsystem energy gaps. Define sigma(t,s) as the unnormalized S operator after both clock effects |t><t|, |s><s|, with time measure dt/(2pi). Simultaneous covariance implies sigma(t+u,s+u)=U(u)sigma(t,s)U(u)^dagger. Hence with K(d)=sigma(0,d), the single-clock marginals are

    rho_A(t)=U(t) [integral K(d) dd/(2pi)] U(t)^dagger,
    rho_B(t+alpha)=U(t)[integral U(alpha-d)K(d)U(alpha-d)^dagger dd/(2pi)]U(t)^dagger.

Here p(d)=Tr K(d) integrates to one, since the single-clock distributions are uniform; the formula includes correlations of the relative phase with S. For a state and a time displacement u modulo 2pi, the trace distance to its time rotation is at most sin(min(pi/2,W*dist(u,0)/2)) if the energy spectral diameter is W. For a pure state this follows because the overlap is a convex combination of phases lying in an arc of angle W*dist(u,0) when that angle is <=pi. For mixed states use convexity; above pi use the trivial bound 1. Applying triangle inequality inside the integral gives

    D(rho_A(t),rho_B(t+alpha))
       <= integral p(d) sin(min(pi/2,W*dist(d,alpha)/2)) dd/(2pi).

Thus actual relative-time synchronization (concentration of p on a scale much smaller than 1/W) is a sufficient operational condition for equivalent reduced predictions, even when K(d)/p(d) depends on d. Nominal bandwidth by itself is insufficient, as shown in the previous round. This bound does not require the special encoding, but it does require the specified periodic finite clock and additive constraint model. It does not construct the physical inner product or Dirac-observable algebra of canonical general relativity.

## 6. Status and sources

PC-328: https://openrsi.foundation/openrsi-physics/#commons/p/PC-328 . Its full goal includes canonical GR, the physical probability rule and conditions for equivalence of different clocks. This is a finite-model completion of a precise clock-resource question, not the full gravitational problem. Properly transformed relational observables are not claimed to disagree. Background on clock-neutral relational dynamics: https://www.frontiersin.org/journals/physics/articles/10.3389/fphy.2021.587083/full (Höhn, Smith, Lock, 2021; consulted in round 001). Isham's canonical quantum gravity review: https://arxiv.org/abs/gr-qc/9210011 (consulted in round 001). The path-matrix calculation and variance argument are supplied in full above. No novelty priority or official checker verdict is claimed.
