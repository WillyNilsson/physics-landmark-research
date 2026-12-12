import Mathlib

open scoped BigOperators

namespace PartialExploration004

/-- A positive-contraction row's squared off-diagonal mass can be charged
    against either the occupied or the unoccupied diagonal budget. -/
theorem row_budget (x c : ℝ) (hx : 0 ≤ x) (hx1 : x ≤ 1)
    (hc : c ≤ x*(1-x)) : c ≤ x ∧ c ≤ 1-x := by
  constructor
  · nlinarith [sq_nonneg x]
  · nlinarith [sq_nonneg (1-x)]

/-- Complete the square for a pair of Fourier modes with positive total cost. -/
theorem pair_square (s b x : ℝ) (hs : 0 < s) :
    2*b*x-s*x^2 ≤ b^2/s := by
  apply (le_div_iff₀ hs).2
  nlinarith [sq_nonneg (s*x-b)]

/-- Rank-independent finite pair budget: no bound on the number of pairs. -/
theorem finite_pair_budget {ι : Type*} (I : Finset ι) (s b x : ι → ℝ)
    (hs : ∀ i ∈ I, 0 < s i) :
    (∑ i ∈ I, (2*b i*x i-s i*(x i)^2)) ≤
      ∑ i ∈ I, (b i)^2/s i := by
  exact Finset.sum_le_sum (fun i hi => pair_square (s i) (b i) (x i) (hs i hi))

/-- The diagonal loss dominates the row-weighted coherence. -/
theorem weighted_row_budget {ι : Type*} (I : Finset ι)
    (d t c : ι → ℝ) (hd : ∀ i ∈ I, 0 ≤ d i)
    (hct : ∀ i ∈ I, c i ≤ t i) :
    (∑ i ∈ I, d i*c i) ≤ ∑ i ∈ I, d i*t i := by
  exact Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (hct i hi) (hd i hi))

/-- Exact rational checks on the final maxima of eight rational certificates.
    The integral majorization and generation of those maxima are separate. -/
theorem threshold_171 :
    (5*(740963383448440451/3735552000000000000 : ℚ))^2 < 99999/100000 := by norm_num
theorem threshold_173 :
    (5*(221371286534308293/1133772800000000000 : ℚ))^2 < 999/1000 := by norm_num
theorem threshold_175 :
    (5*(4453563247341237/22937600000000000 : ℚ))^2 < 199/200 := by norm_num
theorem threshold_178 :
    (5*(111261096219349517/583270400000000000 : ℚ))^2 < 99/100 := by norm_num
theorem threshold_180 :
    (5*(70538674813073/368640000000000 : ℚ))^2 < 49/50 := by norm_num
theorem threshold_185 :
    (5*(18428069406678731/96993280000000000 : ℚ))^2 < 19/20 := by norm_num
theorem threshold_190 :
    (5*(4627605828716027/24903680000000000 : ℚ))^2 < 9/10 := by norm_num
theorem threshold_195 :
    (5*(1545518181073193864077/8519680000000000000000 : ℚ))^2 < 17/20 := by norm_num

theorem long_period_example_margin :
    (5*(24/125+9/5000 : ℚ))^2 < 49/50 := by norm_num

theorem three_mode_region : (171/100 : ℚ)^2 < 3 := by norm_num

end PartialExploration004

#print axioms PartialExploration004.row_budget
#print axioms PartialExploration004.pair_square
#print axioms PartialExploration004.finite_pair_budget
#print axioms PartialExploration004.weighted_row_budget
#print axioms PartialExploration004.threshold_171
#print axioms PartialExploration004.threshold_173
#print axioms PartialExploration004.threshold_175
#print axioms PartialExploration004.threshold_178
#print axioms PartialExploration004.threshold_180
#print axioms PartialExploration004.threshold_185
#print axioms PartialExploration004.threshold_190
#print axioms PartialExploration004.threshold_195
#print axioms PartialExploration004.long_period_example_margin
#print axioms PartialExploration004.three_mode_region
