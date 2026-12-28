import Mathlib.Tactic

namespace StarWarp.AffineRecoil

theorem nonnegative_iff (A B : ℝ) :
    (∀ q : ℝ, -1 ≤ q → q ≤ 1 → 0 ≤ A + B*q) ↔ |B| ≤ A := by
  constructor
  · intro h
    apply abs_le.mpr
    constructor
    · have hp := h 1 (by norm_num) (by norm_num)
      linarith
    · have hm := h (-1) (by norm_num) (by norm_num)
      linarith
  · intro h q hq1 hq2
    have hq : |q| ≤ 1 := abs_le.mpr ⟨hq1, hq2⟩
    have hp : |B| * |q| ≤ |B| := by
      nlinarith [mul_nonneg (abs_nonneg B) (sub_nonneg.mpr hq)]
    have hl := neg_abs_le (B*q)
    rw [abs_mul] at hl
    linarith

theorem efficiency (A B : ℝ) (hA : 0 < A) (h : |B| ≤ A) :
    |B/3| / A ≤ 1/3 := by
  rw [div_le_iff₀ hA, abs_div, abs_of_nonneg (by norm_num : 0 ≤ (3:ℝ))]
  linarith

theorem loss_rate (m a mdot : ℝ) (hm : 0 ≤ m)
    (h : |(-3)*m*a| ≤ -mdot) : 3*m*|a| ≤ -mdot := by
  rw [abs_mul, abs_mul, abs_of_nonneg hm] at h
  norm_num at h
  linarith

theorem trip_bound (Xi L1 L2 loss : ℝ)
    (h1 : Xi ≤ L1) (h2 : Xi ≤ L2)
    (hL : 3*(L1+L2) ≤ loss) :
    Real.exp (-loss) ≤ Real.exp (-6*Xi) := by
  apply Real.exp_le_exp.mpr
  linarith

theorem mass_at_point_nine (Xi : ℝ) (h : Real.exp (2*Xi) = 19) :
    Real.exp (-6*Xi) = 1/6859 := by
  rw [show -6*Xi = -(2*Xi+2*Xi+2*Xi) by ring, Real.exp_neg,
    Real.exp_add, Real.exp_add, h]
  norm_num

theorem exact_controls :
    |(0:ℚ)/3| / 1 = 0 ∧
    |(1:ℚ)/3| / 1 = 1/3 ∧
    |(-1:ℚ)/3| / 1 = 1/3 ∧
    (4/3:ℚ)/(8/3) = 1/2 ∧
    (1/19:ℚ)/(1/6859) = 361 := by
  norm_num

#print axioms nonnegative_iff
#print axioms efficiency
#print axioms loss_rate
#print axioms trip_bound
#print axioms mass_at_point_nine
#print axioms exact_controls

end StarWarp.AffineRecoil
