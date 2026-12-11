# PC-141: a physical-scale transfer certificate, and its missing complement bound

**Date:** 11 December 2026. **Status:** an exact diagnostic and conditional route; the Yang–Mills existence and mass-gap problem is not solved.

## 1. What the actual latest assessment leaves open

The catalogue links the Yang–Mills group's **25 November 2026 assessment of the 4 November submission**. I downloaded and read that one-page assessment, not just the catalogue description. It reports a Wilson-lattice-origin Wightman construction, a full ultraviolet limit along the chosen spacing sequence at fixed volume, and subsequential infinite-volume limits. It expressly does not establish a mass gap or uniqueness across volume subsequences. The proposed all-order perturbative reference still needs comparison with conventional renormalized Yang–Mills theory, including overlapping subtractions, evanescent terms, composite-field conversion and OPE scope. Its finite-order matching bounds do not assert convergence of the perturbative series. [1]

The assessment index identifies the November analyses as AI-generated under human supervision with limited human review. The October assessment has named human authors and group approval. I have not independently rebuilt either Lean development and do not upgrade these reported checks into my own proof of the construction. [2]

The initial assessment's Theorem 5.1 obtains an infinite-volume subsequence from boundedness and equicontinuity on each fixed compact set of separated insertions. These are local compactness bounds; the displayed bounds do not give exponential decay as separation tends to infinity. Its trace two-point asymptotic is a nontrivial ultraviolet check, not a spectral lower bound. [3]

The route tested here is to turn a **single fixed physical time step** into a uniformly contracting transfer operator on all non-vacuum states. This directly targets the missing mass gap. It does not repair the separate identification issues in the November assessment.

## 2. Exact sufficient condition

Assume the required OS reconstruction is available in a selected phase. Let its normalized vacuum be \(\Omega\), its Hamiltonian satisfy \(H\ge0\), and let \(\mathcal K=\Omega^\perp\). Assume also that this selected phase has a unique zero-energy vacuum,
\(\ker H=\operatorname{span}\{\Omega\}\). This is distinct from uniqueness across
infinite-volume subsequences. For a fixed physical \(\tau>0\), define

\[
T=e^{-\tau H}|_{\mathcal K}.
\]

It is a positive self-adjoint contraction. A mass gap of at least \(m>0\) is equivalent to

\[
\|T\|\le e^{-m\tau}<1.
\tag{1}
\]

Choose centered, positive-time field words whose reconstructed vectors \(\psi_1,\ldots,\psi_k\) span a finite-dimensional subspace. Remove null or dependent vectors. Write

\[
(G_n)_{ij}=\langle\psi_i,T^n\psi_j\rangle,\qquad n=0,1,2,
\]

and let \(P\) project onto their span, \(Q=1-P\). In its orthonormalized basis,

\[
A=G_0^{-1/2}G_1G_0^{-1/2},\qquad
BB^*=G_0^{-1/2}G_2G_0^{-1/2}-A^2,
\tag{2}
\]

where \(A=PTP\), \(B=PTQ\) and \(D=QTQ\) are the blocks of \(T\). Formula (2) follows by inserting \(P+Q\) into \(PT^2P\); it is an identity, not an approximation.

Suppose one can prove

\[
\|A\|\le a<1,\quad \|B\|\le b,\quad \|D\|\le d<1.
\]

For \(u\in P\mathcal K\), \(v\in Q\mathcal K\), Cauchy–Schwarz bounds the quadratic form of \(T\) by

\[
a\|u\|^2+2b\|u\|\|v\|+d\|v\|^2.
\]

Diagonalizing this two-by-two form therefore proves

\[
\|T\|\le q:=\frac{a+d+\sqrt{(a-d)^2+4b^2}}2.
\tag{3}
\]

In particular,

\[
b^2<(1-a)(1-d)\quad\Longrightarrow\quad
m\ge-\tau^{-1}\log q>0.
\tag{4}
\]

This gives a concrete finite-observable/complement interface. The first two bounds can be certified from three Euclidean Gram matrices with rigorous errors. The last bound is an independent estimate on **every state omitted from the dictionary**. No finite-dimensional diagonalization establishes it.

To obtain this certificate from lattice approximants, \(\tau\) must stay fixed in physical units, and the same constants must hold through ultraviolet and volume limits for a family whose centered matrix elements converge to a dense set in the chosen OS space. On that dense set the positive quadratic-form inequality passes to the limit and extends by continuity. The reported local compactness bounds do not supply the required estimate on \(QTQ\).

## 3. Exact obstruction to closing the complement from finite data

Here is a counterexample to the inference being tested. It is an elementary spectral-semigroup model, **not** a counterexample to four-dimensional Yang–Mills or its proposed construction.

For a probability measure \(\mu\) on \((0,1)\), define

\[
C_\mu(t)=\int_0^1 x^{t/\tau}\,d\mu(x),\qquad
H=-\tau^{-1}\log x\quad\text{on }L^2(\mu).
\tag{5}
\]

The spectral kernel is reflection positive: for arbitrary complex coefficients and \(t_i\ge0\),

\[
\sum_{ij}\overline c_i c_j C_\mu(t_i+t_j)
=\int\left|\sum_j c_jx^{t_j/\tau}\right|^2d\mu(x)\ge0.
\]

Adjoin a separate vacuum of energy zero if desired. Neither measure below has an atom at \(x=1\), so the gapless example does not get its zero gap by adding a second vacuum.

Take

\[
\mu_{\rm g}=\tfrac13(\delta_{1/4}+\delta_{1/2}+\delta_{3/4})
\]

and

\[
\mu_{0}=\tfrac{59}{192}\delta_{1/4}
+\tfrac5{12}\delta_{1/2}
+\tfrac{41}{192}\delta_{3/4}
+\tfrac14\mathbf1_{[3/4,1]}(x)\,dx.
\tag{6}
\]

All weights are positive and both total masses equal one. Exact integration gives, for **both** measures,

\[
\bigl(C(0),C(\tau),C(2\tau)\bigr)
=\left(1,\tfrac12,\tfrac7{24}\right).
\tag{7}
\]

The first model has gap \(\log(4/3)/\tau\). The second has spectrum arbitrarily close to zero and

\[
C_{\mu_0}(t)
=\sum_{j=1}^3w_jx_j^{t/\tau}
+\frac{1-(3/4)^{1+t/\tau}}{4(1+t/\tau)}
\sim\frac\tau{4t}.
\tag{8}
\]

Thus finite exact time samples, their positive Gram matrices, and the corresponding finite compression do not decide whether a gap exists. In the one-vector dictionary both have \(a=1/2\) and \(b^2=1/24\). The strict condition (4) would require an independently proved \(d<11/12\). The gapless model instead has \(\|QTQ\|=1\): compressing away one vector cannot remove the continuous spectral support approaching one. This can also be proved directly by choosing normalized vectors of zero \(\mu_0\)-mean supported in \((1-\epsilon,1)\); their transfer Rayleigh quotients are at least \(1-\epsilon\).

The example is not restricted to three samples. For any finite \(K\), select \(K+1\) distinct nodes \(0<x_j\le q<1\) with positive weights. Let \(L_j\) be their degree-\(K\) Lagrange polynomials. Add a small positive measure \(\epsilon\nu\) with support reaching one but no atom there, and replace each old weight \(w_j\) by

\[
w_j-\epsilon\int L_j(x)d\nu(x).
\]

For sufficiently small \(\epsilon>0\), all old weights stay positive; Lagrange interpolation preserves \(\int x^k d\mu\) exactly for \(0\le k\le K\). The new measure is gapless. Equation (6) is the explicit \(K=2\) instance with \(\nu\) uniform on \([3/4,1]\) and \(\epsilon=1/16\).

## 4. Where the route could continue, and what it has not achieved

The useful remaining target is a **uniform physical-scale estimate on \(QTQ\)**, or an all-state coercive estimate implying it, together with the cross-block bound in (2). This estimate must control weakly visible low-energy states, not only selected glueball or trace correlators. The exact example demonstrates why increasing a finite dictionary without an estimate on its complement cannot be promoted to a proof.

The unrefereed lattice source in the catalogue already describes a conditional Dobrushin–Shlosman criterion on a cube of fixed physical size. Its record explicitly says the missing steps include a bound off the small-field chart on every fiber and composition across scales. It also explicitly identifies the erroneous inference of a global gap from one observable in another proposed proof. Those warnings are close prior art for the obstruction considered here; they prevent a novelty claim for the general lesson. I read the record description, not its full 52.9 MB archive. [4]

It would be reasonable to try to derive the complement estimate from a physical-scale block inequality, potentially allowing the finite dictionary to absorb difficult low-energy collective variables. This is a proposed interface between two proof tasks, not a verified estimate: no bound \(d<1\), no cutoff-uniform block inequality, and no controlled passage of such a bound to the proposed Yang–Mills theory were obtained. The scalar two-by-two bound is elementary operator theory; its novelty is not claimed.

Nor does a positive gap at each lattice spacing settle the issue. If a lattice transfer ratio has \(m_{\rm lattice}(a)=-\log(\lambda_1/\lambda_0)>0\), then its physical gap is \(m_{\rm lattice}(a)/a\). The example \(m_{\rm lattice}(a)=a^2\) is positive at every cutoff but tends to zero in physical units. A fixed-spacing result must therefore be supplemented by the correct scaling estimate.

Finally, every finite perturbative order leaves nonperturbative functions undetermined: \(e^{-c/g^2}=o(g^N)\) for every finite \(N\) as \(g\downarrow0\). This elementary fact does not prove that the proposed construction has different possible gaps. It explains why one cannot identify a uniform infrared transfer bound with the assessment's finite-order ultraviolet matching statement.

**Outcome:** the attempted finite-data closure fails by an exact counterexample. Equations (2)–(4) isolate a sufficient repair and its missing all-state estimate. PC-141 remains open in this work, including the separate perturbative-identification checks described in its latest assessment.

## Verification

`verify_transfer.py` checks the measures, exact matching moments, general-example interpolation coefficients, complement compression of the three-atom model, and conditional certificate. `transfer_results.json` and `verification_stdout.txt` contain its actual successful run. No Yang–Mills simulation, Lean rebuild, or continuum-limit calculation was performed.

## Sources actually opened

1. Yang–Mills group, *OpenAI Yang–Mills: November assessment*, dated 25 November 2026. Full PDF downloaded and its complete extracted text read: <https://raw.githubusercontent.com/yang-mills-group/submissions/main/docs/assessments/november-4-assessment.pdf>.
2. Submission index, read in the web tool, including review provenance and dated table: <https://github.com/yang-mills-group/submissions>.
3. *Validation of the OpenAI Yang–Mills construction*, 10 November 2026 release companion. Full PDF downloaded; introductory summary and sections 4–7, especially Theorem 5.1 and trace asymptotic, read for this task: <https://raw.githubusercontent.com/yang-mills-group/YM/main/docs/assessment-1.pdf>.
4. *Mass Gap of Four-Dimensional Lattice Yang–Mills Theory for Every Compact Simple Group*, Zenodo version 4.21.0. Record description read; archive not read: <https://zenodo.org/records/23823141>.
5. Clay problem page, read; lists the problem as unsolved: <https://www.claymath.org/millennium/yang-mills-the-maths-gap/>. Official statement downloaded and extracted: <https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf>.

The catalogue's arXiv 2606.19362 abstract was attempted but inaccessible in the web tool; no claims here are attributed to an unread version. The linked updated informal manuscript's GitHub wrapper was opened, but its full contents were not read. The Zenodo newer-version link failed in the web tool; the claims above are deliberately limited to the exact catalogue-linked record.
