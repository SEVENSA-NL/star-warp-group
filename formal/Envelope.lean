import Gain

namespace StarWarp.Envelope
noncomputable section

/- D^6 times the curvature contribution, divided by k.
This expression also has a polynomial extension through k = 0. -/
def bend (k q t d : ℝ) :=
  6*q^2*d - 12*k*q^4 - 3*t*d^2 + 36*k*t*q^2*d - 48*k^2*t*q^4

def block (a c p s m q t k d : ℝ) :=
  a*p*bend k q t d +
    (d^2+q + 3*m*c*(a*p)*q + 24*m*a*s*(1+q)*(2*q-(1-q)*d))*d^4

theorem bendBound (k q t d : ℝ) (hk : 0 ≤ k) (ku : k ≤ 1/96)
    (ht : t = 1-q^2) (ht0 : 0 ≤ t) (hd : d=1-k*t) :
    6*(1-2*k)-10*t ≤ bend k q t d := by
  have ht1 : t ≤ 1 := by nlinarith
  have hn : 0 ≤ d := by nlinarith
  have hu : d ≤ 1 := by nlinarith
  have h4 : q^4 ≤ 1 := by nlinarith [show q^2 ≤ 1 by linarith]
  have hsq : d^2 ≤ 1 := by nlinarith
  have h1 : 1-2*k ≤ d-2*k*q^2 := by rw [hd,ht]; nlinarith [mul_nonneg hk ht0]
  have he : 48*k^2*q^4 ≤ 1 :=
    le_trans (mul_le_of_le_one_right (by positivity) h4) (by nlinarith)
  have he' := mul_le_of_le_one_right ht0 he
  have h2 : (1-2*k)*q^2 = (1-2*k)-(1-2*k)*t := by rw [ht]; ring
  unfold bend
  linarith only [mul_le_mul_of_nonneg_right h1 (sq_nonneg q), h2,
    mul_le_of_le_one_right ht0 hsq, he',mul_nonneg hk ht0,
    show 0 ≤ k*t*q^2*d by positivity]

theorem surplus (p s a k : ℝ) (ha : 0 ≤ a) (hu : a ≤ 1/96)
    (hp : p = 1-s^2) (hk : k ≤ a*p) :
    44*(a*p) ≤ 1-4*k-96*a*|s| := by
  have u : p ≤ 2*(1-|s|) := by nlinarith [sq_abs s, sq_nonneg (1-|s|)]
  linarith only [mul_le_mul_of_nonneg_left u ha, hu, hk]

theorem directed (a c p s m q t k d : ℝ)
    (ha : 0 ≤ a) (hu : a ≤ 1/96) (hc : 0 ≤ c) (cu : c ≤ 2)
    (hp : 0 ≤ p) (ps : p = 1-s^2)
    (hm : 0 ≤ m) (mu : m+2*k ≤ 1) (hk : 0 ≤ k) (ku : k ≤ a*p)
    (ht : t = 1-q^2) (ht0 : 0 ≤ t) (hd : d=1-k*t) :
    2*(a*p)*(1+q) ≤ block a c p s m q t k d := by
  have hq : |q| ≤ 1 := by rw [abs_le];constructor <;> nlinarith
  have hl := (abs_le.mp hq).1
  have hr := (abs_le.mp hq).2
  have h1 : 0 ≤ 1+q := by linarith
  have h2 : t ≤ 2*(1+q) := by nlinarith [sq_nonneg (1+q)]
  have he : k ≤ 1/96 := by nlinarith [mul_nonneg ha (sq_nonneg s)]
  have h3 : 95/96 ≤ d := by nlinarith [mul_nonneg hk (sq_nonneg q)]
  have h4 : d ≤ 1 := by nlinarith
  have dp : 0 ≤ d := by linarith
  have d4 : 1/2 ≤ d^4 :=
    le_trans (by norm_num) (pow_le_pow_left₀ (by norm_num) h3 4)
  have do' := pow_le_one₀ dp h4 (n := 4)
  have h5 : (1-4*k)*(1+q) ≤ d^2+q := by
    nlinarith [mul_le_mul_of_nonneg_left h2 hk, sq_nonneg (d-1)]
  have f : |2*q-(1-q)*d| ≤ 4 := by rw [abs_le]; constructor <;> nlinarith
  have g : -(4*|s|) ≤ m*s*(2*q-(1-q)*d) := by
    have r := mul_le_mul (show |m*s| ≤ |s| by
      rw [abs_mul,abs_of_nonneg hm]
      exact mul_le_of_le_one_left (abs_nonneg _) (by linarith))
      f (abs_nonneg _) (abs_nonneg _)
    rw [← abs_mul,abs_le] at r
    linarith only [r.1]
  have mf : 44*(a*p)*(1+q) ≤ d^2+q+24*m*a*s*(1+q)*(2*q-(1-q)*d) := by
    linarith only [mul_le_mul_of_nonneg_right (surplus p s a k ha hu ps ku) h1,
      h5,mul_le_mul_of_nonneg_left g (mul_nonneg ha h1)]
  have r : -(2*(1-2*k)) ≤ m*c*q*d^4 := by
    have b : |q*d^4| ≤ 1 := by
      rw [abs_mul,abs_of_nonneg (by positivity : 0 ≤ d^4)]
      exact mul_le_one₀ hq (by positivity) do'
    have h := mul_le_mul_of_nonneg_left (abs_le.mp b).1 (mul_nonneg hm hc)
    linarith only [h, mul_le_mul_of_nonneg_left cu hm, mu]
  have ap : 0 ≤ a*p := by positivity
  unfold block
  linarith only [mul_le_mul_of_nonneg_left (bendBound k q t d hk he ht ht0 hd) ap,
    mul_le_mul_of_nonneg_left h2 ap, mul_le_mul_of_nonneg_left r ap,
    mul_le_mul_of_nonneg_right mf (show 0 ≤ d^4 by positivity),
    mul_le_mul_of_nonneg_left d4 (mul_nonneg ap h1)]

theorem leftLimit (f : ℝ → ℝ) (x y : ℝ) (hxy : x < y) (hf : Continuous f)
    (hp : ∀ t ∈ Set.Ioo x y, 0 ≤ f t) : 0 ≤ f x := by
  have hh : Set.Ioo x y ⊆ {t : ℝ | 0 ≤ f t} := hp
  have h := closure_minimal hh (isClosed_le continuous_const hf)
  rw [closure_Ioo hxy.ne] at h
  exact h ⟨le_rfl, hxy.le⟩

#print axioms bendBound
#print axioms surplus
#print axioms directed
#print axioms leftLimit
open StarWarp.Launch StarWarp.Switch

def k (a u : ℝ) := a * ramp u * loss u
def v (a u : ℝ) := 16*a*(1-2*u)*loss u
def driftA (a c u : ℝ) := -loss u / (3*reserve u) - v a u - c * k a u
def shiftA (a c u q : ℝ) := driftA a c u - v a u * q
def radiationA (a c u q : ℝ) :=
  -(h (k a u) q * third (k a u) q + shape (k a u) q * fourth (k a u) q)/8 +
    3*reserve u*(-v a u * shape (k a u) q + shiftA a c u q * h (k a u) q)/2 + loss u

def test (a c u q : ℝ) :=
  block a c (ramp u) (1-2*u) (reserve u) q (w q) (k a u) (den (k a u) q)

def allowed (a c : ℝ) :=
  ∀ u ∈ Set.Icc (0:ℝ) 1, ∀ q ∈ Set.Icc (-1:ℝ) 1,
    0 < den (k a u) q ∧ 0 ≤ radiationA a c u q

theorem kJet (a u : ℝ) : HasDerivAt (k a) (v a u) u := by
  convert (((jets u).1.const_mul a).mul (higher u).1) using 1
  unfold v loss StarWarp.Switch.slope
  ring

theorem angularShift (a c u q : ℝ) : HasDerivAt (shiftA a c u) (-v a u) q := by
  convert ((hasDerivAt_id' q).const_mul (v a u)).const_sub (driftA a c u) using 1
  ring

theorem cleared (a c u q : ℝ) (hd : den (k a u) q ≠ 0) (hm : reserve u ≠ 0) :
    radiationA a c u q * den (k a u) q ^ 6 = loss u * test a c u q := by
  unfold radiationA test block bend h shape third fourth shiftA driftA
  field_simp
  unfold k v w
  ring

theorem room (u : ℝ) (hu : 0 ≤ u) (hf : u ≤ 1) :
    ramp u ^ 4 / 16 ≤ 1 - reserve u := by
  let z := 1-u
  have zv : 0 ≤ z := by unfold z; linarith
  have zu : z ≤ 1 := by unfold z; linarith
  have t := pow_le_one₀ zv zu (n:=4)
  have f : fraction u = u^4*(1+4*z+10*z^2+20*z^3) := by unfold z fraction; ring
  have e : 35*z^4 ≤ 1+4*z+10*z^2+20*z^3 := by
    linarith only [t,mul_le_of_le_one_right zv (pow_le_one₀ zv zu (n:=3)),
      mul_le_of_le_one_right (sq_nonneg z) (pow_le_one₀ zv zu (n:=2)),
      mul_le_of_le_one_right (pow_nonneg zv 3) zu]
  have y : ramp u^4/16 = 16*u^4*z^4 := by unfold ramp z; ring
  unfold reserve
  rw [y,f]
  linarith only [mul_le_mul_of_nonneg_left e (show 0 ≤ u^4 by positivity)]

theorem sufficesA (a c : ℝ) (ha : 0 ≤ a) (hu : a ≤ 1/96) (hc : 0 ≤ c) (cu : c ≤ 2) :
    allowed a c := by
  intro u uu q qq
  obtain ⟨p,pu,l,lu,_,_,_⟩ := window u uu.1 uu.2
  obtain ⟨ml,_⟩ := bounds u uu.1 uu.2
  have m : 0 < reserve u := by linarith
  have r : 0 ≤ k a u := by unfold k; positivity
  have h1 : k a u ≤ a*ramp u := mul_le_of_le_one_right (by positivity) lu
  have h2 : reserve u + 2*k a u ≤ 1 := by
    have eq : k a u = a*ramp u^4 := by unfold k loss; ring
    linarith only [eq, room u uu.1 uu.2,
      mul_le_mul_of_nonneg_right hu (show 0 ≤ ramp u^4 by positivity),
      show 0 ≤ ramp u^4 by positivity]
  have h3 : 0 < den (k a u) q := by unfold den w; nlinarith [mul_nonneg r (sq_nonneg q)]
  have t : 0 ≤ w q := by unfold w; nlinarith [qq.1,qq.2]
  have x : 0 ≤ 1+q := by linarith [qq.1]
  have dt : 0 ≤ test a c u q := by
    apply le_trans _ (directed a c (ramp u) (1-2*u) (reserve u) q (w q)
      (k a u) (den (k a u) q) ha hu hc cu p (by unfold ramp; ring)
      m.le h2 r h1 rfl t rfl)
    positivity
  refine ⟨h3,?_⟩
  apply nonneg_of_mul_nonneg_left _ (show 0 < den (k a u) q ^ 6 by positivity)
  rw [cleared a c u q h3.ne' m.ne']
  exact mul_nonneg l dt

theorem normalized (a c u q : ℝ) (ok : allowed a c) (hu : u ∈ Set.Ioo (0:ℝ) 1)
    (hq : q ∈ Set.Icc (-1:ℝ) 1) : 0 ≤ test a c u q := by
  have hh : u ∈ Set.Icc (0:ℝ) 1 := Set.Ioo_subset_Icc_self hu
  obtain ⟨d,r⟩ := ok u hh q hq
  have m : 0 < reserve u := by linarith [(bounds u hh.1 hh.2).1]
  have p : 0 < ramp u := mul_pos (mul_pos (by norm_num) hu.1) (sub_pos.mpr hu.2)
  apply nonneg_of_mul_nonneg_right _ (show 0 < loss u by unfold loss; positivity)
  rw [← cleared a c u q d.ne' m.ne']
  positivity

theorem initial (a c q : ℝ) (ok : allowed a c) (hq : q ∈ Set.Icc (-1:ℝ) 1) :
    0 ≤ (1+q)*(1+24*a*(3*q-1)) := by
  have f : Continuous (fun u => test a c u q) := by
    unfold test block bend k w den reserve fraction loss ramp
    fun_prop
  have e : test a c 0 q = (1+q)*(1+24*a*(3*q-1)) := by
    norm_num [test,block,k,loss,ramp,den,reserve,fraction]
    ring
  rw [← e]
  exact leftLimit _ 0 1 (by norm_num) f (fun u h => normalized a c u q ok h hq)

theorem atPole (a c u : ℝ) : test a c u (-1) =
    3*a*ramp u*(2-4*k a u - reserve u*c) := by
  norm_num [test,block,bend,w,den]
  ring

theorem required (a c : ℝ) (ha : 0 < a) (ok : allowed a c) :
    a ≤ 1/96 ∧ c ≤ 2 := by
  constructor
  · have hh := leftLimit (fun q => 1+24*a*(3*q-1)) (-1) 1 (by norm_num) (by fun_prop)
      (fun q hq => nonneg_of_mul_nonneg_right
        (initial a c q ok (Set.Ioo_subset_Icc_self hq)) (by linarith [hq.1]))
    linarith
  · have f : Continuous (fun u => 2-4*k a u - reserve u*c) := by
      unfold k loss ramp reserve fraction
      fun_prop
    have h := leftLimit _ 0 1 (by norm_num) f (by
      intro u hu
      have hh := normalized a c u (-1) ok hu (by constructor <;> norm_num)
      rw [atPole] at hh
      have p : 0 < ramp u := mul_pos (mul_pos (by norm_num) hu.1) (sub_pos.mpr hu.2)
      exact nonneg_of_mul_nonneg_right hh (by positivity))
    norm_num [k,ramp,reserve,fraction] at h
    linarith

theorem rectangle (a c : ℝ) (ha : 0 < a) (hc : 0 ≤ c) :
    allowed a c ↔ a ≤ 1/96 ∧ c ≤ 2 :=
  ⟨required a c ha, fun z => sufficesA a c ha.le z.1 hc z.2⟩

#print axioms kJet
#print axioms angularShift
#print axioms cleared
#print axioms room
#print axioms sufficesA
#print axioms normalized
#print axioms initial
#print axioms atPole
#print axioms required
#print axioms rectangle

/- The normalized drift is nonpositive on the admissible rectangle.
A round comparison with identical rapidity history can thus saturate
the nonnegative affine ceiling. -/
theorem signedDrift (a c u : ℝ) (ha : 0 ≤ a) (hu : a ≤ 1/96) (hc : 0 ≤ c)
    (uu : u ∈ Set.Icc (0:ℝ) 1) : driftA a c u ≤ -loss u/6 := by
  obtain ⟨p,_,l,_,_,_,_⟩ := window u uu.1 uu.2
  obtain ⟨ml,mu⟩ := bounds u uu.1 uu.2
  have pm : 0 < reserve u := by linarith
  have e : -loss u/(3*reserve u) ≤ -loss u/3 := by
    rw [div_le_iff₀ (by positivity)]
    nlinarith
  have vv : -loss u/6 ≤ v a u := by
    unfold v
    have low : -1/6 ≤ 16*a*(1-2*u) := by nlinarith [uu.2]
    linarith only [mul_le_mul_of_nonneg_right low l]
  have z : 0 ≤ k a u := by unfold k; positivity
  unfold driftA
  linarith [mul_nonneg hc z]

theorem inactiveA (a c u q : ℝ) (hu : u ≤ 0 ∨ 1 ≤ u) :
    extend (k a) u = 0 ∧ extend (v a) u = 0 ∧ extend (driftA a c) u = 0 ∧
    extend (fun t => radiationA a c t q) u = 0 := by
  have zero (t : ℝ) (ht : t = 0 ∨ t = 1) :
      k a t = 0 ∧ v a t = 0 ∧ driftA a c t = 0 ∧ radiationA a c t q = 0 := by
    rcases ht with e|e <;> subst t <;>
      norm_num [radiationA,shiftA,driftA,v,loss,k,ramp,third,fourth]
  by_cases i : u < 0
  · simpa only [extend,if_pos i] using zero 0 (Or.inl rfl)
  by_cases j : 1 < u
  · simpa only [extend,if_neg i,if_pos j] using zero 1 (Or.inr rfl)
  simp only [extend,if_neg i,if_neg j]
  exact zero u (by rcases hu with x|x <;> [left;right] <;> linarith)

theorem accumulated (a c : ℝ) :
    (∫ u in (0:ℝ)..1, driftA a c u) = Real.log (19/35)/3 - (128/315)*a*c := by
  have pos (u : ℝ) (hu : u ∈ Set.uIcc (0:ℝ) 1) : 0 < reserve u := by
    rw [Set.uIcc_of_le (by norm_num : (0:ℝ) ≤ 1)] at hu
    linarith [(bounds u hu.1 hu.2).1]
  have ct : ContinuousOn (driftA a c) (Set.uIcc (0:ℝ) 1) := by
    have cl : Continuous loss := by unfold loss ramp; fun_prop
    have cd : Continuous (fun t => 3 * reserve t) := by unfold reserve fraction; fun_prop
    have cr : Continuous (v a) := by unfold v loss ramp; fun_prop
    have ck : Continuous (fun t => c * k a t) := by unfold k loss ramp; fun_prop
    exact ((cl.neg.continuousOn.div cd.continuousOn
      (fun u hu => mul_ne_zero (by norm_num) (pos u hu).ne')).sub cr.continuousOn).sub
        ck.continuousOn
  have dh (u : ℝ) (hu : u ∈ Set.uIcc (0:ℝ) 1) :
      HasDerivAt (fun t => Real.log (reserve t) / 3 - k a t - 4096*a*c*Gain.area t)
        (driftA a c u) u := by
    have logJet : HasDerivAt (fun t => Real.log (reserve t) / 3)
        (-loss u / (3*reserve u)) u := by
      convert (((jets u).2.2.log (pos u hu).ne').div_const 3) using 1
      field_simp [pos u hu]
    convert (logJet.sub (kJet a u)).sub ((Gain.areaJet u).const_mul (4096*a*c)) using 1
    unfold driftA k deform loss
    ring
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt dh ct.intervalIntegrable]
  norm_num [reserve,fraction,k,loss,ramp,Gain.area]
  ring

def bonus (a c : ℝ) := (19/35) / Real.exp (3*(∫ u in (0:ℝ)..1, driftA a c u))

theorem ratio (a c : ℝ) : bonus a c = Real.exp (128/105*a*c) := by
  unfold bonus
  rw [accumulated,show 3*(Real.log (19/35)/3 - 128/315*a*c) =
    Real.log (19/35) - 128/105*a*c by ring,Real.exp_sub,Real.exp_log (by norm_num)]
  field_simp

theorem optimum (a c : ℝ) (ha : 0 < a) (hc : 0 ≤ c) (ok : allowed a c) :
    bonus a c ≤ Real.exp (8/315) ∧
      (bonus a c = Real.exp (8/315) ↔ a = 1/96 ∧ c = 2) := by
  obtain ⟨hu,cu⟩ := required a c ha ok
  rw [ratio,Real.exp_le_exp,Real.exp_eq_exp]
  constructor
  · nlinarith
  · constructor
    · intro eq
      constructor <;> nlinarith
    · rintro ⟨rfl,rfl⟩
      norm_num

theorem winner :
    allowed (1/96) 2 ∧ bonus (1/96) 2 = Real.exp (8/315) ∧
    (∫ u in (0:ℝ)..1, driftA (1/96) 2 u) = Real.log (19/35)/3-8/945 := by
  refine ⟨sufficesA _ _ (by norm_num) le_rfl (by norm_num) le_rfl, ?_, ?_⟩
  · rw [ratio]; norm_num
  · rw [accumulated]; ring

#print axioms signedDrift
#print axioms inactiveA
#print axioms accumulated
#print axioms ratio
#print axioms optimum
#print axioms winner
end
end StarWarp.Envelope
