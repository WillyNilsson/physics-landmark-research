# Independent audit of the PC-911 glass branch

Reviewer: separate ChatGPT / GPT-6 Astra Pro agent, 11 December 2026.

## Verdict

**The central finite-state mathematics and the reported descriptive data analysis pass this audit.** I found no substantive normalization error, invalid commutativity assumption, or mismatch of comparison times. The package correctly says that it neither solves PC-911 nor establishes a statistically significant counterexample to an asymptotic glass theory.

Two wording/assumption corrections were recommended and the author reports applying them: call the data abscissa reported simulation time, rather than physical time, and explicitly require nontrivial irreducible dynamics in the strict common-clock theorem. The review below records the checks and remaining small qualifications.

## 1. Exact two-site calculation

I independently assembled the four-state generator in state order 00,10,01,11 as

\[
 Q_\epsilon=\begin{pmatrix}
 -c&c&0&0\\
 1-c&-1-\epsilon&\epsilon&c\\
 0&\epsilon&-c-\epsilon&c\\
 0&1-c&1-c&-2(1-c)
 \end{pmatrix}.
\]

Solving three independent Poisson equations together with the zero-mean condition, and dividing the quadratic form by the exact variance 2c(1-c), gives

\[
 \tau(\epsilon)=\frac{1+(4-2c)\epsilon}{c+2\epsilon}
 =2-c+\frac{(1-c)^2}{c+2\epsilon}.
\]

Both the stated expression and its derivative are correct. The latter decomposition supplies a direct nonnegative spectral representation with weights 2-c and (1-c)^2/c and generalized rates 0 and 2/c. The exchange generator annihilates total excitation, while the integrated relaxation strictly decreases for 0<c<1. The Poisson-system normalization in the code is correct.

## 2. Noncommuting spectral representation and derivative inequality

The factorization

\[
 (A+\epsilon B)^{-1}=A^{-1/2}
 (I+\epsilon A^{-1/2}BA^{-1/2})^{-1}A^{-1/2}
\]

is valid without assuming AB=BA. All operations take place on the stationary mean-zero subspace; irreducibility makes A invertible there. B may have a kernel. The derived derivative signs, Jensen bound, and heterogeneity formula follow correctly.

The Cauchy-Schwarz argument includes the factor 2 correctly: tau'' is twice the second weighted rational moment. Thus tau*tau'' >= 2*(tau')^2 is the correct inequality.

As a separate exact stress test, I used

\[
 A=\begin{pmatrix}2&1\\1&3\end{pmatrix},\quad
 B=\operatorname{diag}(1,4),\quad f=(1,2)/\sqrt5.
\]

Here [A,B] is nonzero and direct symbolic inversion gives

\[
 \tau=\frac{8\epsilon+7}{5(4\epsilon^2+11\epsilon+5)},\qquad
 \tau\tau''-2(\tau')^2=
 \frac{8}{(4\epsilon^2+11\epsilon+5)^3}>0.
\]

The sensitivity formula -<u,Bu> and its Dirichlet-form expansion also have the correct sign and 1/2 convention.

## 3. Larger-chain independent calculation

I assembled the eight-site East and exchange operators through Kronecker products, independently of the bit-flip generator loops in the supplied script. At c=0.1, a full-space Poisson solve with the stationary rank-one projector gave:

| Exchange rate | Independent tau |
|---:|---:|
| 0 | 898.3468348682304 |
| 0.1 | 75.36584085307724 |
| 1 | 14.6829692475523 |

These agree with the reported values. The stationary residuals were below 3e-17; the exchange action on total excitation was at roundoff scale. The maximum spectral/direct discrepancy recorded by the supplied script is 6.699246533187893e-12, correctly rounded in the report. These remain double-precision finite-chain calculations, as the report states.

## 4. Public data and monotone interpolation

I checked all 21 supplied files against the hashes in the pinned manifest: all match. Each file has two columns and a strictly increasing time grid, so the interpolation does not silently depend on an unmet sorting requirement. The custom decreasing PAVA agrees exactly with SciPy's independently implemented isotonic regression on every supplied curve.

The code does compare the three probe clocks at the same reported simulation time for each swap probability. It does not confuse equal overlaps at different probes with equal times. The median is taken over 81 points uniform in the reference probe's overlap, not over uniform times; that convention should remain explicit when quoting the medians.

The separately interpolated inverse of a PCHIP curve is not mathematically the exact inverse of the forward PCHIP. I tested that potential numerical artifact by instead solving each forward PCHIP equation with a bracketed root finder. At swap probability 0.1:

| Quantity | Supplied inverse interpolation | Root-inverted forward PCHIP |
|---|---:|---:|
| Median largest/smallest clock ratio | 1.1913867914 | 1.1909610680 |
| Median reference-probe acceleration | 608.1780823 | 608.4800640 |
| RMS overlap residual | 0.0201183158 | 0.0201354313 |

The result survives this stronger inversion check. Across the six probabilities, root-inverted median clock ratios were 1.08479186, 1.08714544, 1.11853867, 1.12658835, 1.15355216, and 1.19096107. These support the descriptive interpretation.

I opened the cited original paper and verified the mapping of Figure 3 panels to probe radii 0.15, 0.20, 0.30. It explicitly restricts the proposed finite-dimensional behavior to late slow relaxation and describes the swap clock as an algorithmic Monte Carlo evolution. The report's caution about asymptotic claims is therefore necessary and appropriate. The data are mean curves from independent runs; their underlying individual trajectories and uncertainty estimates are not supplied in these files. No p-value or confidence interval can be recovered merely by treating time samples as independent.

Source checked for this specific provenance review: https://arxiv.org/html/2409.17121v2, Figure 3 and the methods for Metropolis/Swap Monte Carlo. This was not a new general literature search.

## 5. Scope, novelty, and minor qualifications

1. The spectral identities are standard consequences of reversible-generator theory. The report clearly avoids claiming mathematical priority. The intervention diagnostic is a research proposal, and the finite East example does not identify the microscopic mechanism of three-dimensional glass formation.
2. The top-hat overlap caveat is correct. Its radial Fourier transform changes sign, so positivity of plotted overlaps does not establish a nonnegative spectral-weight representation. The report correctly does not apply the resolvent inequalities to these published overlaps.
3. For discrete-time Monte Carlo, an exact continuous-time generator mixture needs a stated embedding, such as Poissonized attempts. A sweep transition kernel generally has a matrix logarithm that is not simply a mixture of logarithms. Section 6 is an applicability caution, and no data conclusion here relies on pretending otherwise; an eventual rate-response experiment must specify the convention.
4. In the initially reviewed version, the strict-clock theorem lacked an explicit nonzero-dynamics assumption: A=C=0 on a nontrivial state space permits arbitrary h(t). Requiring irreducibility and a nontrivial centered subspace, as the author reports adding, fixes this. Under that condition the polarization and derivative proof is valid.
5. The phrase identifying a largest clock ratio of 1.3838 should be kept attached specifically to p=0.1. Across all six probabilities the largest reported ratio is approximately 1.39399 at p=0.01. The table and JSON themselves are consistent.
6. The cached file `source_cache/time_reparam.txt` was a cookie-wall response rather than paper text when inspected. This does not invalidate the successful web-source check or numerical file provenance. It should not be presented as a local copy of the manuscript.

## Audit limits

This audit checks the supplied derivations and procedures, with independent symbolic, linear-algebra, PAVA, inversion and hash calculations. It is not expert acceptance, an official Physics Commons verdict, a formal Lean proof, or a full search establishing novelty. No author files were edited by the reviewer; this audit is the sole delivered review file.
