import Mathlib
open scoped BigOperators

namespace PartialExploration009

/-- Scalar real-imaginary part of the shifted complex norm. -/
theorem channel_square (x y u v : ℝ) :
    x^2+y^2+2*(x*v-y*u) =
      (x+v)^2+(y-u)^2-u^2-v^2 := by ring

/-- The two real axes corresponding to a complex line are orthogonal
and have the same norm.  Retain both projections in the energy bound. -/
theorem two_projection_budget {ι : Type*} (I : Finset ι)
    (u v z : ι → ℝ) (r a b : ℝ) (hr : 0 < r)
    (hu : (∑ i ∈ I, (u i)^2) = r)
    (hv : (∑ i ∈ I, (v i)^2) = r)
    (huv : (∑ i ∈ I, u i*v i) = 0)
    (ha : (∑ i ∈ I, u i*z i) = a)
    (hb : (∑ i ∈ I, v i*z i) = b) :
    a^2+b^2 ≤ r*(∑ i ∈ I, (z i)^2) := by
  have hn : 0 ≤ ∑ i ∈ I, (r*z i-a*u i-b*v i)^2 :=
    Finset.sum_nonneg (fun i _ => sq_nonneg _)
  have he : (∑ i ∈ I, (r*z i-a*u i-b*v i)^2) =
      r^2*(∑ i ∈ I, (z i)^2)-r*(a^2+b^2) := by
    calc
      _ = ∑ i ∈ I, (r^2*(z i)^2+a^2*(u i)^2+b^2*(v i)^2
            -(2*r*a)*(u i*z i)-(2*r*b)*(v i*z i)+(2*a*b)*(u i*v i)) := by
        apply Finset.sum_congr rfl
        intro i hi
        ring
      _ = _ := by
        simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib,
          ← Finset.mul_sum, hu, hv, huv, ha, hb, mul_zero, add_zero]
        ring
  by_contra! hbad
  have hh : 0 > r*(r*(∑ i ∈ I, (z i)^2)-(a^2+b^2)) :=
    mul_neg_of_pos_of_neg hr (sub_neg.mpr hbad)
  nlinarith only [hn, he, hh]

/-- Overlap count of translated integer intervals, for nonnegative shifts. -/
theorem interval_overlap (n d : ℕ) :
    ((Finset.range n).filter (fun j => j+d<n)).card = n-d := by
  have h : (Finset.range n).filter (fun j => j+d<n) =
      Finset.range (n-d) := by
    ext j
    simp only [Finset.mem_filter, Finset.mem_range]
    omega
  rw [h, Finset.card_range]

theorem interval_overlap_weight (n d : ℕ) (c : ℝ) :
    (∑ j ∈ (Finset.range n).filter (fun j => j+d<n), c) =
      ((n-d:ℕ):ℝ)*c := by
  rw [Finset.sum_const, interval_overlap, nsmul_eq_mul]

theorem diagonal_overlap (n : ℕ) (hn : 0 < n) (c : ℝ) :
    (∑ j ∈ (Finset.range n).filter (fun j => j+0<n), c)/(n:ℝ) = c := by
  rw [interval_overlap_weight, Nat.sub_zero]
  have h : (n:ℝ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hn)
  field_simp [h]

/-- Tensor-product overlap multipliers converge to one with an explicit
three-direction estimate. -/
theorem three_factor_deficit (x y z : ℝ)
    (hx : 0 ≤ x) (hx1 : x ≤ 1) (hy : 0 ≤ y) (hy1 : y ≤ 1)
    (hz : 0 ≤ z) (hz1 : z ≤ 1) :
    0 ≤ 1-(1-x)*(1-y)*(1-z) ∧
      1-(1-x)*(1-y)*(1-z) ≤ x+y+z := by
  have hxy0 : 0 ≤ (1-x)*(1-y) := by positivity
  have hxy1 : (1-x)*(1-y) ≤ 1 := by
    calc
      _ ≤ 1*(1-y) := mul_le_mul_of_nonneg_right (by linarith) (by linarith)
      _ ≤ 1 := by linarith
  have h1 : 0 ≤ (1-x)*y := by positivity
  have h2 : 0 ≤ (1-x)*(1-y)*z := by positivity
  have h3 : (1-x)*y ≤ y := by nlinarith only [mul_nonneg hx hy]
  have h4 : (1-x)*(1-y)*z ≤ z := by
    calc
      _ ≤ 1*z := mul_le_mul_of_nonneg_right hxy1 hz
      _ = z := by ring
  have h : 1-(1-x)*(1-y)*(1-z) =
      x+(1-x)*y+(1-x)*(1-y)*z := by ring
  constructor <;> linarith only [h, hx, h1, h2, h3, h4]

/-- The finite overlap multipliers leave every momentum-diagonal linear
functional unchanged (in particular, kinetic tensor entries). -/
theorem diagonal_functional {ι : Type*} (I : Finset ι)
    (g w : ι → ι → ℝ) (f : ι → ℝ)
    (hw : ∀ i ∈ I, w i i=1) :
    (∑ i ∈ I, f i*(w i i*g i i)) =
      ∑ i ∈ I, f i*g i i := by
  apply Finset.sum_congr rfl
  intro i hi
  simp [hw i hi]

/-- Exact cancellation in the local rank-one channel obstruction. -/
theorem local_cancellation (p : Fin 3 → ℝ) (j : Fin 3) :
    -p j + (∑ i : Fin 3, if i=j then p i else 0) = 0 := by
  simp

/-- Squared reciprocal shifts in a symmetric interval. -/
theorem square_sum (n : ℕ) :
    6*(∑ i ∈ Finset.range (n+1), (i:ℝ)^2) =
      (n:ℝ)*((n:ℝ)+1)*(2*(n:ℝ)+1) := by
  induction n with
  | zero => norm_num
  | succ n ih =>
    rw [Nat.succ_eq_add_one, Finset.sum_range_succ]
    push_cast
    nlinarith only [ih]

theorem symmetric_shift_variance (n : ℕ) :
    (2*(∑ i ∈ Finset.range (n+1), (i:ℝ)^2))/(2*(n:ℝ)+1) =
      (n:ℝ)*((n:ℝ)+1)/3 := by
  have hd : (2*(n:ℝ)+1) ≠ 0 := by positivity
  field_simp [hd]
  nlinarith only [square_sum n]

end PartialExploration009

#print axioms PartialExploration009.channel_square
#print axioms PartialExploration009.two_projection_budget
#print axioms PartialExploration009.interval_overlap
#print axioms PartialExploration009.interval_overlap_weight
#print axioms PartialExploration009.diagonal_overlap
#print axioms PartialExploration009.three_factor_deficit
#print axioms PartialExploration009.diagonal_functional
#print axioms PartialExploration009.local_cancellation
#print axioms PartialExploration009.square_sum
#print axioms PartialExploration009.symmetric_shift_variance
