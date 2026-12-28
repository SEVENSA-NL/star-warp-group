import Mathlib.Tactic

namespace StarWarp.Modes
noncomputable section
open Finset

abbrev I := Fin 14
abbrev Vec := I → ℝ
abbrev Mat := I → I → ℝ

def metric (s : Vec) (i j : I) := if i = j then s i else 0
def tr (s : Vec) (m : Mat) := ∑ i, s i * m i i
def along (s k : Vec) (m : Mat) (i : I) := ∑ j, m i j * (s j * k j)
def twist (s k : Vec) (m : Mat) (i : I) :=
  along s k (fun a b => m b a) i - along s k m i

/- The adapted frame may have one or two active momentum coordinates.
Only the existence of unused test axes and a nonzero pivot is needed. -/
structure Frame (s k : Vec) (r : I) : Prop where
  pivot : k r ≠ 0
  regular : ∀ i, s i ≠ 0
  spare : ∀ i, ∃ p, p ≠ r ∧ p ≠ i ∧ k p = 0

def skew (m : Mat) (i j : I) := m i j - m j i
def cccCore (s : Vec) (m : Mat) (j v : I) :=
  2*m j v + tr s m * metric s j v + skew m j v
def caaCore (s : Vec) (m : Mat) (j v : I) :=
  m j v + m v j - tr s m * metric s j v

/- Full vector-input symbol rows, including longitudinal tests.
The first two indices label an internal bivector, the last a form test. -/
def CCC (s k : Vec) (m : Mat) : Prop :=
  ∀ i j v, k i * cccCore s m j v - k j * cccCore s m i v -
    k v * skew m j i + 2 * (metric s i v * twist s k m j -
      metric s j v * twist s k m i) = 0

def CAA (s k : Vec) (m : Mat) : Prop :=
  ∀ i j v, k i * caaCore s m j v - k j * caaCore s m i v -
    metric s i v * along s k m j + metric s j v * along s k m i = 0

variable {s k : Vec} {r : I} {m : Mat}

theorem alignmentC (f : Frame s k r) (h : CCC s k m) :
    ∃ c : ℝ, ∀ i, twist s k m i = c * k i := by
  refine ⟨twist s k m r / k r, ?_⟩
  intro i
  obtain ⟨p, pr, pi, hp⟩ := f.spare i
  have a := h p i p
  have b := h p r p
  simp only [hp, metric, if_pos, if_neg pi.symm, if_neg pr.symm] at a b
  rw [div_mul_eq_mul_div, eq_div_iff f.pivot]
  apply mul_left_cancel₀ (f.regular p)
  linear_combination k r / 2 * a - k i / 2 * b

theorem alignmentA (f : Frame s k r) (h : CAA s k m) :
    ∃ c : ℝ, ∀ i, along s k m i = c * k i := by
  refine ⟨along s k m r / k r, ?_⟩
  intro i
  obtain ⟨p, pr, pi, hp⟩ := f.spare i
  have a := h p i p
  have b := h p r p
  simp only [hp, metric, if_pos, if_neg pi.symm, if_neg pr.symm] at a b
  rw [div_mul_eq_mul_div, eq_div_iff f.pivot]
  apply mul_left_cancel₀ (f.regular p)
  linear_combination -k r * a + k i * b

theorem skewCancel (f : Frame s k r) (h : CCC s k m) (c : ℝ)
    (hc : ∀ i, twist s k m i = c * k i) (i j v : I) :
    k i * skew m j v - k j * skew m i v - k v * skew m j i = 0 := by
  have a := h v j r
  have b := h v i r
  have d := h i j r
  simp only [hc] at a b d
  apply mul_left_cancel₀ f.pivot
  linear_combination -k i * a + k j * b + k v * d

theorem kernelC (f : Frame s k r) :
    CCC s k m ↔ ∃ (c : ℝ) (z : Vec), (∀ i, twist s k m i = c*k i) ∧
      ∀ i v, 2*m i v + (tr s m - 2*c)*metric s i v = k i*z v := by
  constructor
  · intro h
    obtain ⟨c,hc⟩ := alignmentC f h
    refine ⟨c, fun v => (2*m r v + (tr s m - 2*c)*metric s r v) / k r, hc, ?_⟩
    intro i v
    rw [← mul_div_assoc, eq_div_iff f.pivot]
    have a := h r i v
    simp only [cccCore, hc] at a
    linear_combination a - skewCancel f h c hc r i v
  · rintro ⟨c,z,hc,hz⟩ i j v
    simp only [cccCore, skew, hc]
    have symm (u w : I) : metric s u w = metric s w u := by
      by_cases hw : u = w
      · rw [hw]
      · simp [metric, hw, Ne.symm hw]
    have a := hz v j
    have b := hz v i
    have d := hz j i
    rw [symm v j] at a
    rw [symm v i] at b
    rw [symm j i] at d
    linear_combination (3*k i/2) * hz j v - (3*k j/2) * hz i v -
      (k i/2) * a + (k j/2) * b - (k v/2) * d + (k v/2) * hz i j

theorem kernelA (f : Frame s k r) :
    CAA s k m ↔ ∃ (c b : ℝ), (∀ i, along s k m i = c*k i) ∧
      ∀ i v, m i v + m v i - (tr s m - c)*metric s i v = b*k i*k v := by
  constructor
  · intro h
    obtain ⟨c,hc⟩ := alignmentA f h
    let w : Mat := fun i v => m i v + m v i - (tr s m - c)*metric s i v
    have eq (i v : I) : k r * w i v = k i * w r v := by
      have a := h r i v
      simp only [caaCore, hc] at a
      unfold w
      linear_combination a
    have symm (v : I) : w r v = w v r := by
      by_cases hv : r = v
      · rw [hv]
      · simp [w, metric, hv, Ne.symm hv, add_comm]
    refine ⟨c, w r r / (k r * k r), hc, ?_⟩
    intro i v
    change w i v = _
    rw [div_mul_eq_mul_div, div_mul_eq_mul_div, eq_div_iff (mul_ne_zero f.pivot f.pivot)]
    have a := eq i v
    rw [symm v] at a
    linear_combination k r * a + k i * eq v r
  · rintro ⟨c,b,hc,hb⟩ i j v
    simp only [caaCore, hc]
    linear_combination k i * hb j v - k j * hb i v

theorem skewSector (f : Frame s k r) (hs : ∀ i j, m i j = -m j i)
    (hk : ∀ i, along s k m i = 0) : CAA s k m := by
  have ht : tr s m = 0 := by
    apply Finset.sum_eq_zero
    intro i _
    have hi : m i i = 0 := by linarith [hs i i]
    rw [hi, mul_zero]
  apply (kernelA f).mpr
  refine ⟨0,0,by simpa using hk, ?_⟩
  intro i v
  rw [ht, hs i v]
  ring

/- One normalized positive form axis u and one positive internal axis x.
They may coincide. The derivative covector need not have nonzero norm. -/
def single (u x : I) : Mat := fun i j => if i = x ∧ j = u then 1 else 0

theorem rejectSingle (u x : I) (kr : k r ≠ 0) (ku : k u = 0)
    (kx : k x = 0) (su : s u = 1) :
    ¬ CCC s k (single u x) ∧ ¬ CAA s k (single u x) := by
  have ht : tr s (single u x) = if x = u then (1:ℝ) else 0 := by
    unfold tr
    rw [Finset.sum_eq_single u]
    · simp [single, su, eq_comm]
    · intro i _ ne
      simp [single, ne]
    · simp
  have ha (i : I) : along s k (single u x) i = 0 := by
    apply Finset.sum_eq_zero
    intro j _
    by_cases h : j = u
    · simp [h,ku]
    · simp [single,h]
  have hb (i : I) : twist s k (single u x) i = 0 := by
    rw [twist,ha,sub_zero]
    apply Finset.sum_eq_zero
    intro j _
    by_cases h : j = x
    · simp [h,kx]
    · simp [single,h]
  constructor
  · intro H
    have a := H r x u
    simp only [cccCore, ht, hb, ku, kx] at a
    by_cases h : x = u
    · subst x
      norm_num [skew, single, metric, su] at a
      exact kr a
    · norm_num [skew, single, metric, h, Ne.symm h] at a
      exact kr a
  · intro H
    have a := H r x u
    simp only [caaCore, ht, ha, kx] at a
    by_cases h : x = u
    · subst x
      norm_num [single, metric, su] at a
      exact kr a
    · norm_num [single, metric, h, Ne.symm h] at a
      exact kr a

/- Project the polarized cubic vertex onto skew vector amplitudes.
A, B and C below have both indices lowered. -/
def skewInput (a : Mat) : Prop := ∀ i j, a i j = -a j i

def comp (s : Vec) (a b : Mat) (i j : I) := ∑ t, a i t * s t * b t j

def direct (s : Vec) (a b : Mat) (i j : I) :=
  tr s a * b i j + tr s b * a i j - comp s a b i j - comp s b a i j

def contract (s : Vec) (c d : Mat) := ∑ i, ∑ j, s i * s j * c i j * d i j

variable {a b c : Mat}

theorem noTrace (ha : skewInput a) (s : Vec) : tr s a = 0 := by
  apply Finset.sum_eq_zero
  intro i _
  have h : a i i = 0 := by linarith [ha i i]
  rw [h, mul_zero]

theorem reverseProduct (ha : skewInput a) (hb : skewInput b) (s : Vec) (i j : I) :
    comp s a b i j = comp s b a j i := by
  apply Finset.sum_congr rfl
  intro t _
  rw [ha i t, hb t j]
  ring

theorem directZero (ha : skewInput a) (hb : skewInput b) (hc : skewInput c) (s : Vec) :
    contract s c (direct s a b) = 0 := by
  have ds (i j : I) : direct s a b i j = direct s a b j i := by
    unfold direct
    rw [noTrace ha, noTrace hb, reverseProduct ha hb s i j, reverseProduct hb ha s i j]
    ring
  have hh : contract s c (direct s a b) + contract s c (direct s a b) = 0 := by
    unfold contract
    conv_lhs =>
      lhs
      rw [Finset.sum_comm]
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_eq_zero
    intro i _
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_eq_zero
    intro j _
    rw [hc j i, ds j i]
    ring
  linarith

variable {R : Type*} [Ring R]

theorem commVector (u x y : R) :
    u*(x*y-y*x) - (x*y-y*x)*u =
      ((u*x+x*u)*y + y*(u*x+x*u)) - ((u*y+y*u)*x + x*(u*y+y*u)) := by
  noncomm_ring

/- Q may have any internal grades. No scalar-only projection is assumed. -/
theorem nestedZero (t : R →+ ℝ) (cyc : ∀ x y, t (x*y) = t (y*x))
    (x g q : R) (hx : x*g + g*x = 0) : t (x*(g*q+q*g)) = 0 := by
  calc
    _ = t ((x*g+g*x)*q) := by
      rw [mul_add, add_mul, map_add, map_add, ← mul_assoc, ← mul_assoc,
        cyc (x*q) g, mul_assoc g x q]
    _ = 0 := by rw [hx, zero_mul, map_zero]

theorem traceVector (t : R →+ ℝ) (cyc : ∀ x y, t (x*y) = t (y*x))
    (x y : R) : 2 * t (x*y) = t (x*y+y*x) := by
  rw [map_add, cyc y x]
  ring

#print axioms noTrace
#print axioms reverseProduct
#print axioms directZero
#print axioms commVector
#print axioms nestedZero
#print axioms traceVector

#print axioms alignmentC
#print axioms alignmentA
#print axioms skewCancel
#print axioms kernelC
#print axioms kernelA
#print axioms skewSector
#print axioms rejectSingle

end
end StarWarp.Modes
