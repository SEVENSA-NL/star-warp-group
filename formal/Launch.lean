import Mathlib.Tactic
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

namespace StarWarp.Launch
noncomputable section

/- Unit initial mass. Parameter k=2u/3. No assumption of a static past. -/
def w (q : ℝ) := 1-q^2
def den (k q : ℝ) := 1-k*w q
def shape (k q : ℝ) := w q / den k q
def tilt (q : ℝ) := -2-2*q/3
def mass (u : ℝ) := 1-4*u
def h (k q : ℝ) := -2*q/(den k q)^2
def j (k q : ℝ) := -2/(den k q)^2 + 8*k*q^2/(den k q)^3
def third (k q : ℝ) := 24*k*q/(den k q)^3 - 48*k^2*q^3/(den k q)^4
def fourth (k q : ℝ) := 24*k/(den k q)^3 - 288*k^2*q^2/(den k q)^4 +
  384*k^3*q^4/(den k q)^5

def light (k q : ℝ) :=
  -(h k q * third k q + shape k q * fourth k q)/8 +
    3*(1-6*k)*((-2/3)*shape k q + tilt q*h k q)/2 + 4

theorem temporal (u q : ℝ) (hd : den (2*u/3) q ≠ 0) :
    HasDerivAt mass (-4) u ∧ HasDerivAt tilt (-2/3) q ∧
    HasDerivAt (fun t => shape (2*t/3) q) (-shape (2*u/3) q ^ 2 * (-2/3)) u ∧
    mass u = 1 - 6*(2*u/3) := by
  refine ⟨?_,?_,?_,by unfold mass; ring⟩
  · convert ((hasDerivAt_id' u).const_mul 4).const_sub 1 using 1
    ring
  · convert (((hasDerivAt_id' q).const_mul 2).div_const 3).const_sub (-2) using 1
    ring
  · have a := ((((hasDerivAt_id' u).const_mul 2).div_const 3).mul_const (w q)).const_sub 1
    convert (hasDerivAt_const u (w q)).div a hd using 1
    unfold shape den
    unfold den at hd
    field_simp
    ring

theorem angular (k q : ℝ) (hd : den k q ≠ 0) :
    HasDerivAt (shape k) (h k q) q ∧ HasDerivAt (h k) (j k q) q ∧
    HasDerivAt (j k) (third k q) q ∧ HasDerivAt (third k) (fourth k q) q := by
  have x := hasDerivAt_id' q
  have wx : HasDerivAt w (-2*q) q := by
    convert (x.pow 2).const_sub 1 using 1
    ring
  have dx : HasDerivAt (den k) (2*k*q) q := by
    convert (wx.const_mul k).const_sub 1 using 1
    ring
  have dn (n : ℕ) : (den k ^ n) q ≠ 0 := pow_ne_zero _ hd
  refine ⟨?_,?_,?_,?_⟩
  · convert wx.div dx hd using 1
    unfold h
    field_simp
    unfold den
    ring
  · convert (x.const_mul (-2)).div (dx.pow 2) (dn 2) using 1
    simp only [j, Pi.pow_apply]
    field_simp
    ring
  · convert (((hasDerivAt_const q (-2 : ℝ)).div (dx.pow 2) (dn 2)).add
      (((x.pow 2).const_mul (8*k)).div (dx.pow 3) (dn 3))) using 1
    simp only [third, Pi.pow_apply]
    field_simp
    ring
  · convert (((x.const_mul (24*k)).div (dx.pow 3) (dn 3)).sub
      (((x.pow 3).const_mul (48*k^2)).div (dx.pow 4) (dn 4))) using 1
    simp only [fourth, Pi.pow_apply]
    field_simp
    ring

theorem start (q : ℝ) : light 0 q = 3*(1+q)^2 := by
  simp [light, h, shape, third, fourth, den, w, tilt]
  ring

theorem poles (k : ℝ) : shape k (-1) = 0 ∧ shape k 1 = 0 ∧
    h k (-1) = 2 ∧ h k 1 = -2 := by
  norm_num [shape, den, w, h]

theorem bend (k q : ℝ) (hk : 0 ≤ k) (ku : k ≤ 1/10) (hq : q^2 ≤ 1) :
    -(h k q * third k q + shape k q * fourth k q)/8 ≥ -6*k := by
  have hw : 0 ≤ w q := sub_nonneg.mpr hq
  have hh : w q ≤ 1 := by unfold w; nlinarith
  have lo : 9/10 ≤ den k q := by unfold den; nlinarith
  have hd : 0 < den k q := by linarith
  have b : k*q^2 ≤ 1/10 := by nlinarith
  have pn : 1/2 ≤ den k q ^ 4 :=
    le_trans (by norm_num : (1:ℝ)/2 ≤ (9/10)^4)
      (pow_le_pow_left₀ (by norm_num) lo 4)
  have one : h k q * third k q ≤ 0 := by
    rw [show h k q * third k q =
      -48*k*q^2*(den k q - 2*k*q^2)/(den k q)^6 by
        unfold h third
        field_simp
        ring]
    have non : 0 ≤ den k q - 2*k*q^2 := by linarith
    apply div_nonpos_of_nonpos_of_nonneg _ (by positivity)
    exact mul_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonpos_of_nonneg
      (by linarith) (sq_nonneg _)) non
  have two : fourth k q ≤ 24*k/(den k q)^3 := by
    rw [show fourth k q = 24*k/(den k q)^3 -
      96*k^2*q^2*(3*den k q-4*k*q^2)/(den k q)^5 by
        unfold fourth
        field_simp
        ring]
    have non : 0 ≤ 3*den k q-4*k*q^2 := by linarith
    exact sub_le_self _ (by positivity)
  have three : shape k q * fourth k q ≤ 48*k := by
    apply (mul_le_mul_of_nonneg_left two (show 0 ≤ shape k q by unfold shape; positivity)).trans
    unfold shape
    rw [div_mul_div_comm, ← pow_succ']
    rw [div_le_iff₀ (by positivity)]
    norm_num
    linarith only [mul_le_mul_of_nonneg_left pn hk, mul_le_mul_of_nonneg_right hh hk]
  linarith

theorem positive (k q : ℝ) (hk : 0 ≤ k) (ku : k ≤ 1/10) (hq : q^2 ≤ 1) :
    10*k ≤ light k q := by
  have hw : 0 ≤ w q := sub_nonneg.mpr hq
  have hh : w q ≤ 1 := by unfold w; nlinarith
  have lo : 9/10 ≤ den k q := by unfold den; nlinarith
  have hi : den k q ≤ 1 := by unfold den; nlinarith
  have hd : 0 < den k q := by linarith
  have hm : 0 < 1-6*k := by linarith
  have sign : 0 ≤ 3*(1+q)^2 + k*(w q)^2 := by positivity
  have eq : 3*(1-6*k)*((-2/3)*shape k q + tilt q*h k q)/2 =
      (1-6*k)*(3*(1+q)^2 + k*(w q)^2 - 4)/(den k q)^2 := by
    unfold shape tilt h
    field_simp
    unfold den w
    ring
  have gap : 1-2*k ≤ den k q ^ 2 := by
    unfold den
    nlinarith [sq_nonneg (k*w q)]
  have low : 16*k-4 ≤ (1-6*k)*(3*(1+q)^2 + k*(w q)^2 - 4)/(den k q)^2 := by
    rw [le_div_iff₀ (by positivity)]
    nlinarith [mul_le_mul_of_nonneg_left gap (show 0 ≤ 4-16*k by linarith),
      mul_nonneg hm.le sign, sq_nonneg k]
  unfold light
  rw [eq]
  linarith [bend k q hk ku hq]

theorem interval (u q : ℝ) (hu : 0 ≤ u) (hf : u ≤ 3/20) (hq : q^2 ≤ 1) :
    2/5 ≤ mass u ∧ 9/10 ≤ den (2*u/3) q ∧
    0 ≤ shape (2*u/3) q ∧ 20*u/3 ≤ light (2*u/3) q := by
  have hw : w q ≤ 1 := by unfold w; nlinarith
  have hd : 9/10 ≤ den (2*u/3) q := by unfold den; nlinarith
  refine ⟨by unfold mass; linarith, hd, ?_, ?_⟩
  · exact div_nonneg (sub_nonneg.mpr hq) (by linarith)
  · linarith [positive (2*u/3) q (by linarith) (by linarith) hq]

theorem backward (k : ℝ) (hk : k < 0) : light k (-1) < 0 := by
  have e : light k (-1) = 30*k - 12*k^2 := by
    norm_num [light,h,third,shape,fourth,tilt,den,w]
    ring
  rw [e]
  nlinarith

def primitive (k q : ℝ) :=
  -(shape k q * third k q)/8 + 3*(1-6*k)*(tilt q*shape k q)/2 + 4*q

theorem primitiveJet (k q : ℝ) (hd : den k q ≠ 0) :
    HasDerivAt (primitive k) (light k q) q := by
  obtain ⟨ds,_,_,dt⟩ := angular k q hd
  have db : HasDerivAt tilt (-2/3) q := by
    convert (((hasDerivAt_id' q).const_mul 2).div_const 3).const_sub (-2) using 1
    ring
  convert ((((ds.mul dt).neg.div_const 8).add
    (((db.mul ds).const_mul (3*(1-6*k))).div_const 2)).add
    ((hasDerivAt_id' q).const_mul 4)) using 1
  unfold light
  ring

theorem total (k : ℝ) (hk : 0 ≤ k) (ku : k ≤ 1/10) :
    (∫ q in (-1:ℝ)..1, light k q) = 8 := by
  have pos (q : ℝ) : 0 < den k q := by unfold den w; nlinarith [mul_nonneg hk (sq_nonneg q)]
  have ct : Continuous (light k) := by
    unfold light h third fourth shape tilt
    have cd : Continuous (den k) := by unfold den w; fun_prop
    have cw : Continuous w := by unfold w; fun_prop
    fun_prop (disch := intros; first | exact pow_ne_zero _ (pos _).ne' | exact (pos _).ne' | norm_num)
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun q _ => primitiveJet k q (pos q).ne') (ct.intervalIntegrable _ _)]
  norm_num [primitive, (poles k).1, (poles k).2.1]

#print axioms primitiveJet
#print axioms total
#print axioms interval
#print axioms backward
#print axioms temporal
#print axioms angular
#print axioms start
#print axioms poles
#print axioms bend
#print axioms positive
end
end StarWarp.Launch
