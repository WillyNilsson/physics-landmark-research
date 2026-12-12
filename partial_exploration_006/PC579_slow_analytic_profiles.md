# Slow full-support periodic potentials: a sharp asymptotic inequality via Jacobi dynamics

Research direction: Willy Nilsson. Mathematical derivation and computational diagnostics: ChatGPT (GPT-6.2), 12 December 2026.

**Status.** Written proof using standard semiclassical trace and aperiodic local Weyl theorems as external inputs. Not an end-to-end Lean proof. No priority claim, external referee report, or full PC-579/PC-2802 resolution. The result is a profile-dependent large-period theorem, not a uniform wavelength threshold.

## 1. Statement

Let Q be a fundamental cell of a full-rank lattice in R^3, and let U be a strictly positive real-analytic function on the resulting flat torus. Put U_l(x)=U(x/l), and let T(U_l) be the trace per unit volume of the negative part of -Delta-U_l on R^3. Write <.> for cell averaging in the original coordinates. Then, as l tends to infinity,

    T(U_l) = <U^(5/2)>/(15*pi^2)
             - <|grad U|^2/sqrt(U)>/(96*pi^2*l^2) + o(l^(-2)).       (1)

In particular, for every fixed nonconstant such profile, there is l0(U)<infinity such that for every l>=l0(U), the conjectured sharp inequality holds strictly. A constant profile gives equality at every l. No separability or small-amplitude assumption. More generally the same expansion applies to any strictly positive smooth profile for which the set of periodic points of the classical Hamiltonian |p|^2-U(x) on its zero energy surface has Liouville measure zero. The analyticity and topology argument below verifies that hypothesis for all strictly positive analytic profiles on the torus.

## 2. Aperiodicity of the Fermi energy surface

We supply this step in detail; arguing merely that each *fixed* return time has an analytic fixed-point set of measure zero is not sufficient because the union of possible return times is uncountable.

Lemma. On a connected compact real-analytic Riemannian torus of dimension >=2, periodic unit-speed geodesic points have Liouville measure zero.

Proof. Let Y be the unit cosphere bundle. It is connected, compact, and real analytic. The unit-speed geodesic flow Phi_t is the Reeb flow of the canonical contact form alpha on Y: alpha(R)=1 and Phi_t^*alpha=alpha. Consider the analytic return relation Phi_t(z)=z with t>0. At any return (z0,t0), in a coordinate chart some component of the return equation has nonzero t derivative, since R(z0) is nonzero. The analytic implicit function theorem solves that component locally as t=tau(z). The remaining components of the return relation are finitely many analytic equations in z on a connected small chart. Second countability provides countably many such charts covering the return relation (all positive times). If the projection of the return relation has positive Liouville measure, then one of these charts projects to a set of positive measure. A nontrivial real-analytic scalar function on a connected chart has a zero set of measure zero. Hence all remaining components vanish identically on this chart, and Phi_tau(z)(z)=z throughout an open set.

The variable-time pullback of alpha under z -> Phi_tau(z)(z) equals alpha+d tau: differentiate the map, use invariance under fixed-time flow and alpha(R)=1. Since the map is the identity, d tau=0, so tau=T>0 is constant on a smaller connected open set. By analytic continuation on connected Y, Phi_T=id on all Y. (The identity theorem for analytic maps can be applied in overlapping charts.)

Lift to the universal cover R^d with the lifted periodic metric. For each initial unit covector the lifted trajectory at time T has base displacement in the deck lattice. This displacement depends continuously on the initial covector, is independent of the choice of lift, and therefore is a constant lattice vector on connected Y. Reversing the initial velocity reverses the displacement: the geodesic run backwards from its start ends at the translate by the negative displacement. The vector must thus be zero, since the lattice is torsion-free. Every lifted unit-speed geodesic returns to its initial point at T. But the lifted metric is complete and its cover is noncompact. By Hopf-Rinow, choose points diverging from a fixed point and length-minimizing geodesic segments to them. A converging subsequence of their initial unit directions gives a geodesic ray minimizing every finite segment. It cannot return to its initial point at T. Contradiction. QED.

On the zero surface H=|p|^2-U=0 of the classical mechanical Hamiltonian, define K=|p|^2/(2U). This surface is K=1/2, the unit cosphere bundle of the Jacobi metric U dx^2. On this surface dK=dH/(2U), so the Hamilton vector fields satisfy X_H=2U X_K. The positive smooth reparametrization preserves the set of periodic points, and the two smooth volume measures on the regular compact energy surface have the same null sets. Apply the lemma to conclude aperiodicity of H on H=0. The regularity of the energy surface follows from U>0 (p!=0). This argument applies on every flat torus, not merely a cubic one.

## 3. Spectral inputs and the non-smooth Riesz test

We describe the short-time smoothing argument explicitly to distinguish it from a formal gradient expansion. Let h=1/l, and let H_h(theta)=(hD+h theta)^2-U on the compact torus, with theta in a bounded reciprocal fundamental cell. Bloch averaging, followed by coordinate dilation, identifies T(U_l) with the average over theta of h^3/|Q| times Tr(H_h(theta))_-. Let mu_h,theta denote the normalized positive spectral measure h^3/|Q| times the eigenvalue counting measure. All eigenvalues are >= -max U. On any fixed compact energy range the mass of mu is uniformly bounded, by comparison to the free shifted Laplacian minus max U.

We use three standard microlocal facts for a smooth elliptic scalar semiclassical differential operator on a compact boundaryless manifold, with principal symbol regular on an energy interval I and energy cutoffs supported there:

(A) Smooth functional calculus has a full normalized trace expansion, given by Weyl symbol calculus; all remainders for a fixed smooth compact test function are uniform in bounded smooth lower-order parameters.

(B) If rho is Schwartz and its Fourier transform is smooth and supported in a sufficiently short fixed time interval around zero, the energy-cutoff spectral density convolved with rho_h(s)=h^-1 rho(s/h) has a full smooth expansion on compact subintervals of I. This is the short-time FIO trace formula: stationary points have t=0 and H=E, and stationary phase in the two normal directions gives a full expansion. No nonzero short periods occur on the compact regular energy slab. The coefficients and remainders are uniform for theta in the fixed compact reciprocal cell. If the Fourier transform is identically 1 near 0 (normalization int rho=1), then rho has zero moments of every positive order; the coefficients of the convolved density agree, as distributions, with those in (A). To see identification, integrate against any fixed smooth test; convolution of that test with rho_h differs from the original by O(h^k) for every k by Taylor's theorem and vanishing moments. Uniform bounded mass after the energy cutoff gives uniqueness of coefficients.

(C) At a regular aperiodic energy E=0, the local Weyl law on the energy scale h says for every c>0,

    h^-1 mu_h,theta([-ch,ch]) -> 2c D0(0),
    D0(E)=(2*pi)^(-3) < int delta(E-|p|^2+U(x)) dp >.               (2)

A local upper bound mu_h,theta([E-h,E+h])<=C h holds uniformly for E in a fixed compact regular interval and theta in its cell. These are standard local semiclassical Weyl estimates, not an assumption of quantum integrability. For the aperiodic conclusion, the short-time trace contribution is the phase-space density. For any fixed bounded time support away from zero, the nonreturning part of the energy surface can be partitioned microlocally so that the trace is O(h^infinity) by propagation; the periodic points have measure zero, and their neighborhoods can have arbitrarily small measure. The contribution of these neighborhoods is bounded by the local short-time positive spectral estimate. This proves weak convergence against tests with compact Fourier support after division by h, and then (2) by approximation. Uniform upper bounds follow by a nonnegative Schwartz majorant with short Fourier support, from (B) at leading order. For fixed theta, the principal symbol and recurrence sets are unchanged by theta; dominated convergence using the uniform upper bound suffices when averaging over theta. No uniform nonperiodicity rate in theta is required.

References for these established inputs: Dimassi and Sjostrand, *Spectral Asymptotics in the Semi-Classical Limit* (1999), Ch. 8-10; Brummelhuis and Uribe, *A semi-classical trace formula for Schrödinger operators*, Commun. Math. Phys. 136 (1991), Theorem 2.2 (centered h-scale windows); Paul and Uribe, *The Semi-Classical Trace Formula and Propagation of Wave Packets*, JFA 132 (1995), DOI 10.1006/jfan.1995.1105; Savale, *Quantitative version of Weyl's law*, Ann. Glob. Anal. Geom. 64, 14 (2023), DOI 10.1007/s10455-023-09922-z, especially equations (3.6)-(3.12) for the short-time and nonreturn microlocal estimates. These inputs are standard prior art and are not claimed as new proofs. A detailed independent review of their application here remains desirable.

We now pass from smooth tests to the first Riesz mean at the Fermi energy, retaining its second coefficient. Replace f(s)=(-s)_+ by a compactly supported function equal to it on the spectrum below 0, using a smooth cutoff below -max U-1. Split into a smooth part and a compactly supported kink part f1 supported in a small regular interval about 0, with f1=f near 0. Take real even rho with Fourier transform identically 1 near zero and supported in the short-time interval of (B), and an energy cutoff equal to 1 on a neighborhood of supp f1. Convolve the cutoff spectral measure and use (B), obtaining

    integral (f1*rho_h) dmu = integral f1 (D0+h D1+h^2 D2) dE + O(h^3).

Cutoff errors in this equation are O(h^k) for every k because the support margins are positive and rho is Schwartz. Away from the kink, Taylor with zero moments gives O(h^k) for the smoothing error. Near the kink the difference is exactly h kappa(E/h) up to such errors, where

    kappa(r)=integral rho(u) (u-r)_+ du - (-r)_+.

The function kappa is even, rapidly decreasing (using int rho=1 and int u rho=0 on the two tails), continuous, and satisfies kappa''=rho-delta_0 as a distribution. Two integrations by parts give 2 int kappa = int r^2 rho(r) dr=0. This zero integral is why a general positive mollifier with nonzero second moment cannot simply be substituted.

By (2), and because kappa is even, h^-1 integral kappa(E/h) dmu -> D0(0) int kappa=0. Here centered intervals determine the even weak limit; tails are controlled by the uniform O(h) mass in h-wide windows and rapid decay of kappa, using the energy cutoff. Consequently integral(f1*rho_h-f1)dmu=o(h^2), not just O(h^2). The same holds after Bloch averaging by the uniform window bound. Together with (A) for the smooth part, the first Riesz mean therefore has its second coefficient given by distributional evaluation of the usual smooth trace coefficients. This supplies the step that a formal gradient expansion alone would miss.

## 4. Evaluation of the coefficient

For clarity put V=-U and a=|p|^2+V. For a smooth compact test g the integrated Weyl trace expansion is

    mu_h,theta(g) = (2*pi)^(-3) < int [g(a) - h^2/12 (Delta V) g''(a)] dp > + O(h^3).   (3)

Here the odd coefficient vanishes, and the momentum shift h theta leaves the integrated coefficients unchanged. Derivation of the second coefficient: write r=(z-a)^-1. The Weyl product parametrix for (z-H)^-1 has r0=r, r1=0 and

    r2= -(Delta V)/2 r^3 - (p^T Hess(V) p + |grad V|^2/2) r^4.

The formula follows by matching the second-order Weyl product of z-a with the resolvent symbol. Functional calculus converts r^3 to g''/2 and r^4 to g'''/6. Integration by parts in p gives int p_i p_j g'''(a) dp = -delta_ij/2 int g''(a) dp; integration in x gives int |grad V|^2 g'''(a) dx = -int (Delta V) g''(a) dx. The three resulting coefficients sum to -1/4+1/12+1/12=-1/12. The smooth functional calculus justifies the remainder in (3); the preceding smoothing argument justifies using its coefficients for the kink test. (See also Guillemin and Wang, *Semiclassical spectral invariants for Schrödinger operators*, J. Differential Geom. 91 (2012), 103-128, for the established smooth coefficient.)

For f(s)=(-s)_+, f''=delta_0. Since U>0, the p integral of delta(|p|^2-U) is 2*pi*sqrt(U); this is smooth in x. The leading coefficient of (3) is <U^(5/2)>/(15*pi^2). The second is

    (1/(48*pi^2)) <sqrt(U) Delta U>
      = -(1/(96*pi^2)) <|grad U|^2/sqrt(U)>,

where periodic integration by parts gives the equality. This proves (1). For a nonconstant profile the integral of the nonnegative gradient integrand is strictly positive, establishing the strict inequality for all sufficiently large l. There is no explicit or profile-uniform l0 in this proof.

## 5. Example and scope

An explicit positive analytic, nonseparable profile is

    U=1+(1/5)cos x+(3/20)cos y+(1/10)cos z+(1/5)cos(x+y+z).

It lies between 7/20 and 33/20, and contains four distinct Fourier directions that cannot be contained in three mutually orthogonal one-dimensional lines. The mean squared gradient is 77/800, by Fourier orthogonality. Its asymptotic deficit coefficient is strictly larger than (77/800)/(96*10*(13/10)) since pi^2<10 and sqrt(33/20)<13/10. The associated potential U(x/l) has full support and a fixed nonzero modulation in all four Fourier directions, as l grows. No numerical threshold l0 is claimed. The exact coefficient calculation and a separable numerical diagnostic are reproduced in the accompanying files.

The full problem is not solved: the proof does not give the sign at intermediate scales or control l0 uniformly over profiles. A sequence of different profiles can change shape with l. Potentials touching zero have critical points at p=0 on the Fermi surface and are not covered by this argument without more work. The leading/second semiclassical terms and the Weyl machinery are established literature; novelty of this particular combination and the implication for the periodic sharp inequality is unconfirmed.
