import Mathlib.Tactic

namespace StarWarp.Dynamics
noncomputable section
open Finset

/-- Twice the signed dimension imbalance. The first entry of the base
    is p. The trace contributes to the p*q side exactly when t is true.
    Flip exchanges the two fibre entries before adding the base. -/
def gap (p q : ℤ) (t flip : Bool) : ℤ :=
  let n := p + q
  let f := 4 * (p*q + if t then 1 else 0) - n*(n+1)
  2*(p-q) + if flip then -f else f

theorem squareRule (p q : ℤ) (t flip : Bool) :
    gap p q t flip = 0 ↔
    p + q + (q - p + if flip then -1 else 1)^2 = if t then 5 else 1 := by
  cases t <;> cases flip <;> simp [gap] <;> constructor <;> intro h <;> nlinarith

theorem allSplits (p q : ℤ) (hp : 1 ≤ p) (hq : p ≤ q) (t flip : Bool) :
    gap p q t flip = 0 ↔
    t = true ∧ ((p = 2 ∧ q = 2) ∨ (flip = true ∧
      ((p = 1 ∧ q = 3) ∨ (p = 2 ∧ q = 3)))) := by
  rw [squareRule]
  constructor
  · intro h
    have b : p + q ≤ 5 := by
      have z := sq_nonneg (q - p + if flip then (-1 : ℤ) else 1)
      cases t <;> simp only [Bool.false_eq_true, if_false, if_true] at h <;> linarith
    have bp : p ≤ 2 := by omega
    have bq : q ≤ 4 := by omega
    have bq' : 1 ≤ q := by omega
    interval_cases p <;> interval_cases q <;> cases t <;> cases flip <;> norm_num at *
  · rintro ⟨rfl, (⟨rfl,rfl⟩ | ⟨rfl, (⟨rfl,rfl⟩ | ⟨rfl,rfl⟩)⟩)⟩ <;>
      (try cases flip) <;> norm_num

def signature (p q : ℕ) :=
  let k := (p+q)*(p+q+1)/2
  (p + (k-(p*q+1)), q + (p*q+1))

theorem examples :
    signature 1 3 = (7,7) ∧ signature 2 2 = (7,7) ∧
    signature 2 3 = (10,10) ∧ signature 1 4 = (11,9) := by decide

/-- Adding k coordinates on the second side of the flipped model. -/
theorem extraDirections (n k : ℤ) :
    gap 1 (n-1) true true - 2*k = 0 ↔ 2*k = (n-1)*(n-4) := by
  simp [gap]
  constructor <;> intro h <;> nlinarith

/-- First variation of the scalar restriction to a line through zero shifted
    torsion, holding the background fixed. Constants absorb all pairings. -/
def ray (a b c t : ℝ) := t*a + t^2*b + t^3*c

theorem variation (a b c : ℝ) : HasDerivAt (ray a b c) a 0 := by
  unfold ray
  convert (((hasDerivAt_id' (0 : ℝ)).mul_const a).add
    (((hasDerivAt_id' (0 : ℝ)).pow 2).mul_const b)).add
    (((hasDerivAt_id' (0 : ℝ)).pow 3).mul_const c) using 1
  norm_num

theorem zeroValue (b c : ℝ) :
    ray 1 b c 0 = 0 ∧ deriv (ray 1 b c) 0 ≠ 0 := by
  rw [(variation 1 b c).deriv]
  norm_num [ray]

variable {I : Type} [Fintype I]
abbrev Jet (I : Type) := I → I → I → I → I → ℝ

structure Laws (D : Jet I) : Prop where
  left : ∀ i a b c d, D i a b c d = -D i b a c d
  pair : ∀ i a b c d, D i a b c d = D i c d a b
  second : ∀ i a b c d, D i a b c d + D a b i c d + D b i a c d = 0

def grad (s : I → ℝ) (D : Jet I) (k : I) := ∑ a, ∑ b, s a * s b * D k a b a b
def divRic (s : I → ℝ) (D : Jet I) (k : I) := ∑ a, ∑ b, s a * s b * D a b a b k

theorem contracted (s : I → ℝ) {D : Jet I} (h : Laws D) (k : I) :
    grad s D k = 2 * divRic s D k := by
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

/-- The extra scalar coefficient relative to the Einstein tensor. -/
def shift (x S L : ℝ) := L + (1-x)*S/2

theorem pathLaw {x S L : ℝ → ℝ} {a dx dS dL : ℝ}
    (hx : HasDerivAt x dx a) (hs : HasDerivAt S dS a) (hl : HasDerivAt L dL a) :
    HasDerivAt (fun t => shift (x t) (S t) (L t))
      (dL + ((1-x a)*dS-S a*dx)/2) a := by
  unfold shift
  convert hl.add ((((hasDerivAt_const a (1 : ℝ)).sub hx).mul hs).div_const 2) using 1
  simp only [Pi.sub_apply]; ring

theorem exchange (s : I → ℝ) {D : Jet I} (h : Laws D) (k : I)
    (x S dx dL Q : ℝ) :
    divRic s D k - (x*grad s D k + S*dx)/2 + dL = Q ↔
    2*(Q-dL) = (1-x)*grad s D k - S*dx := by
  rw [contracted s h]
  constructor <;> intro e <;> linarith

theorem degeneracy (x y S L : ℝ) :
    shift x S L = shift y S (L+(y-x)*S/2) := by unfold shift; ring

theorem varyingExample (t : ℝ) : shift t t ((t^2-t)/2) = 0 := by unfold shift; ring

theorem rigidAtZero {x S : ℝ → ℝ} {a : ℝ} (hz : S a = 0)
    (hc : ∀ t, HasDerivAt (fun z => shift (x z) (S z) 0) 0 t)
    (t : ℝ) (ht : S t ≠ 0) : x t = 1 := by
  let f : ℝ → ℝ := fun z => shift (x z) (S z) 0
  have h : f t = f a := is_const_of_deriv_eq_zero (fun y => (hc y).differentiableAt)
    (fun y => (hc y).deriv) t a
  simp [f, shift, hz, ht] at h
  linarith

/-- Flat four-dimensional dust equations in normalized units. -/
def background (H dH rho K L : ℝ) : Prop :=
  3 * H^2 = K * rho + L ∧ -2 * dH = K * rho

theorem reconstruct (H dH rho K L : ℝ) (hr : rho ≠ 0) :
    background H dH rho K L ↔ K = -2*dH/rho ∧ L = 3*H^2+2*dH := by
  rw [background, eq_div_iff hr]
  constructor <;> rintro ⟨a,b⟩ <;> constructor <;> linarith

theorem vacuumFreedom (H K : ℝ) : background H 0 0 K (3 * H^2) := by
  simp [background]

def hubble (t : ℝ) := 1/t
def dust (t : ℝ) := 1/t^3
def coupling (t : ℝ) := 2*t
def vacuumTerm (t : ℝ) := 1/t^2

theorem derivatives (t : ℝ) (ht : 0 < t) :
    HasDerivAt hubble (-1/t^2) t ∧ HasDerivAt dust (-3/t^4) t ∧
    HasDerivAt coupling 2 t ∧ HasDerivAt vacuumTerm (-2/t^3) t := by
  have hn := ht.ne'
  have e := hasDerivAt_id' t
  unfold hubble dust coupling vacuumTerm
  refine ⟨?_, ?_, ?_, ?_⟩
  · convert (hasDerivAt_const t (1 : ℝ)).div e hn using 1
    ring
  · convert (hasDerivAt_const t (1 : ℝ)).div (e.pow 3) (pow_ne_zero _ hn) using 1
    simp only [Pi.pow_apply]
    field_simp
    ring
  · simpa using e.const_mul (2 : ℝ)
  · convert (hasDerivAt_const t (1 : ℝ)).div (e.pow 2) (pow_ne_zero _ hn) using 1
    simp only [Pi.pow_apply]
    field_simp
    ring

theorem evolvingDust (t : ℝ) (ht : 0 < t) :
    background (hubble t) (deriv hubble t) (dust t) (coupling t) (vacuumTerm t) ∧
    deriv dust t + 3*hubble t*dust t = 0 ∧
    deriv vacuumTerm t + dust t * deriv coupling t = 0 ∧
    0 < deriv coupling t ∧ deriv vacuumTerm t < 0 := by
  obtain ⟨a,b,c,d⟩ := derivatives t ht
  rw [a.deriv,b.deriv,c.deriv,d.deriv]
  unfold background hubble dust coupling vacuumTerm
  refine ⟨⟨?_,?_⟩,?_,?_,by norm_num,div_neg_of_neg_of_pos (by norm_num) (by positivity)⟩ <;>
    field_simp <;> ring

theorem exchangeRequired (H dH rho dr K dK dL : ℝ)
    (acc : -2*dH = K*rho) (matter : dr + 3*H*rho = 0)
    (friedmannDerivative : 6*H*dH = dK*rho + K*dr + dL) :
    dL + rho*dK = 0 := by
  linear_combination -3*H*acc - K*matter - friedmannDerivative

/-- The trace of Ricci minus x times half its trace times the metric,
    in a signed orthonormal frame. -/
theorem signedTrace (s r : I → ℝ) (signs : ∀ i, s i * s i = 1) (x : ℝ) :
    (∑ i, s i * (r i - x * (∑ j, s j * r j) * s i / 2)) =
      (1 - (Fintype.card I : ℝ)*x/2) * (∑ j, s j * r j) := by
  let S := ∑ j, s j * r j
  have e (i : I) : s i * (r i - x * S * s i / 2) = s i * r i - x*S/2 := by
    linear_combination -(x*S/2) * signs i
  change (∑ i, s i * (r i - x * S * s i / 2)) = (1 - _)*S
  simp_rw [e, sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul]
  unfold S
  ring

theorem traceException (n x S : ℝ) (hn : n ≠ 0) (hs : S ≠ 0) :
    (1-n*x/2)*S = 0 ↔ x = 2/n := by
  rw [mul_eq_zero, or_iff_left hs, eq_div_iff hn]
  constructor <;> intro e <;> linarith

theorem pureTraceBranch (n x S : ℝ) (hn : n ≠ 0) (hs : S ≠ 0) :
    S/n - x*S/2 = 0 ↔ x = 2/n := by
  rw [eq_div_iff hn]
  field_simp
  rw [mul_zero, mul_eq_zero, or_iff_right hs]
  constructor <;> intro e <;> linarith

theorem rayStationary {V : Type} (a b c : V → ℝ) :
    (∀ v, deriv (ray (a v) (b v) (c v)) 0 = 0) ↔ ∀ v, a v = 0 := by
  simp_rw [fun v => (variation (a v) (b v) (c v)).deriv]

#print axioms squareRule
#print axioms allSplits
#print axioms examples
#print axioms extraDirections
#print axioms variation
#print axioms zeroValue
#print axioms contracted
#print axioms pathLaw
#print axioms exchange
#print axioms degeneracy
#print axioms varyingExample
#print axioms rigidAtZero
#print axioms reconstruct
#print axioms vacuumFreedom
#print axioms derivatives
#print axioms evolvingDust
#print axioms exchangeRequired
#print axioms signedTrace
#print axioms traceException
#print axioms pureTraceBranch
#print axioms rayStationary

end
end StarWarp.Dynamics
