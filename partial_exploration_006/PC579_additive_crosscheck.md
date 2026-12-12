# Independent slow-profile argument for additive potentials

Research direction: Willy Nilsson; derivation: ChatGPT (GPT-6.2), 12 December 2026. This is a second route to the same gradient coefficient for smooth positive additive profiles. It uses standard one-dimensional Sturm oscillation and smooth semiclassical functional calculus, but not the aperiodicity theorem or an unsmoothed local Weyl law on the energy scale h. No priority claim or independent referee review.

Let V(x)=V1(x1)+V2(x2)+V3(x3) be a smooth real periodic additive potential on an orthogonal product torus, with sum_i max Vi<0. Write U=-V>0 and let H_h=-h^2 Delta+V. Then the expansion for h^3 Tr_vol(H_h)_- is exactly equation (1) of PC579_slow_analytic_profiles.md, also for merely smooth Vi. The positivity condition is essential to the following proof.

## Above-barrier one-dimensional integrated density of states

Fix one of the Vi and a compact interval J strictly above max Vi. Put p(x,E)=sqrt(E-Vi(x)), bounded uniformly away from zero there, and

    P(x,E,h)=p+h^2 c,
    c=-p''/(4p^2)+3(p')^2/(8p^3).

Primes here denote x derivatives. For small h, P>0. The trial complex function y=P^(-1/2) exp(i int_0^x P/h) is an exact solution of the energy-E equation with modified potential

    V_eff(x,E,h)=E-P^2-h^2[P''/(2P)-3(P')^2/(4P^2)].

Its difference from Vi is O(h^4) uniformly in x and E in J, by the explicit choice of c. Its imaginary part is real, with zeros at successive multiples of pi of the phase. The phase increases monotonically; its mean speed is <P>/h. By the Sturm oscillation theorem on increasing intervals, the integrated density of states per unit length at E for V_eff is <P>/(pi h). This counts zeros of one solution, with O(1) boundary discrepancy, then takes the length to infinity. Equivalently it is the one-dimensional periodic rotation number divided by pi. For each fixed E the modified potential is periodic; its dependence on E is harmless for this comparison.

For the original potential, compare at E±C h^4, taking a slightly larger above-barrier interval and C exceeding the uniform potential error bound. By quadratic-form monotonicity of the integrated counting function,

    N_eff(E-C h^4; V_eff(E-C h^4)) <= N_Vi(E)
       <= N_eff(E+C h^4; V_eff(E+C h^4)).

For example V_eff(E-C h^4)>=Vi-C h^4, so its Hamiltonian is no smaller than H_Vi-C h^4 and the lower comparison follows. The upper comparison is analogous. The mean phase is a smooth function of E on J with uniformly bounded derivative for the scaled IDS. Therefore

    h N_Vi(E)=<sqrt(E-Vi)>/pi
                -h^2/(32*pi) <(Vi')^2/(E-Vi)^(5/2)> + O(h^4),

uniformly on J. The second coefficient follows from periodic integration by parts: <c>=-<(p')^2/p^3>/8. No assumption about the absence of small Bloch gaps is needed. In particular integration by parts against uniformly Lipschitz compact tests supported strictly above the barrier allows replacement of the scaled measure h dN_Vi by the derivative of these two smooth coefficients, with O(h^4) error controlled by the L1 norm of the test derivative. Smooth tests on any compact energy range, including turning points, also have the usual one-dimensional smooth trace expansion, with O(h^3) normalized error controlled by finitely many test seminorms. The above-barrier coefficients agree with those smooth trace coefficients on J by uniqueness of the expansion.

## Smoothing the tensor-product Riesz test with one above-barrier coordinate

The three-dimensional normalized Bloch spectral measure is the pushforward under addition of the product of the three scaled one-dimensional Bloch measures. Thus the negative trace is the integral of f(E1+E2+E3)=(-E1-E2-E3)_+ against that product. Each spectrum is bounded below by min Vi; only a bounded energy box is relevant to this integral. Insert a fixed smooth compact cutoff in that box, equal to one on the part of the spectral support where the test is nonzero. All scaled one-dimensional measures have uniformly bounded mass on fixed compact intervals by comparison with the free Hamiltonian.

Let c0=-sum_i max Vi>0. In a neighborhood |sum_i Ei|<c0/4 of the kink, at least one Ei exceeds max Vi+c0/4: otherwise sum_i Ei<=sum_i max Vi+3c0/4=-c0/4. Use a smooth finite partition of unity to split the test into a piece supported away from the kink and three pieces near the kink, each supported strictly above the barrier in its designated coordinate. The strict inequalities and compactness allow a positive barrier margin on each piece.

The away-from-kink piece is smooth in all energies, so apply the one-dimensional smooth trace expansions successively. On a near-kink piece, first use the uniform IDS expansion in its designated above-barrier coordinate. The test in that coordinate has uniformly bounded Lipschitz norm and compact support as the other energies vary; the O(h^4) weak error therefore remains O(h^4) after integration in the other two measures. After this replacement, integration in that coordinate against its smooth coefficient densities gives a smooth compact test of the other energies. To see the smoothing directly, substitute s=E1+E2+E3 in that integral: the kink factor now depends only on s, while all remaining factors are smooth compact functions of s and the other energies. Differentiate under the integral. The resulting smooth seminorms are bounded independently of h for each of the two coefficient densities. Apply the remaining one-dimensional smooth expansions successively. Terms beyond second order are O(h^3) after normalization.

This produces exactly the classical product coefficient and the sum of products with a second-order coefficient in one factor. For smooth tests the same product expansion is the usual three-dimensional smooth trace expansion. For the kink, its coefficients are identified by smooth approximation: on the above-barrier pieces integrate the smooth density in that coordinate first, after which the other test functions converge with all required derivatives. The away-from-kink piece is already smooth. Consequently the second coefficient is the distributional evaluation of the same integrated Weyl coefficient as for smooth tests, with f''=delta_0. Section 4 of PC579_slow_analytic_profiles.md evaluates it as -<|grad U|^2/sqrt U>/(96*pi^2).

This proves the slow-profile strict inequality for all sufficiently small h for each nonconstant smooth positive additive profile, independently of the aperiodic energy-window argument. It does not imply the sharp inequality at intermediate scales or for profiles whose positivity margin vanishes. The numerical separation test in separable_screen.py is a diagnostic of this coefficient, not a proof.
