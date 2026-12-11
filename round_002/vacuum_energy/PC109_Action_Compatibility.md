# PC-109: projectability, the radius, and a minimal softening test

**Research round 002 — 11 December 2026. Status: partial analytical results; the cosmological constant problem is not solved.**

This note tests the missing action behind the conditional two-threshold potential constructed in round 001. It distinguishes a solution of a few background equations from a viable theory, and a local positive minimum of a specified function from a mechanism explaining the cosmological constant. No claim of priority or previously untested novelty is made.

## Main findings

The exact projectable theory in Khoury, Muntz and Padilla's *A Lapse in the Cosmological Constant Problem with Bulk Dynamics* does **not** contain the ordinary local circumference fluctuation used in a standard four-dimensional radion potential. Its proper circumference is a leaf-space variable, constant across four-dimensional spacetime. The positive second derivative of the round-001 potential therefore does not establish radion stabilization in that theory.

There is nevertheless no algebraic contradiction between the round-001 positive stationary point and a constant product background. For an extensive vacuum contribution \(VL\) and a finite residual \(W(L)\), the background equations give

\[
 R_4=4\kappa_5^2\left(W'-\frac{W}{L}\right),\qquad
 f^2=2\kappa_5^2\left[-V+W'-\frac{2W}{L}\right].
\]

At a stationary point of the ordinary Einstein-frame potential \(W_E=(L_{\rm ref}/L)^2W\), these reduce to \(R_4=4\kappa_5^2W/L\) and \(f^2=-2\kappa_5^2V\). Positive \(W\) is compatible with real flux when \(V\leq0\). This is a background compatibility statement; the original action has not selected or dynamically stabilized that circumference.

A minimal nonlinear potential for the projectability multiplier permits local radius fluctuations. A quadratic choice with the appropriate sign adds positive radius stiffness and still cancels a homogeneous extensive vacuum term. However, it fails the original fixed-geometry, fixed-einbein vacuum-shift symmetry on general configurations. Its fixed-metric khoron quadratic action also has no tangential time kinetic term at the homogeneous vacuum. Neither full stability nor quantum protection has been established. Adding a compensating global counterterm restores a formal shift symmetry, but brings back an unselected global residual and is closely related in spirit to established sequestering constructions.

A bounded continuation in SOFTENED_SCALAR_COMPLETION.md checks the full zero-mode metric equations and tests an independent canonical compact-scalar kinetic term. That term restores positive local scalar principal signs and produces a positive-mass graviphoton, while adding a negative curvature contribution and changing the winding spectrum. Its classical improvement does not close the quantum, nonlinear or global-selection gaps.

## 1. Target and scope

The current official PC-000109 entry asks for a physical explanation of the small gravitating vacuum sum that remains small under quantum corrections and heavy-particle thresholds. It is an open, expert-verified landmark problem. The catalogue identifier, current metadata and retrieval hash are preserved in `PC109_current_statement.json`.[1] The older Weinberg review supplies the usual adjustment-theorem context; evading one hypothesis of such a theorem does not by itself supply a viable replacement theory.[2]

The principal source for this action test is the full, locally cached v1 PDF of arXiv:2608.12460, including its Sections IV–VII, not just its abstract.[3] The earlier paper listed by the catalogue is arXiv:2604.08659.[4] This note considers the covariant Einstein–Hilbert point of the August construction, a smooth circle, and a product vacuum background. It does not establish the full nonlinear constraint algebra, a global cosmological boundary-value solution, or the quantum effective action of the modified theory.

Round 001 supplied an interval-certified **local**, metastable positive minimum of an assumed scalar potential. Its two-loop coefficient, complete physical spectrum, and embedding into an action were not established. The present note resolves part of the last gap, rather than relabeling the old conditional potential as a solution.

## 2. Original action and variables

Write \(\kappa_5^2>0\) for the five-dimensional gravitational coupling. The source's covariant action, suppressing boundary terms, is

\[
\begin{split}
 S_0={1\over2\kappa_5^2}\int\!\sqrt{-\gamma}\,R_5
 -{1\over2\kappa_5^2}\int F_5\wedge\star F_5
 +\int d\sigma\,\eta(\sigma)\Gamma_m[q_\sigma,\Psi_\sigma] \\
 \hspace{12mm}+\int\!\sqrt{-\gamma}\,\Xi\,[\eta(Y)X-1],\qquad
 X=\sqrt{\gamma^{ab}\partial_aY\partial_bY}.
\end{split}
\tag{1}
\]

Here \(Y\) is a periodic, spacelike, unit-winding khoron with nonvanishing gradient; \(q_{ab}=\gamma_{ab}-n_an_b\) is the leaf metric; \(n_a=\partial_aY/X\); and the positive einbein \(\eta\) is a function on **leaf space**, not an arbitrary five-dimensional scalar field. To avoid confusing a scalar with the metric \(q_{ab}\), define

\[
 Q\equiv\eta(Y)X.
\]

The multiplier equation is \(Q=1\). In unitary gauge \(Y=y\), \(X=1/N\), hence \(N=\eta(y)\) and \(\partial_\mu N=0\). The source also obtains

\[
 F_5=f\,\epsilon_5,\qquad df=0,\qquad
 \langle\Xi\rangle_\sigma=-\Gamma_m/V_4,
\tag{2}
\]

with a regulated four-volume average on each leaf. On the constraint surface,

\[
 G^{(5)}_{ab}=-\frac12 f^2\gamma_{ab}
             -\kappa_5^2\Xi n_an_b
             +\kappa_5^2\tau^{(m)}_{ab},\qquad
 n^a\tau^{(m)}_{ab}=0.
\tag{3}
\]

The normal Einstein equation and the khoron equation are, with extrinsic curvature \(H_{ab}\),

\[
 R_4=f^2-H_{ab}H^{ab}+H^2+2\kappa_5^2\Xi,
 \qquad D_n\Xi+H\Xi=-\tau^{ab}_{(m)}H_{ab}.
\tag{4}
\]

These are source equations (5.9), (5.17)–(5.23), (5.36), (5.46), and (5.51), with notation made explicit.[3] In particular, \(f\) is one spacetime constant. It cannot be adjusted independently at different points.

For a constant shift of the renormalized matter vacuum term, the original construction maps solutions by

\[
 \Gamma_m\longmapsto\Gamma_m-\Delta V\,V_4,
 \quad \Xi\longmapsto\Xi+\Delta V,
 \quad f^2\longmapsto f^2-2\kappa_5^2\Delta V.
\tag{5}
\]

The final quantity must remain nonnegative for a real top-form flux. This sign restriction is explicitly recognized by the paper; it is not a new objection discovered here.[3]

## 3. Exact projectability excludes the ordinary local radius

For the shift-free product sector,

\[
 ds^2=N^2(y)dy^2+g_{\mu\nu}(x)dx^\mu dx^\nu,
 \qquad L=\oint N(y)\,dy.
\tag{6}
\]

The permitted \(L\) is independent of \(x^\mu\). Replacing it by a local field \(L(x)\), assigning it the usual four-dimensional Einstein-frame kinetic term, and evaluating \(d^2W_E/dL^2\) changes the theory's configuration space.

This is also visible without simply fixing away the khoron fluctuation. Expand around a constant-lapse product metric, with \(N_0=\eta_0>0\),

\[
 Y=y+\pi(x,y),\quad
 \gamma_{yy}=N_0^2+h_{yy}(x,y),\quad
 \eta=\eta_0+\delta\eta(y).
\]

To first order, the exact condition \(Q=1\) gives

\[
 \frac{h_{yy}}{2N_0^2}
   =\partial_y\pi+\frac{\delta\eta}{N_0}.
\tag{7}
\]

The khoron perturbation is periodic in the fixed unit-winding sector. Consequently,

\[
 \delta L(x)=\oint\frac{h_{yy}}{2N_0}\,dy
            =\oint\delta\eta(y)\,dy,
 \qquad \partial_\mu\delta L=0.
\tag{8}
\]

The periodic derivative integrates to zero. The integrated metric variation is unchanged by a periodic infinitesimal \(y\)-diffeomorphism. The zero-mode circumference conclusion therefore is not repaired by retaining \(\pi\).

This argument concerns the ordinary radius mode about the stated product sector. It does **not** prove that the theory has no scalar degrees of freedom of any kind, and it does not analyze nonlinear shift holonomies or every non-product geometry. The source separately analyzes nonzero Kaluza–Klein tensor modes and explicitly leaves nonlinear stability questions open.[3]

## 4. Constant-background compatibility and the sign of the physical source

### 4.1 Reduced equations

Let the four-dimensional vacuum functional on a constant product background be

\[
 \Gamma_{\rm vac}=-\int\sqrt{-g}\,U(L),\qquad
 U(L)=VL+W(L).
\tag{9}
\]

In this convention \(U\) has four-dimensional energy-density units and \(V\) has five-dimensional density units. \(W\) is a specified finite residual, such as a winding contribution. Curvature-dependent quantum operators are omitted at this stage.

A useful stress-consistent reduced functional, after the correct fixed-flux boundary treatment, is

\[
 S_{\rm red}=\int\sqrt{-g}\left[
 \frac{L}{2\kappa_5^2}R_4-\rho_f L-U(L)\right],
 \qquad \rho_f=\frac{f^2}{2\kappa_5^2}.
\tag{10}
\]

One must not substitute \(F_5=f\epsilon_5\) into an action while discarding its boundary prescription and infer the stress sign from that substitution. Equation (10) is chosen to reproduce the Einstein stress in (3).

For a maximally symmetric leaf, variation of the metric and of the global circumference gives respectively

\[
 \frac{R_4}{4}=\frac{f^2}{2}+\kappa_5^2\frac{U}{L},
 \qquad
 \frac{R_4}{2}=\frac{f^2}{2}+\kappa_5^2 U'.
\tag{11}
\]

On a constant background the spacetime-integrated lapse equation reduces to the second algebraic relation. Solving both yields

\[
 \boxed{R_4=4\kappa_5^2\left(W'-\frac{W}{L}\right)},\qquad
 \boxed{f^2=2\kappa_5^2\left[-V+W'-\frac{2W}{L}\right]}.
\tag{12}
\]

This agrees with the source's statement that the contribution to \(G^\mu{}_\nu\) is proportional to \(U/L-U'\), its equation (6.17).[3] A vacuum density enters \(G^\mu{}_\nu\) with a minus sign. Thus the **physical** residual density in the frame with \(M_4^2=L/\kappa_5^2\) is

\[
 \rho_{\rm eff}=LW'-W,
\tag{13}
\]

not \(W-LW'\). In a fixed reference Einstein frame it is 

\[
 \rho_{{\rm eff},E}=(L_{\rm ref}/L)^2(LW'-W).
\tag{14}
\]

The stripped source coefficient used in the round-001 winding calculation had the sign appropriate to \(G^\mu{}_\nu\). It should not be read as a positive physical vacuum density without this conversion.

### 4.2 The round-001 stationary point

For ordinary circle gravity,

\[
 W_E(L)=(L_{\rm ref}/L)^2W(L),\qquad
 W_E'=0\ \Longleftrightarrow\ LW'=2W.
\tag{15}
\]

At such a point equation (12) becomes

\[
 R_4=4\kappa_5^2W/L,\qquad f^2=-2\kappa_5^2V,
 \qquad \rho_{{\rm eff},E}=W_E.
\tag{16}
\]

A positive \(W_E\) is therefore compatible with a real-flux de Sitter product background for \(V\leq0\). It would be incorrect to reject the old positive point merely because the original theory has a global lapse constraint. It would also be incorrect to infer its dynamical selection or stability from these two equations.

The round-001 function was

\[
 W(L)=\frac{A}{L^7}+\frac{B}{L^4}[2C(rmL)-C(mL)],
\quad
 C(x)=\sum_{n\geq1}\frac{e^{-nx}}{n^5}
            \left(1+nx+\frac{n^2x^2}{3}\right),
\tag{17}
\]

with \(a=Am^3/B=10^{-40}\) and the displayed exact decimal

\[
 r=1.00649800458406713214808965898563177187581488.
\]

Recomputing independently from the formula, rather than importing round-001 code, gives the following algebra check in the deliberately dimensionless normalization \(m=B=\kappa_5^2=1\), \(V=-1\):

| Quantity | Recomputed value |
|---|---:|
| \(L_\star\) | \(109.6966092950723560453960483\ldots\) |
| \(W(L_\star)\) | \(7.65335774780714485\ldots\times10^{-56}\) |
| \(R_4\) | \(2.79073630333291942\ldots\times10^{-57}\) |
| \(f^2\) | \(2\) |
| \(R_4L_\star^2\) | approximately \(3.36\times10^{-53}\) |
| Metric and lapse residuals | magnitude below \(10^{-110}\) at 120-digit precision |

This is not a conversion to an observed cosmological scale. The tiny \(R_4L^2\) supports using the flat-background winding expression within this numerical example, but says nothing about omitted quantum sectors or the legitimacy of its assumed \(A\).

### 4.3 What the equations have not selected

With \(V\) and \(W\) specified, equation (12) gives \(R_4(L)\) and \(f^2(L)\). It does not add \(LW'=2W\) as a third equation. A global boundary condition for the flux, a condition on the modulus, or some further dynamics would be needed to select the particular radius. The explicit product ansatz also does not construct regulated global de Sitter leaf volumes or admissible flux boundary data.

The real-flux condition is

\[
 -V+W'-2W/L\geq0.
\tag{18}
\]

The source's cancellation is a map between appropriately shifted global solutions, subject to this sign domain. A fixed-flux ensemble cannot simply be presumed equivalent to an ensemble in which the integrated flux is allowed to respond.

## 5. A restricted theorem for softening the constraint

Consider changing only the multiplier sector to

\[
 S_\Xi^{P}=\int\sqrt{-\gamma}\,[\Xi(Q-1)-P(\Xi)],
\tag{19}
\]

where \(P\) is differentiable and nonlinear. This is a definite, minimal deformation, not a scan of unrelated potentials. Its auxiliary equation becomes

\[
 Q-1=P'(\Xi).
\tag{20}
\]

Because \(\Xi(x,y)\) can vary within a leaf, equation (20) no longer enforces a projectable lapse.

**Restricted shift-protection statement.** Demand that the original matter-vacuum shift, together with the original multiplier shift \(\Xi\mapsto\Xi+\Delta V\), preserve the same metric, einbein and matter couplings for all allowed field values and arbitrary sufficiently small constant \(\Delta V\). Then \(P\) must be affine on the connected field domain.

**Proof.** Equation (20) on the same configuration requires

\[
 P'(\Xi+\Delta V)=P'(\Xi)
\]

for every \(\Xi\) and every sufficiently small \(\Delta V\). Thus \(P'\) is constant. Equivalently, the extra action change

\[
 -\{P(\Xi+\Delta V)-P(\Xi)\}
\tag{21}
\]

can be a field-independent density absorbable into a constant flux shift for all \(\Delta V\) only when \(P(\Xi)=a\Xi+b\). Such a function enforces \(Q=1+a\), another hard projectability condition. 

This statement applies to this auxiliary-potential class and this fixed-geometry, fixed-einbein shift law. It is not a theorem excluding all modifications of gravity. In particular, it does not exclude other transformation laws, new compensators, derivative interactions, or cancellation restricted to homogeneous backgrounds. The next section shows explicitly that homogeneous cancellation can survive despite the theorem.

## 6. Quadratic softening: a constructive background and a stability gap

Choose

\[
 P(\Xi)=\frac{\Xi^2}{2K},\qquad K\ne0.
\tag{22}
\]

\(K\) has density units. Eliminating \(\Xi\) gives

\[
 \Xi=K(Q-1),\qquad
 \Xi(Q-1)-P(\Xi)=\frac K2(Q-1)^2.
\tag{23}
\]

### 6.1 Homogeneous vacuum cancellation still works

Take a unit coordinate circumference and homogeneous positive \(\eta\). Let \(L\) now be an ordinary local circle radius in this **modified** action. For a constant vacuum density \(V\), the reduced Jordan potential is

\[
 U_J(L,\eta)=\rho_fL+\eta V
             -\frac K{2L}(\eta-L)^2+W(L).
\tag{24}
\]

The homogeneous einbein equation gives

\[
 \eta=L\left(1+\frac VK\right),\qquad
 \Xi=V,\qquad Q_0=1+V/K>0.
\tag{25}
\]

One must vary \(L\) **at fixed \(\eta\)** before imposing equation (25). Otherwise a global equation is wrongly used as a local elimination rule.

Metric and radius variations then give

\[
 R_4=4\kappa_5^2\left(W'-\frac WL\right),\qquad
 \rho_f=-V-\frac{V^2}{2K}+W'-\frac{2W}{L}.
\tag{26}
\]

Hence a constant extensive vacuum contribution is still absent from the curvature formula. With \(W=0\), there is a flat product family satisfying

\[
 \rho_f=-V-\frac{V^2}{2K}.
\tag{27}
\]

More generally, for a differentiable \(P\), the constant-vacuum einbein equation sets \(\Xi=V\), the constraint gives \(Q_0=1+P'(V)\), and the combined vacuum stress is isotropic with coefficient (-[V+P(V)]). The flat relation is \(\rho_f=-V-P(V)\). Thus failure of the original generic shift symmetry is **not** a proof that every homogeneous vacuum of the softened theory gravitates strongly.

### 6.2 Radius stiffness

For \(W=0\), at the flat background, fixed-\(\eta\) differentiation yields

\[
 U_{J,LL}=-\frac K L\left(1+\frac VK\right)^2.
\tag{28}
\]

Assume the usual positive circle-radion kinetic term of the Einstein–Hilbert reduction. At a background with \(L_{\rm ref}=L_\star\),

\[
 \phi=\sqrt{\frac32}M_4\ln(L/L_\star),\qquad
 M_4^2=L_\star/\kappa_5^2.
\]

The conditional radion mass is

\[
 m_\phi^2=-\frac23\kappa_5^2K\left(1+\frac VK\right)^2.
\tag{29}
\]

Thus \(K>0\) is tachyonic in this reduced sector and \(K<0\) supplies positive stiffness. For \(K<0,V<0\), both \(Q_0>0\) and the positive real-flux density in (27) are possible. At a round-001 stationary point with \(W\ne0\), the additional contribution to the ordinary canonical radion mass is the same \(-2\kappa_5^2KQ_0^2/3\), in the stated reference frame.

The code checks a concrete background with \(K=-2,V=-1\), \(Q_0=3/2\), and the same round-001 \(W\). It has \(\rho_f=5/4\), the same small positive \(R_4\), and a conditional added radius mass squared of \(3\) in the illustrative dimensionless normalization. These numbers verify the algebra only; no EFT cutoff or physical scale assignment is claimed for them.

This is a positive construction at the background-and-radius level. It can evade the particular very-light-radius problem of the unmodified round-001 ordinary-circle potential. It has not yet supplied a complete stable model.

### 6.3 Generic matter response changes

For a local leaf Lagrangian, split \(\mathcal L_m=-V+\mathcal L_{\rm dyn}\) and write \(\Xi=V+\chi\). The tangential and normal vacuum parts of the stress of the quadratic deformation are

\[
\begin{split}
 T^{\rm tan}_{ab}
 &=Q\,\tau^{\rm dyn}_{ab}
  +\left[-V-\frac{V^2}{2K}+\frac{\chi^2}{2K}\right]q_{ab},\\
 T_{nn}
 &=-V-\frac{V^2}{2K}
   -\left(1+\frac VK\right)\chi-\frac{\chi^2}{2K},\\
 Q&=1+\frac{V+\chi}{K}.
\end{split}
\tag{30}
\]

The homogeneous constant can be absorbed into the flux. The multiplier of dynamical stress and the remaining response nevertheless depend on \(V\). A threshold shift changes these quantities. Whether a controlled limit can convert them into acceptable renormalizations without a new tuning is a further physical question, not answered by the flat vacuum alone.

The violation of the original shift law is explicit:

\[
 P(\Xi+\Delta V)-P(\Xi)
 =\frac{\Delta V}{K}\Xi+\frac{(\Delta V)^2}{2K}.
\tag{31}
\]

Its derivative with respect to the local field is \(\Delta V/K\). For an exact rational diagnostic, \(K=-2,\Delta V=1/10\), evaluated at \(\Xi=-1\) and \(\Xi=-1/2\), gives a difference of \(1/40\). One constant flux shift cannot remove both values. This checks the restricted theorem without claiming a universal impossibility result.

### 6.4 A degenerate khoron quadratic action

The positive radius stiffness does not audit every mode. On a fixed flat background, choose normal coordinates with \(N_0=1\) and perturb \(Y=y+\pi\). At the homogeneous stationary value \(Q_0=1+V/K\),

\[
 Q=Q_0\left[1+\partial_y\pi
             +\frac12\eta^{\mu\nu}\partial_\mu\pi\partial_\nu\pi
             +O(\pi^3)\right].
\tag{32}
\]

The local scalar density is \(F(Q)=-VQ+K(Q-1)^2/2\), and \(F'(Q_0)=0\). Its quadratic term therefore is

\[
 \boxed{\mathcal L^{(2)}_\pi
       =\frac{KQ_0^2}{2}(\partial_y\pi)^2}.
\tag{33}
\]

There is no quadratic four-dimensional time kinetic or tangential-gradient term in this fixed-metric calculation. The result signals a degenerate principal part, not a completed healthy scalar spectrum. Metric mixing, constraints, nonlinear interactions and possible higher-derivative terms must be treated together before deciding whether the missing term is a constraint, strong coupling, or an instability. This note does not infer a full ghost theorem from a decoupled calculation.

The original paper also does not establish nonlinear stability of its own complete gravity–khoron–constraint system; its healthy tensor result is a quadratic statement.[3] It cannot be imported as a stability certificate for the modified action.

### 6.5 Global selection remains separate

The einbein remains a global variable. With \(W=0\), changing \(L\) and \(\eta=LQ_0\) together describes a family of constant backgrounds. Local stiffness at fixed \(\eta\) is not a prediction of the absolute circumference. With \(W\ne0\), equation (26) again needs global boundary data or an additional selection mechanism. The full winding sector and the assumed coefficient \(A\) in (17) also remain to be derived from this modified action.

## 7. A formal compensator repair and its limitation

There is a simple way to repair the restricted shift symmetry: add a new spacetime constant \(\Lambda\), enforce its constancy by a new four-form potential \(A_4\), and use the local density

\[
 \mathcal D=Q\mathcal L_m+\Xi(Q-1)+\Lambda-P(\Xi-\Lambda),
 \qquad S_{\rm top}=-\int\Lambda\,dA_4.
\tag{34}
\]

Under

\[
 \mathcal L_m\to\mathcal L_m-\Delta V,\quad
 \Xi\to\Xi+\Delta V,\quad
 \Lambda\to\Lambda+\Delta V,
\tag{35}
\]

the density \(\mathcal D\) is exactly invariant. The topological term changes by a constant proportional to the fixed flux. With \(\chi=\Xi-\Lambda\),

\[
 \mathcal D=Q(\mathcal L_m+\Lambda)+\chi(Q-1)-P(\chi).
\tag{36}
\]

Variation of \(A_4\) imposes \(d\Lambda=0\). Variation of \(\Lambda\), together with the \(\Xi\) equation, sets the new five-form density equal to \(Q\sqrt{-\gamma}\); globally it relates its flux to a weighted five-volume. This introduces a genuine global constraint, whose boundary data must be specified.

This algebra does not select a small physical residual. In a homogeneous vacuum define \(d=V-\Lambda\). For quadratic \(P\), the flat relation is

\[
 \rho_f+d+\frac{d^2}{2K}=0.
\tag{37}
\]

The shift symmetry makes \(d\) invariant; it does not explain its value. Its relation to flux and volume data, the positive small residual when \(W\ne0\), and all quantum and stability conditions are still needed. This is a formal continuation toward a sequestering-type action, not an independent solution of PC-109. Established local sequestering already uses topological sectors to impose global relations and explicitly discusses the residual curvature as an integration datum.[5]

## 8. What is and is not established

| Requirement | Result of this round |
|---|---|
| Use the actual projectable action | Its exact radius constraint and relevant background equations were applied. |
| Check the old positive point against the lapse/flux constraint | It is algebraically compatible for a real-flux sign domain. |
| Justify ordinary local radion stabilization in the original theory | Excluded in the stated product perturbation sector by exact projectability. |
| Construct a definite modification | A nonlinear multiplier potential was written and varied; its quadratic case was checked. |
| Obtain local positive radius stiffness in the modification | Yes, conditionally, for \(K<0\). |
| Retain homogeneous vacuum cancellation | Yes, at the displayed background level; \(V\) is replaced by (V+P(V)) in the flux relation. |
| Retain original arbitrary-matter vacuum-shift law | No for nonlinear \(P\) in the specified fixed-einbein class. |
| Establish the complete healthy perturbative spectrum | No; the khoron fixed-metric quadratic principal part is degenerate. |
| Derive the finite residual \(W\) and two-loop sign in the actual action | No. Gravity, khoron and constraint loops remain uncomputed. |
| Select the radius and observed positive vacuum scale | No global selection mechanism or cosmological boundary solution supplied. |
| Establish heavy-threshold and all-loop radiative stability | No. The homogeneous cancellation is only one part of that requirement. |
| Solve PC-109 or certify novelty | No. |

The ordinary-circle matter-density test in `RADION_MATTER_TEST.md` is complementary. It applies the conventional radion kinetic term and Jordan matter coupling to the round-001 potential. Its fifth-force and density-fold results should not be attached to the exactly projectable action, where that local radius is absent. Conversely, the present nonlinear-multiplier deformation changes the action and requires its own matter and stability analysis. Existing compactification examples with much heavier stabilized radions also prevent any inference that every Casimir compactification must have the particular light scalar of round 001.[6]

## 9. Reproduction and evidentiary status

Run from the shared research checkout:

```bash
python round_002/vacuum_energy/verify_action_compatibility.py
```

The script reads round-001 `results.json` as input data only; it does not import or modify the old code. It writes `action_results.json`. The recorded output of the successful run is `check_output.txt`. The environment used SymPy 1.14.0 and mpmath 1.3.0.

The checks cover the product equations, their physical sign, the old stationary point, the quadratic softened action, fixed-einbein derivatives, the surviving homogeneous cancellation, the stress coefficients, the exact shift contrast, the khoron quadratic degeneracy, and the formal compensator identity. They are symbolic algebra and high-precision arithmetic checks. They are not an official Commons verifier, a proof-assistant formalization, or a full field-theory consistency test.

The prior minimum has a separate numerical interval existence certificate in the round-001 audit files. Rechecking its compatibility here does not strengthen that certificate into a theorem about an actual quantum-gravitational model.

## Sources

1. Physics Commons official catalogue, exact current PC-000109 row: <https://openrsi.foundation/openrsi-physics/data/commons_founding.json>. Retrieved 11 December 2026; local metadata and full-catalogue hash in `PC109_current_statement.json`.
2. S. Weinberg, *The cosmological constant problem*, Rev. Mod. Phys. **61**, 1 (1989): <https://doi.org/10.1103/RevModPhys.61.1>.
3. J. Khoury, B. Muntz and A. Padilla, *A Lapse in the Cosmological Constant Problem with Bulk Dynamics*, arXiv:2608.12460v1, 12 August 2026: <https://arxiv.org/abs/2608.12460>; full PDF <https://arxiv.org/pdf/2608.12460>. Equations and limitations checked against the full cached PDF, especially Sections IV–VII. Its finite winding obstruction and its uncomputed complete gravity–khoron–constraint renormalization are stated in the paper itself.
4. J. Khoury, B. Muntz and A. Padilla, earlier lapse proposal, arXiv:2604.08659: <https://arxiv.org/abs/2604.08659>.
5. N. Kaloper, A. Padilla, D. Stefanyszyn and G. Zahariade, *A Manifestly Local Theory of Vacuum Energy Sequestering*, arXiv:1505.01492: <https://arxiv.org/abs/1505.01492>.
6. F. Biswas, Y. Juberi and A. R. Kamal, *Quality time in extra dimensions: axion quality and radion cosmology*, arXiv:2611.12765, 9 November 2026: <https://arxiv.org/abs/2611.12765>. The abstract was checked as relevant nearby work, not used as a proof of radiative protection or as a substitute for an audit of this action.

