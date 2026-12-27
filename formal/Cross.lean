import Mathlib.Tactic

namespace StarWarp.Cross
noncomputable section

/- A signed blade on four positive axes. The low four bits are ordered
Clifford labels. Count inversions before cancelling repeated labels. -/
abbrev Blade := ℕ × ℤ

def g (m : ℕ) : Blade := (m, 1)

def bit (m i : ℕ) := m / 2^i % 2

def inversions (a b : ℕ) :=
  bit a 1 * bit b 0 + bit a 2 * (bit b 0 + bit b 1) +
  bit a 3 * (bit b 0 + bit b 1 + bit b 2)

def mul (u v : Blade) : Blade :=
  (u.1 ^^^ v.1, u.2 * v.2 * (-1)^inversions u.1 v.1)

def bracket (plus : Bool) (u v : Blade) : Blade :=
  ((mul u v).1, (mul u v).2 + (if plus then 1 else -1) * (mul v u).2)

def scalarPart (u : Blade) : ℤ := if u.1 = 0 then u.2 else 0

/- The two central i factors in CAA are restored in weight.
The first Ricci term cannot reach the distinct third form axis. -/
def slot (plus : Bool) (i j k a b c : Blade) : ℤ :=
  scalarPart (mul c (bracket plus k (bracket plus (mul i j) (bracket false a b))))

def slots (plus : Bool) (a b c : Blade) :=
  (slot plus (g 1) (g 2) (g 4) a b c,
   slot plus (g 2) (g 4) (g 1) b c a,
   slot plus (g 4) (g 1) (g 2) c a b)

theorem aligned :
    slots false (g 1) (g 2) (g 4) = (0,0,0) ∧
    slots true (g 1) (g 2) (g 4) = (-8,-8,-8) := by decide

theorem exchanged :
    slots false (g 1) (g 4) (g 2) = (8,0,8) ∧
    slots true (g 1) (g 4) (g 2) = (0,8,0) := by decide

theorem blind :
    (bracket false (g 1) (g 2)).2 = 2 ∧
    slots false (g 1) (g 2) (g 8) = (0,0,0) ∧
    slots true (g 1) (g 2) (g 8) = (0,0,0) := by decide

theorem evenInputs :
    slots false (g 9) (g 12) (g 2) = (-8,0,0) ∧
    slots true (g 9) (g 10) (g 4) = (8,0,0) := by decide

def weight (plus : Bool) (a b c : Blade) : ℝ :=
  let v := slots plus a b c
  (if plus then -1 else 1) * ((v.1 + v.2.1 + v.2.2 : ℤ) : ℝ) / 3

theorem commonChannel :
    weight false (g 1) (g 4) (g 2) = 16/3 ∧
    weight true (g 1) (g 4) (g 2) = -8/3 := by
  norm_num [weight, exchanged.1, exchanged.2]

theorem mixedDerivative (w a b : ℝ) :
    HasDerivAt (fun z : ℝ => w*a*b*z) (w*a*b) 0 := by
  simpa using (hasDerivAt_id' (0 : ℝ)).const_mul (w*a*b)

theorem sidebands (w x h t : ℝ) :
    w * Real.cos (2*x+h-t) * Real.cos (-2*x+h+t) =
    w/2 * (Real.cos (2*h) + Real.cos (4*x-2*t)) := by
  have h₁ : 2*h = (2*x+h-t) + (-2*x+h+t) := by ring
  have h₂ : 4*x-2*t = (2*x+h-t) - (-2*x+h+t) := by ring
  rw [h₁, h₂, Real.cos_add (2*x+h-t) (-2*x+h+t), Real.cos_sub (2*x+h-t) (-2*x+h+t)]
  ring

/- Conditional forced response in dimensionless clock units. -/
def response (w t : ℝ) := w/16 * (Real.exp (2*t) + Real.exp (-(2*t)) - 2)
def speed (w t : ℝ) := w/8 * (Real.exp (2*t) - Real.exp (-(2*t)))

theorem forced (w t : ℝ) :
    HasDerivAt (response w) (speed w t) t ∧
    HasDerivAt (speed w) (4*response w t + w/2) t ∧
    response w 0 = 0 ∧ speed w 0 = 0 := by
  have h : HasDerivAt (fun y : ℝ => 2*y) 2 t := by
    simpa using (hasDerivAt_id' t).const_mul (2 : ℝ)
  refine ⟨?_, ?_, by norm_num [response], by norm_num [speed]⟩
  · convert (((h.exp.add h.neg.exp).sub_const 2).const_mul (w/16)) using 1
    unfold speed
    simp only [Pi.neg_apply]
    ring
  · convert (h.exp.sub h.neg.exp).const_mul (w/8) using 1
    unfold response
    simp only [Pi.neg_apply]
    ring

#print axioms aligned
#print axioms exchanged
#print axioms blind
#print axioms evenInputs
#print axioms commonChannel
#print axioms mixedDerivative
#print axioms sidebands
#print axioms forced

end
end StarWarp.Cross
