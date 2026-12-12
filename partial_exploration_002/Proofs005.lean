import Mathlib

open scoped BigOperators

namespace PartialExploration005

/-- Finite weighted geometric series controlling the resolvent remainder. -/
theorem geometric_weight_identity (r : ℝ) (n : ℕ) :
    (1-r)^2 * (∑ j ∈ Finset.range n, ((j:ℝ)+3)*r^j) =
      3-2*r-r^n*((n:ℝ)+3-((n:ℝ)+2)*r) := by
  induction n with
  | zero => norm_num <;> ring
  | succ n ih =>
    rw [Finset.sum_range_succ, mul_add, ih, pow_succ]
    simp only [Nat.cast_succ]
    ring

theorem geometric_quarter_bound (n : ℕ) :
    (∑ j ∈ Finset.range n, ((j:ℝ)+3)*(1/4:ℝ)^j) ≤ 40/9 := by
  have h := geometric_weight_identity (1/4) n
  have hn : 0 ≤ (n:ℝ) := Nat.cast_nonneg n
  have ht : 0 ≤ (n:ℝ)+3-((n:ℝ)+2)*(1/4) := by linarith
  have htail := mul_nonneg (show 0 ≤ (1/4:ℝ)^n by positivity) ht
  norm_num at h
  linarith

/-- Exact rational upper certificates for reciprocal square roots. -/
theorem reciprocal_roots :
    1 ≤ 2*(708/1000:ℚ)^2 ∧
    1 ≤ 3*(578/1000:ℚ)^2 ∧
    1 ≤ 5*(448/1000:ℚ)^2 ∧
    1 ≤ 6*(409/1000:ℚ)^2 ∧
    1 ≤ 8*(354/1000:ℚ)^2 := by norm_num

theorem cubic_shell_weight :
    6+12*(708/1000:ℚ)+8*(578/1000)+6/2+
    24*(448/1000)+24*(409/1000)+12*(354/1000) < 47 := by norm_num

/-- Positive Taylor terms of exp(7/3) already exceed 10. -/
theorem exponential_seed :
    10 < (∑ j ∈ Finset.range 8, (7/3:ℚ)^j / (j.factorial:ℚ)) := by norm_num [Finset.sum_range_succ, Nat.factorial_succ]

/-- After multiplying the margin comparison by pi^2, this is a purely
    rational sufficient bound for epsilon <= 10^-7 in the cubic example.
    The analytic reductions and lattice count are separate proof steps. -/
theorem uniform_radius_certificate :
    (27:ℚ)/10^7*(1/12+3/2+47*66)+(3/2)/(48*10^7) < 1/96 := by norm_num

theorem envelope_gap :
    (112:ℚ) < (12-5/4)^2-3/2 := by norm_num

theorem envelope_effective_depth :
    (3/4:ℚ)+(9/16)/((12-5/4)^2-3/2) < 151/200 := by norm_num

theorem envelope_sharp_margin :
    (151/200:ℚ)^5 < 1/4 := by norm_num

/-- A same-sign 2-mode block can create a negative eigenvalue.
    This scalar identity is the characteristic polynomial factorization
    for the explicit matrix in the manuscript. -/
theorem same_sign_crossing (x : ℝ) :
    (1/4-x)^2-(1/2)^2 = (x+1/4)*(x-3/4) := by ring

end PartialExploration005

#print axioms PartialExploration005.geometric_weight_identity
#print axioms PartialExploration005.geometric_quarter_bound
#print axioms PartialExploration005.reciprocal_roots
#print axioms PartialExploration005.cubic_shell_weight
#print axioms PartialExploration005.exponential_seed
#print axioms PartialExploration005.uniform_radius_certificate
#print axioms PartialExploration005.envelope_gap
#print axioms PartialExploration005.envelope_effective_depth
#print axioms PartialExploration005.envelope_sharp_margin
#print axioms PartialExploration005.same_sign_crossing
