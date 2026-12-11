# An exact charge-sensitive CP invariant at every Euclidean momentum

**Result and limit.** The aligned strong-CP mass texture does not make every new-gauge flavor contraction real. We derive an exact resolvent invariant for arbitrary positive masses and identify all charge assignments in the stated three-charge family that make it vanish identically. Only universal right-handed charge does so, provided the displayed CP spurion is nonzero. No nontrivial linear combination of this model's two extra generators has that property. This closes an algebraic protection question; it does **not** calculate a two-loop amplitude or the physical strong angle.

Willy Nilsson directed the project. ChatGPT performed the derivation, implementation and internal cross-review. The gauge danger itself is established prior art; the result here is the explicit mass-texture calculation and its all-momentum classification.

## 1. Active block and invariant

The third light down state is a spectator in the singlet mixing. The active block of the round004/005 six-state matrix is

$$
M=\begin{pmatrix}
m_1&0&0&0&0\\
0&m_2&0&0&0\\
0&0&M_D&-u&iu\\
f&0&0&M_F&0\\
0&f&0&0&M_F
\end{pmatrix},\qquad
H=MM^\dagger .
$$

All six parameters are real and positive. Write $U$ for the up-Yukawa spurion $H_u=Y_uY_u^\dagger$ on the two light-left rows, with zeros on the other rows. Its diagonal entries do not contribute to the imaginary trace. The full third-family entries of $H_u$ also give zero because the corresponding down row is a decoupled spectator. Let $h=(H_u)_{12}$ be real, as in the CP-symmetric input basis.

Consider

$$
Q_R=\operatorname{diag}(q,q,d,t,t),\qquad
I(z)=\operatorname{Im}\operatorname{Tr}
\left[U(z1+H)^{-1}M Q_R M^{-1}\right],\quad z>0.
$$

Under independent weak-basis changes $M\mapsto LMR^\dagger$, $U\mapsto LUL^\dagger$, $Q_R\mapsto RQ_RR^\dagger$, every factor in the trace transforms by the same left similarity. The trace is consequently basis invariant. Complex conjugation of the flavor data reverses its imaginary part. Thus this is a CP-odd invariant, rather than a phase of a selected matrix entry.

Define the mass-dimension-four prefactor

$$
I_* = f^2u^2h\left(\frac{m_2}{m_1}-\frac{m_1}{m_2}\right).
$$

The exact answer is

$$
\boxed{I(z)=\frac{I_*\,z\big[(d-t)(z+f^2)+(d-q)M_F^2\big]}
{\det(z1+H)}}. \tag{1}
$$

The denominator is strictly positive for $z>0$: $H=MM^\dagger$ is positive definite because $\det M=m_1m_2M_DM_F^2\ne0$. Equation (1) keeps every light and heavy mass, including the inverse light masses in the determinant-phase contraction.

## 2. Derivation by two Schur complements

Put

$$
p_i=z+m_i^2,\quad
b_i=z+M_F^2+f^2-\frac{m_i^2f^2}{p_i},\quad
D_i=p_i b_i=(z+M_F^2)(z+m_i^2)+f^2z,
$$

$$
S=z+M_D^2+2u^2-u^2M_F^2(b_1^{-1}+b_2^{-1}).
$$

Eliminating the two light rows and then the two messenger rows gives

$$
\det(z1+H)=p_1p_2b_1b_2S
=(z+M_D^2+2u^2)D_1D_2-u^2M_F^2(p_1D_2+p_2D_1). \tag{2}
$$

The charge similarity is explicitly

$$
M Q_R M^{-1}=
\begin{pmatrix}
q&0&0&0&0\\
0&q&0&0&0\\
-(d-t)uf/(M_Fm_1)&i(d-t)uf/(M_Fm_2)&d&(d-t)u/M_F&-i(d-t)u/M_F\\
(q-t)f/m_1&0&0&t&0\\
0&(q-t)f/m_2&0&0&t
\end{pmatrix}. \tag{3}
$$

The two off-diagonal light entries of the product with the resolvent contribute the numerator

$$
f^2u^2h\left\{
(d-t)\left(\frac{m_2}{m_1}D_1-\frac{m_1}{m_2}D_2\right)
+(q-t)M_F^2\left(\frac{m_1}{m_2}p_2-\frac{m_2}{m_1}p_1\right)
\right\}.
$$

Terms proportional to $q m_1m_2$ cancel between the two entries. Substituting $D_i,p_i$ reduces this expression to the numerator in (1). The accompanying program constructs the full symbolic Schur inverse, verifies its product with $z1+H$, and checks this trace identity without using numerical mass values.

## 3. Which charges eliminate the whole family?

Assume $I_*\ne0$. Vanishing for every $z>0$ requires the numerator polynomial to vanish identically:

$$
d-t=0,\qquad (d-t)f^2+(d-q)M_F^2=0.
$$

Since $M_F\ne0$, this is equivalent to

$$
\boxed{q=d=t.} \tag{4}
$$

There are expected degenerate exceptions if $h=0$, $m_1=m_2$, $f=0$ or $u=0$. Those remove this particular CP spurion and are not the nondegenerate benchmark being tested.

For the actual right-handed generator $aA+bT$, the charges are $(q,d,t)=(a,a+b,0)$. Equations (4) then force $a=b=0$. The following three cases make the obstruction concrete:

| Generator | $(q,d,t)$ | Resolvent numerator divided by $I_*z$ |
| --- | --- | --- |
| $A$ | $(1,1,0)$ | $z+f^2$ |
| $T$ | $(0,1,0)$ | $z+f^2+M_F^2$ |
| $A-T$ | $(1,0,0)$ | $-M_F^2$ |

The large-$z$ expansion starts with

$$
\operatorname{ImTr}(U M Q_R M^{-1})=0,\qquad
\operatorname{ImTr}(U H M Q_R M^{-1})=0,
$$

$$
\operatorname{ImTr}(U H^2 M Q_R M^{-1})=(d-t)I_*.
$$

Choosing $A-T$ therefore cancels the first nonzero polynomial moment, but its next moment is exactly $M_F^2I_*$. Such a choice cannot establish a zero for a general propagator kernel. This is a useful counterexample to proving protection from only one term of a heavy-mass expansion.

There is a further sign result. For $A$ and $T$, $I(z)$ has the sign of $I_*$ at every $z>0$. If a matrix function has a convergent Stieltjes representation

$$
F(H)=\int_0^\infty \frac{d\mu(s)}{s1+H},\qquad d\mu\ge0,
$$

with nonzero weight on $(0,\infty)$, its analogous invariant is nonzero with the same sign. This is a theorem for that function class. A complete gauge-loop kernel has not been shown to belong to it; numerator tensors, counterterms and different graphs can supply signed combinations.

## 4. Goldstone identities and upstream gauge charges

The left generator has the form $Q_L=\operatorname{diag}(q_L,q_L,d_L,t_L,t_L)$ and commutes with $U$. Since $UQ_L$ and $(z1+H)^{-1}$ are Hermitian,

$$
\operatorname{ImTr}[U(z1+H)^{-1}Q_L]=0.
$$

It follows that the charge-mismatch matrix occurring in broken-gauge Ward identities obeys

$$
\operatorname{ImTr}\left[U(z1+H)^{-1}
\left(Q_L-MQ_RM^{-1}\right)\right]=-I(z). \tag{5}
$$

Thus replacing a gauge charge by its Goldstone charge mismatch does not algebraically remove the allowed CP structure. Equation (5) does **not** establish that the Goldstone and vector amplitudes add rather than cancel: their coefficients and momentum dependence still have to be calculated together.

Likewise, a pure $T$ boson does not couple to the original Standard Model doublet/up rows. A two-loop graph that needs an upstream gauge endpoint carries that additional coupling, which is absent for pure $T$ before gauge mixing. The invariant in (1) contains the right-handed charge only. Actual mass-eigenstate vectors have coefficients set by the scalar vevs, couplings and real kinetic mixing. Those facts must be included in any amplitude calculation.

## 5. Benchmark and its practical interpretation

Using the displayed round005 real Yukawa input and $M_F=10^5\,\mathrm{GeV}$, $f/M_F=0.1$, the invariant is

$$
\frac{I_*}{M_F^4}=-3.7555590353694973\times10^{-8}.
$$

The comparison points $(M_F,\epsilon)=(10^6\,\mathrm{GeV},0.1)$ and $(10^6\,\mathrm{GeV},0.05)$ give $-3.42256\times10^{-10}$ and $-3.40621\times10^{-10}$ respectively. These are polynomial moments, **not strong-angle estimates**. The exact resolvent can be much larger at small momentum because its denominator contains the physical light and heavy scales. Multiplying the displayed moment by a guessed loop factor would not constitute a reliable bound on $\bar\theta$.

At fixed effective Nelson–Barr mixing and fixed $\epsilon$, the moment scales approximately as $M_F^{-2}$ when $M_F\gg u$. The lower messenger scale that improves the radial hierarchy need not improve every gauge-sensitive flavor quantity. The remaining gauge calculation is therefore a real test of the preferred branch, not an optional refinement.

## 6. Prior work and remaining matching problem

Schwichtenberg, Tremper and Ziegler's *A grand-unified Nelson–Barr model* (2018), section 4.2, already exhibits a two-loop heavy-gauge/up-Higgs contribution with an inverse down-Yukawa flavor contraction. It establishes that such a gauge danger is known in Nelson–Barr models. Its mass hierarchy and charge matrices differ from ours, so its estimate cannot be imported as our coefficient. [Primary article](https://link.springer.com/article/10.1140/epjc/s10052-018-6388-6).

The next required calculation is the complete new-vector/Higgs set, its Goldstone and counterterm partners, full mass-block matching, and direct topological matching where relevant. One must retain the actual vector and scalar masses. The scalar Ward cancellation in the separate matching directory does not cover these gauge graphs.

## Verification

`verify_charge_resolvent.py` checks the symbolic inverse and numerator; moments through the first nonzero term; the exact $A-T$ next moment; the universal-charge classification; and the Goldstone mismatch identity. It also checks 24 arbitrary-mass cases, independent left/right unitary basis changes, and CP conjugation, enforcing an absolute residual bound of $3\times10^{-12}$. It reports the verified bound instead of platform-specific BLAS roundoff. A separate agent independently checked the closed formula at four exact rational mass/momentum points and four charge choices. This is internal computational cross-review, not external acceptance.
