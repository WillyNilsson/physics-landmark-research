import Mathlib

open scoped BigOperators
namespace PartialExploration002

private theorem split_range {R : Type*} [AddCommMonoid R] (f : ℕ → R) (a b : ℕ) :
    (∑ k ∈ Finset.range (a + b), f k) =
      (∑ k ∈ Finset.range a, f k) + ∑ k ∈ Finset.range b, f (a + k) := by
  induction b with
  | zero => simp
  | succ b ih =>
    simp only [Nat.add_succ, Finset.sum_range_succ, ih, add_assoc]

/-- Exact high-order vanishing of the binomial truncation residual,
    over any commutative ring, including the integer polynomial ring. -/
theorem binomial_head_tail {R : Type*} [CommRing R] (n a b : ℕ)
    (h : n + 1 = a + b) (x : R) :
    (x + 1)^n - (∑ k ∈ Finset.range a, (n.choose k : R) * x^k) =
      x^a * (∑ k ∈ Finset.range b, (n.choose (a+k) : R) * x^k) := by
  have full : (x + 1)^n = ∑ k ∈ Finset.range (n+1), (n.choose k : R) * x^k := by
    rw [add_pow]
    simp only [one_pow, mul_one]
    apply Finset.sum_congr rfl
    intro k hk
    ring
  calc
    _ = ((∑ k ∈ Finset.range a, (n.choose k : R) * x^k) +
        (∑ k ∈ Finset.range b, (n.choose (a+k) : R) * x^(a+k))) -
        (∑ k ∈ Finset.range a, (n.choose k : R) * x^k) := by
          rw [full, h, split_range]
    _ = ∑ k ∈ Finset.range b, (n.choose (a+k) : R) * x^(a+k) := by ring
    _ = _ := by
          rw [Finset.mul_sum]
          apply Finset.sum_congr rfl
          intro k hk
          rw [pow_add]
          ring

theorem extensive_moment_kernel {R : Type*} [CommRing R] (r : ℕ) (x : R) :
    (x+1)^(5*r) - (∑ k ∈ Finset.range (2*r+1), ((5*r).choose k : R)*x^k) =
      x^(2*r+1) * (∑ k ∈ Finset.range (3*r), ((5*r).choose (2*r+1+k) : R)*x^k) := by
  exact binomial_head_tail (5*r) (2*r+1) (3*r) (by omega) x

/-- Discrete Cauchy-Schwarz bound for clock-profile shifts. -/
theorem clock_shift_bound (f : ℕ → ℝ) (s n : ℕ) :
    (f (s+n)-f s)^2 ≤ (n : ℝ) *
      ∑ i ∈ Finset.range n, (f (s+i+1)-f (s+i))^2 := by
  have ht : (∑ i ∈ Finset.range n, (f (s+i+1)-f (s+i))) = f (s+n)-f s := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [Finset.sum_range_succ, ih]
      simp only [Nat.add_succ]
      ring
  have hc := Finset.sum_mul_sq_le_sq_mul_sq (Finset.range n)
    (fun _ => (1 : ℝ)) (fun i => f (s+i+1)-f (s+i))
  simp only [one_mul, one_pow, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at hc
  rw [ht] at hc
  simpa using hc

end PartialExploration002

#print axioms PartialExploration002.binomial_head_tail
#print axioms PartialExploration002.extensive_moment_kernel
#print axioms PartialExploration002.clock_shift_bound
