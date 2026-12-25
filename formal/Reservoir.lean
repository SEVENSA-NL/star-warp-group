import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Tactic

/-! MAT-02, findings SWG-F-0025 and SWG-F-0026. The equations of docs/RESERVOIR_DYNAMICS.md are
the input. Whether a trajectory comes to rest is a hypothesis here, never a conclusion. -/
namespace StarWarp.Reservoir
open Filter Topology Set

/-- Affine wall fluid, density and pressure at radius r. -/
noncomputable def Sf (η e r : ℝ) : ℝ :=
  1/2 - e + (5/8 - 2*e)/(1+η) * (r ^ (-(2*(1+η))) - 1)
noncomputable def Pf (η e r : ℝ) : ℝ :=
  1/8 - e + η * ((5/8 - 2*e)/(1+η) * (r ^ (-(2*(1+η))) - 1))

/-- Total density and pressure of fluid, scalar, reservoir and viscosity. -/
noncomputable def density (η e χ ω r φ u X : ℝ) : ℝ :=
  Sf η e r + (u^2 + ω^2*φ^2)/2 + X * r ^ (-(2*(1+χ)))
noncomputable def pressure (η e χ ω ζ r v φ u X : ℝ) : ℝ :=
  Pf η e r + (u^2 - ω^2*φ^2)/2 + χ * (X * r ^ (-(2*(1+χ)))) - ζ*(2*v/r)

/-- Exterior mass M = m (√(1+v²) - m/(2R)) with m = R² S. -/
noncomputable def mass (r v S : ℝ) : ℝ := r^2*S * (√(1+v^2) - r*S/2)

/-- Junction acceleration, with d = R S, B = √(1+v²) - R S and x = 2M/R. -/
noncomputable def accel (r v S P : ℝ) : ℝ :=
  √(1+v^2) * (√(1+v^2) - r*S) / (r*(r*S)) *
    (2*r*P + r*S - 2*mass r v S/r/(2*(√(1+v^2) - r*S)))

/-- The damped shell on the regular branch for all wall times t ≥ 0. -/
structure Solution (η e χ ω Γ ζ : ℝ) (R v φ u X : ℝ → ℝ) : Prop where
  radius_pos : ∀ t, 0 ≤ t → 0 < R t
  density_pos : ∀ t, 0 ≤ t → 0 < density η e χ ω (R t) (φ t) (u t) (X t)
  branch : ∀ t, 0 ≤ t →
    0 < √(1+(v t)^2) - R t * density η e χ ω (R t) (φ t) (u t) (X t)
  dR : ∀ t, 0 ≤ t → HasDerivAt R (v t) t
  dv : ∀ t, 0 ≤ t → HasDerivAt v (accel (R t) (v t) (density η e χ ω (R t) (φ t) (u t) (X t))
    (pressure η e χ ω ζ (R t) (v t) (φ t) (u t) (X t))) t
  dφ : ∀ t, 0 ≤ t → HasDerivAt φ (u t) t
  du : ∀ t, 0 ≤ t → HasDerivAt u (-(2*v t/R t)*u t - ω^2*φ t - Γ*u t) t
  dX : ∀ t, 0 ≤ t →
    HasDerivAt X (R t ^ (2*(1+χ)) * (Γ*(u t)^2 + ζ*(2*v t/R t)^2)) t

/-- The registered start without a kick. -/
structure Start (e : ℝ) (R v φ u X : ℝ → ℝ) : Prop where
  R0 : R 0 = 1
  v0 : v 0 = 0
  φ0 : φ 0 = 0
  u0 : u 0 = √(2*e)
  X0 : X 0 = 0

variable {η e χ ω Γ ζ : ℝ} {R v φ u X : ℝ → ℝ}

private theorem rpow_deriv {p t : ℝ} {R : ℝ → ℝ} {v : ℝ} (hr : 0 < R t) (h : HasDerivAt R v t) :
    HasDerivAt (fun s => R s ^ (-p)) (-(p*v/R t) * R t ^ (-p)) t := by
  convert h.rpow_const (p := -p) (Or.inl hr.ne') using 1
  rw [Real.rpow_sub_one hr.ne']
  ring

/-- First law in the form dS/dτ = -θ (S+P). Every loss of the scalar and the wall is kept. -/
theorem densityLaw (hη : 1+η ≠ 0) (h : Solution η e χ ω Γ ζ R v φ u X) {t : ℝ} (ht : 0 ≤ t) :
    HasDerivAt (fun s => density η e χ ω (R s) (φ s) (u s) (X s))
      (-(2*v t/R t) * (density η e χ ω (R t) (φ t) (u t) (X t) +
        pressure η e χ ω ζ (R t) (v t) (φ t) (u t) (X t))) t := by
  have hr := h.radius_pos t ht
  have f := rpow_deriv (p := 2*(1+η)) hr (h.dR t ht)
  have g := rpow_deriv (p := 2*(1+χ)) hr (h.dR t ht)
  have inv : R t ^ (2*(1+χ)) * R t ^ (-(2*(1+χ))) = 1 := by
    rw [← Real.rpow_add hr]; simp
  have key := (((f.sub_const 1).const_mul ((5/8 - 2*e)/(1+η))).const_add (1/2 - e)).add
    ((((h.du t ht).pow 2).add (((h.dφ t ht).pow 2).const_mul (ω^2))).div_const 2) |>.add
    ((h.dX t ht).mul g)
  refine key.congr_deriv ?_
  unfold density pressure Sf Pf
  generalize R t ^ (-(2*(1+χ))) = c at *
  generalize R t ^ (2*(1+χ)) = c' at *
  generalize R t ^ (-(2*(1+η))) = q at *
  have hr' := hr.ne'
  have e1 : c' * (Γ*(u t)^2 + ζ*(2*v t/R t)^2) * c = Γ*(u t)^2 + ζ*(2*v t/R t)^2 := by
    linear_combination (Γ*(u t)^2 + ζ*(2*v t/R t)^2) * inv
  rw [e1]
  field_simp
  ring

/-- d(R² S)/dτ = -2 R v P. No energy leaves the shell. -/
theorem firstLaw (hη : 1+η ≠ 0) (h : Solution η e χ ω Γ ζ R v φ u X) {t : ℝ} (ht : 0 ≤ t) :
    HasDerivAt (fun s => (R s)^2 * density η e χ ω (R s) (φ s) (u s) (X s))
      (-(2*R t*v t*pressure η e χ ω ζ (R t) (v t) (φ t) (u t) (X t))) t := by
  refine (((h.dR t ht).pow 2).mul (densityLaw hη h ht)).congr_deriv ?_
  have := (h.radius_pos t ht).ne'
  simp only [Pi.pow_apply]
  field_simp
  push_cast
  ring

/-- Reservoir content, and with it X^(1/(1+χ)), never decreases. -/
theorem heatMonotone (hΓ : 0 ≤ Γ) (hζ : 0 ≤ ζ) (h : Solution η e χ ω Γ ζ R v φ u X) :
    MonotoneOn X (Ici 0) := by
  apply monotoneOn_of_deriv_nonneg (convex_Ici 0)
  · exact fun t ht => (h.dX t ht).continuousAt.continuousWithinAt
  · intro t ht
    rw [interior_Ici] at ht
    exact (h.dX t ht.le).differentiableAt.differentiableWithinAt
  · intro t ht
    rw [interior_Ici] at ht
    rw [(h.dX t ht.le).deriv]
    have := h.radius_pos t ht.le
    positivity

/-- The exterior mass is exactly constant along every solution. -/
theorem massConstant (hη : 1+η ≠ 0) (h : Solution η e χ ω Γ ζ R v φ u X) {t : ℝ} (ht : 0 ≤ t) :
    mass (R t) (v t) (density η e χ ω (R t) (φ t) (u t) (X t)) =
    mass (R 0) (v 0) (density η e χ ω (R 0) (φ 0) (u 0) (X 0)) := by
  have d : ∀ s, 0 ≤ s → HasDerivAt
      (fun s => mass (R s) (v s) (density η e χ ω (R s) (φ s) (u s) (X s))) 0 s := by
    intro s hs
    have hr := h.radius_pos s hs
    have hS := h.density_pos s hs
    have hB := h.branch s hs
    have hA : 0 < √(1+(v s)^2) := Real.sqrt_pos.mpr (by positivity)
    have sq : √(1+(v s)^2)^2 = 1+(v s)^2 := Real.sq_sqrt (by positivity)
    have dA := (((h.dv s hs).pow 2).const_add 1).sqrt
      (by simp only [Pi.pow_apply]; positivity)
    have key := (firstLaw hη h hs).mul
      (dA.sub (((h.dR s hs).mul (densityLaw hη h hs)).div_const 2))
    refine key.congr_deriv ?_
    simp only [Pi.mul_apply, Pi.pow_apply, Pi.sub_apply, accel, mass]
    generalize density η e χ ω (R s) (φ s) (u s) (X s) = S at *
    generalize pressure η e χ ω ζ (R s) (v s) (φ s) (u s) (X s) = P at *
    generalize √(1+(v s)^2) = A at *
    have := hr.ne'; have := hS.ne'; have := hB.ne'; have := hA.ne'
    field_simp
    push_cast
    ring
  exact constant_of_has_deriv_right_zero
    (fun s hs => (d s hs.1).continuousAt.continuousWithinAt)
    (fun s hs => (d s hs.1).hasDerivWithinAt) t ⟨ht, le_refl t⟩

/-! ## Static shells of exterior mass 3/8 -/

/-- √(1 - 2M/r) at M = 3/8. -/
noncomputable def lapse (r : ℝ) : ℝ := √(1 - 3/(4*r))

/-- Force balance of a shell at rest without field energy. Its density is (1-s)/r and
    everything that is not fluid is heat. A rest radius is a zero. -/
noncomputable def force (η e χ r : ℝ) : ℝ :=
  2*r*(Pf η e r + χ*((1 - lapse r)/r - Sf η e r)) + (1 - lapse r) - 3/8/(r*lapse r)

/-- Pressure that gravity requires, in terms of s. -/
noncomputable def need (s : ℝ) : ℝ := (1-s)^2*(1-s^2)/(3*s)

private theorem lapse_facts {r : ℝ} (hr : 3/4 < r) :
    0 < lapse r ∧ lapse r < 1 ∧ (lapse r)^2 = 1 - 3/(4*r) ∧ r = 3/(4*(1 - (lapse r)^2)) := by
  have r0 : 0 < r := by linarith
  have a : 0 < 1 - 3/(4*r) := by rw [sub_pos, div_lt_one (by positivity)]; linarith
  have sq : (lapse r)^2 = 1 - 3/(4*r) := Real.sq_sqrt a.le
  refine ⟨Real.sqrt_pos.mpr a, ?_, sq, ?_⟩
  · have : 0 < 3/(4*r) := by positivity
    have hs : 0 < lapse r := Real.sqrt_pos.mpr a
    nlinarith
  · rw [sq]; field_simp; ring

private theorem force_eq {r : ℝ} (hr : 3/4 < r) : force η e χ r = 2*r*
    (Pf η e r + χ*(4/3*(1 - lapse r)*(1 - (lapse r)^2) - Sf η e r) - need (lapse r)) := by
  obtain ⟨s0, _, sq, _⟩ := lapse_facts hr
  have r0 : r ≠ 0 := by linarith
  have k : 1 - (lapse r)^2 = 3/(4*r) := by linarith
  unfold force need
  rw [k]
  generalize lapse r = s at *
  have := s0.ne'
  have k' : (1-s)*(1+s) = 3/(4*r) := by linear_combination k
  have k'' : 4*r*(1-s^2) = 3 := by rw [k]; field_simp
  field_simp
  linear_combination (4 : ℝ) * k''

/-- The initial shell has exterior mass 3/8 for every e. -/
theorem startMass (he : 0 ≤ e) (h0 : Start e R v φ u X) :
    mass (R 0) (v 0) (density η e χ ω (R 0) (φ 0) (u 0) (X 0)) = 3/8 := by
  have : √(2*e)^2 = 2*e := Real.sq_sqrt (by linarith)
  rw [h0.R0, h0.v0, h0.φ0, h0.u0, h0.X0]
  unfold mass density Sf
  rw [this]
  simp only [Real.one_rpow]
  norm_num

/-- A shell that comes to rest, with its field energy gone, does so at a zero of the static
    force balance. The end state does not involve the damping constants Γ and ζ. -/
theorem restIsStatic (hη : 1+η ≠ 0) (he : 0 ≤ e) (h : Solution η e χ ω Γ ζ R v φ u X)
    (h0 : Start e R v φ u X) {r : ℝ} (hr : 3/4 < r) (lR : Tendsto R atTop (𝓝 r))
    (lv : Tendsto v atTop (𝓝 0)) (lφ : Tendsto φ atTop (𝓝 0)) (lu : Tendsto u atTop (𝓝 0)) :
    force η e χ r = 0 := by
  have r0 : 0 < r := by linarith
  obtain ⟨s0, s1, _, _⟩ := lapse_facts hr
  set S := fun t => density η e χ ω (R t) (φ t) (u t) (X t) with hS
  set P := fun t => pressure η e χ ω ζ (R t) (v t) (φ t) (u t) (X t) with hP
  have m (t : ℝ) (ht : 0 ≤ t) : mass (R t) (v t) (S t) = 3/8 :=
    (massConstant hη h ht).trans (startMass he h0)
  have lA : Tendsto (fun t => √(1+(v t)^2)) atTop (𝓝 1) := by
    simpa using ((lv.pow 2).const_add 1).sqrt
  -- the junction equation with constant mass fixes the density
  have hB : ∀ t, 0 ≤ t → √(1+(v t)^2) - R t*S t = √(1+(v t)^2 - 3/(4*R t)) := by
    intro t ht
    have a := h.radius_pos t ht
    have b := m t ht
    have sq : √(1+(v t)^2)^2 = 1+(v t)^2 := Real.sq_sqrt (by positivity)
    symm
    rw [Real.sqrt_eq_iff_mul_self_eq_of_pos (h.branch t ht), ← pow_two]
    unfold mass at b
    have : 3/(4*R t) = 2*R t*S t*√(1+(v t)^2) - (R t*S t)^2 := by
      rw [div_eq_iff (by positivity)]
      linear_combination (-8 : ℝ) * b
    rw [this]
    linear_combination sq
  have lB : Tendsto (fun t => √(1+(v t)^2) - R t*S t) atTop (𝓝 (lapse r)) := by
    have : Tendsto (fun t => √(1+(v t)^2 - 3/(4*R t))) atTop (𝓝 (lapse r)) := by
      have := (((lv.pow 2).const_add 1).sub
        ((tendsto_const_nhds (x := (3:ℝ))).div (lR.const_mul 4) (by positivity))).sqrt
      simpa [lapse] using this
    refine this.congr' ?_
    filter_upwards [eventually_ge_atTop 0] with t ht
    exact (hB t ht).symm
  have lS : Tendsto S atTop (𝓝 ((1 - lapse r)/r)) := by
    refine ((lA.sub lB).div lR r0.ne').congr' ?_
    filter_upwards [eventually_ge_atTop 0] with t ht
    have := (h.radius_pos t ht).ne'
    simp only [Pi.div_apply]
    field_simp
    ring
  have lq : Tendsto (fun t => R t ^ (-(2*(1+η)))) atTop (𝓝 (r ^ (-(2*(1+η))))) :=
    lR.rpow_const (Or.inl r0.ne')
  have lSf : Tendsto (fun t => Sf η e (R t)) atTop (𝓝 (Sf η e r)) :=
    ((lq.sub_const 1).const_mul _).const_add _
  have lPf : Tendsto (fun t => Pf η e (R t)) atTop (𝓝 (Pf η e r)) :=
    (((lq.sub_const 1).const_mul _).const_mul η).const_add _
  have lP : Tendsto P atTop (𝓝 (Pf η e r + χ*((1 - lapse r)/r - Sf η e r))) := by
    have := ((lPf.add (((lu.pow 2).sub ((lφ.pow 2).const_mul (ω^2))).div_const 2)).add
      (((lS.sub lSf).sub (((lu.pow 2).add ((lφ.pow 2).const_mul (ω^2))).div_const 2)).const_mul
        χ)).sub (((lv.const_mul 2).div lR r0.ne').const_mul ζ)
    convert this using 1
    · funext t
      simp only [hP, hS, pressure, density, Pi.div_apply]
      ring
    · simp
  have la : Tendsto (fun t => accel (R t) (v t) (S t) (P t)) atTop
      (𝓝 (1*lapse r/(r*(1 - lapse r)) * force η e χ r)) := by
    have d0 : r*(1 - lapse r) ≠ 0 := (mul_pos r0 (by linarith)).ne'
    have key := ((lA.mul lB).div (lR.mul (lA.sub lB)) d0).mul
      ((((lR.const_mul 2).mul lP).add (lA.sub lB)).sub
        ((tendsto_const_nhds (x := (3/8:ℝ))).div (lR.mul lB) (mul_pos r0 s0).ne'))
    refine key.congr' ?_
    filter_upwards [eventually_ge_atTop 0] with t ht
    have a := (h.radius_pos t ht).ne'
    have b : √(1+(v t)^2) - R t*S t ≠ 0 := (h.branch t ht).ne'
    simp only [Pi.div_apply, accel, m t ht]
    have c : √(1+(v t)^2) - (√(1+(v t)^2) - R t*S t) = R t*S t := by ring
    rw [c]
    congr 1
    field_simp
  -- a velocity with a limit cannot keep a nonzero limiting slope
  have zero : 1*lapse r/(r*(1 - lapse r)) * force η e χ r = 0 := by
    have ex : ∀ n : ℕ, ∃ c ∈ Ioo (n:ℝ) (n+1), accel (R c) (v c) (S c) (P c) = v (n+1) - v n := by
      intro n
      have n0 : (0:ℝ) ≤ n := n.cast_nonneg
      obtain ⟨c, hc, hd⟩ := exists_hasDerivAt_eq_slope v
        (fun t => accel (R t) (v t) (S t) (P t)) (by linarith : (n:ℝ) < n+1)
        (fun t ht => (h.dv t (n0.trans ht.1)).continuousAt.continuousWithinAt)
        (fun t ht => h.dv t (n0.trans ht.1.le))
      exact ⟨c, hc, by rw [hd]; simp⟩
    choose c hc hd using ex
    have lc : Tendsto c atTop atTop :=
      tendsto_atTop_mono (fun n => (hc n).1.le) tendsto_natCast_atTop_atTop
    have l1 := la.comp lc
    have l2 : Tendsto (fun n : ℕ => v (n+1) - v n) atTop (𝓝 (0 - 0)) :=
      (lv.comp (tendsto_atTop_add_const_right _ 1 tendsto_natCast_atTop_atTop)).sub
        (lv.comp tendsto_natCast_atTop_atTop)
    rw [sub_zero] at l2
    exact tendsto_nhds_unique (l1.congr hd) l2
  have : 1*lapse r/(r*(1 - lapse r)) ≠ 0 := by
    have : 0 < 1 - lapse r := by linarith
    positivity
  exact (mul_eq_zero.mp zero).resolve_left this

/-- Force balance at the starting radius: -2e(1-χ). -/
theorem forceAtStart : force η e χ 1 = -(2*e*(1-χ)) := by
  have s : lapse 1 = 1/2 := by
    unfold lapse
    rw [show (1 - 3/(4*1) : ℝ) = (1/2)^2 by norm_num]
    exact Real.sqrt_sq (by norm_num)
  unfold force Pf Sf
  rw [s]
  simp only [Real.one_rpow]
  ring

theorem startIsRest (he : 0 < e) : force η e χ 1 = 0 ↔ χ = 1 := by
  rw [forceAtStart, neg_eq_zero]
  constructor
  · intro h
    have : 1 - χ = 0 := by
      rcases mul_eq_zero.mp h with a | a
      · linarith
      · exact a
    linarith
  · rintro rfl
    ring

/-- The definitions are not empty: without field energy the static shell is a solution. -/
theorem staticExample : Solution η 0 χ ω Γ ζ (fun _ => 1) (fun _ => 0) (fun _ => 0) (fun _ => 0)
    (fun _ => 0) ∧ Start 0 (fun _ => 1) (fun _ => 0) (fun _ => 0) (fun _ => 0) (fun _ => 0) := by
  have S : density η 0 χ ω 1 0 0 0 = 1/2 := by simp [density, Sf]
  have P : pressure η 0 χ ω ζ 1 0 0 0 0 = 1/8 := by simp [pressure, Pf]
  constructor
  · refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> intro t _
    · norm_num
    · rw [S]; norm_num
    · rw [S]; norm_num
    · exact hasDerivAt_const t 1
    · rw [S, P]
      convert hasDerivAt_const t (0:ℝ) using 1
      norm_num [accel, mass]
    · exact hasDerivAt_const t 0
    · convert hasDerivAt_const t (0:ℝ) using 1
      simp
    · convert hasDerivAt_const t (0:ℝ) using 1
      simp
  · constructor <;> simp

/-! ## Where a shell can rest -/

private theorem fluidExponent {η r : ℝ} (hη : 0 ≤ η) (hr : 1 ≤ r) :
    1 - 2*(1+η)*(r-1) ≤ r ^ (-(2*(1+η))) ∧
    r ^ (-(2*(1+η))) * (1 + 2*(1+η)*(r-1)) ≤ 1 := by
  have r0 : 0 < r := by linarith
  constructor
  · have a := Real.add_one_le_exp (Real.log r * -(2*(1+η)))
    rw [← Real.rpow_def_of_pos r0] at a
    have b := Real.log_le_sub_one_of_pos r0
    nlinarith
  · have a := one_add_mul_self_le_rpow_one_add (s := r-1) (by linarith)
      (p := 2*(1+η)) (by linarith)
    rw [add_sub_cancel] at a
    calc _ ≤ r ^ (-(2*(1+η))) * r ^ (2*(1+η)) :=
          mul_le_mul_of_nonneg_left a (Real.rpow_nonneg r0.le _)
      _ = 1 := by rw [← Real.rpow_add r0]; simp

private theorem poly₁ {s δ : ℝ} (sl : 1/2 ≤ s) (su : s ≤ 107/200)
    (dδ : δ = (4*s^2-1)/(4*(1-s^2))) :
    1/8 - 5/4*(3/5*δ/(1 + 16/5*δ)) ≤ (1-s)^2*(1-s^2)/(3*s) := by
  have p0 : 0 < 1 - s^2 := by nlinarith
  have s0 : 0 < s := by linarith
  have : 5/4*(3/5*δ/(1 + 16/5*δ)) = 3/4*(4*s^2-1)/(4/5+44/5*s^2) := by
    have : 0 < 4/5+44/5*s^2 := by positivity
    have e1 : 1 + 16/5*δ = (4/5+44/5*s^2)/(4*(1-s^2)) := by rw [dδ]; field_simp; ring
    rw [e1, dδ]; field_simp
  rw [this, sub_le_iff_le_add, ← sub_nonneg]
  have : (1-s)^2*(1-s^2)/(3*s) + 3/4*(4*s^2-1)/(4/5+44/5*s^2) - 1/8 =
      (2*s-1)*(51*s - 88*s^5 + 132*s^4 + 58*s^3 - 74*s^2 - 16)/(48*s*(11*s^2+1)) := by
    field_simp; ring
  rw [this]
  apply div_nonneg _ (by positivity)
  apply mul_nonneg (by linarith)
  obtain ⟨t, rfl⟩ : ∃ t, s = 1/2 + t := ⟨s - 1/2, by ring⟩
  have t0 : 0 ≤ t := by linarith
  have t1 : t ≤ 7/200 := by linarith
  have t2 : t^2 ≤ 7/200*t := by nlinarith
  have t3 : 0 ≤ t^3 := by positivity
  have t4 : 0 ≤ t^4 := by positivity
  have t5 : t^5 ≤ t^2 := pow_le_pow_of_le_one t0 (by linarith) (by norm_num)
  nlinarith

private theorem poly₂ {s δ : ℝ} (sl : 1/2 ≤ s) (su : s ≤ 107/200)
    (dδ : δ = (4*s^2-1)/(4*(1-s^2))) :
    4/3*(1-s)*(1-s^2) - 3/8 + 1/2*δ ≤ (1-s)^2*(1-s^2)/(3*s) := by
  have p0 : 0 < 1 - s^2 := by nlinarith
  have s0 : 0 < s := by linarith
  rw [dδ, ← sub_nonneg]
  have : (1-s)^2*(1-s^2)/(3*s) -
      (4/3*(1-s)*(1-s^2) - 3/8 + 1/2*((4*s^2-1)/(4*(1-s^2)))) =
      (2*s-1)*(20*s^5 - 14*s^4 - 43*s^3 + 16*s^2 + 20*s - 8)/(24*s*(1-s^2)) := by
    field_simp; ring
  rw [this]
  apply div_nonneg _ (by positivity)
  apply mul_nonneg (by linarith)
  obtain ⟨t, rfl⟩ : ∃ t, s = 1/2 + t := ⟨s - 1/2, by ring⟩
  have t0 : 0 ≤ t := by linarith
  have t1 : t ≤ 7/200 := by linarith
  have t2 : t^2 ≤ 7/200*t := by nlinarith
  have t3 : t^3 ≤ t^2 := pow_le_pow_of_le_one t0 (by linarith) (by norm_num)
  have t4 : 0 ≤ t^4 := by positivity
  have t5 : 0 ≤ t^5 := by positivity
  nlinarith

/-- Without reservoir pressure the fluid cannot meet the need of gravity outside r = 1. -/
private theorem cold {η e s δ a q : ℝ} (h1 : 3/5 ≤ η) (h2 : η ≤ 1) (e0 : 0 < e) (sl : 1/2 ≤ s)
    (su : s ≤ 107/200) (dδ : δ = (4*s^2-1)/(4*(1-s^2))) (d0 : 0 ≤ δ) (d1 : δ ≤ 1/20) (a0 : 0 ≤ a)
    (ak : a*(1+η) = 5/8 - 2*e) (qu : q*(1 + 2*(1+η)*δ) ≤ 1) :
    1/8 - e + η*(a*(q-1)) < need s := by
  have n0 : 0 < 1+η := by linarith
  have pp : 0 < 1 + 2*(1+η)*δ := by positivity
  have pp0 : 0 < 1 + 16/5*δ := by positivity
  have q1 : q - 1 ≤ -(2*(1+η)*δ/(1 + 2*(1+η)*δ)) := by
    have : q ≤ 1/(1 + 2*(1+η)*δ) := by rw [le_div_iff₀ pp]; exact qu
    refine (sub_le_sub_right this 1).trans (le_of_eq ?_)
    field_simp; ring
  have g1 : 3/5*δ/(1 + 16/5*δ) ≤ η*δ/(1 + 2*(1+η)*δ) := by
    rw [div_le_div_iff₀ pp0 pp]
    have := mul_nonneg d0 (sub_nonneg.mpr h1)
    have := mul_nonneg (mul_nonneg d0 d0) (sub_nonneg.mpr h1)
    linarith
  have g2 : η*δ/(1 + 2*(1+η)*δ) ≤ 1/20 := by
    rw [div_le_iff₀ pp]
    have := mul_nonneg d0 (sub_nonneg.mpr h2)
    have := mul_nonneg d0 n0.le
    linarith
  have b0 : η*(a*(q-1)) ≤ η*(a*(-(2*(1+η)*δ/(1 + 2*(1+η)*δ)))) :=
    mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left q1 a0) (by linarith)
  have b1 : η*(a*(-(2*(1+η)*δ/(1 + 2*(1+η)*δ)))) =
      -((5/4 - 4*e)*(η*δ/(1 + 2*(1+η)*δ))) := by
    linear_combination (-(2*(η*δ/(1 + 2*(1+η)*δ)))) * ak
  have poly := poly₁ sl su dδ
  unfold need
  have := mul_le_mul_of_nonneg_left g2 e0.le
  linarith

/-- With the limiting reservoir the total pressure does not exceed that need either. -/
private theorem hot {η e s δ a q : ℝ} (h1 : 3/5 ≤ η) (h2 : η ≤ 1) (e0 : 0 < e) (sl : 1/2 ≤ s)
    (su : s ≤ 107/200) (dδ : δ = (4*s^2-1)/(4*(1-s^2))) (d0 : 0 ≤ δ) (a0 : 0 ≤ a)
    (ak : a*(1+η) = 5/8 - 2*e) (ql : 1 - 2*(1+η)*δ ≤ q) :
    1/8 - e + η*(a*(q-1)) + (4/3*(1-s)*(1-s^2) - (1/2 - e + a*(q-1))) ≤ need s := by
  have b0 : (1-η)*(a*(1-q)) ≤ (1-η)*(a*(2*(1+η)*δ)) :=
    mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (by linarith) a0) (by linarith)
  have b1 : (1-η)*(a*(2*(1+η)*δ)) = (1-η)*(5/4 - 4*e)*δ := by
    linear_combination 2*(1-η)*δ*ak
  have b2 : (1-η)*(5/4 - 4*e)*δ ≤ 1/2*δ := by
    apply mul_le_mul_of_nonneg_right _ d0
    nlinarith
  have poly := poly₂ sl su dδ
  unfold need
  linarith

/-- Outside the starting radius the static force always points inward for χ < 1. This covers
    all η in [3/5, 1], all e in (0, 5/16] and r up to the edge of the 5% band. -/
theorem inwardOutside (h1 : 3/5 ≤ η) (h2 : η ≤ 1) (e0 : 0 < e) (e1 : e ≤ 5/16)
    (c0 : 0 ≤ χ) (c1 : χ < 1) {r : ℝ} (r1 : 1 ≤ r) (r2 : r ≤ 21/20) : force η e χ r < 0 := by
  have r0 : 0 < r := by linarith
  obtain ⟨s0, s1, sq, hrs⟩ := lapse_facts (by linarith : 3/4 < r)
  obtain ⟨ql, qu⟩ := fluidExponent (by linarith : 0 ≤ η) r1
  have sl : 1/2 ≤ lapse r := by
    have : 3/(4*r) ≤ 3/4 := by rw [div_le_div_iff₀ (by positivity) (by norm_num)]; linarith
    nlinarith
  have su : lapse r ≤ 107/200 := by
    have : 5/7 ≤ 3/(4*r) := by rw [div_le_div_iff₀ (by norm_num) (by positivity)]; linarith
    nlinarith
  have p0 : 0 < 1 - (lapse r)^2 := by nlinarith
  have dδ : r - 1 = (4*(lapse r)^2-1)/(4*(1-(lapse r)^2)) := by
    rw [eq_div_iff (by positivity)]
    have : r*(4*(1 - (lapse r)^2)) = 3 := by rw [sq]; field_simp; ring
    linarith
  have n0 : 0 < 1+η := by linarith
  have a0 : 0 ≤ (5/8 - 2*e)/(1+η) := div_nonneg (by linarith) n0.le
  have ak : (5/8 - 2*e)/(1+η)*(1+η) = 5/8 - 2*e := div_mul_cancel₀ _ n0.ne'
  have A := cold h1 h2 e0 sl su dδ (by linarith) (by linarith) a0 ak qu
  have B := hot h1 h2 e0 sl su dδ (by linarith) a0 ak ql
  rw [force_eq (by linarith)]
  apply mul_neg_of_pos_of_neg (by positivity)
  have x := mul_pos (sub_pos.mpr c1) (sub_pos.mpr A)
  have y := mul_nonneg c0 (sub_nonneg.mpr B)
  unfold Pf Sf
  linarith

/-- H2 of MAT-02 without a run: a shell with an ordinary reservoir that comes to rest inside
    the band does so at a radius strictly smaller than the starting radius. -/
theorem restsInside (h1 : 3/5 ≤ η) (h2 : η ≤ 1) (e0 : 0 < e) (e1 : e ≤ 5/16) (c0 : 0 ≤ χ)
    (c1 : χ < 1) (h : Solution η e χ ω Γ ζ R v φ u X) (h0 : Start e R v φ u X) {r : ℝ}
    (r2 : r ≤ 21/20) (lR : Tendsto R atTop (𝓝 r)) (lv : Tendsto v atTop (𝓝 0))
    (lφ : Tendsto φ atTop (𝓝 0)) (lu : Tendsto u atTop (𝓝 0)) : r < 1 := by
  by_contra! hr
  have := restIsStatic (by linarith) e0.le h h0 (by linarith) lR lv lφ lu
  exact (inwardOutside h1 h2 e0 e1 c0 c1 hr r2).ne this

/-! ### The case without a rest radius -/

private theorem need_anti {s σ : ℝ} (s0 : 0 < s) (h : s ≤ σ) (σ1 : σ ≤ 1) : need σ ≤ need s := by
  unfold need
  have : 0 ≤ 1 - σ^2 := by nlinarith
  have : 0 ≤ 1 - σ := by linarith
  have : 0 ≤ 1 - s^2 := by nlinarith
  gcongr

private theorem rpow_le_of {n : ℕ} {r Q : ℝ} (r0 : 0 < r) (Q0 : 0 ≤ Q) (h : 1 ≤ Q^5*r^n) :
    r ^ (-((n:ℝ)/5)) ≤ Q := by
  have x0 : 0 ≤ r ^ (-((n:ℝ)/5)) := Real.rpow_nonneg r0.le _
  refine le_of_pow_le_pow_left₀ (n := 5) (by norm_num) Q0 ?_
  have : (r ^ (-((n:ℝ)/5)))^5 * r^n = 1 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul r0.le, ← Real.rpow_natCast, ← Real.rpow_add r0]
    norm_num
  exact le_of_mul_le_mul_right (this.trans_le h) (pow_pos r0 n)

private theorem le_rpow_of {n : ℕ} {r Q : ℝ} (r0 : 0 < r) (h : Q^5*r^n ≤ 1) :
    Q ≤ r ^ (-((n:ℝ)/5)) := by
  have x0 : 0 ≤ r ^ (-((n:ℝ)/5)) := Real.rpow_nonneg r0.le _
  refine le_of_pow_le_pow_left₀ (n := 5) (by norm_num) x0 ?_
  have : (r ^ (-((n:ℝ)/5)))^5 * r^n = 1 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul r0.le, ← Real.rpow_natCast, ← Real.rpow_add r0]
    norm_num
  exact le_of_mul_le_mul_right (h.trans_eq this.symm) (pow_pos r0 n)

/-- One interval [a,b] in units 10⁻⁵, with Q and σ in units 10⁻⁶ bounding the fluid power and
    the lapse. All three conditions are integer inequalities checked by the kernel. -/
private def cell (a b Q σ : ℤ) : Bool :=
  decide (0 < a ∧ 0 ≤ Q ∧ 0 < σ ∧ σ < 10^6 ∧ 75000 < b ∧ 10^110 ≤ Q^5*a^16 ∧
    10^12*(4*b - 300000) ≤ σ^2*(4*b) ∧
    3*σ*(124*10^9 + 233625*(Q - 10^6))*10^12 < (10^6-σ)^2*(10^12-σ^2)*10^6)

private def chain : ℤ → List (ℤ × ℤ × ℤ) → ℤ → Bool
  | a, [], z => decide (z ≤ a)
  | a, (b, Q, σ) :: l, z => cell a b Q σ && chain b l z

private theorem cell_sound {a b Q σ : ℤ} (h : cell a b Q σ = true) {r : ℝ} (hr : 3/4 < r)
    (h1 : (a:ℝ)/10^5 ≤ r) (h2 : r ≤ (b:ℝ)/10^5) : force (3/5) (1/1000) 0 r < 0 := by
  simp only [cell, decide_eq_true_eq] at h
  obtain ⟨a0, Q0, σ0, σ1, b0, hQ, hσ, hP⟩ := h
  have a0' : (0:ℝ) < a := by exact_mod_cast a0
  have Q0' : (0:ℝ) ≤ Q := by exact_mod_cast Q0
  have σ0' : (0:ℝ) < σ := by exact_mod_cast σ0
  have σ1' : (σ:ℝ) < 10^6 := by exact_mod_cast σ1
  have b0' : (75000:ℝ) < b := by exact_mod_cast b0
  have hQ' : (10:ℝ)^110 ≤ Q^5*a^16 := by exact_mod_cast hQ
  have hσ' : (10:ℝ)^12*(4*b - 300000) ≤ σ^2*(4*b) := by exact_mod_cast hσ
  have hP' : 3*(σ:ℝ)*(124*10^9 + 233625*(Q - 10^6))*10^12 <
      (10^6-σ)^2*(10^12-σ^2)*10^6 := by exact_mod_cast hP
  have r0 : 0 < r := by linarith
  obtain ⟨s0, s1, sq, _⟩ := lapse_facts hr
  have q : r ^ (-(2*(1+3/5)) : ℝ) ≤ (Q:ℝ)/10^6 := by
    have := rpow_le_of (n := 16) r0 (by positivity : (0:ℝ) ≤ Q/10^6) (by
      calc (1:ℝ) ≤ (Q/10^6)^5*(a/10^5)^16 := by
            rw [div_pow, div_pow, div_mul_div_comm, le_div_iff₀ (by positivity)]
            norm_num at hQ' ⊢; exact hQ'
        _ ≤ _ := by gcongr)
    convert this using 2
    norm_num
  have s : lapse r ≤ (σ:ℝ)/10^6 := by
    refine Real.sqrt_le_iff.mpr ⟨by positivity, ?_⟩
    have x : 3/(4*((b:ℝ)/10^5)) ≤ 3/(4*r) := by gcongr
    have y : 1 - 3/(4*((b:ℝ)/10^5)) ≤ ((σ:ℝ)/10^6)^2 := by
      have : 1 - 3/(4*((b:ℝ)/10^5)) = (4*b-300000)/(4*b) := by field_simp; ring
      rw [this, div_pow, div_le_div_iff₀ (by linarith) (by positivity)]
      norm_num at hσ' ⊢; linarith
    linarith
  have n := need_anti s0 s (by rw [div_le_one (by norm_num)]; exact σ1'.le)
  have m : 124/1000 + 233625/10^6*((Q:ℝ)/10^6 - 1) < need ((σ:ℝ)/10^6) := by
    unfold need
    rw [lt_div_iff₀ (by positivity)]
    norm_num at hP' ⊢
    linarith
  rw [force_eq hr]
  apply mul_neg_of_pos_of_neg (by positivity)
  unfold Pf
  norm_num at q m ⊢
  linarith

private theorem chain_sound {z : ℤ} : ∀ (l : List (ℤ × ℤ × ℤ)) (a : ℤ), chain a l z = true →
    ∀ r : ℝ, 3/4 < r → (a:ℝ)/10^5 ≤ r → r < (z:ℝ)/10^5 → force (3/5) (1/1000) 0 r < 0
  | [], a, h, r, _, h1, h2 => by
    simp only [chain, decide_eq_true_eq] at h
    have : (z:ℝ) ≤ a := by exact_mod_cast h
    have : (z:ℝ)/10^5 ≤ a/10^5 := by gcongr
    linarith
  | (b, Q, σ) :: l, a, h, r, hr, h1, h2 => by
    simp only [chain, Bool.and_eq_true] at h
    rcases le_or_gt r ((b:ℝ)/10^5) with c | c
    · exact cell_sound h.1 hr h1 c
    · exact chain_sound l b h.2 r hr c.le h2

private def cover : List (ℤ × ℤ × ℤ) :=
  [(95216, 1178378, 460779), (95408, 1169845, 462496), (95580, 1162328, 464023),
   (95735, 1155648, 465390), (95876, 1149672, 466626), (96005, 1144270, 467751),
   (96124, 1139357, 468784), (96234, 1134850, 469734), (96336, 1130704, 470612),
   (96431, 1126877, 471426), (96520, 1123329, 472186), (96604, 1120017, 472901),
   (96683, 1116904, 473571), (96758, 1113986, 474205), (96829, 1111225, 474804),
   (96897, 1108620, 475376), (96962, 1106132, 475922), (97024, 1103761, 476441),
   (97084, 1101506, 476942), (97142, 1099329, 477425), (97198, 1097230, 477891),
   (97252, 1095208, 478339), (97304, 1093264, 478770), (97355, 1091395, 479191),
   (97405, 1089567, 479603), (97453, 1087778, 479999), (97500, 1086064, 480385),
   (97547, 1084390, 480771), (97593, 1082719, 481147), (97638, 1081087, 481515),
   (97683, 1079493, 481883), (97727, 1077902, 482241), (97771, 1076350, 482599),
   (97815, 1074801, 482956), (97858, 1073255, 483305), (97901, 1071746, 483653),
   (97944, 1070241, 484001), (97987, 1068738, 484348), (98030, 1067238, 484694),
   (98074, 1065740, 485048), (98118, 1064211, 485402), (98162, 1062685, 485754),
   (98207, 1061161, 486115), (98252, 1059606, 486474), (98298, 1058054, 486841),
   (98345, 1056470, 487216), (98393, 1054855, 487597), (98442, 1053209, 487986),
   (98492, 1051533, 488382), (98543, 1049826, 488786), (98595, 1048088, 489196),
   (98649, 1046320, 489622), (98705, 1044488, 490062), (98763, 1042593, 490517),
   (98823, 1040635, 490987), (98885, 1038615, 491471), (98950, 1036532, 491978),
   (99018, 1034355, 492506), (99089, 1032084, 493057), (99164, 1029719, 493637),
   (99244, 1027229, 494254), (99328, 1024582, 494900), (99418, 1021812, 495590),
   (99514, 1018854, 496324), (99617, 1015713, 497109), (99728, 1012356, 497951),
   (99848, 1008754, 498857), (99979, 1004880, 499843), (100000, 1000673, 500000)]

/-- For η=0.6, e=0.001, χ=0 no radius in the whole 5% band is static. -/
theorem noStaticRadius {r : ℝ} (r1 : 19/20 ≤ r) (r2 : r ≤ 21/20) :
    force (3/5) (1/1000) 0 r < 0 := by
  rcases le_or_gt 1 r with h | h
  · exact inwardOutside le_rfl (by norm_num) (by norm_num) (by norm_num) le_rfl (by norm_num) h r2
  · refine chain_sound (z := 100000) cover 95000 (by decide +kernel) r (by linarith) ?_ ?_
    · norm_num; linarith
    · norm_num; exact h

/-- So that shell can never come to rest inside the band, whatever the damping or frequency. -/
theorem neverRests (h : Solution (3/5) (1/1000) 0 ω Γ ζ R v φ u X)
    (h0 : Start (1/1000) R v φ u X) {r : ℝ} (r1 : 19/20 ≤ r) (r2 : r ≤ 21/20) :
    ¬ (Tendsto R atTop (𝓝 r) ∧ Tendsto v atTop (𝓝 0) ∧ Tendsto φ atTop (𝓝 0) ∧
      Tendsto u atTop (𝓝 0)) := by
  rintro ⟨lR, lv, lφ, lu⟩
  have := restIsStatic (by norm_num) (by norm_num) h h0 (by linarith) lR lv lφ lu
  exact (noStaticRadius r1 r2).ne this

/-! ### Rest radii of the published table -/

private noncomputable def radius (σ : ℝ) : ℝ := 3/(4*(1-σ^2))

private theorem at_radius {σ : ℝ} (s0 : 0 < σ) (s1 : σ < 1) :
    3/4 < radius σ ∧ lapse (radius σ) = σ := by
  have p : 0 < 1 - σ^2 := by nlinarith
  constructor
  · unfold radius
    rw [div_lt_div_iff₀ (by norm_num) (by positivity)]
    nlinarith [sq_pos_of_pos s0]
  · have : 1 - 3/(4*radius σ) = σ^2 := by unfold radius; field_simp; ring
    unfold lapse
    rw [this, Real.sqrt_sq s0.le]

/-- Force balance divided by 2r, with the fluid power replaced by q. -/
private noncomputable def gap (η e χ σ q : ℝ) : ℝ :=
  1/8 - e + η*((5/8-2*e)/(1+η)*(q-1)) +
    χ*(4/3*(1-σ)*(1-σ^2) - (1/2 - e + (5/8-2*e)/(1+η)*(q-1))) - need σ

private theorem gap_mono {η e χ σ q q' : ℝ} (a : 0 ≤ (5/8-2*e)/(1+η)) (c : χ ≤ η) (h : q ≤ q') :
    gap η e χ σ q ≤ gap η e χ σ q' := by
  unfold gap
  nlinarith [mul_nonneg (mul_nonneg a (sub_nonneg.mpr c)) (sub_nonneg.mpr h)]

private theorem force_pos {n : ℕ} {η e χ σ q : ℝ} (s0 : 0 < σ) (s1 : σ < 1)
    (a : 0 ≤ (5/8-2*e)/(1+η)) (c : χ ≤ η) (hn : 2*(1+η) = n/5) (hq : q^5*(radius σ)^n ≤ 1)
    (g : 0 < gap η e χ σ q) : 0 < force η e χ (radius σ) := by
  obtain ⟨r1, l⟩ := at_radius s0 s1
  have r0 : 0 < radius σ := by linarith
  have m := g.trans_le (gap_mono a c (le_rpow_of r0 hq))
  rw [force_eq r1, l]
  unfold gap at m
  unfold Pf Sf
  rw [hn]
  exact mul_pos (by positivity) m

private theorem force_neg {n : ℕ} {η e χ σ q : ℝ} (s0 : 0 < σ) (s1 : σ < 1)
    (a : 0 ≤ (5/8-2*e)/(1+η)) (c : χ ≤ η) (hn : 2*(1+η) = n/5) (q0 : 0 ≤ q)
    (hq : 1 ≤ q^5*(radius σ)^n) (g : gap η e χ σ q < 0) : force η e χ (radius σ) < 0 := by
  obtain ⟨r1, l⟩ := at_radius s0 s1
  have r0 : 0 < radius σ := by linarith
  have m := (gap_mono a c (rpow_le_of r0 q0 hq)).trans_lt g
  rw [force_eq r1, l]
  unfold gap at m
  unfold Pf Sf
  rw [hn]
  exact mul_neg_of_pos_of_neg (by positivity) m

private theorem force_cont : ContinuousOn (force η e χ) (Ioi (3/4)) := by
  intro r hr
  have hr : 3/4 < r := hr
  have r0 : r ≠ 0 := by linarith
  have l : ContinuousAt lapse r := by
    unfold lapse
    exact (continuousAt_const.sub (continuousAt_const.div (continuousAt_const.mul continuousAt_id)
      (by simpa using r0))).sqrt
  have q : ContinuousAt (fun x : ℝ => x ^ (-(2*(1+η)))) r := Real.continuousAt_rpow_const _ _ (Or.inl r0)
  have S : ContinuousAt (Sf η e) r :=
    continuousAt_const.add (continuousAt_const.mul (q.sub continuousAt_const))
  have P : ContinuousAt (Pf η e) r :=
    continuousAt_const.add (continuousAt_const.mul
      (continuousAt_const.mul (q.sub continuousAt_const)))
  have n : r*lapse r ≠ 0 := mul_ne_zero r0 (lapse_facts hr).1.ne'
  unfold force
  exact ((((continuousAt_const.mul continuousAt_id).mul (P.add (continuousAt_const.mul
    (((continuousAt_const.sub l).div continuousAt_id r0).sub S)))).add
    (continuousAt_const.sub l)).sub (continuousAt_const.div (continuousAt_id.mul l)
      n)).continuousWithinAt

/-- The force changes from outward to inward: a restoring rest radius. -/
private theorem falling {n : ℕ} {η e χ σ₁ σ₂ q₁ q₂ lo hi : ℝ} (s0 : 0 < σ₁) (s : σ₁ < σ₂)
    (s1 : σ₂ < 1) (l : lo*(4*(1-σ₁^2)) < 3) (u : 3 < hi*(4*(1-σ₂^2)))
    (a : 0 ≤ (5/8-2*e)/(1+η)) (c : χ ≤ η) (hn : 2*(1+η) = n/5) (q0 : 0 ≤ q₂)
    (h₁ : q₁^5*(3/(4*(1-σ₁^2)))^n ≤ 1) (h₂ : 1 ≤ q₂^5*(3/(4*(1-σ₂^2)))^n)
    (g₁ : 0 < 1/8 - e + η*((5/8-2*e)/(1+η)*(q₁-1)) +
      χ*(4/3*(1-σ₁)*(1-σ₁^2) - (1/2 - e + (5/8-2*e)/(1+η)*(q₁-1))) - need σ₁)
    (g₂ : 1/8 - e + η*((5/8-2*e)/(1+η)*(q₂-1)) +
      χ*(4/3*(1-σ₂)*(1-σ₂^2) - (1/2 - e + (5/8-2*e)/(1+η)*(q₂-1))) - need σ₂ < 0) :
    ∃ r ∈ Ioo lo hi, force η e χ r = 0 := by
  have p1 : 0 < 1-σ₁^2 := by nlinarith
  have p2 : 0 < 1-σ₂^2 := by nlinarith
  have le : radius σ₁ ≤ radius σ₂ := by unfold radius; gcongr
  have f1 := force_pos s0 (s.trans s1) a c hn h₁ g₁
  have f2 := force_neg (s0.trans s) s1 a c hn q0 h₂ g₂
  obtain ⟨r, hr, z⟩ := intermediate_value_Icc' le (force_cont.mono fun x hx =>
    (at_radius s0 (s.trans s1)).1.trans_le hx.1) ⟨f2.le, f1.le⟩
  refine ⟨r, ⟨lt_of_lt_of_le ?_ hr.1, lt_of_le_of_lt hr.2 ?_⟩, z⟩
  · unfold radius; rw [lt_div_iff₀ (by positivity)]; exact l
  · unfold radius; rw [div_lt_iff₀ (by positivity)]; exact u

/-- The force changes from inward to outward: a rest radius that repels. -/
private theorem rising {n : ℕ} {η e χ σ₁ σ₂ q₁ q₂ lo hi : ℝ} (s0 : 0 < σ₁) (s : σ₁ < σ₂)
    (s1 : σ₂ < 1) (l : lo*(4*(1-σ₁^2)) < 3) (u : 3 < hi*(4*(1-σ₂^2)))
    (a : 0 ≤ (5/8-2*e)/(1+η)) (c : χ ≤ η) (hn : 2*(1+η) = n/5) (q0 : 0 ≤ q₁)
    (h₁ : 1 ≤ q₁^5*(3/(4*(1-σ₁^2)))^n) (h₂ : q₂^5*(3/(4*(1-σ₂^2)))^n ≤ 1)
    (g₁ : 1/8 - e + η*((5/8-2*e)/(1+η)*(q₁-1)) +
      χ*(4/3*(1-σ₁)*(1-σ₁^2) - (1/2 - e + (5/8-2*e)/(1+η)*(q₁-1))) - need σ₁ < 0)
    (g₂ : 0 < 1/8 - e + η*((5/8-2*e)/(1+η)*(q₂-1)) +
      χ*(4/3*(1-σ₂)*(1-σ₂^2) - (1/2 - e + (5/8-2*e)/(1+η)*(q₂-1))) - need σ₂) :
    ∃ r ∈ Ioo lo hi, force η e χ r = 0 := by
  have p1 : 0 < 1-σ₁^2 := by nlinarith
  have p2 : 0 < 1-σ₂^2 := by nlinarith
  have le : radius σ₁ ≤ radius σ₂ := by unfold radius; gcongr
  have f1 := force_neg s0 (s.trans s1) a c hn q0 h₁ g₁
  have f2 := force_pos (s0.trans s) s1 a c hn h₂ g₂
  obtain ⟨r, hr, z⟩ := intermediate_value_Icc le (force_cont.mono fun x hx =>
    (at_radius s0 (s.trans s1)).1.trans_le hx.1) ⟨f1.le, f2.le⟩
  refine ⟨r, ⟨lt_of_lt_of_le ?_ hr.1, lt_of_le_of_lt hr.2 ?_⟩, z⟩
  · unfold radius; rw [lt_div_iff₀ (by positivity)]; exact l
  · unfold radius; rw [div_lt_iff₀ (by positivity)]; exact u

theorem softSmallCold : ∃ r ∈ Ioo (199667/200000 : ℝ) (199669/200000), force (3/5) (1/10000) (0) r = 0 := by
  apply falling (σ₁ := 4987476/10000000) (σ₂ := 4987551/10000000) (q₁ := 100534667736/100000000000)
    (q₂ := 100531464239/100000000000) (n := 16) <;> norm_num [need]

theorem softSmallHalf : ∃ r ∈ Ioo (199837/200000 : ℝ) (199839/200000), force (3/5) (1/10000) (1/2) r = 0 := by
  apply falling (σ₁ := 4993879/10000000) (σ₂ := 4993953/10000000) (q₁ := 100261236956/100000000000)
    (q₂ := 100258078038/100000000000) (n := 16) <;> norm_num [need]

theorem softLargeHalf : ∃ r ∈ Ioo (197929/200000 : ℝ) (197931/200000), force (3/5) (1/1000) (1/2) r = 0 := by
  apply falling (σ₁ := 4920900/10000000) (σ₂ := 4920977/10000000) (q₁ := 103386935647/100000000000)
    (q₂ := 103383627602/100000000000) (n := 16) <;> norm_num [need]

theorem softLargeHalfInner : ∃ r ∈ Ioo (1939/2000 : ℝ) (1941/2000), force (3/5) (1/1000) (1/2) r = 0 := by
  apply rising (σ₁ := 4758208/10000000) (σ₂ := 4766576/10000000) (q₁ := 110419778468/100000000000)
    (q₂ := 110056141347/100000000000) (n := 16) <;> norm_num [need]

theorem stiffSmallCold : ∃ r ∈ Ioo (39987/40000 : ℝ) (199937/200000), force (4/5) (1/10000) (0) r = 0 := by
  apply falling (σ₁ := 4997562/10000000) (σ₂ := 4997636/10000000) (q₁ := 100117044807/100000000000)
    (q₂ := 100113491757/100000000000) (n := 18) <;> norm_num [need]

theorem stiffSmallHalf : ∃ r ∈ Ioo (199967/200000 : ℝ) (199969/200000), force (4/5) (1/10000) (1/2) r = 0 := by
  apply falling (σ₁ := 4998763/10000000) (σ₂ := 4998837/10000000) (q₁ := 100059381284/100000000000)
    (q₂ := 100055828859/100000000000) (n := 18) <;> norm_num [need]

theorem stiffLargeCold : ∃ r ∈ Ioo (199349/200000 : ℝ) (199351/200000), force (4/5) (1/1000) (0) r = 0 := by
  apply falling (σ₁ := 4975448/10000000) (σ₂ := 4975523/10000000) (q₁ := 101180601858/100000000000)
    (q₂ := 101176989260/100000000000) (n := 18) <;> norm_num [need]

theorem stiffLargeHalf : ∃ r ∈ Ioo (199677/200000 : ℝ) (199679/200000), force (4/5) (1/1000) (1/2) r = 0 := by
  apply falling (σ₁ := 4987854/10000000) (σ₂ := 4987928/10000000) (q₁ := 100583525266/100000000000)
    (q₂ := 100579967192/100000000000) (n := 18) <;> norm_num [need]

#print axioms densityLaw
#print axioms firstLaw
#print axioms heatMonotone
#print axioms massConstant
#print axioms startMass
#print axioms restIsStatic
#print axioms forceAtStart
#print axioms startIsRest
#print axioms staticExample
#print axioms inwardOutside
#print axioms restsInside
#print axioms noStaticRadius
#print axioms neverRests
#print axioms softSmallCold
#print axioms softSmallHalf
#print axioms softLargeHalf
#print axioms softLargeHalfInner
#print axioms stiffSmallCold
#print axioms stiffSmallHalf
#print axioms stiffLargeCold
#print axioms stiffLargeHalf
end StarWarp.Reservoir
