import Mathlib
open scoped BigOperators

namespace PartialExploration008

/-- Strengthened moment tangent, after writing the variables as squares. -/
theorem power_tangent_identity (b c : ℝ) :
    2*c^5-2*b^5-5*b^3*(c^2-b^2)-3*b*(c^2-b^2)^2 =
      c^2*(c-b)^2*(2*c+b) := by ring

theorem power_tangent (b c : ℝ) (hb : 0 ≤ b) (hc : 0 ≤ c) :
    2*b^5+5*b^3*(c^2-b^2)+3*b*(c^2-b^2)^2 ≤ 2*c^5 := by
  have h : 0 ≤ c^2*(c-b)^2*(2*c+b) := by positivity
  linarith only [power_tangent_identity b c, h]

/-- Passing from the centered moment inequality to a variance bound. -/
theorem variance_from_tangent (b m q M : ℝ) (hb : 0 < b)
    (hbM : b^2 ≤ M) (hq : m^2 ≤ q)
    (h : 3*(q-2*b^2*m+b^4) ≤ 5*b^2*(b^2-m)) :
    3*(q-m^2) ≤ 5*M*(b^2-m) := by
  have hc : 0 ≤ q-2*b^2*m+b^4 := by
    nlinarith only [hq, sq_nonneg (b^2-m)]
  have hd : 0 ≤ b^2-m := by
    by_contra! hn
    have hh := mul_neg_of_pos_of_neg (pow_pos hb 2) hn
    linarith only [hh, h, hc]
  have hh := mul_nonneg (sub_nonneg.mpr hbM) hd
  nlinarith only [h, hh, sq_nonneg (b^2-m)]

/-- Complete the square for an aggregate Fourier coupling. -/
theorem compression_square (D a z : ℝ) (hD : 0 < D) :
    2*a*z-D*z^2 ≤ a^2/D := by
  apply (le_div_iff₀ hD).2
  nlinarith only [sq_nonneg (D*z-a)]

theorem example_depth_and_gap :
    (1:ℚ)-(1/6+1/2+1/12+1/32) = 7/32 ∧
    1+(1/6+1/2+1/12+1/32) < 2 ∧
    (8-3/2:ℚ)^2-2 = 161/4 ∧
    (3/2:ℚ)^2 > 2 := by norm_num

theorem example_moment_margin :
    ((3/10:ℚ)-4/161)/8-1/32 = 81/25760 := by norm_num

theorem example_ratio_certificate :
    (1-81/51520:ℚ)^5 < (9961/10000)^2 := by norm_num

/-- The nonnegative density-gradient (Fisher) mixing deficit. -/
theorem fisher_identity (x y a b : ℝ) (hx : 0 < x) (hy : 0 < y) :
    a^2/x+b^2/y-(a+b)^2/(x+y) =
      (y*a-x*b)^2/(x*y*(x+y)) := by
  field_simp [ne_of_gt hx, ne_of_gt hy, ne_of_gt (add_pos hx hy)] <;> ring

theorem fisher_convex_two (x y a b : ℝ) (hx : 0 < x) (hy : 0 < y) :
    (a+b)^2/(x+y) ≤ a^2/x+b^2/y := by
  have h : 0 ≤ (y*a-x*b)^2/(x*y*(x+y)) := by positivity
  linarith only [fisher_identity x y a b hx hy, h]

/-- Elementary phase-space comparison on either side of the Fermi surface. -/
theorem bathtub_inside (e r f : ℝ) (he : e ≤ r) (hf : f ≤ 1) :
    0 ≤ (e-r)*(f-1) :=
  mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr he) (sub_nonpos.mpr hf)

theorem bathtub_outside (e r f : ℝ) (he : r ≤ e) (hf : 0 ≤ f) :
    0 ≤ (e-r)*f := mul_nonneg (sub_nonneg.mpr he) hf

end PartialExploration008

#print axioms PartialExploration008.power_tangent_identity
#print axioms PartialExploration008.power_tangent
#print axioms PartialExploration008.variance_from_tangent
#print axioms PartialExploration008.compression_square
#print axioms PartialExploration008.example_depth_and_gap
#print axioms PartialExploration008.example_moment_margin
#print axioms PartialExploration008.example_ratio_certificate
#print axioms PartialExploration008.fisher_identity
#print axioms PartialExploration008.fisher_convex_two
#print axioms PartialExploration008.bathtub_inside
#print axioms PartialExploration008.bathtub_outside
