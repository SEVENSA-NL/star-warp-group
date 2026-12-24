import Init

/-! Conditional endpoint arithmetic for SWG-F-0013. See README.md for the model boundary. -/
namespace StarWarp.Cavity

/-- For β = n/d in [0,1), does initial radius R retain floor F?
    R and F are natural multiples of the same length unit. -/
def Meets (R F n d : Nat) : Prop :=
  n < d ∧ F * (d + n)^3 ≤ R * (d - n)^3

private theorem cube_mono {x y : Nat} (h : x ≤ y) : x^3 ≤ y^3 := by
  simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
  exact Nat.mul_le_mul (Nat.mul_le_mul h h) h

/-- At fixed denominator a smaller admissible speed preserves success. -/
theorem slower {R F m n d : Nat} (h : m ≤ n) (ok : Meets R F n d) :
    Meets R F m d := by
  obtain ⟨hn, bound⟩ := ok
  refine ⟨by omega, ?_⟩
  calc
    F * (d + m)^3 ≤ F * (d + n)^3 := Nat.mul_le_mul_left F (cube_mono (by omega))
    _ ≤ R * (d - n)^3 := bound
    _ ≤ R * (d - m)^3 := Nat.mul_le_mul_left R (cube_mono (by omega))

theorem minimumAtNineTenths (R : Nat) : Meets R 1 9 10 ↔ 6859 ≤ R := by
  simp [Meets]

theorem tenMetresFail : ¬ Meets 10 1 9 10 := by
  rw [minimumAtNineTenths]
  decide

theorem controls : Meets 10 1 0 1 ∧ Meets 10 1 1 3 ∧ ¬ Meets 10 1 1 2 := by
  unfold Meets
  decide

/-- Exact cutoff on the entire 2^48 grid, including rejection of n ≥ d. -/
theorem gridCutoff (n : Nat) :
    Meets 10 1 n 281474976710656 ↔ n ≤ 103011952828674 := by
  constructor
  · intro ok
    apply Nat.le_of_not_gt
    intro h
    have bad : ¬ Meets 10 1 103011952828675 281474976710656 := by
      unfold Meets
      decide
    exact bad (slower (by omega) ok)
  · intro h
    apply slower h
    unfold Meets
    decide

#print axioms slower
#print axioms minimumAtNineTenths
#print axioms tenMetresFail
#print axioms controls
#print axioms gridCutoff
end StarWarp.Cavity
