import Switch
import Bondi
namespace StarWarp.Gain
noncomputable section

def curv (k q t d : ℝ) :=
  6*k*q^2*d - 12*k^2*q^4 - 3*k*t*d^2 + 36*k^2*t*q^2*d - 48*k^3*t*q^4

def motion (k q t d m l r : ℝ) :=
  l*(d^2+q) + 3*m*k*q + 3*r*(1+q)*q - 3*r*t*d/2

theorem curveFloor (k q t d : ℝ) (hk : 0 ≤ k) (ku : k ≤ 1/100)
    (ht : t = 1-q^2) (ht0 : 0 ≤ t) (hd : d=1-k*t) :
    5*k-10*k*t ≤ curv k q t d := by
  have ht1 : t ≤ 1 := by nlinarith
  have hn : 0 ≤ d := by nlinarith
  have hu : d ≤ 1 := by nlinarith
  have h4 : q^4 ≤ 1 := by nlinarith [sq_nonneg t, show q^2 ≤ 1 by linarith]
  have hsq : d^2 ≤ 1 := by nlinarith
  have hq : 1-t-k ≤ q^2*d := by
    have low : 1-k ≤ d := by nlinarith
    nlinarith [mul_le_mul_of_nonneg_left low (sq_nonneg q)]
  have he : 48*k^2*q^4 ≤ 1 :=
    le_trans (mul_le_of_le_one_right (by positivity) h4) (by nlinarith)
  have he' : 48*k^3*t*q^4 ≤ k*t := by
    linarith only [mul_le_of_le_one_right (mul_nonneg hk ht0) he]
  unfold curv
  linarith only [mul_le_mul_of_nonneg_left hq hk,
    mul_le_of_le_one_right (sq_nonneg k) h4, he',
    mul_le_of_le_one_right (mul_nonneg hk ht0) hsq,
    mul_le_mul_of_nonneg_left ku hk, hk, show 0 ≤ k^2*t*q^2*d by positivity]

theorem motionFloor (k q t d m l r : ℝ) (hk : 0 ≤ k) (ku : k ≤ 1/100)
    (ht : t = 1-q^2) (ht0 : 0 ≤ t) (hd : d=1-k*t) (hm : 0 ≤ m) (mu : m ≤ 1)
    (hl : 0 ≤ l) (hr : |r| ≤ l/256) :
    9/10*l*(1+q)-3*k ≤ motion k q t d m l r := by
  have hq : |q| ≤ 1 := by rw [abs_le];constructor <;> nlinarith
  have h1 : 0 ≤ 1+q := by nlinarith
  have h2 : t ≤ 2*(1+q) := by nlinarith [sq_nonneg (1+q)]
  have h3 : 0 ≤ d := by nlinarith [sq_nonneg q]
  have h4 : d ≤ 1 := by nlinarith
  have h5 : 24/25*(1+q) ≤ d^2+q := by
    nlinarith [mul_le_mul_of_nonneg_left h2 hk, mul_le_mul_of_nonneg_right ku h1,
      sq_nonneg (d-1)]
  have a : -k ≤ m*k*q := by
    have z := mul_le_of_le_one_right (mul_nonneg hm hk) hq
    rw [← abs_of_nonneg (mul_nonneg hm hk), ← abs_mul, abs_le] at z
    rw [abs_of_nonneg (mul_nonneg hm hk)] at z
    nlinarith [z.1]
  have b : -(l/256)*(1+q) ≤ r*(1+q)*q := by
    have z := mul_le_of_le_one_right (abs_nonneg (r*(1+q))) hq
    rw [← abs_mul,abs_le,abs_mul,abs_of_nonneg h1] at z
    linarith only [z.1,mul_le_mul_of_nonneg_right hr h1]
  have e : r*t*d ≤ l/256*(2*(1+q)) := by
    rw [mul_assoc]
    exact mul_le_mul ((le_abs_self r).trans hr)
      ((mul_le_of_le_one_right ht0 h4).trans h2) (by positivity) (by positivity)
  unfold motion
  linarith only [mul_le_mul_of_nonneg_left h5 hl,a,b,e,mul_nonneg hl h1]

theorem floor (k q t d m l r : ℝ) (hk : 0 ≤ k) (ku : k ≤ 1/100)
    (ht : t = 1-q^2) (ht0 : 0 ≤ t) (hd : d=1-k*t) (hm : 0 ≤ m) (mu : m ≤ 1)
    (hl : 0 ≤ l) (hr : |r| ≤ l/256) (small : k ≤ l/4096) :
    2*k + l*(1+q)/2 ≤ curv k q t d + motion k q t d m l r*d^4 := by
  have h1 : 0 ≤ 1+q := by nlinarith
  have h2 : t ≤ 2*(1+q) := by nlinarith [sq_nonneg (1+q)]
  have lo : 99/100 ≤ d := by nlinarith [sq_nonneg q]
  have hi : d ≤ 1 := by nlinarith
  have h4 := pow_le_one₀ (show 0 ≤ d by linarith) hi (n := 4)
  have b4 : 9/10 ≤ d^4 :=
    le_trans (by norm_num) (pow_le_pow_left₀ (by norm_num) lo 4)
  have v := motionFloor k q t d m l r hk ku ht ht0 hd hm mu hl hr
  linarith only [curveFloor k q t d hk ku ht ht0 hd,
    mul_le_mul_of_nonneg_right v (show 0 ≤ d^4 by positivity),
    mul_le_of_le_one_right hk h4, mul_le_mul_of_nonneg_left b4 (mul_nonneg hl h1),
    mul_le_mul_of_nonneg_left h2 hk, mul_le_mul_of_nonneg_right small h1,
    mul_nonneg hl h1]

#print axioms curveFloor
#print axioms motionFloor
#print axioms floor
open StarWarp.Launch StarWarp.Switch

def boost (u : ℝ) := -loss u / (3*reserve u) - rate u - deform u
def tiltG (u q : ℝ) := boost u - rate u*q
def lightG (u q : ℝ) :=
  -(h (deform u) q * third (deform u) q + shape (deform u) q * fourth (deform u) q)/8 +
    3*reserve u*(-rate u * shape (deform u) q + tiltG u q * h (deform u) q)/2 + loss u

theorem compatible (u q : ℝ) : HasDerivAt (tiltG u) (-rate u) q := by
  convert ((hasDerivAt_id' q).const_mul (rate u)).const_sub (boost u) using 1
  ring

theorem expansion (u q : ℝ) (hd : den (deform u) q ≠ 0) (hm : reserve u ≠ 0) :
    let k := deform u
    let d := den k q
    lightG u q * d^6 =
      curv k q (w q) d + motion k q (w q) d (reserve u) (loss u) (reserve u*rate u) * d^4 := by
  dsimp only
  unfold lightG h third shape fourth tiltG boost curv motion
  field_simp
  ring

theorem positive (u q : ℝ) (hu : 0 ≤ u) (hf : u ≤ 1) (hq : q^2 ≤ 1) :
    2*deform u + loss u*(1+q)/2 ≤ lightG u q := by
  obtain ⟨_,_,l,_,a,e,b⟩ := window u hu hf
  obtain ⟨ml,mu⟩ := bounds u hu hf
  have pm : 0 < reserve u := by linarith
  have r : |rate u| ≤ loss u / 256 := by
    unfold rate
    rw [abs_div, abs_mul, abs_of_nonneg l, abs_of_pos (by norm_num : (0:ℝ) < 256)]
    have t : |1-2*u| ≤ 1 := by rw [abs_le]; constructor <;> linarith
    linarith only [mul_le_mul_of_nonneg_left t l]
  have mr : |reserve u * rate u| ≤ loss u / 256 := by
    rw [abs_mul, abs_of_pos pm]
    linarith only [r, mul_le_mul_of_nonneg_right mu (abs_nonneg (rate u))]
  have t : 0 ≤ w q := sub_nonneg.mpr hq
  have d : 0 < den (deform u) q := by linarith [(angularBounds _ q a b hq).1]
  have one : den (deform u) q ≤ 1 := by unfold den; nlinarith
  have g := floor (deform u) q (w q) (den (deform u) q) (reserve u) (loss u)
    (reserve u*rate u) a b rfl t rfl pm.le mu l mr e
  have eq := expansion u q d.ne' pm.ne'
  dsimp only at eq
  rw [← eq] at g
  have y : 0 ≤ 1+q := by nlinarith
  apply le_of_mul_le_mul_right _ (show 0 < den (deform u) q ^ 6 by positivity)
  exact (mul_le_of_le_one_right (by positivity) (pow_le_one₀ d.le one)).trans g

theorem inactive (u q : ℝ) (hu : u ≤ 0 ∨ 1 ≤ u) :
    extend boost u = 0 ∧ extend (fun t => lightG t q) u = 0 := by
  have zero (t : ℝ) (ht : t = 0 ∨ t = 1) : boost t = 0 ∧ lightG t q = 0 := by
    rcases ht with e|e <;> subst t <;>
      norm_num [lightG,tiltG,boost,rate,loss,deform,ramp,reserve,fraction,third,fourth]
  by_cases a : u < 0
  · simpa only [extend,if_pos a] using zero 0 (Or.inl rfl)
  by_cases b : 1 < u
  · simpa only [extend,if_neg a,if_pos b] using zero 1 (Or.inr rfl)
  rw [inside _ _ (by linarith) (by linarith),inside _ _ (by linarith) (by linarith)]
  exact zero u (by rcases hu with x|x <;> [left;right] <;> linarith)

theorem allTimes (u q : ℝ) (hq : q^2 ≤ 1) :
    0 ≤ extend (fun t => lightG t q) u := by
  by_cases hu : u ≤ 0 ∨ 1 ≤ u
  · exact (inactive u q hu).2.ge
  push_neg at hu
  rw [inside _ _ hu.1.le hu.2.le]
  have h := window u hu.1.le hu.2.le
  have a := h.2.2.1
  have b := h.2.2.2.2.1
  have y : 0 ≤ 1+q := by nlinarith
  exact le_trans (by positivity) (positive u q hu.1.le hu.2.le hq)

#print axioms compatible
#print axioms expansion
#print axioms positive
#print axioms inactive
#print axioms allTimes

/- Primitive of k = u^4 (1-u)^4 / 16 on the active interval. -/
def area (u : ℝ) := u^5/80 - u^6/24 + 3*u^7/56 - u^8/32 + u^9/144

theorem areaJet (u : ℝ) : HasDerivAt area (deform u) u := by
  have x := hasDerivAt_id' u
  have p := ((x.pow 5).div_const 80).sub ((x.pow 6).div_const 24)
  have t := (p.add (((x.pow 7).const_mul 3).div_const 56)).sub ((x.pow 8).div_const 32)
  convert t.add ((x.pow 9).div_const 144) using 1
  unfold deform ramp
  ring

theorem boostIntegral :
    (∫ u in (0:ℝ)..1, boost u) = Real.log (19/35) / 3 - 1/10080 := by
  have pos (u : ℝ) (hu : u ∈ Set.uIcc (0:ℝ) 1) : 0 < reserve u := by
    rw [Set.uIcc_of_le (by norm_num : (0:ℝ) ≤ 1)] at hu
    linarith [(StarWarp.Switch.bounds u hu.1 hu.2).1]
  have cont : ContinuousOn boost (Set.uIcc (0:ℝ) 1) := by
    have cl : Continuous loss := by unfold loss ramp; fun_prop
    have cd : Continuous (fun t => 3 * reserve t) := by unfold reserve fraction; fun_prop
    have cr : Continuous rate := by unfold rate loss ramp; fun_prop
    have ck : Continuous deform := by unfold deform ramp; fun_prop
    exact ((cl.neg.continuousOn.div cd.continuousOn
      (fun u hu => mul_ne_zero (by norm_num) (pos u hu).ne')).sub cr.continuousOn).sub
        ck.continuousOn
  have dh (u : ℝ) (hu : u ∈ Set.uIcc (0:ℝ) 1) :
      HasDerivAt (fun t => Real.log (reserve t) / 3 - deform t - area t) (boost u) u := by
    have logJet : HasDerivAt (fun t => Real.log (reserve t) / 3)
        (-loss u / (3*reserve u)) u := by
      convert (((StarWarp.Switch.jets u).2.2.log (pos u hu).ne').div_const 3) using 1
      field_simp [pos u hu]
    exact (logJet.sub (StarWarp.Switch.jets u).2.1).sub (areaJet u)
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt dh cont.intervalIntegrable]
  norm_num [reserve,fraction,deform,ramp,area]

theorem boostComparison (a : ℝ) (ha : a = ∫ u in (0:ℝ)..1, boost u) :
    a < 0 ∧ Real.exp (3*a) < 19/35 ∧
    (19/35) / Real.exp (3*a) = Real.exp (1/3360) := by
  rw [boostIntegral] at ha
  have small : Real.log (19/35) < 0 := Real.log_neg (by norm_num) (by norm_num)
  have back : Real.exp (Real.log (19/35)) = 19/35 := Real.exp_log (by norm_num)
  refine ⟨by linarith,?_,?_⟩
  · exact (Real.exp_lt_exp.mpr (show 3*a < Real.log (19/35) by linarith)).trans_eq back
  · have eq : (1:ℝ)/3360 = Real.log (19/35) - 3*a := by linarith
    rw [eq, Real.exp_sub, back]

#print axioms areaJet
#print axioms boostIntegral
#print axioms boostComparison
/- Both endpoints have zero deformation. Combine the exact boost integral
with both light-cone components of the inertial momentum. -/
theorem finalFrame :
    let a := ∫ u in (0:ℝ)..1, boost u
    let m := reserve 1
    let k := deform 1
    let p := StarWarp.Bondi.plus m k a
    let n := StarWarp.Bondi.minus m k a
    a < 0 ∧ p = m*Real.exp a ∧ n = m*Real.exp (-a) ∧ p*n = m^2 ∧
      Real.exp (3*a) < m ∧ m/Real.exp (3*a) = Real.exp (1/3360) := by
  let a := ∫ u in (0:ℝ)..1, boost u
  have hc := boostComparison a rfl
  have hm : reserve 1 = 19/35 := by norm_num [reserve,fraction]
  have hk : deform 1 = 0 := by norm_num [deform,ramp]
  dsimp only
  rw [hm,hk]
  obtain ⟨l,r⟩ := StarWarp.Bondi.components (19/35) 0 a
  have n := StarWarp.Bondi.norm (19/35) 0 a
  rw [StarWarp.Bondi.round,mul_one] at l r n
  exact ⟨hc.1,l,r,n,hc.2⟩

#print axioms finalFrame
end
end StarWarp.Gain
