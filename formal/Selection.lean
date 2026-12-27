import Mathlib.Tactic

namespace StarWarp.Selection
noncomputable section
open Finset

/-- Both products commute with every algebra automorphism fixing the phase. -/
theorem covariance {A : Type} [Ring A] (f : A ≃+* A) (J X Y : A) (hj : f J = J) :
    f (X * Y - Y * X) = f X * f Y - f Y * f X ∧
    f (J * (X * Y + Y * X)) = J * (f X * f Y + f Y * f X) := by
  simp [hj]

/-- Skew-adjoint closure does not distinguish the two products either. -/
theorem closure {A : Type} [Ring A] [StarRing A] (J X Y : A)
    (hj : star J = -J) (cent : ∀ Z, J * Z = Z * J)
    (hx : star X = -X) (hy : star Y = -Y) :
    star (X * Y - Y * X) = -(X * Y - Y * X) ∧
    star (J * (X * Y + Y * X)) = -(J * (X * Y + Y * X)) := by
  simp only [star_sub, star_add, star_mul, hj, hx, hy, mul_neg, neg_mul, neg_neg]
  rw [cent (X * Y + Y * X), add_comm (Y * X), neg_sub]
  exact ⟨rfl, rfl⟩

theorem signFreedom {V : Type} [AddCommGroup V] [Module ℝ V]
    (F : V) (hne : F ≠ 0) (Q : V → ℝ) (evenQ : ∀ v, Q (-v) = Q v)
    (action : Set (V →ₗ[ℝ] V)) (fixed : ∀ f ∈ action, f F = F) :
    -F ≠ F ∧ Q (-F) = Q F ∧ ∀ f ∈ action, f (-F) = -F := by
  refine ⟨?_, evenQ F, fun f hf => by rw [map_neg, fixed f hf]⟩
  intro e
  have z : (2 : ℝ) • F = 0 := by rw [two_smul, ← neg_eq_iff_add_eq_zero]; exact e
  exact hne ((smul_eq_zero.mp z).resolve_left (by norm_num))

abbrev I := Fin 14
def s (a : I) : ℝ := if a.val < 7 then 1 else -1
abbrev Jet := I → I → I → I → I → ℝ

/-- The derivative index comes first. Every index is down. -/
structure Laws (D : Jet) : Prop where
  left : ∀ i a b c d, D i a b c d = -D i b a c d
  right : ∀ i a b c d, D i a b c d = -D i a b d c
  pair : ∀ i a b c d, D i a b c d = D i c d a b
  first : ∀ i a b c d, D i a b c d + D i b c a d + D i c a b d = 0
  second : ∀ i a b c d, D i a b c d + D a b i c d + D b i a c d = 0

def grad (D : Jet) (k : I) := ∑ a, ∑ b, s a * s b * D k a b a b
def divRic (D : Jet) (k : I) := ∑ a, ∑ b, s a * s b * D a b a b k

theorem contracted {D : Jet} (h : Laws D) (k : I) : grad D k = 2 * divRic D k := by
  rw [two_mul]
  unfold divRic grad
  conv => rhs; rhs; rw [sum_comm]
  simp only [← sum_add_distrib]
  refine sum_congr rfl fun a _ => sum_congr rfl fun b _ => ?_
  have t := h.second k a b a b
  rw [h.pair a b k a b, h.left a a b b k, h.left b k a a b, h.pair b a k a b] at t
  rw [mul_comm (s b) (s a), ← mul_add]
  congr 1
  linarith

def u (i : I) : ℝ := if i = 0 then 1 else 0
def v (i : I) : ℝ := if i = 1 then 1 else 0
def blade (i j : I) := u i * v j - v i * u j
def probe : Jet := fun i a b c d => u i * blade a b * blade c d

theorem probeLaws : Laws probe := by
  constructor <;> intros <;> unfold probe blade <;> ring

theorem probeDiv : divRic probe 0 = 1 := by
  unfold divRic
  rw [sum_eq_single 0]
  · rw [sum_eq_single 1]
    · norm_num [s, probe, blade, u, v]
    · intro b _ hb
      simp [probe, blade, u, v, hb]
    · simp
  · intro a _ ha
    simp [probe, u, ha]
  · simp

theorem probeGrad : grad probe 0 = 2 := by rw [contracted probeLaws, probeDiv, mul_one]

/-- Divergence of the two-term response, in a metric-compatible normal frame. -/
def residual (D : Jet) (k : I) (r y : ℝ) := r * divRic D k - y * grad D k / 2

theorem conserved (r y : ℝ) :
    (∀ D, Laws D → ∀ k, residual D k r y = 0) ↔ y = r := by
  constructor
  · intro all
    have e := all probe probeLaws 0
    rw [residual, probeDiv, probeGrad] at e
    linarith
  · rintro rfl D h k
    rw [residual, contracted h]
    ring

/-- Conditional on the specified response weights. True means i times the symmetric product. -/
theorem selection (firstA innerA outerA : Bool) (x : ℝ) :
    ((if firstA then (0 : ℝ) else 1) ≠ 0 ∧ ∀ D, Laws D → ∀ k,
      residual D k (if firstA then 0 else 1) (if innerA && outerA then x else 0) = 0) ↔
    firstA = false ∧ innerA = true ∧ outerA = true ∧ x = 1 := by
  rw [conserved]
  cases firstA <;> cases innerA <;> cases outerA <;> simp

#print axioms covariance
#print axioms closure
#print axioms signFreedom
#print axioms contracted
#print axioms probeLaws
#print axioms probeDiv
#print axioms probeGrad
#print axioms conserved
#print axioms selection

end
end StarWarp.Selection
