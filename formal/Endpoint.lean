import Mathlib.Data.Real.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace StarWarp.Endpoint

/-- This is the stipulated rest-to-rest law, with β expressed in units of c. -/
noncomputable def finalRadius (R β : ℝ) : ℝ := R * ((1 - β) / (1 + β)) ^ 3

theorem floor_iff (R F β : ℝ) (h : 0 ≤ β) :
    F ≤ finalRadius R β ↔ F * (1 + β)^3 ≤ R * (1 - β)^3 := by
  have hp : 0 < 1 + β := add_pos_of_pos_of_nonneg zero_lt_one h
  unfold finalRadius
  rw [div_pow, ← mul_div_assoc, le_div_iff₀ (pow_pos hp 3)]

theorem nineTenths (R : ℝ) : finalRadius R (9 / 10) = R / 6859 := by
  unfold finalRadius
  ring

theorem minimumRadius (R : ℝ) : 1 ≤ finalRadius R (9 / 10) ↔ 6859 ≤ R := by
  rw [nineTenths, le_div_iff₀ (by norm_num : (0 : ℝ) < 6859), one_mul]

#print axioms floor_iff
#print axioms nineTenths
#print axioms minimumRadius
end StarWarp.Endpoint
