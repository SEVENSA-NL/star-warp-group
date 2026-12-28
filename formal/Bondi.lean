import Mathlib.Tactic
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

namespace StarWarp.Bondi
noncomputable section
open Real

/- k is the deformation, a the signed boost. Components are E ± Pz.
The integrals are on Robinson-Trautman cuts, with azimuth integrated out. -/
def D (k q : ℝ) := 1-k*(1-q^2)
def f (k q : ℝ) := (1+q)*exp (-k*q-log (D k q)/2)
def scale (k : ℝ) := (∫ q in (-1:ℝ)..1, f k q)/2
def plus (m k a : ℝ) := m/2 * ∫ q in (-1:ℝ)..1, exp a * f k q
def minus (m k a : ℝ) := m/2 * ∫ q in (-1:ℝ)..1, exp (-a) * f k (-q)

theorem components (m k a : ℝ) :
    plus m k a = m*scale k*exp a ∧ minus m k a = m*scale k*exp (-a) := by
  unfold plus minus scale
  rw [intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul,
    intervalIntegral.integral_comp_neg]
  simp only [neg_neg]
  constructor <;> ring

theorem norm (m k a : ℝ) :
    plus m k a * minus m k a = (m*scale k)^2 := by
  rw [(components m k a).1, (components m k a).2, exp_neg]
  field_simp

theorem denominator (k q : ℝ) (hk : 0 ≤ k) (ku : k ≤ 1/10) :
    9/10 ≤ D k q := by
  unfold D
  nlinarith [mul_nonneg hk (sq_nonneg q)]

theorem continuousF (k : ℝ) (hk : 0 ≤ k) (ku : k ≤ 1/10) :
    Continuous (f k) := by
  have hd : ∀ x, D k x ≠ 0 := fun x => by linarith [denominator k x hk ku]
  have cd : Continuous (D k) := by unfold D; fun_prop
  unfold f
  fun_prop (disch := exact hd)

def tangent (k q : ℝ) := (1+q)*(1-k*q+k*(1-q^2)/2)

theorem sandwich (k q : ℝ) (hk : 0 ≤ k) (ku : k ≤ 1/10)
    (hq : q ∈ Set.Icc (-1:ℝ) 1) :
    tangent k q ≤ f k q ∧ f k q ≤ 5/4*(1+q) := by
  have h := denominator k q hk ku
  have hd : 0 < D k q := by linarith
  have hp : 0 ≤ 1+q := by linarith [hq.1]
  have ht := log_le_sub_one_of_pos hd
  have hi := log_le_sub_one_of_pos (inv_pos.mpr hd)
  rw [log_inv] at hi
  have hb : (D k q)⁻¹ ≤ 10/9 := by rw [inv_le_iff_one_le_mul₀ hd]; linarith
  have he : -k*q-log (D k q)/2 ≤ 1/5 := by nlinarith [hq.1]
  constructor
  · apply mul_le_mul_of_nonneg_left _ hp
    apply le_trans _ (add_one_le_exp _)
    unfold D at ht ⊢
    linarith
  · rw [mul_comm (5/4)]
    apply mul_le_mul_of_nonneg_left _ hp
    exact (exp_le_exp.mpr he).trans
      ((exp_bound_div_one_sub_of_interval (by norm_num) (by norm_num)).trans (by norm_num))

theorem tangentIntegral (k : ℝ) : (∫ q in (-1:ℝ)..1, tangent k q) = 2 := by
  let F := fun x : ℝ => x+x^2/2+k*(x/2-x^2/4-x^3/2-x^4/8)
  have hd (x : ℝ) : HasDerivAt F (tangent k x) x := by
    have d := hasDerivAt_id' x
    unfold F tangent
    convert (d.add ((d.pow 2).div_const 2)).add (((((d.div_const 2).sub
      ((d.pow 2).div_const 4)).sub ((d.pow 3).div_const 2)).sub
        ((d.pow 4).div_const 8)).const_mul k) using 1
    ring
  have ct : Continuous (tangent k) := by unfold tangent; fun_prop
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun q _ => hd q) (ct.intervalIntegrable _ _)]
  unfold F
  ring

theorem round : scale 0 = 1 := by
  have h : f 0 = tangent 0 := by ext x; simp [f,tangent,D]
  unfold scale
  rw [h, tangentIntegral]
  norm_num

theorem scaleBounds (k : ℝ) (hk : 0 ≤ k) (ku : k ≤ 1/10) :
    1 ≤ scale k ∧ scale k ≤ 5/4 := by
  have hi := (continuousF k hk ku).intervalIntegrable (-1:ℝ) 1 (μ := MeasureTheory.volume)
  have ct : Continuous (tangent k) := by unfold tangent; fun_prop
  have cc : Continuous (fun q : ℝ => 5/4*(1+q)) := by fun_prop
  have hl := intervalIntegral.integral_mono_on (by norm_num : (-1:ℝ) ≤ 1)
    (ct.intervalIntegrable _ _) hi (fun q hq => (sandwich k q hk ku hq).1)
  have hu := intervalIntegral.integral_mono_on (by norm_num : (-1:ℝ) ≤ 1)
    hi (cc.intervalIntegrable _ _) (fun q hq => (sandwich k q hk ku hq).2)
  have h : (fun q : ℝ => 1+q) = tangent 0 := by ext x; simp [tangent]
  rw [tangentIntegral] at hl
  rw [intervalIntegral.integral_const_mul, h, tangentIntegral] at hu
  unfold scale
  constructor <;> linarith

/- Launch at u=1/10. Compare the invariant rest mass to the round affine
ceiling for the same rapidity. The final angular cut is deformed. -/
theorem finiteCut :
    exp (-(3:ℝ)/5) < 3/5*scale (1/15) ∧ 3/5*scale (1/15) ≤ 3/4 := by
  obtain ⟨hl,hu⟩ := scaleBounds (1/15) (by norm_num) (by norm_num)
  have h := add_one_le_exp (3/10)
  have e : 5/3 < exp (3/5) := by
    rw [show (3:ℝ)/5 = 3/10 + 3/10 by norm_num, exp_add]
    nlinarith
  rw [neg_div, exp_neg, inv_lt_iff_one_lt_mul₀ (exp_pos _)]
  constructor
  · nlinarith
  · linarith

theorem pulse (m : ℝ) (hm : 0 < m) (hu : m < 1) :
    let a := log m/4
    plus m 0 a * minus m 0 a = m^2 ∧
      exp (4*a) = m ∧ m < exp (3*a) := by
  dsimp
  have eq : exp (4*(log m/4)) = m := by rw [show 4*(log m/4)=log m by ring, exp_log hm]
  rw [norm, round, mul_one]
  refine ⟨rfl,eq,?_⟩
  conv_lhs => rw [← eq]
  exact (show exp (4*(log m/4)) < exp (3*(log m/4)) from
    exp_lt_exp.mpr (by linarith [log_neg hm hu]))

/- The two weights reconstruct z=1/V and y by sum and difference.
Their product is G, with no division by the vanishing pole factor. -/
theorem weights (k a q : ℝ) (hd : 0 < D k q) :
    (exp a * f k q)*(exp (-a)*f k (-q)) = (1-q^2)/D k q := by
  have hh : D k (-q) = D k q := by simp [D]
  unfold f
  rw [hh]
  calc
    _ = (1+q)*(1+ -q) *
        exp (a + (-k*q-log (D k q)/2) + -a + (-k * -q-log (D k q)/2)) := by
          simp only [exp_add]
          ring
    _ = _ := by
      rw [show a + (-k*q-log (D k q)/2) + -a + (-k * -q-log (D k q)/2)
        = -log (D k q) by ring, exp_neg, exp_log hd]
      ring

theorem coordinates (p n : ℝ) (hn : p+n ≠ 0) :
    let z := (p+n)/2
    let y := (p-n)/(p+n)
    z^2*(1-y^2) = p*n ∧ (1+y)*z = p ∧ (1-y)*z = n := by
  dsimp
  constructor
  · field_simp; ring
  · constructor <;> field_simp <;> ring

def weight (s a k q : ℝ) := (1+s*q)*exp (s*(a-k*q)-log (D k q)/2)

theorem signs (a k q : ℝ) :
    weight 1 a k q = exp a*f k q ∧ weight (-1) a k q = exp (-a)*f k (-q) := by
  have hd : D k (-q) = D k q := by simp [D]
  unfold weight f
  rw [hd, show 1*(a-k*q)-log (D k q)/2 = a+(-k*q-log (D k q)/2) by ring,
    show -1*(a-k*q)-log (D k q)/2 = -a+(-k * -q-log (D k q)/2) by ring,
    exp_add, exp_add]
  constructor <;> ring

theorem spatial (s a k q : ℝ) (hs : s^2 = 1) (hd : D k q ≠ 0) :
    (1-q^2)/D k q * deriv (weight s a k) q =
      weight s a k q * (-q/(D k q)^2+s) := by
  have i := hasDerivAt_id' q
  have dd : HasDerivAt (D k) (2*k*q) q := by
    unfold D
    convert ((((i.pow 2).const_sub 1).const_mul k).const_sub 1) using 1
    ring
  have dw := (((i.const_mul s).const_add 1).mul
    (((((i.const_mul k).const_sub a).const_mul s).sub ((dd.log hd).div_const 2)).exp))
  unfold weight
  rw [show deriv (fun x => (1+s*x)*exp (s*(a-k*x)-log (D k x)/2)) q = _ from dw.deriv]
  simp only [Pi.sub_apply]
  field_simp
  unfold D
  ring_nf
  simp only [hs]
  ring

theorem temporal (s q u B v : ℝ) (a k : ℝ → ℝ)
    (da : HasDerivAt a B u) (dk : HasDerivAt k v u) (hd : D (k u) q ≠ 0) :
    HasDerivAt (fun t => weight s (a t) (k t) q)
      (weight s (a u) (k u) q * (s*(B-v*q)+(1-q^2)/D (k u) q*v/2)) u := by
  have dd : HasDerivAt (fun t => D (k t) q) (-(v*(1-q^2))) u :=
    (dk.mul_const (1-q^2)).const_sub 1
  unfold weight
  convert ((((da.sub (dk.mul_const q)).const_mul s).sub
    ((dd.log hd).div_const 2)).exp.const_mul (1+s*q)) using 1
  simp only [Pi.sub_apply]
  ring

#print axioms weights
#print axioms coordinates
#print axioms signs
#print axioms spatial
#print axioms temporal

#print axioms components
#print axioms norm
#print axioms denominator
#print axioms continuousF
#print axioms sandwich
#print axioms tangentIntegral
#print axioms round
#print axioms scaleBounds
#print axioms finiteCut
#print axioms pulse
end
end StarWarp.Bondi
