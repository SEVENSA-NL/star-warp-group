import Mathlib.Tactic

namespace StarWarp.KineticParity

variable {A : Type*} [Ring A]

def Even (s : A →+* A) (a : A) : Prop := s a = a
def Odd (s : A →+* A) (a : A) : Prop := s a = -a

theorem oddEven (s : A →+* A) (a b : A)
    (ha : Odd s a) (hb : Even s b) :
    Odd s (a * b) ∧ Odd s (b * a) := by
  unfold Odd at ha ⊢
  unfold Even at hb
  constructor <;> simp [map_mul, ha, hb]

theorem oddOdd (s : A →+* A) (a b : A)
    (ha : Odd s a) (hb : Odd s b) :
    Even s (a * b - b * a) ∧ Even s (a * b + b * a) := by
  unfold Odd at ha hb
  unfold Even
  constructor <;> simp [map_mul, ha, hb]

theorem oddTrace (s : A →+* A) (tr : A →+ ℝ)
    (htr : ∀ a, tr (s a) = tr a) (a : A) (ha : Odd s a) :
    tr a = 0 := by
  unfold Odd at ha
  have h := htr a
  rw [ha, map_neg] at h
  linarith

theorem kineticTrace (s : A →+* A) (tr : A →+ ℝ)
    (htr : ∀ a, tr (s a) = tr a) (a b : A)
    (ha : Odd s a) (hb : Even s b) : tr (a * b) = 0 :=
  oddTrace s tr htr _ (oddEven s a b ha hb).1

def traceProd2 (a b c d e f g h : ℚ) : ℚ :=
  a*e + b*g + c*f + d*h

theorem controls :
    traceProd2 0 1 1 0 2 0 0 3 = 0 ∧
    traceProd2 0 1 1 0 0 2 3 0 = 5 ∧
    traceProd2 2 0 0 3 2 0 0 3 = 13 := by
  norm_num [traceProd2]

#print axioms oddEven
#print axioms oddOdd
#print axioms oddTrace
#print axioms kineticTrace
#print axioms controls

end StarWarp.KineticParity
