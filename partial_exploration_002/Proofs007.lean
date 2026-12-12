import Mathlib
open scoped BigOperators

namespace PartialExploration007

/-- Concavity certificate for the harmonic-mean comparison.  The variables
b,c are square roots of potential values, A is the Fourier kinetic cutoff,
and M bounds the potential. -/
theorem harmonic_tangent_numerator (A M b c : ℝ)
    (hb : 0 ≤ b) (hc : 0 ≤ c) (hbM : b^2 ≤ M) (hcM : c^2 ≤ M)
    (hA : 7*M ≤ 3*A) :
    0 ≤ 2*(A-c^2)*(c^5-b^5)-5*b^3*(A-b^2)*(c^2-b^2) := by
  have hbc : b*c ≤ M := by nlinarith [sq_nonneg (b-c)]
  have hB : 0 ≤ M-b^2 := sub_nonneg.mpr hbM
  have hC : 0 ≤ M-c^2 := sub_nonneg.mpr hcM
  have hBC : 0 ≤ M-b*c := sub_nonneg.mpr hbc
  have hAM : 0 ≤ 3*A-7*M := sub_nonneg.mpr hA
  let Q : ℝ := A*(3*b^3+6*b^2*c+4*b*c^2+2*c^3) -
    (5*b^5+10*b^4*c+8*b^3*c^2+6*b^2*c^3+4*b*c^4+2*c^5)
  have heq : 3*Q =
      (3*A-7*M)*(3*b^3+6*b^2*c+4*b*c^2+2*c^3) +
      15*b^3*(M-b^2)+6*b^3*(M-b*c)+
      24*b^2*c*(M-b^2)+18*b^2*c*(M-b*c)+
      6*b*c^2*(M-b^2)+18*b*c^2*(M-b*c)+4*b*c^2*(M-c^2)+
      8*c^3*(M-b*c)+6*c^3*(M-c^2) := by
    dsimp [Q]
    ring
  have hsum : 0 ≤
      (3*A-7*M)*(3*b^3+6*b^2*c+4*b*c^2+2*c^3) +
      15*b^3*(M-b^2)+6*b^3*(M-b*c)+
      24*b^2*c*(M-b^2)+18*b^2*c*(M-b*c)+
      6*b*c^2*(M-b^2)+18*b*c^2*(M-b*c)+4*b*c^2*(M-c^2)+
      8*c^3*(M-b*c)+6*c^3*(M-c^2) := by positivity
  have hQ : 0 ≤ Q := by linarith only [heq, hsum]
  have hfac : 2*(A-c^2)*(c^5-b^5)-5*b^3*(A-b^2)*(c^2-b^2) =
      (c-b)^2*Q := by dsimp [Q]; ring
  rw [hfac]
  exact mul_nonneg (sq_nonneg _) hQ

theorem harmonic_tangent (A M b c : ℝ) (hb : 0 < b) (hc : 0 ≤ c)
    (hbM : b^2 ≤ M) (hcM : c^2 ≤ M) (hA : 7*M ≤ 3*A)
    (hMA : M < A) :
    1/(A-c^2) ≤ 1/(A-b^2) +
      (2/(5*b^3*(A-b^2)^2))*(c^5-b^5) := by
  have hdB : 0 < A-b^2 := sub_pos.mpr (lt_of_le_of_lt hbM hMA)
  have hdC : 0 < A-c^2 := sub_pos.mpr (lt_of_le_of_lt hcM hMA)
  have hden : 0 < 5*b^3*(A-b^2)^2 := by positivity
  have hp := harmonic_tangent_numerator A M b c hb.le hc hbM hcM hA
  have hp' := mul_nonneg hp hdB.le
  have hx : (c^2-b^2)/((A-c^2)*(A-b^2)) ≤
      (2*(c^5-b^5))/(5*b^3*(A-b^2)^2) := by
    apply (div_le_div_iff₀ (mul_pos hdC hdB) hden).2
    nlinarith only [hp']
  have heq : 1/(A-c^2)-1/(A-b^2) =
      (c^2-b^2)/((A-c^2)*(A-b^2)) := by
    field_simp [ne_of_gt hdB, ne_of_gt hdC] <;> ring
  have heq' : 2*(c^5-b^5)/(5*b^3*(A-b^2)^2) =
      (2/(5*b^3*(A-b^2)^2))*(c^5-b^5) := by ring
  rw [← heq, heq'] at hx
  linarith only [hx]

/-- Weighted finite harmonic comparison, given the exact fifth moment
of square-root variables.  No differentiability or numerical roots used. -/
theorem weighted_harmonic_moment {ι : Type*} (I : Finset ι)
    (w c : ι → ℝ) (A M b : ℝ) (hb : 0 < b) (hbM : b^2 ≤ M)
    (hA : 7*M ≤ 3*A) (hMA : M < A)
    (hw : ∀ i ∈ I, 0 ≤ w i) (hc : ∀ i ∈ I, 0 ≤ c i)
    (hcM : ∀ i ∈ I, (c i)^2 ≤ M)
    (hnorm : (∑ i ∈ I, w i) = 1)
    (hmoment : (∑ i ∈ I, w i*(c i)^5) = b^5) :
    (∑ i ∈ I, w i*(1/(A-(c i)^2))) ≤ 1/(A-b^2) := by
  let K : ℝ := 2/(5*b^3*(A-b^2)^2)
  calc
    _ ≤ ∑ i ∈ I, w i*(1/(A-b^2)+K*((c i)^5-b^5)) := by
      apply Finset.sum_le_sum
      intro i hi
      exact mul_le_mul_of_nonneg_left
        (harmonic_tangent A M b (c i) hb (hc i hi) hbM (hcM i hi) hA hMA) (hw i hi)
    _ = _ := by
      have ht : ∀ i, w i*(1/(A-b^2)+K*((c i)^5-b^5)) =
        (1/(A-b^2))*w i + (K*(w i*(c i)^5)- (K*b^5)*w i) := by
        intro i
        ring
      simp only [ht, Finset.sum_add_distrib, Finset.sum_sub_distrib,
        ← Finset.mul_sum, hnorm, hmoment, mul_one, sub_self, add_zero]

theorem harmonic_effective_bound (A b S : ℝ)
    (hd : 0 < A-b^2) (hs : 0 < S) (hS : S ≤ 1/(A-b^2)) :
    A-1/S ≤ b^2 := by
  have h := (le_div_iff₀ hd).mp hS
  have h' : (A-b^2)*S ≤ 1 := by linarith only [h, mul_comm S (A-b^2)]
  have h'' := (le_div_iff₀ hs).mpr h'
  linarith only [h'']

/-- Exact frequency certificate for the nonseparable example. -/
theorem example_frequency_certificate :
    0 < (7/2:ℚ)^2-(10/3)*(23/12) ∧
    ((7/2:ℚ)^2-(10/3)*(23/12))^2 > (28/3)*(23/12)^2 := by norm_num

/-- Gap in the affine scaling objective. -/
theorem scale_gap_identity (x : ℝ) :
    108-3125*x^3*(1-x)^2 =
      (5*x-3)^2*(12+40*x+100*x^2-125*x^3) := by ring

theorem scale_gap_bound (x : ℝ) (hx : 0 ≤ x) (hx1 : x ≤ 1) :
    12*(5*x-3)^2 ≤ 108-3125*x^3*(1-x)^2 := by
  have hp : 0 ≤ x*(40-25*x) := mul_nonneg hx (by linarith)
  have hq : 0 ≤ 125*x^2*(1-x) := by positivity
  have h := mul_nonneg (sq_nonneg (5*x-3)) (add_nonneg hp hq)
  rw [scale_gap_identity]
  nlinarith only [h]

theorem affine_scale_near_optimal (x d : ℝ) (hx : 0 ≤ x) (hx1 : x ≤ 1)
    (h : 108*(1-d)^2 ≤ 3125*x^3*(1-x)^2) :
    (5*x-3)^2 ≤ 9*(2*d-d^2) := by
  linarith only [scale_gap_bound x hx hx1, h, show
    108*(1-d)^2 = 108-108*(2*d-d^2) by ring]

/-- For a normalized eigenvalue of the kinetic tensor, the other two
are bounded by their arithmetic-mean product. -/
theorem stress_gap_identity (r : ℝ) :
    1/27-r*(1-r)^2/4 = (3*r-1)^2*(4-3*r)/108 := by ring

theorem stress_gap_bound (r s t : ℝ) (hr : 0 ≤ r) (hs : 0 ≤ s)
    (ht : 0 ≤ t) (h : r+s+t=1) :
    (3*r-1)^2/108 ≤ 1/27-r*s*t := by
  have hr1 : r ≤ 1 := by linarith
  have hst : 4*s*t ≤ (1-r)^2 := by
    have hh : s+t=1-r := by linarith
    rw [← hh]
    nlinarith [sq_nonneg (s-t)]
  have hmul := mul_le_mul_of_nonneg_left hst hr
  have hn := mul_nonneg (sq_nonneg (3*r-1)) (show 0 ≤ 3-3*r by linarith)
  have hgap := stress_gap_identity r
  nlinarith only [hmul, hn, hgap]

theorem stress_near_optimal (r s t d : ℝ) (hr : 0 ≤ r) (hs : 0 ≤ s)
    (ht : 0 ≤ t) (h : r+s+t=1) (hdet : (1-d)^2/27 ≤ r*s*t) :
    (3*r-1)^2 ≤ 4*(2*d-d^2) := by
  linarith only [stress_gap_bound r s t hr hs ht h, hdet, show
    (1-d)^2/27 = 1/27-(2*d-d^2)/27 by ring]

/-- The Hölder-gap control can also be expressed using a convex
fifth-power moment of square-root variables. -/
theorem fifth_power_bregman (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 ≤ 2*a^5-2*b^5-5*b^3*(a^2-b^2) := by
  have h : 2*a^5-2*b^5-5*b^3*(a^2-b^2) =
      (a-b)^2*(2*a^3+4*a^2*b+6*a*b^2+3*b^3) := by ring
  rw [h]
  positivity

end PartialExploration007

#print axioms PartialExploration007.harmonic_tangent_numerator
#print axioms PartialExploration007.harmonic_tangent
#print axioms PartialExploration007.weighted_harmonic_moment
#print axioms PartialExploration007.harmonic_effective_bound
#print axioms PartialExploration007.example_frequency_certificate
#print axioms PartialExploration007.scale_gap_identity
#print axioms PartialExploration007.scale_gap_bound
#print axioms PartialExploration007.affine_scale_near_optimal
#print axioms PartialExploration007.stress_gap_identity
#print axioms PartialExploration007.stress_gap_bound
#print axioms PartialExploration007.stress_near_optimal
#print axioms PartialExploration007.fifth_power_bregman
