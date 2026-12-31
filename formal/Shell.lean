import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic

/-! Finding SWG-F-0027. The linear Newtonian equations of docs/ANGULAR_STABILITY.md are the
input. Units: shell radius 1 and surface gravity 1. The perturbation equations themselves are
not derived from the Poisson equation here. -/
namespace StarWarp.Shell
open Set

/-- Stiffness of angular order l. g is Γ, m the surface shear and b the bending modulus, ν is
    Poisson's ratio. The off-diagonal entry is -c √(l(l+1)). -/
noncomputable def Kww (l g b ν : ℝ) : ℝ :=
  -(l*(l+1)-2)/4 + 4*(g/4 - 1/4) - 1 + l*(l+1)/(2*l+1) + b*(l*(l+1)-2)*(l*(l+1)-1-ν)
noncomputable def cross (l g : ℝ) : ℝ := 2*(g/4) - (l+1)/(2*l+1)
noncomputable def Kwv (l g : ℝ) : ℝ := -(cross l g) * √(l*(l+1))
noncomputable def Kvv (l g m : ℝ) : ℝ := g/4*(l*(l+1)) - l*(l+1)/(2*l+1) + m*(l*(l+1)-2)
noncomputable def det (l g m b ν : ℝ) : ℝ := Kww l g b ν * Kvv l g m - (Kwv l g)^2

/-- The matrix is the published pair of equations of motion in v = √(l(l+1)) V. -/
theorem fromEquations {l : ℝ} (hl : 0 < l) (g W V : ℝ) :
    1/4*(l*(l+1)-2)*W - 2*(g/4-1/4)*(2*W - l*(l+1)*V) + W
        - l*(l+1)*(V+2*W)/(2*(2*l+1)) =
      -(Kww l g 0 0 * W + Kwv l g * (√(l*(l+1))*V)) ∧
    √(l*(l+1)) * (g/4*(2*W - l*(l+1)*V) - ((l+1)*W - l*(l+1)*V)/(2*l+1)) =
      -(Kwv l g * W + Kvv l g 0 * (√(l*(l+1))*V)) := by
  have p : 0 < 2*l+1 := by linarith
  have sq : √(l*(l+1))^2 = l*(l+1) := Real.sq_sqrt (by positivity)
  unfold Kww Kwv Kvv cross
  constructor
  · field_simp
    linear_combination (V * (-8*g*l - 4*g + 8*l + 8)) * sq
  · field_simp
    ring

/-- Closed form of the determinant for a perfect fluid. -/
theorem fluidDet {l : ℝ} (hl : 0 < l) (g : ℝ) : det l g 0 0 0 =
    -((l-1)*l*(l+1)*((l+2)*(2*l-3)*g - 4*(l-2)))/(16*(2*l+1)) := by
  have p : 0 < 2*l+1 := by linarith
  have sq : √(l*(l+1))^2 = l*(l+1) := Real.sq_sqrt (by positivity)
  unfold det Kwv
  rw [mul_pow, sq]
  unfold Kww Kvv cross
  field_simp
  ring

/-- Radial stability, the l = 0 entry, is Γ ≥ 3/2. -/
theorem radialThreshold (g : ℝ) : 0 ≤ Kww 0 g 0 0 ↔ 3/2 ≤ g := by
  unfold Kww
  norm_num
  constructor <;> intro h <;> linarith

/-- A radially stable fluid shell has a negative determinant at every order l ≥ 2. -/
theorem fluidUnstable {l g : ℝ} (hl : 2 ≤ l) (hg : 3/2 ≤ g) : det l g 0 0 0 < 0 := by
  rw [fluidDet (by linarith)]
  apply div_neg_of_neg_of_pos _ (by linarith)
  have a : 0 < (l+2)*(2*l-3)*g - 4*(l-2) := by
    have b : 0 < (l+2)*(2*l-3) := mul_pos (by linarith) (by linarith)
    nlinarith [mul_le_mul_of_nonneg_left hg b.le]
  have : 0 < (l-1)*l*(l+1) := mul_pos (mul_pos (by linarith) (by linarith)) (by linarith)
  linarith [mul_pos this a]

/-- Two coupled modes with stiffness (a c; c b) and any constant friction matrix. -/
structure Motion (a c b d₁ d₂ d₃ d₄ : ℝ) (x y x' y' : ℝ → ℝ) : Prop where
  dx : ∀ t, HasDerivAt x (x' t) t
  dy : ∀ t, HasDerivAt y (y' t) t
  dx' : ∀ t, HasDerivAt x' (-(d₁*x' t + d₂*y' t) - (a*x t + c*y t)) t
  dy' : ∀ t, HasDerivAt y' (-(d₃*x' t + d₄*y' t) - (c*x t + b*y t)) t

/-- A singular 2×2 matrix has a nonzero kernel vector. -/
private theorem kernelVector {a b c d : ℝ} (h : a*d - b*c = 0) :
    ∃ p q : ℝ, (p ≠ 0 ∨ q ≠ 0) ∧ a*p + b*q = 0 ∧ c*p + d*q = 0 := by
  by_cases h1 : a = 0
  · by_cases h2 : b = 0
    · by_cases h3 : d = 0
      · by_cases h4 : c = 0
        · exact ⟨1, 0, Or.inl one_ne_zero, by simp [h1], by simp [h4]⟩
        · exact ⟨0, 1, Or.inr one_ne_zero, by simp [h2], by simp [h3]⟩
      · exact ⟨d, -c, Or.inl h3, by rw [h1, h2]; ring, by ring⟩
    · exact ⟨b, -a, Or.inl h2, by ring, by linarith⟩
  · exact ⟨-b, a, Or.inr h1, by ring, by linarith⟩

private theorem expDeriv (k s t : ℝ) :
    HasDerivAt (fun t => k*Real.exp (s*t)) (k*s*Real.exp (s*t)) t := by
  have := (((hasDerivAt_id t).const_mul s).exp).const_mul k
  simp only [id, mul_one] at this
  exact this.congr_deriv (by ring)

/-- Friction cannot remove the growth: for a negative determinant every constant friction
    matrix, symmetric or not, leaves a solution proportional to exp(st) with s > 0. -/
theorem frictionCannotHelp {a b c : ℝ} (neg : a*b - c^2 < 0) (d₁ d₂ d₃ d₄ : ℝ) :
    ∃ s > 0, ∃ p q : ℝ, (p ≠ 0 ∨ q ≠ 0) ∧
      Motion a c b d₁ d₂ d₃ d₄ (fun t => p*Real.exp (s*t)) (fun t => q*Real.exp (s*t))
        (fun t => p*s*Real.exp (s*t)) (fun t => q*s*Real.exp (s*t)) := by
  let f : ℝ → ℝ := fun s => (s^2 + s*d₁ + a)*(s^2 + s*d₄ + b) - (s*d₂ + c)*(s*d₃ + c)
  have cont : Continuous f := by fun_prop
  set N : ℝ := 1 + |d₁| + |d₂| + |d₃| + |d₄| + |a| + |b| + |c| with hN
  have n1 : 1 ≤ N := by
    have := abs_nonneg d₁; have := abs_nonneg d₂; have := abs_nonneg d₃; have := abs_nonneg d₄
    have := abs_nonneg a; have := abs_nonneg b; have := abs_nonneg c
    linarith
  have big : 0 < f (2*N) := by
    have bound (z w : ℝ) (h : |z| + |w| ≤ N) : |2*N*z + w| ≤ 2*N^2 := by
      have a1 := abs_add_le (2*N*z) w
      rw [abs_mul, abs_of_pos (by linarith : 0 < 2*N)] at a1
      nlinarith [abs_nonneg z, abs_nonneg w]
    have k₁ := abs_le.mp (bound d₁ a (by
      linarith [abs_nonneg d₂, abs_nonneg d₃, abs_nonneg d₄, abs_nonneg b, abs_nonneg c]))
    have k₄ := abs_le.mp (bound d₄ b (by
      linarith [abs_nonneg d₂, abs_nonneg d₃, abs_nonneg d₁, abs_nonneg a, abs_nonneg c]))
    have strict (z : ℝ) (h : |z| + |c| ≤ N - 1) : |2*N*z + c| < 2*N^2 := by
      have a1 := abs_add_le (2*N*z) c
      rw [abs_mul, abs_of_pos (by linarith : 0 < 2*N)] at a1
      nlinarith [abs_nonneg z, abs_nonneg c]
    have k₂ := strict d₂ (by
      linarith [abs_nonneg d₁, abs_nonneg d₃, abs_nonneg d₄, abs_nonneg a, abs_nonneg b])
    have k₃ := strict d₃ (by
      linarith [abs_nonneg d₁, abs_nonneg d₂, abs_nonneg d₄, abs_nonneg a, abs_nonneg b])
    have pq : (2*N*d₂ + c)*(2*N*d₃ + c) < (2*N^2)*(2*N^2) := by
      refine (le_abs_self _).trans_lt ?_
      rw [abs_mul]
      exact mul_lt_mul'' k₂ k₃ (abs_nonneg _) (abs_nonneg _)
    have uv : (2*N^2)*(2*N^2) ≤ ((2*N)^2 + 2*N*d₁ + a)*((2*N)^2 + 2*N*d₄ + b) :=
      mul_le_mul (by linarith [k₁.1]) (by linarith [k₄.1]) (by positivity)
        (by linarith [k₁.1, sq_nonneg N])
    simp only [f]
    linarith
  have at0 : f 0 < 0 := by simp only [f]; linarith
  obtain ⟨s, hs, root⟩ := intermediate_value_Icc (by linarith : (0:ℝ) ≤ 2*N)
    cont.continuousOn (show (0:ℝ) ∈ Icc (f 0) (f (2*N)) from ⟨at0.le, big.le⟩)
  have spos : 0 < s := lt_of_le_of_ne hs.1 (by rintro rfl; exact at0.ne root)
  obtain ⟨p, q, ne, e1, e2⟩ := kernelVector root
  refine ⟨s, spos, p, q, ne, fun t => expDeriv p s t, fun t => expDeriv q s t, fun t => ?_, fun t => ?_⟩
  · refine (expDeriv (p*s) s t).congr_deriv ?_
    linear_combination Real.exp (s*t) * e1
  · refine (expDeriv (q*s) s t).congr_deriv ?_
    linear_combination Real.exp (s*t) * e2

/-- The published statement for the fluid shell: every order l ≥ 2 grows under any friction. -/
theorem fluidShellNeverRound {l g : ℝ} (hl : 2 ≤ l) (hg : 3/2 ≤ g) (d₁ d₂ d₃ d₄ : ℝ) :
    ∃ s > 0, ∃ p q : ℝ, (p ≠ 0 ∨ q ≠ 0) ∧
      Motion (Kww l g 0 0) (Kwv l g) (Kvv l g 0) d₁ d₂ d₃ d₄
        (fun t => p*Real.exp (s*t)) (fun t => q*Real.exp (s*t))
        (fun t => p*s*Real.exp (s*t)) (fun t => q*s*Real.exp (s*t)) :=
  frictionCannotHelp (fluidUnstable hl hg) d₁ d₂ d₃ d₄

/-- Without friction exactly one of the two squared rates is negative. -/
theorem oneGrowingMode {a b c : ℝ} (neg : a*b - c^2 < 0) :
    ∃ x y : ℝ, x < 0 ∧ 0 < y ∧ ∀ z, (a - z)*(b - z) - c^2 = (z - x)*(z - y) := by
  have d : 0 ≤ (a-b)^2 + 4*c^2 := by positivity
  have sq := Real.sq_sqrt d
  have big : |a+b| < √((a-b)^2 + 4*c^2) := by
    apply Real.lt_sqrt_of_sq_lt
    rw [sq_abs]; nlinarith
  obtain ⟨h1, h2⟩ := abs_lt.mp big
  refine ⟨(a+b-√((a-b)^2 + 4*c^2))/2, (a+b+√((a-b)^2 + 4*c^2))/2, by linarith, by linarith, ?_⟩
  intro z
  linear_combination (1/4 : ℝ) * sq

/-- With positive definite stiffness and friction that takes out energy, the energy bounds the
    motion for all later times. -/
theorem elasticStaysBounded {a b c d₁ d₂ d₃ d₄ : ℝ} {x y x' y' : ℝ → ℝ}
    (diss : ∀ p q : ℝ, 0 ≤ d₁*p^2 + (d₂+d₃)*p*q + d₄*q^2)
    (h : Motion a c b d₁ d₂ d₃ d₄ x y x' y') {t : ℝ} (ht : 0 ≤ t) :
    a*(x t)^2 + 2*c*x t*y t + b*(y t)^2 ≤
      (x' 0)^2 + (y' 0)^2 + a*(x 0)^2 + 2*c*x 0*y 0 + b*(y 0)^2 := by
  let E : ℝ → ℝ := fun t => (x' t)^2 + (y' t)^2 + a*(x t)^2 + 2*c*x t*y t + b*(y t)^2
  have dE (t : ℝ) : HasDerivAt E
      (-2*(d₁*(x' t)^2 + (d₂+d₃)*x' t*y' t + d₄*(y' t)^2)) t := by
    have := ((((h.dx' t).pow 2).add ((h.dy' t).pow 2)).add (((h.dx t).pow 2).const_mul a)).add
      (((h.dx t).const_mul (2*c)).mul (h.dy t)) |>.add (((h.dy t).pow 2).const_mul b)
    refine this.congr_deriv ?_
    push_cast
    ring
  have mono : Antitone E := antitone_of_deriv_nonpos (fun t => (dE t).differentiableAt)
    (fun t => by rw [(dE t).deriv]; linarith [diss (x' t) (y' t)])
  have := mono ht
  simp only [E] at this
  linarith [sq_nonneg (x' t), sq_nonneg (y' t)]

/-! ## Required stiffness of an elastic plate, ν = 3/10

e is (E/ρ)/(GM/R), h is thickness over radius. -/

noncomputable def solidDet (l e h : ℝ) : ℝ :=
  det l (e/(2*(1-3/10))/(1/4)) (e/(2*(1+3/10))) (e*h^2/(12*(1-(3/10)^2))) (3/10)
noncomputable def solidKww (l e h : ℝ) : ℝ :=
  Kww l (e/(2*(1-3/10))/(1/4)) (e*h^2/(12*(1-(3/10)^2))) (3/10)

/-- Stable at every angular order l ≥ 2 and against uniform compression. -/
def Stable (e h : ℝ) : Prop :=
  3/2 < e/(2*(1-3/10))/(1/4) ∧ ∀ l : ℕ, 2 ≤ l → 0 < solidKww l e h ∧ 0 < solidDet l e h

private theorem solidDet_eq {l e h : ℝ} (hl : 0 < l) : solidDet l e h =
    Kww l (e/(2*(1-3/10))/(1/4)) (e*h^2/(12*(1-(3/10)^2))) (3/10) *
      Kvv l (e/(2*(1-3/10))/(1/4)) (e/(2*(1+3/10))) -
      (cross l (e/(2*(1-3/10))/(1/4)))^2*(l*(l+1)) := by
  unfold solidDet det Kwv
  rw [mul_pow, Real.sq_sqrt (by positivity)]
  ring

/-- Adding a nonnegative symmetric matrix keeps a positive definite one positive definite. -/
private theorem addNonneg {a b c a' b' c' : ℝ} (ha : 0 < a) (hd : 0 < a*b - c^2) (ha' : 0 ≤ a')
    (hb' : 0 ≤ b') (hd' : c'^2 ≤ a'*b') : 0 < (a+a')*(b+b') - (c+c')^2 := by
  have hb : 0 < b := by
    by_contra! h
    nlinarith [mul_nonneg ha.le (neg_nonneg.mpr h), sq_nonneg c]
  have n : 0 ≤ a*b' + a'*b := by positivity
  have k : (c*c')^2 ≤ (a*b)*(a'*b') := by
    rw [mul_pow]
    exact mul_le_mul (by linarith) hd' (sq_nonneg _) (by positivity)
  have : (2*(c*c'))^2 ≤ (a*b' + a'*b)^2 := by nlinarith [sq_nonneg (a*b' - a'*b)]
  have := abs_le_of_sq_le_sq' this n
  nlinarith

/-- A stiffer plate of the same thickness stays stable, so one threshold separates the cases. -/
theorem Stable.mono {e e' h : ℝ} (st : Stable e h) (he : e ≤ e') : Stable e' h := by
  refine ⟨st.1.trans_le (by gcongr), fun l hl => ?_⟩
  obtain ⟨p, d⟩ := st.2 l hl
  have l2 : (2:ℝ) ≤ l := by exact_mod_cast hl
  set x := e' - e with hx
  have x0 : 0 ≤ x := by linarith
  have L6 : 6 ≤ (l:ℝ)*(l+1) := by nlinarith
  rw [solidDet_eq (by linarith)] at d ⊢
  have w : solidKww l e' h = solidKww l e h +
      (20/7*x + x*h^2/(12*(1-(3/10)^2))*((l:ℝ)*(l+1)-2)*(l*(l+1)-1-3/10)) := by
    unfold solidKww Kww; rw [hx]; ring
  have bend : 0 ≤ x*h^2/(12*(1-(3/10)^2))*((l:ℝ)*(l+1)-2)*(l*(l+1)-1-3/10) := by
    have : 0 ≤ x*h^2/(12*(1-(3/10)^2)) := div_nonneg (by positivity) (by norm_num)
    exact mul_nonneg (mul_nonneg this (by linarith)) (by linarith)
  refine ⟨by rw [w]; linarith, ?_⟩
  have sL : √((l:ℝ)*(l+1))^2 = l*(l+1) := Real.sq_sqrt (by positivity)
  have key := addNonneg (c := cross l (e/(2*(1-3/10))/(1/4))*√((l:ℝ)*(l+1)))
    (c' := 10/7*x*√((l:ℝ)*(l+1)))
    (a' := 20/7*x + x*h^2/(12*(1-(3/10)^2))*((l:ℝ)*(l+1)-2)*(l*(l+1)-1-3/10))
    (b' := 5/7*x*(l*(l+1)) + x/(2*(1+3/10))*(l*(l+1)-2)) p
    (b := Kvv l (e/(2*(1-3/10))/(1/4)) (e/(2*(1+3/10))))
    (by rw [mul_pow, sL]; exact d) (by positivity)
    (add_nonneg (by positivity) (mul_nonneg (by positivity) (by linarith)))
    (by
      rw [mul_pow, sL]
      have a1 : 0 ≤ x/(2*(1+3/10))*((l:ℝ)*(l+1)-2) := mul_nonneg (by positivity) (by linarith)
      have a2 : 0 ≤ 5/7*x*((l:ℝ)*(l+1)) := by positivity
      have a3 : 0 ≤ 20/7*x := by positivity
      nlinarith [mul_nonneg a3 a1, mul_nonneg bend a2, mul_nonneg bend a1])
  rw [← w, ← add_mul, mul_pow, sL] at key
  convert key using 2
  · unfold solidKww Kvv; rw [hx]; ring
  · unfold cross; rw [hx]; ring

/-- A thicker plate of the same stiffness stays stable. The required stiffness can therefore
    only rise as the wall gets thinner. -/
theorem Stable.thicker {e h h' : ℝ} (st : Stable e h) (h0 : 0 ≤ h) (hh : h ≤ h') : Stable e h' := by
  refine ⟨st.1, fun l hl => ?_⟩
  obtain ⟨p, d⟩ := st.2 l hl
  have e0 : 0 < e := by have := st.1; by_contra! x; norm_num at this; linarith
  have l2 : (2:ℝ) ≤ l := by exact_mod_cast hl
  have L6 : 6 ≤ (l:ℝ)*(l+1) := by nlinarith
  rw [solidDet_eq (by linarith)] at d ⊢
  set y := e*(h'^2-h^2)/(12*(1-(3/10)^2))*((l:ℝ)*(l+1)-2)*(l*(l+1)-1-3/10) with hy
  have y0 : 0 ≤ y := by
    have : 0 ≤ h'^2-h^2 := by nlinarith
    have : 0 ≤ e*(h'^2-h^2)/(12*(1-(3/10)^2)) := div_nonneg (by positivity) (by norm_num)
    exact mul_nonneg (mul_nonneg this (by linarith)) (by linarith)
  have w : solidKww l e h' = solidKww l e h + y := by
    unfold solidKww Kww; rw [hy]; ring
  refine ⟨by rw [w]; linarith, ?_⟩
  have sL : √((l:ℝ)*(l+1))^2 = l*(l+1) := Real.sq_sqrt (by positivity)
  have key := addNonneg (c := cross l (e/(2*(1-3/10))/(1/4))*√((l:ℝ)*(l+1))) (c' := 0)
    (a' := y) (b' := 0) p (b := Kvv l (e/(2*(1-3/10))/(1/4)) (e/(2*(1+3/10))))
    (by rw [mul_pow, sL]; exact d) y0 le_rfl (by simp)
  rw [← w, add_zero, add_zero, mul_pow, sL] at key
  exact key

private theorem fifthHigh : Stable (36/25) (1/5) := by
  refine ⟨by norm_num, fun l hl => ?_⟩
  rcases lt_or_ge l 4 with small | large
  · interval_cases l <;> norm_num [solidKww, solidDet_eq, Kww, Kvv, cross]
  · obtain ⟨n, rfl⟩ := Nat.exists_eq_add_of_le large
    push_cast
    obtain ⟨k, hk⟩ : ∃ k : ℝ, k = n := ⟨n, rfl⟩
    have k0 : 0 ≤ k := hk ▸ n.cast_nonneg
    rw [← hk]
    have p : 0 < 2*(4+k)+1 := by linarith
    constructor
    · refine pos_of_mul_pos_left (b := 2*(4+k)+1) ?_ p.le
      have : solidKww (4+k) (36/25) (1/5) * (2*(4+k)+1) =
          24/2275*k^5 + 108/455*k^4 + 36313/22750*k^3 + 1661/500*k^2 + 20863/6500*k^1 +
            330053/22750 := by
        unfold solidKww Kww; field_simp; ring
      rw [this]; positivity
    · refine pos_of_mul_pos_left (b := 2*(4+k)+1) ?_ p.le
      have : solidDet (4+k) (36/25) (1/5) * (2*(4+k)+1) =
          3456/207025*k^7 + 15396/29575*k^6 + 1259964/207025*k^5 + 140394077/4140500*k^4
            + 72506851/796250*k^3 + 2012882111/20702500*k^2 + 15773399/1478750*k^1 +
            25781394/5175625 := by
        rw [solidDet_eq (by linarith)]; unfold Kww Kvv cross; field_simp; ring
      rw [this]; positivity

/-- Required stiffness at h/R = 1/5: between 143/100 and 36/25. -/
theorem fifth : (∀ e, 36/25 ≤ e → Stable e (1/5)) ∧ ∀ e, e ≤ 143/100 → ¬ Stable e (1/5) := by
  refine ⟨fun e he => fifthHigh.mono he, fun e he st => ?_⟩
  have := ((st.mono he).2 4 (by norm_num)).2
  norm_num [solidDet_eq, Kww, Kvv, cross] at this

private theorem tenthHigh : Stable (307/100) (1/10) := by
  refine ⟨by norm_num, fun l hl => ?_⟩
  rcases lt_or_ge l 6 with small | large
  · interval_cases l <;> norm_num [solidKww, solidDet_eq, Kww, Kvv, cross]
  · obtain ⟨n, rfl⟩ := Nat.exists_eq_add_of_le large
    push_cast
    obtain ⟨k, hk⟩ : ∃ k : ℝ, k = n := ⟨n, rfl⟩
    have k0 : 0 ≤ k := hk ▸ n.cast_nonneg
    rw [← hk]
    have p : 0 < 2*(6+k)+1 := by linarith
    constructor
    · refine pos_of_mul_pos_left (b := 2*(6+k)+1) ?_ p.le
      have : solidKww (6+k) (307/100) (1/10) * (2*(6+k)+1) =
          307/54600*k^5 + 307/1680*k^4 + 1012409/546000*k^3 + 527077/84000*k^2 +
            1839043/156000*k^1 + 125009/2100 := by
        unfold solidKww Kww; field_simp; ring
      rw [this]; positivity
    · refine pos_of_mul_pos_left (b := 2*(6+k)+1) ?_ p.le
      have : solidDet (6+k) (307/100) (1/10) * (2*(6+k)+1) =
          94249/4968600*k^7 + 15657/18200*k^6 + 74248871/4968600*k^5 +
            322144899/2548000*k^4 + 1804820687/3380000*k^3 + 24995053149/25480000*k^2 +
            413027279351/993720000*k^1 + 789151/39000 := by
        rw [solidDet_eq (by linarith)]; unfold Kww Kvv cross; field_simp; ring
      rw [this]; positivity

/-- Required stiffness at h/R = 1/10: between 153/50 and 307/100. -/
theorem tenth : (∀ e, 307/100 ≤ e → Stable e (1/10)) ∧ ∀ e, e ≤ 153/50 → ¬ Stable e (1/10) := by
  refine ⟨fun e he => tenthHigh.mono he, fun e he st => ?_⟩
  have := ((st.mono he).2 6 (by norm_num)).2
  norm_num [solidDet_eq, Kww, Kvv, cross] at this

private theorem threePercentHigh : Stable (23/2) (3/100) := by
  refine ⟨by norm_num, fun l hl => ?_⟩
  rcases lt_or_ge l 11 with small | large
  · interval_cases l <;> norm_num [solidKww, solidDet_eq, Kww, Kvv, cross]
  · obtain ⟨n, rfl⟩ := Nat.exists_eq_add_of_le large
    push_cast
    obtain ⟨k, hk⟩ : ∃ k : ℝ, k = n := ⟨n, rfl⟩
    have k0 : 0 ≤ k := hk ▸ n.cast_nonneg
    rw [← hk]
    have p : 0 < 2*(11+k)+1 := by linarith
    constructor
    · refine pos_of_mul_pos_left (b := 2*(11+k)+1) ?_ p.le
      have : solidKww (11+k) (23/2) (3/100) * (2*(11+k)+1) =
          69/36400*k^5 + 1587/14560*k^4 + 727903/364000*k^3 + 1282451/104000*k^2 +
            36679687/728000*k^1 + 371687/800 := by
        unfold solidKww Kww; field_simp; ring
      rw [this]; positivity
    · refine pos_of_mul_pos_left (b := 2*(11+k)+1) ?_ p.le
      have : solidDet (11+k) (23/2) (3/100) * (2*(11+k)+1) =
          1587/66248*k^7 + 1824153/946400*k^6 + 397702499/6624800*k^5 +
            60703509137/66248000*k^4 + 232330288311/33124000*k^3 +
            774785759261/33124000*k^2 + 12586744757/728000*k^1 + 2402443/39200 := by
        rw [solidDet_eq (by linarith)]; unfold Kww Kvv cross; field_simp; ring
      rw [this]; positivity

/-- Required stiffness at h/R = 3/100: between 229/20 and 23/2. -/
theorem threePercent : (∀ e, 23/2 ≤ e → Stable e (3/100)) ∧ ∀ e, e ≤ 229/20 → ¬ Stable e (3/100) := by
  refine ⟨fun e he => threePercentHigh.mono he, fun e he st => ?_⟩
  have := ((st.mono he).2 10 (by norm_num)).2
  norm_num [solidDet_eq, Kww, Kvv, cross] at this

private theorem onePercentHigh : Stable (186/5) (1/100) := by
  refine ⟨by norm_num, fun l hl => ?_⟩
  rcases lt_or_ge l 19 with small | large
  · interval_cases l <;> norm_num [solidKww, solidDet_eq, Kww, Kvv, cross]
  · obtain ⟨n, rfl⟩ := Nat.exists_eq_add_of_le large
    push_cast
    obtain ⟨k, hk⟩ : ∃ k : ℝ, k = n := ⟨n, rfl⟩
    have k0 : 0 ≤ k := hk ▸ n.cast_nonneg
    rw [← hk]
    have p : 0 < 2*(19+k)+1 := by linarith
    constructor
    · refine pos_of_mul_pos_left (b := 2*(19+k)+1) ?_ p.le
      have : solidKww (19+k) (186/5) (1/100) * (2*(19+k)+1) =
          31/45500*k^5 + 93/1400*k^4 + 950097/455000*k^3 + 1548223/70000*k^2 +
            152816249/910000*k^1 + 93221599/35000 := by
        unfold solidKww Kww; field_simp; ring
      rw [this]; positivity
    · refine pos_of_mul_pos_left (b := 2*(19+k)+1) ?_ p.le
      have : solidDet (19+k) (186/5) (1/100) * (2*(19+k)+1) =
          5766/207025*k^7 + 345929/91000*k^6 + 1671032463/8281000*k^5 +
            33515910151/6370000*k^4 + 713509263811/10351250*k^3 +
            2516562027807/6370000*k^2 + 124921178237/236600*k^1 + 1805301747/8125 := by
        rw [solidDet_eq (by linarith)]; unfold Kww Kvv cross; field_simp; ring
      rw [this]; positivity

/-- Required stiffness at h/R = 1/100: between 743/20 and 186/5. -/
theorem onePercent : (∀ e, 186/5 ≤ e → Stable e (1/100)) ∧ ∀ e, e ≤ 743/20 → ¬ Stable e (1/100) := by
  refine ⟨fun e he => onePercentHigh.mono he, fun e he st => ?_⟩
  have := ((st.mono he).2 18 (by norm_num)).2
  norm_num [solidDet_eq, Kww, Kvv, cross] at this

private theorem tenthPercentHigh : Stable (3991/10) (1/1000) := by
  refine ⟨by norm_num, fun l hl => ?_⟩
  rcases lt_or_ge l 58 with small | large
  · interval_cases l <;> norm_num [solidKww, solidDet_eq, Kww, Kvv, cross]
  · obtain ⟨n, rfl⟩ := Nat.exists_eq_add_of_le large
    push_cast
    obtain ⟨k, hk⟩ : ∃ k : ℝ, k = n := ⟨n, rfl⟩
    have k0 : 0 ≤ k := hk ▸ n.cast_nonneg
    rw [← hk]
    have p : 0 < 2*(58+k)+1 := by linarith
    constructor
    · refine pos_of_mul_pos_left (b := 2*(58+k)+1) ?_ p.le
      have : solidKww (58+k) (3991/10) (1/1000) * (2*(58+k)+1) =
          307/4200000*k^5 + 11973/560000*k^4 + 84051409/42000000*k^3 +
            238156429/4000000*k^2 + 43087862007/28000000*k^1 + 121227830281/1400000 :=
            by
        unfold solidKww Kww; field_simp; ring
      rw [this]; positivity
    · refine pos_of_mul_pos_left (b := 2*(58+k)+1) ?_ p.le
      have : solidDet (58+k) (3991/10) (1/1000) * (2*(58+k)+1) =
          94249/2940000*k^7 + 110271023/8400000*k^6 + 122564620951/58800000*k^5 +
            31532468388749/196000000*k^4 + 1788622362415333/294000000*k^3 +
            424360986058577/4593750*k^2 + 2504181560487529/28000000*k^1 +
            95753493812349/9800000 := by
        rw [solidDet_eq (by linarith)]; unfold Kww Kvv cross; field_simp; ring
      rw [this]; positivity

/-- Required stiffness at h/R = 1/1000: between 399 and 3991/10. -/
theorem tenthPercent : (∀ e, 3991/10 ≤ e → Stable e (1/1000)) ∧ ∀ e, e ≤ 399 → ¬ Stable e (1/1000) := by
  refine ⟨fun e he => tenthPercentHigh.mono he, fun e he st => ?_⟩
  have := ((st.mono he).2 57 (by norm_num)).2
  norm_num [solidDet_eq, Kww, Kvv, cross] at this


/-- With sound no faster than c, E/(ρc²) is at most 26/35 for ν = 3/10. At compactness C the
    required e then gives these formal upper limits. Weak gravity is assumed throughout. -/
theorem compactnessLimits {e C : ℝ} (hC : 0 < C) (sound : e*C ≤ 26/35) :
    (Stable e (1/5) → C < 13/25) ∧ (Stable e (1/10) → C < 243/1000) ∧
    (Stable e (3/100) → C < 65/1000) ∧ (Stable e (1/100) → C < 2/100) ∧
    (Stable e (1/1000) → C < 187/100000) := by
  have lim {lo h : ℝ} (no : ∀ e, e ≤ lo → ¬ Stable e h) (st : Stable e h) : lo*C < 26/35 := by
    have : lo < e := by by_contra! x; exact no e x st
    exact (mul_lt_mul_of_pos_right this hC).trans_le sound
  refine ⟨fun st => ?_, fun st => ?_, fun st => ?_, fun st => ?_, fun st => ?_⟩
  · linarith [lim fifth.2 st]
  · linarith [lim tenth.2 st]
  · linarith [lim threePercent.2 st]
  · linarith [lim onePercent.2 st]
  · linarith [lim tenthPercent.2 st]

#print axioms fromEquations
#print axioms fluidDet
#print axioms radialThreshold
#print axioms fluidUnstable
#print axioms frictionCannotHelp
#print axioms fluidShellNeverRound
#print axioms oneGrowingMode
#print axioms elasticStaysBounded
#print axioms Stable.mono
#print axioms Stable.thicker
#print axioms fifth
#print axioms tenth
#print axioms threePercent
#print axioms onePercent
#print axioms tenthPercent
#print axioms compactnessLimits

/- Independent static screen. The geometry, material law, admissible domain,
   continuity of the exact determinant and rigorous numerical enclosures are inputs. -/

/-- The jump in the numerator of K vanishes at a free face. The variables
    z, j and h denote the matter minus vacuum jumps of r Z, r H0' and H2.
    The two hypotheses use dimensionless U, Q, W and the free tractions. -/
theorem matFaceCancellation (a f u q w z j h : ℝ)
    (hz : f*z = (a+1)*f*h - 4*q*w)
    (hj : f*j = a*f*h - 2*w*(u+2*q)) :
    2*f*(a*(z-j)+z-(2*a+1)*h) - 4*w*(a*u-2*q) = 0 := by
  linear_combination 2*(a+1)*hz - 2*a*hj

/-- Opposite endpoint signs of a continuous real determinant suffice.
    This does not certify the signs of floating point samples. -/
theorem matCrossing {a b : ℝ} (hab : a ≤ b) {F : ℝ → ℝ}
    (hc : ContinuousOn F (Icc a b))
    (hs : (F a ≤ 0 ∧ 0 ≤ F b) ∨ (F b ≤ 0 ∧ 0 ≤ F a)) :
    ∃ c ∈ Icc a b, F c = 0 := by
  rcases hs with h | h
  · exact intermediate_value_Icc hab hc (show (0:ℝ) ∈ Icc (F a) (F b) from h)
  · exact intermediate_value_Icc' hab hc (show (0:ℝ) ∈ Icc (F b) (F a) from h)

/-- If the fine bracket belongs to the exact determinant, its root is
    below the target and within the predeclared absolute tolerance. -/
theorem matThreshold {a b : ℝ} (hab : a ≤ b) {F : ℝ → ℝ}
    (hc : ContinuousOn F (Icc a b))
    (hs : (F a ≤ 0 ∧ 0 ≤ F b) ∨ (F b ≤ 0 ∧ 0 ≤ F a))
    (ha : 340766/1000000 ≤ a) (hb : b ≤ 340769/1000000) :
    ∃ c, F c = 0 ∧ c < 3/8 ∧ |c - 34076739/100000000| < 1/10000 := by
  obtain ⟨c, ⟨h₁,h₂⟩, hr⟩ := matCrossing hab hc hs
  exact ⟨c, hr, by linarith, abs_lt.mpr ⟨by linarith, by linarith⟩⟩

/-- Even a smooth determinant positive at both ends can vanish inside. -/
theorem matMissedZero {a b : ℝ} (hab : a < b) :
    ∃ F : ℝ → ℝ, Continuous F ∧ 0 < F a ∧ 0 < F b ∧
      ∃ c ∈ Ioo a b, F c = 0 := by
  refine ⟨fun x => (x-(a+b)/2)^2, by fun_prop, ?_, ?_, (a+b)/2,
    ⟨by linarith, by linarith⟩, ?_⟩
  · exact sq_pos_of_ne_zero (by linarith)
  · exact sq_pos_of_ne_zero (by linarith)
  · simp

#print axioms matFaceCancellation
#print axioms matCrossing
#print axioms matThreshold
#print axioms matMissedZero

/- P1-1. The energy law, principal stresses and normalized acoustic
   symbol in Acoustic.md are inputs. These are pointwise implications. -/

theorem acousticStored (α β g t : ℝ) (hb : 0 ≤ β) (ha : β ≤ α) :
    1 ≤ 1 + α*(g^2/2+t^2) + β*(2*g*t+t^2) := by
  have bulk := mul_nonneg hb (sq_nonneg (g+2*t))
  have shear := mul_nonneg (sub_nonneg.mpr ha)
    (add_nonneg (sq_nonneg g) (mul_nonneg (show (0:ℝ) ≤ 2 by norm_num) (sq_nonneg t)))
  linarith only [bulk, shear]

theorem acousticLongitudinal (α w p : ℝ)
    (ha : α ≤ 1) (hw : 1 ≤ w) (hi : 0 < w+p) :
    (α+p)/(w+p) ≤ 1 := by
  apply (div_le_iff₀ hi).mpr
  linarith

/-- The oblique determinant after the off-diagonal entry is squared. -/
theorem acousticDet (u v d e k z : ℝ) :
    (u+d*z)*(v+e*z) - k^2*z*(1-z) =
      (d*e+k^2)*z^2 + (u*e+v*d-k^2)*z + u*v := by
  ring

/-- Endpoint tests suffice unless a convex quadratic has an interior minimum. -/
theorem acousticVertex (a b c z : ℝ) (hz : 0 ≤ z) (hz' : z ≤ 1)
    (h₀ : 0 ≤ c) (h₁ : 0 ≤ a+b+c)
    (hv : 0 < a → b < 0 → -2*a < b → b^2 ≤ 4*a*c) :
    0 ≤ a*z^2 + b*z + c := by
  have ht := sub_nonneg.mpr hz'
  rcases le_or_gt a 0 with ha | ha
  · have bend := mul_nonpos_of_nonpos_of_nonneg ha (mul_nonneg hz ht)
    linarith only [bend, mul_nonneg ht h₀, mul_nonneg hz h₁]
  rcases le_or_gt 0 b with hb | hb
  · exact add_nonneg (add_nonneg (mul_nonneg ha.le (sq_nonneg z)) (mul_nonneg hb hz)) h₀
  rcases le_or_gt b (-2*a) with he | he
  · have tail := mul_nonneg (sub_nonneg.mpr he) ht
    linarith only [h₁, tail, mul_nonneg ha.le (sq_nonneg (z-1))]
  have prod : 0 ≤ 4*a*(a*z^2+b*z+c) := by
    linarith only [hv ha hb he, sq_nonneg (2*a*z+b)]
  by_contra neg
  exact (not_lt_of_ge prod) (mul_neg_of_pos_of_neg (by positivity) (lt_of_not_ge neg))

/-- The shifted symbol is nonnegative on every polarization. -/
theorem acousticBlock (a b k s x y w : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hs : 0 ≤ s) (hd : 0 ≤ a*b-k^2) :
    0 ≤ a*x^2 + 2*k*x*y + b*y^2 + s*w^2 := by
  apply add_nonneg _ (mul_nonneg hs (sq_nonneg w))
  rcases ha.eq_or_lt with h | h
  · have hk : k = 0 := by
      by_contra hn
      rw [← h, zero_mul] at hd
      linarith only [hd, sq_pos_of_ne_zero hn]
    rw [← h, hk]
    simpa using mul_nonneg hb (sq_nonneg y)
  have prod : 0 ≤ a*(a*x^2+2*k*x*y+b*y^2) := by
    linarith only [sq_nonneg (a*x+k*y), mul_nonneg hd (sq_nonneg y)]
  by_contra neg
  exact (not_lt_of_ge prod) (mul_neg_of_pos_of_neg h (lt_of_not_ge neg))

/-- A synthetic oblique mode violates both limits despite passing each axis. -/
theorem acousticControl :
    (1/2:ℝ) - (6/5)*(1/2) < 0 ∧ 1 < (1/2:ℝ) + (6/5)*(1/2) := by
  norm_num

#print axioms acousticStored
#print axioms acousticLongitudinal
#print axioms acousticDet
#print axioms acousticVertex
#print axioms acousticBlock
#print axioms acousticControl

/- P1-2. Positive radial edge terms and a lower potential bound for the
   lumped axial equations. The spectral identification is a model input. -/
theorem torsionEdge (s x y v w : ℝ) :
    v*(s*(x-y)) + w*(s*(y-x)) = s*(x-y)*(v-w) := by
  ring

theorem torsionFactor (l : ℝ) (hl : 2 ≤ l) : 0 < (l-1)*(l+2) := by
  exact mul_pos (by linarith) (by linarith)

theorem torsionFloor (n : ℕ) (w q x : ℕ → ℝ)
    (floor flux val : ℝ) (hf : 0 < floor) (hs : 0 ≤ flux)
    (hw : ∀ i, 0 ≤ w i) (hq : ∀ i, floor ≤ q i)
    (hm : 0 < ∑ i ∈ Finset.range n, w i * (x i)^2)
    (eigen : val * (∑ i ∈ Finset.range n, w i * (x i)^2) =
       flux + ∑ i ∈ Finset.range n, q i * (w i * (x i)^2)) :
    0 < val ∧ floor ≤ val := by
  have bound : (∑ i ∈ Finset.range n, floor * (w i * (x i)^2)) ≤
      ∑ i ∈ Finset.range n, q i * (w i * (x i)^2) := by
    exact Finset.sum_le_sum fun i _ =>
      mul_le_mul_of_nonneg_right (hq i) (mul_nonneg (hw i) (sq_nonneg _))
  rw [← Finset.mul_sum] at bound
  have h : floor ≤ val := by
    by_contra ht
    have lt := mul_lt_mul_of_pos_right (lt_of_not_ge ht) hm
    rw [eigen] at lt
    exact (not_lt_of_ge (bound.trans (le_add_of_nonneg_left hs))) lt
  exact ⟨hf.trans_le h, h⟩

theorem torsionPower (x y v w a b g k rot : ℝ) :
    x*v+y*w + v*(-x+2*rot*w-g*a) + w*(-y-2*rot*v-g*b) +
      a*(g*v-k*a) + b*(g*w-k*b) = -k*(a^2+b^2) := by
  ring

theorem torsionDamping (a b k : ℝ) (hk : 0 ≤ k) :
    -k*(a^2+b^2) ≤ 0 := by
  exact mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hk)
    (add_nonneg (sq_nonneg _) (sq_nonneg _))

#print axioms torsionEdge
#print axioms torsionFactor
#print axioms torsionFloor
#print axioms torsionPower
#print axioms torsionDamping
end StarWarp.Shell
