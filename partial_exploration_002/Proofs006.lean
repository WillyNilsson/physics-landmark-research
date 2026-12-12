import Mathlib

open scoped BigOperators

namespace PartialExploration006

/-- On the zero energy surface, the two coordinate expressions for
    the Hamilton vector fields are related by a positive time change. -/
theorem jacobi_position (U p : ℝ) (hU : 0 < U) :
    2 * U * (p / U) = 2 * p := by
  field_simp [ne_of_gt hU] <;> ring

theorem jacobi_momentum (U p2 dU : ℝ) (hU : 0 < U) (hp : p2 = U) :
    2 * U * (p2 * dU / (2 * U^2)) = dU := by
  rw [hp]
  field_simp [ne_of_gt hU] <;> ring

/-- Second-order WKB residual vanishes for the chosen coefficient. -/
theorem wkb_residual (p pp ppp : ℝ) (hp : p ≠ 0) :
    2*p*(-ppp/(4*p^2)+3*pp^2/(8*p^3)) +
      ppp/(2*p)-3*pp^2/(4*p^2) = 0 := by
  field_simp [hp] <;> ring

/-- Algebraic integrated version of a signed kink smoothing kernel.
    The polynomial (t+R)^2/2 is the integral of (t-r)_+ over [-R,R]
    for t in that interval. The integration step is not formalized here. -/
theorem kink_moment_budget {ι : Type*} (I : Finset ι) (w t : ι → ℝ)
    (R : ℝ) (h0 : (∑ i ∈ I, w i) = 1)
    (h1 : (∑ i ∈ I, w i*t i) = 0) :
    (∑ i ∈ I, w i*(t i+R)^2/2) - R^2/2 =
      (∑ i ∈ I, w i*(t i)^2)/2 := by
  have hterm : ∀ i, w i*(t i+R)^2/2 =
      (w i*(t i)^2)/2 + R*(w i*t i) + (R^2/2)*w i := by
    intro i
    ring
  simp only [hterm, Finset.sum_add_distrib, ← Finset.sum_div, ← Finset.mul_sum,
    h0, h1, mul_zero, mul_one, add_zero] <;> ring

/-- Convex one-sided slopes cannot straddle a strict maximum of the
    scale-weighted trace with different values. -/
theorem one_sided_stationarity (s F l r : ℝ) (hs : 0 < s)
    (hlr : l ≤ r) (hl : 0 ≤ s*l + (3/2)*F)
    (hr : s*r+(3/2)*F ≤ 0) :
    s*l = -(3/2)*F ∧ s*r = -(3/2)*F := by
  have h : s*l ≤ s*r := mul_le_mul_of_nonneg_left hlr hs.le
  constructor <;> linarith

theorem dilation_energy_split (T K V : ℝ) (hK : K = (3/2)*T)
    (hT : T = V-K) : V = (5/2)*T := by linarith

theorem integrated_weyl_coefficient : -(1/4:ℚ)+1/12+1/12 = -1/12 := by norm_num
theorem gradient_coefficient : (1/12:ℚ)*(2/8)*(1/2) = 1/96 := by norm_num

theorem nonseparable_example :
    (1:ℚ)-(1/5+3/20+1/10+1/5) = 7/20 ∧
    1+(1/5+3/20+1/10+1/5) = 33/20 ∧
    ((1/5:ℚ)^2+(3/20)^2+(1/10)^2+3*(1/5)^2)/2 = 77/800 := by norm_num

theorem example_margin : (33/20:ℚ) < (13/10)^2 ∧
    (77/1000000:ℚ) < (77/800)/(96*10*(13/10)) := by norm_num

end PartialExploration006

#print axioms PartialExploration006.jacobi_position
#print axioms PartialExploration006.jacobi_momentum
#print axioms PartialExploration006.wkb_residual
#print axioms PartialExploration006.kink_moment_budget
#print axioms PartialExploration006.one_sided_stationarity
#print axioms PartialExploration006.dilation_energy_split
#print axioms PartialExploration006.integrated_weyl_coefficient
#print axioms PartialExploration006.gradient_coefficient
#print axioms PartialExploration006.nonseparable_example
#print axioms PartialExploration006.example_margin
