import Launch

namespace StarWarp.Switch
noncomputable section

open StarWarp.Launch

/- Polynomial branch for the active interval. The extension is constant on each side. -/
def ramp (u : ℝ) := 4*u*(1-u)
def loss (u : ℝ) := ramp u ^ 3
def deform (u : ℝ) := ramp u ^ 4 / 4096
def rate (u : ℝ) := loss u * (1-2*u)/256
def fraction (u : ℝ) := u^4*(35-84*u+70*u^2-20*u^3)
def reserve (u : ℝ) := 1 - 16 * fraction u / 35
def drift (u : ℝ) := -loss u / (4*reserve u)
def shift (u q : ℝ) := drift u - rate u * q
def density (u q : ℝ) :=
  -(h (deform u) q * third (deform u) q + shape (deform u) q * fourth (deform u) q)/8 +
    3*reserve u*(-rate u * shape (deform u) q + shift u q * h (deform u) q)/2 + loss u

theorem window (u : ℝ) (hu : 0 ≤ u) (hf : u ≤ 1) :
    0 ≤ ramp u ∧ ramp u ≤ 1 ∧ 0 ≤ loss u ∧ loss u ≤ 1 ∧
    0 ≤ deform u ∧ deform u ≤ loss u / 4096 ∧ deform u ≤ 1/100 := by
  have a : 0 ≤ ramp u := by unfold ramp; exact mul_nonneg (by positivity) (by linarith)
  have b : ramp u ≤ 1 := by unfold ramp; nlinarith [sq_nonneg (2*u-1)]
  have l : 0 ≤ loss u := by unfold loss; positivity
  have t : loss u ≤ 1 := by unfold loss; exact pow_le_one₀ a b
  have d : 0 ≤ deform u := by unfold deform; positivity
  have e : deform u ≤ loss u / 4096 := by
    unfold deform loss
    nlinarith only [mul_le_mul_of_nonneg_left b (pow_nonneg a 3)]
  exact ⟨a,b,l,t,d,e,by linarith⟩

theorem bounds (u : ℝ) (hu : 0 ≤ u) (hf : u ≤ 1) :
    19/35 ≤ reserve u ∧ reserve u ≤ 1 := by
  have aux (t : ℝ) (a : 0 ≤ t) (b : t ≤ 1) : 0 ≤ fraction t := by
    rw [show fraction t = t^4*(1+4*(1-t)+10*(1-t)^2+20*(1-t)^3) by unfold fraction; ring]
    have z : 0 ≤ 1-t := by linarith
    positivity
  have x := aux u hu hf
  have y := aux (1-u) (by linarith) (by linarith)
  have z : fraction u + fraction (1-u) = 1 := by unfold fraction; ring
  unfold reserve
  constructor <;> linarith

theorem jets (u : ℝ) :
    HasDerivAt ramp (4*(1-2*u)) u ∧
    HasDerivAt deform (rate u) u ∧ HasDerivAt reserve (-loss u) u := by
  have x := hasDerivAt_id' u
  have a : HasDerivAt ramp (4*(1-2*u)) u := by
    convert (x.const_mul 4).mul (x.const_sub 1) using 1
    ring
  refine ⟨a,?_,?_⟩
  · convert (a.pow 4).div_const 4096 using 1
    unfold rate loss
    ring
  · have f := (x.pow 4).mul ((((x.const_mul 84).const_sub 35).add
      ((x.pow 2).const_mul 70)).sub ((x.pow 3).const_mul 20))
    convert ((f.const_mul 16).div_const 35).const_sub 1 using 1
    simp only [Pi.pow_apply, Pi.add_apply, Pi.sub_apply, loss, ramp]
    ring

theorem compatibility (u q : ℝ) (hd : den (deform u) q ≠ 0) :
    HasDerivAt (shift u) (-rate u) q ∧
    HasDerivAt (fun t => shape (deform t) q)
      (-shape (deform u) q ^ 2 * (-rate u)) u := by
  constructor
  · convert ((hasDerivAt_id' q).const_mul (rate u)).const_sub (drift u) using 1
    ring
  · have d := (((jets u).2.1).mul_const (w q)).const_sub 1
    convert (hasDerivAt_const u (w q)).div d hd using 1
    unfold shape den
    unfold den at hd
    field_simp
    ring

theorem angularBounds (k q : ℝ) (hk : 0 ≤ k) (ku : k ≤ 1/100) (hq : q^2 ≤ 1) :
    99/100 ≤ den k q ∧ 0 ≤ shape k q ∧ shape k q ≤ 2 ∧ |h k q| ≤ 21/10 := by
  have hw : 0 ≤ w q := sub_nonneg.mpr hq
  have hh : w q ≤ 1 := by unfold w; nlinarith
  have z : 99/100 ≤ den k q := by unfold den; nlinarith
  have hd : 0 < den k q := by linarith
  refine ⟨z,by unfold shape; positivity,?_,?_⟩
  · unfold shape
    rw [div_le_iff₀ hd]
    linarith
  · unfold h
    rw [abs_div, abs_of_pos (by positivity : 0 < den k q ^ 2), div_le_iff₀ (by positivity)]
    rw [abs_le]
    have t : (99/100) ^ 2 ≤ den k q ^ 2 := pow_le_pow_left₀ (by norm_num) z 2
    have y : -1 ≤ q ∧ q ≤ 1 := by constructor <;> nlinarith
    constructor <;> linarith

theorem motionBound (u q : ℝ) (hu : 0 ≤ u) (hf : u ≤ 1) (hq : q^2 ≤ 1) :
    -(27/32)*loss u ≤
      3*reserve u*(-rate u * shape (deform u) q + shift u q * h (deform u) q)/2 := by
  obtain ⟨_,_,l,_,a,_,b⟩ := window u hu hf
  obtain ⟨m,M⟩ := bounds u hu hf
  have pos : 0 < reserve u := by linarith
  obtain ⟨_,g,G,H⟩ := angularBounds (deform u) q a b hq
  have r : |rate u| ≤ loss u / 256 := by
    unfold rate
    rw [abs_div, abs_mul, abs_of_nonneg l, abs_of_pos (by norm_num : (0:ℝ) < 256)]
    have t : |1-2*u| ≤ 1 := by rw [abs_le]; constructor <;> linarith
    linarith only [mul_le_mul_of_nonneg_left t l]
  have mr : |reserve u * rate u| ≤ loss u / 256 := by
    rw [abs_mul, abs_of_pos pos]
    linarith only [r, mul_le_mul_of_nonneg_right M (abs_nonneg (rate u))]
  have ms : |reserve u * shift u q| ≤ loss u/4 + loss u/256 := by
    have eq : reserve u * shift u q = -loss u / 4 - reserve u * rate u * q := by
      unfold shift drift
      field_simp
    rw [eq]
    apply (abs_sub _ _).trans
    rw [abs_div,abs_neg,abs_of_nonneg l,abs_of_pos (by norm_num : (0:ℝ) < 4),abs_mul]
    have sq : |q| ≤ 1 := by rw [abs_le]; constructor <;> nlinarith
    linarith only [mr,mul_le_mul_of_nonneg_left sq (abs_nonneg (reserve u * rate u))]
  have gs : reserve u * rate u * shape (deform u) q ≤ loss u / 256 * 2 :=
    mul_le_mul ((le_abs_self _).trans mr) G g (by positivity)
  have hs : -(loss u/4 + loss u/256)*(21/10) ≤ reserve u * shift u q * h (deform u) q := by
    have z := mul_le_mul ms H (abs_nonneg _) (by positivity)
    rw [← abs_mul,abs_le] at z
    linarith only [z.1]
  linarith only [gs,hs,l]

theorem radiation (u q : ℝ) (hu : 0 ≤ u) (hf : u ≤ 1) (hq : q^2 ≤ 1) :
    loss u/8 ≤ density u q := by
  obtain ⟨_,_,l,_,a,e,b⟩ := window u hu hf
  have c := bend (deform u) q a (by linarith) hq
  have v := motionBound u q hu hf hq
  unfold density
  linarith only [l,e,c,v]

theorem duration (u : ℝ) (hu : 0 < u) (hf : u < 1) :
    0 < deform u ∧ 0 < loss u ∧ 0 < density u (-1) ∧
    density u 1 - density u (-1) = 3*loss u/2 := by
  have p : 0 < ramp u := by unfold ramp; exact mul_pos (by positivity) (by linarith)
  have l : 0 < loss u := by unfold loss; positivity
  have m : 0 < reserve u := by linarith [(bounds u hu.le hf.le).1]
  refine ⟨by unfold deform; positivity,l,?_,?_⟩
  · linarith [radiation u (-1) hu.le hf.le (by norm_num)]
  · norm_num [density,shift,drift,h,shape,third,fourth,den,w]
    field_simp
    ring

theorem integral :
    (∫ u in (0:ℝ)..1, drift u) = Real.log (19/35) / 4 := by
  have pos (u : ℝ) (hu : u ∈ Set.uIcc (0:ℝ) 1) : 0 < reserve u := by
    rw [Set.uIcc_of_le (by norm_num : (0:ℝ) ≤ 1)] at hu
    linarith [(bounds u hu.1 hu.2).1]
  have cont : ContinuousOn drift (Set.uIcc (0:ℝ) 1) := by
    have cl : Continuous loss := by unfold loss ramp; fun_prop
    have cm : Continuous reserve := by unfold reserve fraction; fun_prop
    have cd : Continuous (fun t => 4 * reserve t) := by fun_prop
    exact cl.neg.continuousOn.div cd.continuousOn
      (fun u hu => mul_ne_zero (by norm_num) (pos u hu).ne')
  have dh (u : ℝ) (hu : u ∈ Set.uIcc (0:ℝ) 1) :
      HasDerivAt (fun t => Real.log (reserve t) / 4) (drift u) u := by
    convert (((jets u).2.2.log (pos u hu).ne').div_const 4) using 1
    unfold drift
    field_simp [pos u hu]
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt dh cont.intervalIntegrable]
  norm_num [reserve,fraction]

/- Join a scalar branch to constants outside the unit interval. -/
def extend (f : ℝ → ℝ) (u : ℝ) := if u < 0 then f 0 else if 1 < u then f 1 else f u

theorem inside (f : ℝ → ℝ) (u : ℝ) (a : 0 ≤ u) (b : u ≤ 1) :
    extend f u = f u := by simp [extend, not_lt.mpr a, not_lt.mpr b]

theorem glue (f d : ℝ → ℝ) (hd : ∀ t, HasDerivAt f (d t) t)
    (a : d 0 = 0) (b : d 1 = 0) (u : ℝ) :
    HasDerivAt (extend f) (extend d u) u := by
  have left (t : ℝ) (ht : t ≤ 0) : extend f t = f 0 := by
    rcases ht.eq_or_lt with e|e
    · simp [e,extend]
    · simp [extend,e]
  have right (t : ℝ) (ht : 1 ≤ t) : extend f t = f 1 := by
    rcases ht.eq_or_lt with e|e
    · norm_num [← e,extend]
    · simp [extend,e,not_lt.mpr (by linarith : 0 ≤ t)]
  rcases lt_trichotomy u 0 with l|rfl|r
  · rw [show extend d u = 0 by simp [extend,l,a]]
    apply (hasDerivAt_const u (f 0)).congr_of_eventuallyEq
    filter_upwards [gt_mem_nhds l] with t ht using left t (le_of_lt ht)
  · rw [inside d 0 (by norm_num) (by norm_num), a, ← hasDerivWithinAt_univ,
      ← Set.Iic_union_Ici (a := (0:ℝ))]
    have p : HasDerivWithinAt (extend f) 0 (Set.Iic 0) 0 :=
      (hasDerivAt_const (0:ℝ) (f 0)).hasDerivWithinAt.congr left (left 0 le_rfl)
    apply p.union
    have e : HasDerivAt f 0 0 := by simpa only [a] using hd 0
    refine (e.hasDerivWithinAt (s := Set.Ici 0)).congr_of_eventuallyEq ?_ (left 0 le_rfl)
    filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds
      (gt_mem_nhds (by norm_num : (0:ℝ) < 1))] with t ht h1 using inside f t ht (le_of_lt h1)
  · rcases lt_trichotomy u 1 with l|rfl|s
    · rw [inside d u r.le l.le]
      apply (hd u).congr_of_eventuallyEq
      filter_upwards [lt_mem_nhds r, gt_mem_nhds l] with t h0 h1
        using inside f t (le_of_lt h0) (le_of_lt h1)
    · rw [inside d 1 (by norm_num) (by norm_num), b, ← hasDerivWithinAt_univ,
        ← Set.Iic_union_Ici (a := (1:ℝ))]
      have p : HasDerivWithinAt (extend f) 0 (Set.Ici 1) 1 :=
        (hasDerivAt_const (1:ℝ) (f 1)).hasDerivWithinAt.congr right (right 1 le_rfl)
      have e : HasDerivAt f 0 1 := by simpa only [b] using hd 1
      refine HasDerivWithinAt.union ?_ p
      refine (e.hasDerivWithinAt (s := Set.Iic 1)).congr_of_eventuallyEq ?_ (right 1 le_rfl)
      filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds
        (lt_mem_nhds (by norm_num : (0:ℝ) < 1))] with t ht h0 using inside f t (le_of_lt h0) ht
    · rw [show extend d u = 0 by simp [extend,s,b,not_lt.mpr r.le]]
      apply (hasDerivAt_const u (f 1)).congr_of_eventuallyEq
      filter_upwards [lt_mem_nhds s] with t ht using right t (le_of_lt ht)

def slope (u : ℝ) := 12 * ramp u ^ 2 * (1-2*u)
def accel (u : ℝ) := (slope u * (1-2*u) - 2*loss u) / 256
def curve (u : ℝ) := 96*ramp u*(1-2*u)^2 - 24*ramp u^2
def jerk (u : ℝ) := (curve u * (1-2*u) - 4*slope u) / 256

theorem higher (u : ℝ) :
    HasDerivAt loss (slope u) u ∧ HasDerivAt rate (accel u) u ∧
    HasDerivAt slope (curve u) u ∧ HasDerivAt accel (jerk u) u := by
  have x := ((hasDerivAt_id' u).const_mul 2).const_sub 1
  have l : HasDerivAt loss (slope u) u := by
    convert (jets u).1.pow 3 using 1
    unfold slope
    ring
  have s : HasDerivAt slope (curve u) u := by
    convert (((jets u).1.pow 2).const_mul 12).mul x using 1
    simp only [curve, Pi.pow_apply]
    ring
  refine ⟨l,?_,s,?_⟩
  · convert (l.mul x).div_const 256 using 1
    unfold accel
    ring
  · convert ((s.mul x).sub (l.const_mul 2)).div_const 256 using 1
    unfold jerk
    ring

theorem joins (u : ℝ) :
    HasDerivAt (extend reserve) (extend (fun t => -loss t) u) u ∧
    HasDerivAt (extend deform) (extend rate u) u ∧
    HasDerivAt (extend loss) (extend slope u) u ∧
    HasDerivAt (extend rate) (extend accel u) u ∧
    HasDerivAt (extend slope) (extend curve u) u ∧
    HasDerivAt (extend accel) (extend jerk u) u := by
  refine ⟨glue _ _ (fun t => (jets t).2.2) ?_ ?_ u,
    glue _ _ (fun t => (jets t).2.1) ?_ ?_ u,
    glue _ _ (fun t => (higher t).1) ?_ ?_ u,
    glue _ _ (fun t => (higher t).2.1) ?_ ?_ u,
    glue _ _ (fun t => (higher t).2.2.1) ?_ ?_ u,
    glue _ _ (fun t => (higher t).2.2.2) ?_ ?_ u⟩ <;>
      norm_num [loss,ramp,rate,slope,accel,curve,jerk]

theorem outside (u q : ℝ) (hu : u ≤ 0 ∨ 1 ≤ u) :
    extend deform u = 0 ∧ extend rate u = 0 ∧ extend loss u = 0 ∧
    extend (fun t => shift t q) u = 0 ∧ extend (fun t => density t q) u = 0 ∧
    extend reserve u = if u ≤ 0 then 1 else 19/35 := by
  rcases hu with x|x
  · rcases x.eq_or_lt with rfl|e
    · norm_num [extend,density,shift,drift,rate,loss,deform,ramp,reserve,fraction,third,fourth]
    · norm_num [extend,e,e.le,density,shift,drift,rate,loss,deform,ramp,reserve,fraction,third,fourth]
  · have j : ¬u ≤ 0 := by linarith
    have i : ¬u < 0 := by linarith
    rcases x.eq_or_lt with e|e
    · subst u
      norm_num [extend,density,shift,drift,rate,loss,deform,ramp,reserve,fraction,third,fourth]
    · norm_num [extend,i,j,e,density,shift,drift,rate,loss,deform,ramp,reserve,fraction,third,fourth]

theorem globalBounds (u q : ℝ) (hq : q^2 ≤ 1) :
    19/35 ≤ extend reserve u ∧ 99/100 ≤ den (extend deform u) q ∧
    0 ≤ extend (fun t => density t q) u := by
  by_cases hu : u ≤ 0 ∨ 1 ≤ u
  · obtain ⟨z,_,_,_,x,y⟩ := outside u q hu
    rw [z,x,y]
    split <;> norm_num [den]
  · push_neg at hu
    rw [inside _ _ hu.1.le hu.2.le, inside _ _ hu.1.le hu.2.le,
      inside _ _ hu.1.le hu.2.le]
    obtain ⟨_,_,l,_,a,_,b⟩ := window u hu.1.le hu.2.le
    exact ⟨(bounds u hu.1.le hu.2.le).1,(angularBounds _ q a b hq).1,
      by linarith [radiation u q hu.1.le hu.2.le hq]⟩
def potential (u q : ℝ) :=
  -(shape (deform u) q * third (deform u) q)/8 +
    3*reserve u*(shift u q*shape (deform u) q)/2 + loss u*q

theorem measure (u : ℝ) (hu : 0 ≤ u) (hf : u ≤ 1) :
    (∫ q in (-1:ℝ)..1, density u q) = 2*loss u := by
  obtain ⟨_,_,_,_,hk,_,ku⟩ := window u hu hf
  have pos (q : ℝ) : 0 < den (deform u) q := by
    unfold den w
    nlinarith [mul_nonneg hk (sq_nonneg q)]
  have ds (q : ℝ) : HasDerivAt (potential u) (density u q) q := by
    obtain ⟨dg,_,_,dt⟩ := angular (deform u) q (pos q).ne'
    have db := (compatibility u q (pos q).ne').1
    convert ((((dg.mul dt).neg.div_const 8).add
      (((db.mul dg).const_mul (3*reserve u)).div_const 2)).add
      ((hasDerivAt_id' q).const_mul (loss u))) using 1
    unfold density
    ring
  have ct : Continuous (density u) := by
    unfold density h third fourth shape shift
    have cd : Continuous (den (deform u)) := by unfold den w; fun_prop
    have cw : Continuous w := by unfold w; fun_prop
    fun_prop (disch := intros; first | exact pow_ne_zero _ (pos _).ne' | exact (pos _).ne' | norm_num)
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun q _ => ds q) (ct.intervalIntegrable _ _)]
  simp [potential, (poles (deform u)).1, (poles (deform u)).2.1]
  ring

#print axioms measure
#print axioms window
#print axioms bounds
#print axioms jets
#print axioms compatibility
#print axioms angularBounds
#print axioms motionBound
#print axioms radiation
#print axioms duration
#print axioms integral
#print axioms inside
#print axioms glue
#print axioms higher
#print axioms joins
#print axioms outside
#print axioms globalBounds
end
end StarWarp.Switch
