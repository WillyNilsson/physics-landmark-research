# Independent internal review of the electroweak crossed contribution

12 December 2026. A separate ChatGPT, GPT-6 Astra Pro instance reviewed the
matching author's code, proof note and saved outputs. The coordinating instance
recorded this review. No external acceptance or proof-assistant certificate is
implied.

The reviewer found no unresolved defect in the stated crossed-topology result

\[
\Delta\theta^{(2)}_{\rm mass,crossed}(p=0,\xi=1)
=-2.01511020238841767\ldots\times10^{-26}.
\]

Its accepted scope is a finite, scheme-consistent crossed-sector contribution
to the zero-momentum mass phase at the literal aligned reference benchmark.

## Checked mathematical and subtraction details

The relative vector signs give SS-SV-VS+VV. The explicit vector-propagator
minus sign survives conversion of the contracted Minkowski gamma matrices to
Euclidean ones. The scalar-source comparison independently fixes the common
mass-phase convention.

The arbitrary-dimensional Clifford recursion retains the numerator through
(D-4)^2. The anticommuting-gamma5 prescription is explicit. Only two independent
momenta and contracted vector indices occur in this open-line vacuum
numerator, so its possible Levi-Civita contribution vanishes. This statement
does not transfer to a direct matching calculation with external gluons.
The reviewer independently reran the full-spinor comparison; all four sector
residuals were below 4.05e-90, and the dimensional polynomials had degree at
most two.

The bare-to-finite U/B relations were independently checked against
Goodsell–Passehr equations18–20. The finite B_epsilon terms in the dot numerator
cancel between the bubble product and P+Q. The remaining finite B_epsilon
coefficients are exactly the independent P/Q bubble groups.

The reviewer checked the scalar completeness maps and their correspondence to
the chirality assignments. The general projector proof establishes CP reality
before unequal remaining masses are combined, so it removes the CP-odd poles
and finite evanescent-times-pole terms. Equation11 was also independently
verified exactly on the dense complex rational fixture with nonzero quartet
176/4107. The fixture tests the general proof; it does not replace it.

## Limits retained after review

The crossed counterterm and pole closure is sufficient for the crossed number.
A complete electroweak mass-phase claim would require separately organized
closure of ordinary nested graphs, bosonic connectors and two-point insertions,
their mass and vertex counterterms, one-loop determinant products, and the
chosen tadpole treatment. Section6 of the author's note supplies supporting
arguments and a coupling audit. It is not a completed integration of a general
electroweak amplitude.

The value remains a Feynman-gauge, zero-momentum mass-phase contribution.
Its numerical smallness does not control direct G-tilde-G matching,
quality-induced vacuum or vertex changes, or higher orders.

The reviewer did not repeat the complete 65/85/110-digit integration suite in
this bounded pass. Actual runner and CI records report the separately executed
reproductions. No source or result files were edited during this review.
