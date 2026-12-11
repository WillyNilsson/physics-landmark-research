import Mathlib

namespace PartialExploration003

/-- Scalar moment inequality at exponent 5/2, in the square-root variable. -/
theorem moment_polynomial (x : ℝ) :
    x^5 - (1 + (5/2)*(x^2-1) + (3/2)*(x^2-1)^2) =
      x^2 * (x-1)^2 * (2*x+1)/2 := by ring

theorem moment_minorant (x : ℝ) (hx : 0 ≤ x) :
    1 + (5/2)*(x^2-1) + (3/2)*(x^2-1)^2 ≤ x^5 := by
  have hn : 0 ≤ x^2 * (x-1)^2 * (2*x+1)/2 := by positivity
  linarith [moment_polynomial x]

/-- Normalized one-band low-mean correction constant. -/
theorem low_mean_margin (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hab : b^2 = a) (h : a ≤ 4/5) :
    (5/32)*b + (1+a)/32 ≤ 63/320 := by
  have h9 : b ≤ 9/10 := by
    by_contra! hh
    nlinarith [sq_nonneg (b - 9/10)]
  linarith

theorem high_mean_margin (a : ℝ) (h : 4/5 ≤ a) :
    5/32 ≤ (25/128)*a := by linarith

/-- Scaled two-level trace correction, expressed through the discriminant.
    t is an upper-bounded absolute trace; s is the sum of absolute diagonals. -/
theorem pair_discriminant_bound (s t d b : ℝ) (hs : 0 ≤ s)
    (ht : t ≤ s) (hd : 0 ≤ d) (hdisc : d^2 ≤ s^2+4*b^2) :
    s*(max t d-s) ≤ 2*b^2 := by
  rcases le_total t d with htd | hdt
  · rw [max_eq_right htd]
    nlinarith [sq_nonneg (d-s)]
  · rw [max_eq_left hdt]
    have hn : s*(t-s) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hs (sub_nonpos.mpr ht)
    nlinarith [sq_nonneg b]

/-- Three low Fourier modes cannot fit within the chosen radius when
    the lower bound on squared pair distances exceeds 3 R^2.
    This is the scalar consequence of the centroid identity. -/
theorem two_band_geometry (g R : ℝ) (h : 3*R^2 < g^2)
    (d₁ d₂ d₃ : ℝ) (h₁ : g^2 ≤ d₁) (h₂ : g^2 ≤ d₂)
    (h₃ : g^2 ≤ d₃) (hcap : d₁+d₂+d₃ ≤ 9*R^2) : False := by linarith

theorem chosen_geometry : 3*(101/100 : ℚ)^2 < (199/100 : ℚ)^2 := by norm_num

/-- The rational certificate after the elementary log estimates:
    log 200 < 6 and log(400/201) > 2*(x+x^3/3+x^5/5), x=199/601. -/
def logLower : ℚ := 2*((199/601 : ℚ) + (199/601 : ℚ)^3/3 + (199/601 : ℚ)^5/5)
def capBound : ℚ :=
    9/1600 + ((-(3:ℚ)^2/2 + 2*(199/100)*3) -
      (-(101/100 : ℚ)^2/2 + 2*(199/100)*(101/100)) +
      (1/50)*6 - (99/25)*logLower)/(4*(199/100))
theorem cap_certificate : capBound < (69/400 : ℚ) := by
  norm_num [capBound, logLower]

theorem two_band_margin : capBound + (101/100 - (199/100)/2)/2 < (9/50 : ℚ) := by
  norm_num [capBound, logLower]

theorem log_two_rational_seed : (11/16 : ℚ) < 2*(1/3 + (1/3 : ℚ)^3/3) := by norm_num

end PartialExploration003

#print axioms PartialExploration003.moment_polynomial
#print axioms PartialExploration003.moment_minorant
#print axioms PartialExploration003.low_mean_margin
#print axioms PartialExploration003.high_mean_margin
#print axioms PartialExploration003.pair_discriminant_bound
#print axioms PartialExploration003.two_band_geometry
#print axioms PartialExploration003.chosen_geometry
#print axioms PartialExploration003.cap_certificate
#print axioms PartialExploration003.two_band_margin
#print axioms PartialExploration003.log_two_rational_seed
