# Exact regulated nonlinear source: what resummation does and does not fix

**Round 006, 11 December 2026.** The original square-root source can be evaluated exactly at its Gaussian point using a positive finite-regulator covariance. This supplies a bounded test of the proposed resummation repair. It does not specify the renormalized composite operator, the original foliation contour, or the effective action away from that Gaussian point. No controlled completion of the original vacuum model follows from the calculation.

## 1. The source that remained problematic

In the earlier softened theory, write the local scalar terms as

$$
 F=-\frac N2X^2+A X+\text{constant},
 \qquad X=\sqrt{(\partial Y)^2}.
$$

At $A=0$, the oscillator field is Gaussian at a fixed metric and fixed rigid coefficients. In the Euclidean action, the linear source is $-AX$, and the previous variable $D$ obeys $\partial_D A=-\eta$. Thus a first derivative of the effective potential inserts the nonlinear operator:

$$
 \frac{U_D}{\eta}=L\langle X\rangle.
 \tag{1}
$$

An exactly Gaussian **vacuum determinant** at $A=0$ therefore did not make its global source classical. The scalar two-loop derivative found in round 005 was a complete single composite insertion at that point; cubic-sunset diagrams proportional to $A^2$ have zero first derivative there.

With zero-winding contributions subtracted in that calculation, the derivative contractions were

$$
 \langle\partial_\mu\pi\partial_\nu\pi\rangle_w
 =a_w\delta_{\mu\nu},\qquad
 \langle\pi_y^2\rangle_w=b_w=-4a_w,
 \qquad a_w=\frac C{NL^5},
 \quad C=\frac{3\zeta(5)}{4\pi^2}.
 \tag{2}
$$

The normal winding contraction is negative. It is a subtracted contraction, not the covariance of a probability distribution. A probabilistic resummation may not substitute $a_w,b_w$ alone into a real Gaussian expectation.

For reference, the formal source expansion in $a_*=C/(NL^3)$ begins

$$
 \frac{U_D}{\eta}=1+2a_*-11a_*^2+180a_*^3+\cdots.
 \tag{3}
$$

At the old small-pair point $a_*=0.4$, the successive displayed corrections are $+0.8,-1.76,+11.52$. The earlier obstruction to a small loop expansion remains; resumming a different bare operator does not erase it.

## 2. A positive regulated covariance

Work on a fixed flat Euclidean $\mathbb R^4\times S^1_L$ and set the background norm $v_0=1/L$. Define the proper-time regulated propagator explicitly by

$$
 G_\Lambda=\frac1N\int_{1/\Lambda^2}^{\infty}ds\,e^{-s\Delta},
 \qquad \Delta=-\partial^2.
 \tag{4}
$$

It is a positive covariance. This observation is not a claim that a nonlocal proper-time regulator satisfies reflection positivity at finite cutoff.

Let $a$ be each of the four tangent derivative variances and $b$ the normal derivative variance. Poisson summation of the circle gives

$$
 a=a_\infty+a_w(\Lambda),\qquad
 b=a_\infty+b_w(\Lambda),\qquad
 a_\infty=\frac{\Lambda^5}{5N(4\pi)^{5/2}},
 \tag{5}
$$

$$
 a_w(\Lambda)=\frac C{NL^5}[1-f_W(r)],
$$

$$
 b_w(\Lambda)=\frac C{NL^5}[-4-f_W(r)+f_Q(r)],
 \qquad r=\Lambda L,
 \tag{6}
$$

where

$$
 f_W(r)=\frac{1}{\Gamma(5/2)\zeta(5)}
 \sum_{w\geq1}\frac{\Gamma(5/2,w^2r^2/4)}{w^5},
$$

$$
 f_Q(r)=\frac{2}{\Gamma(5/2)\zeta(5)}
 \sum_{w\geq1}\frac{\Gamma(7/2,w^2r^2/4)}{w^5}.
 \tag{7}
$$

The uncompactified contribution in (5) follows from $\int ds\,(4\pi s)^{-5/2}/(2Ns)$. In the winding normal derivative, the extra term $-w^2L^2/(4s^2)$ produces the second line of (6). The total $a,b$, rather than their subtracted parts, enter the Gaussian integral.

## 3. Exact Gaussian composite integral

Let the four tangent components have independent variance $a$, and let the normal component have variance $b$ and mean $v_0$. For $a,b\geq0$,

$$
 \boxed{
 \mathcal E(a,b,v_0)=\frac1{2\sqrt\pi}
 \int_0^\infty\frac{dt}{t^{3/2}}
 \left[1-
 \frac{\exp[-v_0^2t/(1+2bt)]}
 {(1+2at)^2\sqrt{1+2bt}}\right]
 }
 \tag{8}
$$

is exactly the expected Euclidean gradient norm. It follows from the Laplace representation of a square root and the five elementary Gaussian integrals. There is no field-amplitude expansion in (8).

The numerical implementation sets $t=u^2$, evaluates the difference using `expm1`, and checks two independent limits. For $a=b=\sigma^2$, (8) equals the noncentral-chi mean

$$
 \sqrt2\sigma\frac{\Gamma(3)}{\Gamma(5/2)}
 {}_1F_1\left(-\frac12;\frac52;-\frac{v_0^2}{2\sigma^2}\right).
 \tag{9}
$$

For $a=0,b=\sigma^2$, it equals the folded-normal mean

$$
 \sigma\sqrt{\frac2\pi}e^{-v_0^2/(2\sigma^2)}
 +v_0\operatorname{erf}\left(\frac{v_0}{\sqrt2\sigma}\right).
 \tag{10}
$$

The verifier agrees with both formulas to more than forty decimal places and also checks the zero-variance limit.

At $L=1$, $N=2C/0.8=0.196992651567597\ldots$, define the **bare regulated difference**

$$
 \delta\mathcal E_\Lambda=
 \mathcal E(a_\infty+a_w,a_\infty+b_w,1)
 -\mathcal E(a_\infty,a_\infty,1).
 \tag{11}
$$

The resulting table is:

| $\Lambda L$ | Bare compact mean $\langle X\rangle$ | Bare compact-minus-uncompact difference |
|---:|---:|---:|
| 3 | 1.85602902656851 | 0.146099397593885 |
| 5 | 5.16422200929396 | 0.0100334305621355 |
| 8 | 16.4301373017413 | $2.32838595888629\times10^{-6}$ |
| 10 | 28.6698746242486 | $2.97772715698289\times10^{-8}$ |
| 20 | 162.094739456516 | $5.05456602597575\times10^{-12}$ |

The total covariance is positive in every row. The sums in (7) are truncated at winding twenty with a positive incomplete-gamma bound on the remainder; in these rows that remainder is below $10^{-400}$.

## 4. A rigorous large-cutoff bound

The small values in the last column are not just a numerical cancellation. Couple the compact and uncompactified Gaussian vectors to the same five independent unit normals. The Euclidean norm is a 1-Lipschitz function. Applying this fact and then Cauchy–Schwarz gives

$$
 |\delta\mathcal E_\Lambda|\leq
 \sqrt{4(\sqrt{a_\infty+a_w}-\sqrt{a_\infty})^2
 +(\sqrt{a_\infty+b_w}-\sqrt{a_\infty})^2}.
 \tag{12}
$$

The finite winding parts remain bounded as $\Lambda\to\infty$, while $a_\infty\propto\Lambda^5$. The right-hand side therefore tends to zero. Meanwhile the bare norm itself grows as $\sqrt{a_\infty}$, hence as $\Lambda^{5/2}$.

This establishes a definite fact about the specified **bare** nonlinear observable. It also shows why the proposed repair cannot simply interchange subtraction and nonlinear resummation. Subtracting zero-winding pieces in every Wick contraction and then treating the formal series (3) as a probability average is different from evaluating the positive-covariance bare operator first and subtracting two completed expectations as in (11).

## 5. Why this is not yet a renormalized source

Equation (11) is not a matching prescription for the operator appearing in the original global action. Its large-cutoff limit does not prove that the correct renormalized source correction is zero, nor that the terms in (3) should be replaced by the tiny last column.

A specified ultraviolet theory or a composite-operator renormalization condition must determine the renormalized function of the gradient and its allowed curvature terms. The square root is nonpolynomial, and its expansion around a nonzero gradient contains arbitrarily many field vertices. The scalar vacuum-energy counterterm alone does not determine all those composite insertions. Symmetries or a microscopic theory might relate the necessary matching terms, but that relation has not been constructed here.

There is a second limitation. Formula (8) is exact only at the fixed-coefficient Gaussian point $A=0$. A global integration over the source coefficient samples theories with $A\neq0$, for which the field action itself is nonlinear. The first composite derivative is tractable; the whole constrained functional has not thereby been resummed.

This distinction between a specified cutoff calculation and unknown ultraviolet matching is consistent with the cutoff-dependence issues discussed in [Asai and Sakamura, *UV sensitivity of Casimir energy*](https://arxiv.org/abs/2112.04708). That paper is context for the distinction, not a proof of (8) or of a renormalization theorem for this source. Equations (5)–(12) follow from the explicitly stated free covariance.

## 6. The original foliation domain remains an independent issue

The original Lorentzian theory required a nonvanishing spacelike gradient. The Euclidean norm integral alone does not impose that Lorentzian domain or specify a contour implementing it.

A bounded support observation makes the gap explicit. Suppose one were to propose a nondegenerate, full-support **real Gaussian derivative contour** in Lorentzian signature, with background spatial derivative $v_0$ along the circle. Consider the open set

$$
 |\partial_t\pi|>2v_0,\qquad
 |\partial_y\pi|<v_0/10,\qquad
 |\partial_i\pi|<v_0/10\quad(i=1,2,3).
$$

There,

$$
 (\partial Y)^2
 <\left[(1.1)^2+3(0.1)^2-4\right]v_0^2
 =-\frac{69}{25}v_0^2<0.
 \tag{13}
$$

A full-support real Gaussian assigns positive measure to a bounded open subset of this region. It cannot exactly be the strictly spacelike-domain prescription. Conditioning away the region changes the measure. A correct complex contour or a different ultraviolet completion could change this conclusion; neither is supplied here. This is a support statement about the proposed naive contour, not an assertion that Lorentzian quantum-vacuum time derivatives have an ordinary classical Gaussian probability law.

## 7. Result of this route

The resummation question now has a concrete answer within a specified finite regulator: the nonlinear insertion is the convergent one-dimensional integral (8), and its bare finite-size difference satisfies (12). The calculation does not produce a unique renormalized source or the original foliation contour. It therefore neither removes the previous controlled-expansion obstruction nor proves that every possible renormalized foliation model fails.

The separate quadratic replacement removes this nonlinear insertion by changing the microscopic constraint. Its exact finite-mode integral is simpler, but its sharp constraint encounters the reflection-positivity obstruction established in the companion note. Both routes remain short of a full physical solution for different, explicitly identified reasons.

## Reproducibility

Run `python verify_nonlinear_resummation.py`. The script is self-contained, checks the independent limits, bounds the winding sum, tests covariance positivity and the Lipschitz bound, and records the table in `nonlinear_resummation_results.json`. It also independently reproduces the minus-eleven quartic contraction of the formal earlier source series. No external data or earlier-round imports are required.
