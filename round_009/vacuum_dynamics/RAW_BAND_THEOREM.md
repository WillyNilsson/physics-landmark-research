# All-time bound for the unsubtracted coupled model

## Result

The actual finite homogeneous-scalar/volume Hamiltonian admits an all-time heavy-excitation bound **without subtracting its ground energy**. This removes the calibration assumption from the earlier all-time result, at the price of an explicit separated-band condition.

In the even-parity sector on a finite volume interval, let

\[
H=m\,\frac{N+1/2}{v}+G,\qquad
G\le0,\qquad \|G\|\le g.
\]

Let \(P\) project onto the instantaneous oscillator ground channel and \(Q=1-P\). Set

\[
\delta=\frac{5}{2v_{\max}}-\frac1{2v_{\min}},\qquad
d=m\delta-g.
\]

If \(d>0\), and \(\|QGP\|\le k\), then

\[
\boxed{
\|Qe^{-itH}P\|^2
\le\min\left(1,\frac{4k^2}{d^2}\right)
\quad\hbox{for every real }t.
}
\tag{1}
\]

The operator norm covers **every** normalized ground-channel initial packet. For each such packet,

\[
\boxed{
\|e^{-itH}\psi_0-e^{-itPHP}\psi_0\|
\le
\min\left(2,\frac{2k(1+|t|k)}d\right).
}
\tag{2}
\]

For the round009 regulator at \(m=400\), the exact rational bound in (1) is

\[
\frac{854001792}{311195506801}
\simeq0.00274426132.
\]

This is a finite-dimensional result. Its sufficient gap fails in the geometry-continuum limit at fixed mass. It does not construct a continuum boundary prescription, renormalize the complete field, or select a cosmological state.

## 1. General separated-block theorem

Let a finite Hermitian matrix have block form

\[
H=\begin{pmatrix}A&B^\dagger\\B&C\end{pmatrix}
\quad\hbox{on }P\mathcal H\oplus Q\mathcal H,
\]

with

\[
A\le aI,\qquad C\ge cI,\qquad c>a,\qquad \|B\|\le k.
\tag{3}
\]

Write \(r=\operatorname{rank}P\), \(d=c-a\), and order the eigenvalues increasingly.

### Minmax fixes the spectral rank

The two forms of the Courant–Fischer principle give

\[
\lambda_r(H)
\le\max_{\psi\in P\mathcal H,\ \|\psi\|=1}
\langle\psi,H\psi\rangle
=\max\sigma A\le a,
\]
\[
\lambda_{r+1}(H)
\ge\min_{\psi\in Q\mathcal H,\ \|\psi\|=1}
\langle\psi,H\psi\rangle
=\min\sigma C\ge c.
\tag{4}
\]

Consequently, a spectral cut anywhere in \((a,c)\) defines a low projection \(\Pi\) of exactly rank \(r\). No smallness condition on \(B\) is needed for this rank statement. Large \(B\) may make the final numerical bound trivial, but it does not invalidate (4).

### Sylvester equation controls its angle

Choose an isometry \(V:\mathbb C^r\to\mathcal H\) whose columns span the low eigenspace. Define

\[
X=QV,\qquad Y=PV,\qquad H_{\rm low}=V^\dagger HV.
\]

Then \(H_{\rm low}\le aI\), \(\|Y\|\le1\), and the lower block of \(HV=VH_{\rm low}\) reads

\[
CX-XH_{\rm low}=-BY.
\]

Since the spectra are ordered and separated, the solution is

\[
X=-\int_0^\infty e^{-Cs}BYe^{H_{\rm low}s}\,ds.
\tag{5}
\]

Differentiating \(e^{-Cs}Xe^{H_{\rm low}s}\) verifies the formula, and its limit at infinity is zero because \(c-a>0\). Therefore

\[
\|Q\Pi\|=\|X\|
\le\int_0^\infty e^{-(c-a)s}\|B\|\,\|Y\|\,ds
\le\frac{k}{d}.
\tag{6}
\]

This is a finite ordered-spectrum case of the established invariant-subspace angle estimates associated with Davis–Kahan theory. The needed special case is proved here rather than imported with unstated spectral hypotheses. The original paper's primary publisher abstract describes the spectral-gap/subspace-angle framework [Davis–Kahan 1970].

### Why equal ranks matter

Because \(P\) and \(\Pi\) have equal rank, \(Y\) is a square \(r\times r\) matrix after bases are chosen. The identity \(Y^\dagger Y+X^\dagger X=I_r\) gives

\[
\|Q\Pi\|^2=1-\sigma_{\min}(Y)^2.
\]

On \(P\mathcal H\), \(P\Pi P=YY^\dagger\), so

\[
\|P(I-\Pi)\|^2=1-\sigma_{\min}(Y)^2.
\]

Finally \((P-\Pi)^2\) is block diagonal with respect to \(P\), with blocks \(P-P\Pi P\) and \(Q\Pi Q\). Hence

\[
\|P-\Pi\|
=\max\{\|P(I-\Pi)\|,\|Q\Pi\|\}
=\|Q\Pi\|
\le k/d.
\tag{7}
\]

This argument includes principal angles of \(\pi/2\); it does not assume in advance that the projections are close.

### All-time transition and compressed evolution

The exact evolution \(U(t)=e^{-itH}\) commutes with \(\Pi\). Thus

\[
QU(t)P
=QU(t)(P-\Pi)+Q\Pi U(t),
\]

and (6)–(7) give \(\|QU(t)P\|\le2k/d\). This proves (1), including its trivial upper bound 1.

For an initial vector in \(P\), the projected equation is

\[
i\partial_tP\psi(t)=A\,P\psi(t)+B^\dagger Q\psi(t).
\]

Duhamel's formula gives

\[
\|P\psi(t)-e^{-itA}\psi_0\|
\le|t|\,k\sup_{\tau\in[0,t]}\|Q\psi(\tau)\|
\le\frac{2|t|k^2}{d}.
\]

Adding the final \(Q\)-component proves (2). For negative time use the interval between \(t\) and zero; the same bound depends on \(|t|\). \(\square\)

## 2. Application to the original mode energy

The regulator is the one defined in [MODE_AND_QUANTUM_DYNAMICS.md](MODE_AND_QUANTUM_DYNAMICS.md): a Dirichlet geometry grid, exact finite-matrix dilation links, and the negative highest-level Galerkin correction. Unlike the calibrated theorem, this application retains

\[
\frac m v\left(N+\frac12\right)
\]

in full.

Parity is preserved. Starting in the oscillator ground channel restricts evolution to the even sector, whose first excited occupation is \(N=2\). Accordingly,

\[
PHP\le\frac{m}{2v_{\min}}P,
\]
\[
QHQ\ge
\left(\frac{5m}{2v_{\max}}-g\right)Q.
\tag{8}
\]

Here the first inequality uses \(G\le0\), and the second uses \(G\ge-gI\). Take

\[
a=\frac{m}{2v_{\min}},\qquad
c=\frac{5m}{2v_{\max}}-g,\qquad
d=m\left(\frac5{2v_{\max}}-\frac1{2v_{\min}}\right)-g.
\tag{9}
\]

The sufficient geometric condition is \(v_{\max}<5v_{\min}\), followed by sufficiently large mass. It is specific to the even homogeneous oscillator sector. It is not asserted for arbitrary matter spectra, for an odd-sector initial state, or for an unrestricted volume interval.

### Explicit coupling bound

Let the geometry spacing be \(h\) and let \(D_{\rm tr}\) denote the truncated anti-Hermitian dilation generator. Each nearest-neighbor link is

\[
L_j=e^{t_jD_{\rm tr}},\qquad
t_j=\frac12\log(v_{j+1}/v_j).
\]

For at least two retained even levels,
\(\|D_{\rm tr}|0\rangle\|=1/\sqrt2\). The identity

\[
(e^{tD_{\rm tr}}-I)|0\rangle
=\int_0^t e^{sD_{\rm tr}}D_{\rm tr}|0\rangle\,ds
\]

and unitarity imply

\[
\|Q_{\rm fast}L_j|0\rangle\|
\le\frac{|t_j|}{\sqrt2}
\le\frac{h}{2\sqrt2\,v_{\min}}.
\tag{10}
\]

The two neighbor directions each define a shift whose norm is bounded by the largest associated fast vector norm. The diagonal Laplacian and the highest-level correction do not couple the ground channel to \(Q\). Summing the two shift bounds gives

\[
\boxed{
k=\|QGP\|
\le\frac{\alpha}{\sqrt2\,h\,v_{\min}}.
}
\tag{11}
\]

The link Laplacian is unitarily gauge-equivalent to the free Dirichlet Laplacian and is nonpositive. Adding the negative highest-level term preserves \(G\le0\). A conservative norm bound remains

\[
g\le\frac{4\alpha}{h^2}
+\frac{\alpha W}{4v_{\min}^2},\qquad
W=\frac{n_f(2n_f-1)}2.
\tag{12}
\]

Equations (9), (11), and (12) contain only explicit regulator parameters. A scalar constant \(B I\) can be removed before the proof and restored as an overall phase. The band separation and off-diagonal coupling are unaffected by that scalar shift.

## 3. Exact bounds for the primary regulator

For \(v_{\min}=2/5\), \(v_{\max}=9/5\), 40 interior grid points, ten even fast levels, and \(\alpha=1/100\),

\[
h=\frac7{205},\qquad
g=\frac{112239}{3136},\qquad
k^2\le\frac{1681}{6272},\qquad
\delta=\frac5{36}.
\tag{13}
\]

The sufficient mass condition is

\[
m>\frac{g}{\delta}=\frac{1010151}{3920}
\simeq257.692.
\]

At \(m=400\),

\[
d=\frac{557849}{28224}\simeq19.7650581,
\]

and (1) gives the bound quoted at the beginning.

The probability bounds use exact rational \(k^2\) and \(d\). For (2), the verifier constructs an explicit rational upper square root of the \(k^2\) bound using integer arithmetic, rather than treating a rounded floating-point square root as an exact upper endpoint.

## 4. Independent computation

The new verifier independently constructs the dense raw Hamiltonian. It does not import the earlier verifier or apply the ground-energy subtraction.

| \(m\) | Certified gap lower | All-time transition-probability upper | Operator transition probability at \(T=0.08\) |
|---:|---:|---:|---:|
| 280 | 3.09839144 | 0.111673232 | \(3.84708\,10^{-7}\) |
| 400 | 19.76505811 | 0.00274426132 | \(1.75462\,10^{-7}\) |
| 800 | 75.32061366 | 0.000188970475 | \(4.63506\,10^{-8}\) |

The operator transition column is \(\|QU(T)P\|^2\), so it is stronger than checking one chosen packet at that time. The theorem supplies the all-time result; selected times \(0.08,0.7,2\) are independent numerical regressions.

For \(m=400\), the observed low-subspace angle sine is approximately \(0.000258170913\); the equal-rank projection-distance identity agrees within the stated numerical tolerance. The Sylvester residual is approximately \(9.09\,10^{-12}\). The numerically observed compressed gap is larger than the conservative exact gap, but it is not substituted into the analytic certificate.

For the original Gaussian-like packet at \(T=0.08\), independent dense evolution gives excited probability \(1.8927516\,10^{-8}\), matching the earlier sparse raw evolution within rounding error. Its full state error against raw \(PHP\) is \(0.000137578578\), below the exact-upper-root bound \(0.0545553171\).

The verifier has **73 checks**: analytic rational parameter identities, signs and norms, minmax spectral placement, low-subspace rank, principal-angle equality, Sylvester residuals, operator-norm transition bounds, state errors and normalization. Floating-point matrix regressions are not represented as directed-rounding interval certificates. The analytic bounds apply to the ideal matrices defined by unitary links.

## 5. What this extension closes

The raw finite model now has a proved all-time excitation bound and a finite-time compressed-evolution estimate. The ground energy \(m/(2v)\) is retained, and its nonconstant backreaction remains present in the evolution.

The result remains a sufficient finite-regulator theorem. The bound \(g\) grows as \(h^{-2}\), while the coupling bound grows as \(h^{-1}\). At fixed mass the certified gap is lost as the geometry grid is removed. Widening the interval can also destroy the ordered-band hypothesis. Those failures do not prove that the underlying evolution fails; they specify what this particular argument no longer controls.

The previous calibrated proof remains useful as a simpler result under different assumptions. This extension supplies the missing raw-model statement without changing the earlier state-tail, form-domain or field-renormalization conclusions.

## Primary-source attribution

Chandler Davis and W. M. Kahan, [The Rotation of Eigenvectors by a Perturbation. III](https://epubs.siam.org/doi/abs/10.1137/0707001), SIAM Journal on Numerical Analysis 7 (1970), 1–46. The primary publisher abstract was read for the established spectral-gap/subspace-angle framework. The exact ordered-block proof used here is fully provided in section 1; full-text access to that paper is not claimed.
