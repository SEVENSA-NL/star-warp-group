import Envelope
import Balance

namespace StarWarp.Cycle
noncomputable section
open Real

/- s reflects the polar direction. M sets both the mass and duration. -/
theorem rescale (G H J K L b c m dm M s : ℝ) (hm : 0 < M) (hs : s^2=1) :
    Balance.source G (s*H) (s*K) L (s*b/M) (c/M) (M*m) dm =
      Balance.source G H K L b c m dm ∧
    Balance.wave G (s*H) J = Balance.wave G H J := by
  constructor
  · unfold Balance.source
    field_simp
    ring_nf
    simp [hs]
  · unfold Balance.wave Balance.C
    rw [mul_pow,hs,one_mul]

theorem dilation (M : ℝ) (hm : 0 < M) (f : ℝ → ℝ) :
    (∫ u in (0:ℝ)..M, f (u/M)) = M * ∫ t in (0:ℝ)..1, f t := by
  rw [intervalIntegral.integral_comp_div f hm.ne',zero_div,div_self hm.ne',smul_eq_mul]

def r : ℝ := 19/35
def peak := -log r / 3 + 8/945

theorem positive : 0 < peak := by
  have hn := Real.log_neg (show 0 < r by norm_num [r]) (show r < 1 by norm_num [r])
  unfold peak
  linarith

theorem single (M s : ℝ) (hm : 0 < M) :
    (∫ u in (0:ℝ)..M, (s/M)*Envelope.driftA (1/96) 2 (u/M)) = -s*peak := by
  rw [intervalIntegral.integral_const_mul, dilation M hm, Envelope.winner.2.2]
  unfold peak r
  field_simp
  ring

def step (M x s : ℝ) := (M*r, x-s*peak)

theorem milestones :
    step 1 0 1 = (r,-peak) ∧ step r (-peak) (-1) = (r^2,0) ∧
    step (r^2) 0 (-1) = (r^3,peak) ∧ step (r^3) peak 1 = (r^4,0) := by
  norm_num [step,r]

def light (M x s : ℝ) := M * exp (s*x)

theorem telescoping (s : ℝ) :
    (light 1 0 s - light r (-peak) s) + (light r (-peak) s - light (r^2) 0 s) +
    (light (r^2) 0 s - light (r^3) peak s) + (light (r^3) peak s - light (r^4) 0 s)
      = 1-r^4 := by
  simp only [light,mul_zero,exp_zero]
  ring

theorem rest (plus minus : ℝ) (hp : plus = 1-r^4) (hm : minus = 1-r^4) :
    (plus+minus)/2 = 1-r^4 ∧ (plus-minus)/2 = 0 ∧ 0 < r^4 ∧ r^4 < 1 := by
  subst plus minus
  norm_num [r]

theorem ratio (n : ℕ) :
    r^n / exp (-(3*n*peak)) = exp (n*(8/315)) := by
  have e : r^n = exp ((n:ℝ) * log r) := by
    rw [Real.exp_nat_mul, Real.exp_log (by norm_num [r])]
  rw [e, ← Real.exp_sub]
  unfold peak
  congr 1
  ring

theorem gain :
    r^2 / exp (-6*peak) = exp (16/315) ∧
    r^4 / exp (-12*peak) = exp (32/315) ∧ exp (-12*peak) < r^4 := by
  have a := ratio 2
  have b := ratio 4
  norm_num at a b
  rw [neg_mul, neg_mul]
  have h : 1 < exp ((32:ℝ)/315) := Real.one_lt_exp_iff.mpr (by norm_num)
  rw [← b, lt_div_iff₀ (Real.exp_pos _), one_mul] at h
  exact ⟨a,b,h⟩

/- A proxy for position. d is the sum of all active displacements.
A coast in either direction offsets the residual exactly. -/
theorem closure (d β : ℝ) (hb : 0 < β) :
    ∃ t₁ t₂ : ℝ, 0 ≤ t₁ ∧ 0 ≤ t₂ ∧ d - β*t₁ + β*t₂ = 0 := by
  by_cases hd : 0 ≤ d
  · refine ⟨d/β, 0, div_nonneg hd hb.le, le_rfl, ?_⟩
    field_simp
    ring
  · refine ⟨0, -d/β, le_rfl, div_nonneg (by linarith) hb.le, ?_⟩
    field_simp
    ring

theorem velocity : 0 < Real.tanh peak := by
  rw [Real.tanh_eq_sinh_div_cosh]
  apply div_pos _ (Real.cosh_pos _)
  rw [Real.sinh_eq]
  exact div_pos (sub_pos.mpr (Real.exp_lt_exp.mpr (by linarith [positive]))) (by norm_num)

/- A fixed interior direction in the initial sky. z = 1/V.
The signed amplitude is even in q and has a fixed dyad phase. -/
def shear (q z : ℝ → ℝ) (u : ℝ) :=
  Balance.amplitude (Envelope.k (1/96) u) (1-(q u)^2) * z u

theorem sign (q z : ℝ → ℝ) (u : ℝ) (hu : 0 < u) (hf : u < 1)
    (hq : (q u)^2 < 1) (hz : 0 < z u) : 0 < shear q z u := by
  have p : 0 < StarWarp.Switch.ramp u := by
    unfold StarWarp.Switch.ramp
    exact mul_pos (mul_pos (by norm_num) hu) (by linarith)
  obtain ⟨_,pu,_,lu,_,_,_⟩ := StarWarp.Switch.window u hu.le hf.le
  apply mul_pos _ hz
  apply Balance.signalInside
  · unfold Envelope.k StarWarp.Switch.loss
    positivity
  · unfold Envelope.k
    nlinarith [mul_le_mul_of_nonneg_left lu p.le]
  · linarith
  · nlinarith [sq_nonneg (q u)]

def view (q z : ℝ → ℝ) :=
  ContinuousOn (shear q z) (Set.Icc (0:ℝ) 1) ∧
  ∀ u ∈ Set.Ioo (0:ℝ) 1, (q u)^2 < 1 ∧ 0 < z u

def change (q z : ℝ → ℝ) := ∫ u in (0:ℝ)..1, shear q z u

theorem memory (q z : ℝ → ℝ) (h : view q z) : 0 < change q z := by
  apply intervalIntegral.integral_pos (by norm_num) h.1
  · intro u hu
    rcases lt_or_eq_of_le hu.2 with hf|hf
    · obtain ⟨hq,hz⟩ := h.2 u ⟨hu.1,hf⟩
      exact (sign q z u hu.1 hf hq hz).le
    · subst u
      norm_num [shear,Balance.amplitude,Envelope.k,StarWarp.Switch.ramp]
  · obtain ⟨hq,hz⟩ := h.2 (1/2) (by norm_num [Set.mem_Ioo])
    exact ⟨1/2, by norm_num [Set.mem_Icc], sign q z _ (by norm_num) (by norm_num) hq hz⟩

theorem shearWeight (V A : ℝ) (hv : 0 < V) :
    ((A/V)/V)*V = A*(1/V) := by
  field_simp

theorem reflect (q z : ℝ → ℝ) (u : ℝ) :
    shear (fun t => -q t) z u = shear q z u := by
  simp [shear]

theorem pole (q z : ℝ → ℝ) (u : ℝ) (hp : (q u)^2=1) : shear q z u = 0 := by
  simp [shear,hp,Balance.amplitude]

theorem persists (q z : Fin 4 → ℝ → ℝ) (h : ∀ i, view (q i) (z i)) :
    0 < ∑ i : Fin 4, r^(i.val) * change (q i) (z i) := by
  have hr : 0 < r := by norm_num [r]
  exact Finset.sum_pos (fun i _ => mul_pos (pow_pos hr _) (memory _ _ (h i)))
    Finset.univ_nonempty

#print axioms rescale
#print axioms dilation
#print axioms positive
#print axioms single
#print axioms milestones
#print axioms telescoping
#print axioms rest
#print axioms ratio
#print axioms gain
#print axioms closure
#print axioms velocity
#print axioms sign
#print axioms memory
#print axioms shearWeight
#print axioms reflect
#print axioms pole
#print axioms persists
end
end StarWarp.Cycle
