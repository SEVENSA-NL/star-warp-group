import Endpoint
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Tactic.Linarith

namespace StarWarp.Threshold
open StarWarp.Endpoint

noncomputable def gap (b : ℝ) := (1+b)^3 - 10*(1-b)^3

theorem increasing {x y : ℝ} (hx : 0 ≤ x) (hy : y ≤ 1) (h : x < y) :
    gap x < gap y := by
  have a : (1+x)^3 < (1+y)^3 :=
    pow_lt_pow_left₀ (by linarith) (by linarith) (by decide)
  have b : (1-y)^3 < (1-x)^3 :=
    pow_lt_pow_left₀ (by linarith) (by linarith) (by decide)
  unfold gap
  linarith

/-- Unique continuous-domain crossing, plus the full acceptance region. -/
theorem crossing :
    ∃ c : ℝ, (365971973/1000000000 < c ∧ c < 365971974/1000000000) ∧
      (∀ b ∈ Set.Icc (0:ℝ) 1, finalRadius 10 b = 1 ↔ b = c) ∧
      (∀ b ∈ Set.Icc (0:ℝ) 1, 1 ≤ finalRadius 10 b ↔ b ≤ c) := by
  have cont : Continuous gap :=
    ((continuous_const.add continuous_id).pow 3).sub
      (continuous_const.mul ((continuous_const.sub continuous_id).pow 3))
  obtain ⟨c, hc, root⟩ := intermediate_value_Icc (show (0:ℝ) ≤ 1 by norm_num)
    cont.continuousOn (show (0:ℝ) ∈ Set.Icc (gap 0) (gap 1) by
      constructor <;> norm_num [gap])
  have cmp (b : ℝ) (hb : b ∈ Set.Icc (0:ℝ) 1) : gap b ≤ 0 ↔ b ≤ c := by
    constructor
    · intro h
      by_contra! h'
      linarith [increasing hc.1 hb.2 h']
    · intro h
      rcases h.eq_or_lt with rfl | lt
      · exact le_of_eq root
      · linarith [increasing hb.1 hc.2 lt]
  have low : gap (365971973/1000000000) < 0 := by norm_num [gap]
  have high : 0 < gap (365971974/1000000000) := by norm_num [gap]
  have lo := (cmp _ (by constructor <;> norm_num : (365971973/1000000000:ℝ) ∈ Set.Icc 0 1)).mp low.le
  have hi := (cmp _ (by constructor <;> norm_num : (365971974/1000000000:ℝ) ∈ Set.Icc 0 1)).not.mp high.not_ge
  refine ⟨c, ⟨lt_of_le_of_ne lo ?_, lt_of_not_ge hi⟩, ?_, ?_⟩
  · intro e
    rw [e, root] at low
    exact (lt_irrefl _ low)
  · intro b hb
    have pos : 0 < 1+b := by linarith [hb.1]
    unfold finalRadius
    rw [div_pow, ← mul_div_assoc, div_eq_iff (pow_ne_zero 3 pos.ne')]
    have eq : gap b = 0 ↔ b = c := by
      constructor
      · intro e
        rcases lt_trichotomy b c with l|m|r
        · linarith [increasing hb.1 hc.2 l]
        · exact m
        · linarith [increasing hc.1 hb.2 r]
      · rintro rfl
        exact root
    rw [← eq]
    unfold gap
    constructor <;> intro h <;> linarith
  · intro b hb
    rw [floor_iff _ _ _ hb.1, ← cmp b hb]
    simp [gap]

#print axioms increasing
#print axioms crossing
end StarWarp.Threshold

namespace StarWarp.Return
/-- Each row gives the chance of returning to visible state true.
    k deterministic hidden steps precede that return. -/
def mass (p : Bool → ℚ) (i j : Bool) : ℚ := if j then p i else 1 - p i

def timed (p : Bool → ℚ) (k : ℕ) (i j : Bool) (t : ℕ) : ℚ :=
  if t = k+1 then mass p i j else 0

def visible (p : Bool → ℚ) (k : ℕ) (i j : Bool) :=
  ∑ t ∈ Finset.range (k+2), timed p k i j t

def mean (p : Bool → ℚ) (k : ℕ) (i : Bool) :=
  ∑ t ∈ Finset.range (k+2), (t : ℚ) * (timed p k i false t + timed p k i true t)

theorem marginal (p : Bool → ℚ) (k : ℕ) (i j : Bool) :
    visible p k i j = mass p i j := by
  simp [visible, timed]

theorem duration (p : Bool → ℚ) (k : ℕ) (i : Bool) :
    mean p k i = (k : ℚ) + 1 := by
  unfold mean
  rw [Finset.sum_eq_single (k+1)]
  · simp [timed, mass]
  · intro t _ h
    simp [timed, h]
  · simp

theorem hidden (p : Bool → ℚ) (hp : ∀ i, p i ∈ Set.Icc (0:ℚ) 1)
    (k l : ℕ) (h : k < l) (i : Bool) :
    (∀ j, 0 ≤ visible p k i j ∧ visible p k i j = visible p l i j) ∧
    visible p k i false + visible p k i true = 1 ∧ mean p k i < mean p l i := by
  simp only [marginal, duration]
  refine ⟨?_, by simp [mass], ?_⟩
  · intro j
    cases j
    · exact ⟨sub_nonneg.mpr (hp i).2, trivial⟩
    · exact ⟨(hp i).1, trivial⟩
  · exact add_lt_add_right (Nat.cast_lt.mpr h) _

#print axioms duration
#print axioms marginal
#print axioms hidden
end StarWarp.Return
