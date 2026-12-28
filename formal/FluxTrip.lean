import Mathlib.Tactic
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

namespace StarWarp.Flux
noncomputable section

/- Integrands already include the azimuthal factor. -/
def energy (f : ℝ → ℝ) : ℝ := ∫ q in (-1 : ℝ)..1, f q
def momentum (f : ℝ → ℝ) : ℝ := ∫ q in (-1 : ℝ)..1, q * f q

theorem cubic (A B C D : ℝ) :
    (∫ q in (-1 : ℝ)..1, A + B*q + C*q^2 + D*q^3) = 2*A + 2*C/3 := by
  let F := fun x : ℝ => A*x + (B/2)*x^2 + (C/3)*x^3 + (D/4)*x^4
  have hd : ∀ x : ℝ, HasDerivAt F (A + B*x + C*x^2 + D*x^3) x := by
    intro x
    have d := hasDerivAt_id' x
    convert (((d.const_mul A).add ((d.pow 2).const_mul (B/2))).add
      ((d.pow 3).const_mul (C/3))).add ((d.pow 4).const_mul (D/4)) using 1
    ring
  have hc : Continuous (fun x : ℝ => A + B*x + C*x^2 + D*x^3) := by fun_prop
  have hi := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (f := F) (f' := fun x : ℝ => A + B*x + C*x^2 + D*x^3)
    (a := -1) (b := 1) (fun x _ => hd x) (hc.intervalIntegrable _ _)
  rw [hi]
  unfold F
  ring

def profile (A B C q : ℝ) : ℝ := (A + B*q + C*q^2)/2

theorem moments (A B C : ℝ) :
    energy (profile A B C) = A + C/3 ∧ momentum (profile A B C) = B/3 := by
  have e : profile A B C = fun q : ℝ => A/2 + B/2*q + C/2*q^2 + 0*q^3 := by
    funext q
    unfold profile
    ring
  have p : (fun q : ℝ => q * profile A B C q) =
      fun q : ℝ => 0 + A/2*q + B/2*q^2 + C/2*q^3 := by
    funext q
    unfold profile
    ring
  constructor
  · unfold energy
    rw [e, cubic]
    ring
  · unfold momentum
    rw [p, cubic]
    ring

theorem affine (A B : ℝ) (hA : 0 < A)
    (hn : ∀ q : ℝ, -1 ≤ q → q ≤ 1 → 0 ≤ profile A B 0 q) :
    |momentum (profile A B 0)| / energy (profile A B 0) ≤ 1/3 := by
  have hp := hn 1 (by norm_num) (by norm_num)
  have hm := hn (-1) (by norm_num) (by norm_num)
  unfold profile at hp hm
  rw [(moments A B 0).1, (moments A B 0).2, zero_div, add_zero, div_le_iff₀ hA]
  apply abs_le.mpr
  constructor <;> linarith

theorem excluded :
    (∀ q : ℝ, 0 ≤ profile 1 2 1 q) ∧
    |momentum (profile 1 2 1)| / energy (profile 1 2 1) = 1/2 := by
  constructor
  · intro q
    unfold profile
    nlinarith [sq_nonneg (1+q)]
  · rw [(moments 1 2 1).1, (moments 1 2 1).2]
    norm_num

/- Exterior matter component from equation (2), radius strictly positive. -/
def density (m a mdot r q : ℝ) : ℝ := (-mdot - 3*m*a*q) / (4*Real.pi*r^2)

def radiation (m a mdot r q : ℝ) : ℝ := 2*Real.pi*r^2*density m a mdot r q

theorem reduce (m a mdot r : ℝ) (hr : 0 < r) :
    radiation m a mdot r = profile (-mdot) (-3*m*a) 0 := by
  funext q
  unfold radiation density profile
  have hpi := Real.pi_pos
  field_simp
  ring

theorem balance (m a mdot r : ℝ) (hr : 0 < r) :
    energy (radiation m a mdot r) = -mdot ∧
    momentum (radiation m a mdot r) = -m*a := by
  rw [reduce m a mdot r hr, (moments _ _ _).1, (moments _ _ _).2]
  constructor <;> ring

theorem sourceLoss (m a mdot r : ℝ) (hm : 0 ≤ m) (hr : 0 < r)
    (hn : ∀ q : ℝ, -1 ≤ q → q ≤ 1 → 0 ≤ density m a mdot r q) :
    3*m*|a| ≤ -mdot := by
  have h : 0 < 4*Real.pi*r^2 := by positivity
  have hp := hn 1 (by norm_num) (by norm_num)
  have hn' := hn (-1) (by norm_num) (by norm_num)
  unfold density at hp hn'
  rw [le_div_iff₀ h, zero_mul] at hp hn'
  rw [← abs_of_nonneg (show 0 ≤ 3*m by positivity), ← abs_mul]
  apply abs_le.mpr
  constructor <;> linarith

theorem saturated (m a r : ℝ) (hr : 0 < r) (ha : 0 < 3*m*|a|) :
    |momentum (radiation m a (-(3*m*|a|)) r)| /
      energy (radiation m a (-(3*m*|a|)) r) = 1/3 := by
  rw [(balance _ _ _ _ hr).1, (balance _ _ _ _ hr).2, neg_neg, div_eq_iff ha.ne']
  have hm : 0 ≤ m := by
    by_contra! h
    exact (not_lt_of_ge (mul_nonpos_of_nonpos_of_nonneg
      (show 3*m ≤ 0 by linarith) (abs_nonneg a))) ha
  rw [abs_mul, abs_neg, abs_of_nonneg hm]
  ring

#print axioms cubic
#print axioms moments
#print axioms affine
#print axioms excluded
#print axioms reduce
#print axioms balance
#print axioms sourceLoss
#print axioms saturated

end
end StarWarp.Flux

namespace StarWarp.Trip
open Real Set
noncomputable section

/- Exterior retarded time. Balance of the outgoing positive light-cone
component of four-momentum. E = -dm and P = -m a in the rest frame. -/
structure Burn (m χ dm a v : ℝ → ℝ) (i f : ℝ) : Prop where
  pos : ∀ t ∈ Icc i f, 0 < m t
  mass : ∀ t ∈ Icc i f, HasDerivAt m (dm t) t
  boost : ∀ t ∈ Icc i f, HasDerivAt χ (v t) t
  balance : ∀ t ∈ Icc i f,
    HasDerivAt (fun u => m u * exp (χ u)) (-(-dm t - m t*a t) * exp (χ t)) t
  emission : ∀ t ∈ Icc i f, 3*m t*|a t| ≤ -dm t
  cm : ContinuousOn dm (Icc i f)
  ca : ContinuousOn a (Icc i f)

variable {m χ dm a v : ℝ → ℝ} {i f : ℝ}

theorem acceleration (b : Burn m χ dm a v i f) (t : ℝ) (h : t ∈ Icc i f) : v t = a t := by
  have eq := ((b.mass t h).mul (b.boost t h).exp).unique (b.balance t h)
  apply mul_left_cancel₀ (b.pos t h).ne'
  apply mul_right_cancel₀ (Real.exp_pos (χ t)).ne'
  linarith

theorem leg (b : Burn m χ dm a v i f) {x y : ℝ} (hi : i ≤ x) (h : x ≤ y) (hf : y ≤ f)
    (s : ℝ) (hs : s = 1 ∨ s = -1) :
    log (m y) - log (m x) ≤ (-3*s*χ y) - (-3*s*χ x) := by
  have sub : Icc x y ⊆ Icc i f := Icc_subset_Icc hi hf
  have sub' : uIcc x y ⊆ Icc i f := by rwa [uIcc_of_le h]
  have c : ContinuousOn m (Icc i f) :=
    fun t ht => (b.mass t ht).continuousAt.continuousWithinAt
  have hm : IntervalIntegrable (fun t => dm t / m t) MeasureTheory.volume x y :=
    ((b.cm.div c (fun t ht => (b.pos t ht).ne')).mono sub').intervalIntegrable
  have ha : IntervalIntegrable (fun t => -3*s*a t) MeasureTheory.volume x y :=
    ((continuousOn_const.mul b.ca).mono sub').intervalIntegrable
  have lm := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (f := fun t => log (m t)) (fun t ht =>
      (b.mass t (sub' ht)).log (b.pos t (sub' ht)).ne') hm
  have la := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (f := fun t => -3*s*χ t) (fun t ht => by
      rw [← acceleration b t (sub' ht)]
      exact (b.boost t (sub' ht)).const_mul _) ha
  rw [← lm, ← la]
  refine intervalIntegral.integral_mono_on h hm ha ?_
  intro t ht
  have p := b.pos t (sub ht)
  have e := b.emission t (sub ht)
  rw [div_le_iff₀ p]
  rcases hs with rfl | rfl
  · nlinarith [mul_le_mul_of_nonneg_left (le_abs_self (a t)) p.le]
  · nlinarith [mul_le_mul_of_nonneg_left (neg_le_abs (a t)) p.le]

theorem trip (b : Burn m χ dm a v i f) {p : ℝ} (hi : i ≤ p) (hf : p ≤ f)
    (start : χ i = 0) (finish : χ f = 0) :
    m f / m i ≤ exp (-6 * χ p) := by
  have l := leg b le_rfl hi hf 1 (.inl rfl)
  have r := leg b hi hf le_rfl (-1) (.inr rfl)
  have pi := b.pos i ⟨le_rfl,hi.trans hf⟩
  have pf := b.pos f ⟨hi.trans hf,le_rfl⟩
  rw [← Real.log_le_iff_le_exp (div_pos pf pi), Real.log_div pf.ne' pi.ne']
  rw [start] at l
  rw [finish] at r
  linarith

theorem speed (z : ℝ) (hz : tanh z = 9/10) : exp (2*z) = 19 := by
  rw [Real.tanh_eq_sinh_div_cosh, div_eq_iff (cosh_pos z).ne', sinh_eq, cosh_eq,
      exp_neg] at hz
  have he := (exp_pos z).ne'
  field_simp at hz
  rw [two_mul, exp_add]
  nlinarith

theorem benchmark (b : Burn m χ dm a v i f) {p : ℝ} (hi : i ≤ p) (hf : p ≤ f)
    (start : χ i = 0) (finish : χ f = 0) (peak : tanh (χ p) = 9/10) :
    m f / m i ≤ 1/6859 := by
  apply (trip b hi hf start finish).trans
  rw [show -6*χ p = -(2*χ p+2*χ p+2*χ p) by ring, exp_neg, exp_add, exp_add, speed _ peak]
  norm_num


open StarWarp.Flux

/- The positive null component transforms with exp χ. Conservation
is imposed on the integral flux itself, before evaluating the moments. -/
theorem fromDensity (r : ℝ → ℝ)
    (pos : ∀ t ∈ Icc i f, 0 < m t) (rad : ∀ t ∈ Icc i f, 0 < r t)
    (mass : ∀ t ∈ Icc i f, HasDerivAt m (dm t) t)
    (boost : ∀ t ∈ Icc i f, HasDerivAt χ (v t) t)
    (cm : ContinuousOn dm (Icc i f)) (ca : ContinuousOn a (Icc i f))
    (nonneg : ∀ t ∈ Icc i f, ∀ q : ℝ, -1 ≤ q → q ≤ 1 →
      0 ≤ density (m t) (a t) (dm t) (r t) q)
    (conserve : ∀ t ∈ Icc i f,
      let F := radiation (m t) (a t) (dm t) (r t)
      HasDerivAt (fun u => m u * exp (χ u)) (-(energy F + momentum F)*exp (χ t)) t) :
    Burn m χ dm a v i f := by
  refine ⟨pos, mass, boost, ?_, ?_, cm, ca⟩
  · intro t ht
    have hc := conserve t ht
    dsimp only at hc
    rw [(balance _ _ _ _ (rad t ht)).1, (balance _ _ _ _ (rad t ht)).2,
      neg_mul (m t) (a t), ← sub_eq_add_neg] at hc
    exact hc
  · intro t ht
    exact sourceLoss _ _ _ _ (pos t ht).le (rad t ht) (nonneg t ht)

theorem accumulated (b : Burn m χ dm a v i f) (h : i ≤ f) :
    (∫ t in i..f, 3 * |a t|) ≤ log (m i) - log (m f) := by
  have sub : uIcc i f ⊆ Icc i f := by rw [uIcc_of_le h]
  have c : ContinuousOn m (Icc i f) :=
    fun t ht => (b.mass t ht).continuousAt.continuousWithinAt
  have hm : IntervalIntegrable (fun t => -(dm t / m t)) MeasureTheory.volume i f :=
    (((b.cm.div c (fun t ht => (b.pos t ht).ne')).neg).mono sub).intervalIntegrable
  have ha : IntervalIntegrable (fun t => 3*|a t|) MeasureTheory.volume i f :=
    ((continuousOn_const.mul b.ca.abs).mono sub).intervalIntegrable
  have lm := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (f := fun t => -log (m t)) (fun t ht =>
      ((b.mass t (sub ht)).log (b.pos t (sub ht)).ne').neg) hm
  rw [show log (m i) - log (m f) = -log (m f) - -log (m i) by ring, ← lm]
  refine intervalIntegral.integral_mono_on h ha hm ?_
  intro t ht
  rw [← neg_div, le_div_iff₀ (b.pos t ht)]
  linarith [b.emission t ht]

theorem boosted (E P z : ℝ) :
    (cosh z * E + sinh z * P) + (sinh z * E + cosh z * P) = (E+P)*exp z := by
  rw [cosh_eq, sinh_eq]
  ring

#print axioms boosted
#print axioms fromDensity
#print axioms accumulated

#print axioms acceleration
#print axioms leg
#print axioms trip
#print axioms speed
#print axioms benchmark
end
end StarWarp.Trip
