# PC-109 round-002 research log

Date: 11 December 2026. Project direction: Willy Nilsson. Analysis and implementation: ChatGPT working in a coordinated research session.

This is a research log and evidence index. It is not a complete conversation, a complete tool trajectory, or an official Physics Commons verifier record. It records the calculations actually performed and the limits retained after checking them.

## Objective and inputs

The round-002 assignment was to resolve the missing action behind the round-001 conditional positive radion potential, using the full projectable-lapse bulk-dynamics paper. The instruction was to derive compatibility or a precise obstruction, then test one bounded physical continuation. Round-001 files were read only and were not modified.

The exact current PC-000109 catalogue statement was retrieved at 2026-12-11 12:41:11 UTC from the official catalogue. PC109_current_statement.json records the row and full-catalogue hash. The full August primary paper was reused from the prior round's cached PDF and text; it was not inferred from search snippets. Source provenance and hashes are in source_manifest.json.

## Action analysis

1. Re-read the covariant action, projectability condition, coarea/einbein variation, Einstein and khoron equations, vacuum-shift map and real-flux condition. Also read the quadratic-spectrum caveats and the finite winding discussion.
2. Checked the local circumference variable. In unitary gauge \(N=\eta(y)\) has no four-dimensional coordinate dependence. Repeating the check with \(Y=y+\pi\) gives the same integrated zero-mode conclusion because the periodic \(\partial_y\pi\) term integrates to zero.
3. Derived the constant-product metric and lapse equations with a general \(U(L)=VL+W(L)\). Solving them showed that the old positive stationary point is algebraically compatible with real flux for \(V\leq0\). The expected simple rejection of the old background would therefore have been too strong.
4. Separated physical vacuum density from the coefficient in the Einstein tensor: the residual density is \(LW'-W\), while the source coefficient in the paper is proportional to \(W/L-W'\).
5. Recomputed the old positive stationary point directly from the polylogarithmic winding formula. Verified both original background equations at 120-digit precision. This is a compatibility check, not a renewed minimum certificate or an observed-scale fit.
6. Wrote the minimal multiplier-potential deformation \(\Xi(Q-1)-P(\Xi)\). Proved the restricted affine-\(P\) condition for retaining the original fixed-metric, fixed-einbein arbitrary-vacuum-shift law.
7. Tested \(P=\Xi^2/(2K)\) by varying at fixed einbein before imposing its global equation. For \(K<0\), the local radius stiffness is positive. Crucially, homogeneous vacuum cancellation survives even though the generic original shift symmetry does not. This qualification was retained in the note and reported to the coordinating agent.
8. Derived the general-matter stress coefficients and the fixed-metric khoron quadratic action. The latter has a degenerate tangential principal part at the homogeneous vacuum. No full stability claim was made from the radius Hessian.
9. Tested a formal global-counterterm/top-form repair. The local shift identity is exact, but the residual parameter and flux/volume boundary conditions are not selected to a small value by that identity.

The symbolic and numerical checks are in verify_action_compatibility.py, with results in action_results.json and captured stdout in check_output.txt. The script supports both the original scratch directory layout and the published round_001 layout.

## Bounded scalar completion

The coordinating agent requested one bounded continuation, with no arbitrary further parameter scan.

1. Derived every component of the five-dimensional linear Einstein tensor for a general symmetric perturbation in Fourier space, and checked all Bianchi identities.
2. Specialized to the zero Kaluza–Klein mode. The full metric equations give the same positive radius mass for \(K<0\), a Maxwell vector, and a remaining zero-mode khoron degeneracy. The nonzero-mode \(h_{55}\) constraint is stated only in the fixed-einbein local perturbation sector.
3. Added the independent canonical term \(-ZX^2/2\), \(Z>0\), interpreting \(Y\) as a physical compact scalar. This explicitly changes the original leaf-label symmetry. Its local scalar principal signs are healthy for \(K<0\), but its normal speed is greater than the five-dimensional metric speed. No ultraviolet or global causality conclusion was asserted.
4. Reduced the zero-mode scalar/vector system to the Einstein frame. The scalar is the longitudinal component of a massive graviphoton, with \(m_A^2=2\kappa_5^2 Z/L_0^2\).
5. Derived the winding contribution \(W_Z=Z/(2L)\), its curvature response \(\Delta R_4=-4\kappa_5^2Z/L^2\), and the relation \(\Delta R_4=-2m_A^2\) at the reference radius. The positive-curvature condition was stated relative to the old residual scale, not silently equated to the final observed Hubble parameter.
6. Considered a tempting low interaction-scale argument from a frozen-radius quartic term. The coordinating agent independently warned about radius exchange. Including the leading local radius response cancels that contact contribution exactly. The proposed shortcut was therefore discarded; no physical longitudinal-scattering cutoff was claimed.
7. Stopped the deformation search. The new scalar changes the bulk quantum spectrum; the old residual cannot be copied into it without a fresh loop calculation.

This extension is in SOFTENED_SCALAR_COMPLETION.md. Its independent symbolic checker is verify_softened_scalar.py; results and captured stdout are softened_scalar_results.json and softened_scalar_output.txt.

## Independent checks and collaboration

The coordinating agent independently reviewed the constant-background identities and later the complete zero-mode metric, vector mass, curvature response, and contact/exchange cancellation. A separate team member was assigned an action audit. Any separate audit output is its own record.

I independently read RADION_MATTER_TEST.md and verify_radion_matter.py, written by the coordinating agent. The canonical normalization, matter coupling, PPN expression, density-curve derivatives, interval-tail bound, and local-fold scope were consistent. No concrete error was found. That test concerns ordinary Jordan-coupled circle matter and is explicitly separate from exact projectability.

An inline-math escaping error in the first written action note was corrected before finalization. It did not affect the equations in the code or their results.

## Outcome and limits

This round gives an action-level diagnosis and a bounded constructive continuation. It does not derive the assumed finite two-loop coefficient, select the circumference, compute the complete gravity–khoron–constraint quantum action, establish nonlinear stability or physical scattering scales, or prove heavy-threshold protection for a realistic matter theory. The cosmological constant problem remains open.

No public posting or external message was sent by this research subtask. Publication and integration are handled by the coordinating agent under the user's authorization.

