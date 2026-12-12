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

/-- Full finite ordered-pair estimate from symmetric coherence entries
    and row budgets. No assumption on the number of modes or their graph. -/
theorem ordered_pair_budget {ι : Type*} [Fintype ι]
    (d t : ι → ℝ) (b z : ι → ι → ℝ)
    (hd : ∀ i, 0 < d i) (hz : ∀ i j, z i j = z j i)
    (hrow : ∀ i, (∑ j, (z i j)^2) ≤ t i) :
    (∑ i, ∑ j, b i j * z i j) - (∑ i, d i*t i) ≤
      (1/2)*(∑ i, ∑ j, (b i j)^2/(d i+d j)) := by
  have hcharge : (∑ i, d i*(∑ j, (z i j)^2)) ≤ ∑ i, d i*t i := by
    exact Finset.sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (hrow i) (hd i).le)
  have hsym : (∑ i, ∑ j, d j*(z i j)^2) = ∑ i, ∑ j, d i*(z i j)^2 := by
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro i hi
    apply Finset.sum_congr rfl
    intro j hj
    rw [hz j i]
  have henergy : (∑ i, ∑ j, (d i+d j)*(z i j)^2) =
      2*(∑ i, d i*(∑ j, (z i j)^2)) := by
    calc
      _ = (∑ i, ∑ j, d i*(z i j)^2) + (∑ i, ∑ j, d j*(z i j)^2) := by
        simp only [add_mul, Finset.sum_add_distrib]
      _ = _ := by
        rw [hsym]
        simp only [← Finset.mul_sum]
        ring
  have hp : (∑ i, ∑ j, (2*b i j*z i j-(d i+d j)*(z i j)^2)) ≤
      ∑ i, ∑ j, (b i j)^2/(d i+d j) := by
    apply Finset.sum_le_sum
    intro i hi
    apply Finset.sum_le_sum
    intro j hj
    exact pair_square (d i+d j) (b i j) (z i j) (add_pos (hd i) (hd j))
  have hfactor : (∑ i, ∑ j, 2*b i j*z i j) =
      2*(∑ i, ∑ j, b i j*z i j) := by
    simp only [mul_assoc, ← Finset.mul_sum]
  simp only [Finset.sum_sub_distrib] at hp
  rw [hfactor, henergy] at hp
  linarith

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
    (5*(24/125+(3/2500)*(201/100) : ℚ))^2 < 49/50 := by norm_num

theorem three_mode_region : (171/100 : ℚ)^2 < 3 := by norm_num

end PartialExploration004

#print axioms PartialExploration004.row_budget
#print axioms PartialExploration004.pair_square
#print axioms PartialExploration004.ordered_pair_budget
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
