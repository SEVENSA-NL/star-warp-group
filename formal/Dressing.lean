import Mathlib.Tactic

namespace StarWarp.Dressing
noncomputable section

/- A simultaneous moving frame, connection and derivative jet.
   g is the relative dressing, h its inverse, j its spatial derivative.
   The variation parameter is independent of the spacetime coordinate. -/
variable {A : Type*} [NormedRing A] [NormedAlgebra ℝ A]

def cov (w x j : A) := j + (w*x - x*w)

def pulled (g h j w b : A) := (g*w - j)*h - b

omit [NormedAlgebra ℝ A] in
theorem finitePull (g h j w b : A) (hg : g*h = 1) :
    g * (w - (h*b*g + h*j)) * h = pulled g h j w b := by
  rw [mul_sub, mul_add, ← mul_assoc g (h*b), ← mul_assoc g h,
    hg, one_mul, ← mul_assoc g h, hg, one_mul]
  unfold pulled
  rw [sub_mul, add_mul, mul_assoc b g h, hg]
  simp [sub_mul]
  abel

theorem inverseJet (g h : ℝ → A) (x y : A)
    (g0 : g 0 = 1) (h0 : h 0 = 1) (inv : ∀ t, g t * h t = 1)
    (dg : HasDerivAt g x 0) (dh : HasDerivAt h y 0) : y = -x := by
  have ha := dg.mul dh
  have eq : g * h = fun _ => 1 := funext inv
  rw [eq, g0, h0, mul_one, one_mul] at ha
  have e := ha.unique (hasDerivAt_const (0 : ℝ) (1 : A))
  exact eq_neg_of_add_eq_zero_left (by rw [add_comm]; exact e)

theorem pullJet (g h j w : ℝ → A) (b x y J α : A)
    (g0 : g 0 = 1) (h0 : h 0 = 1) (j0 : j 0 = 0)
    (inv : ∀ t, g t * h t = 1)
    (dg : HasDerivAt g x 0) (dh : HasDerivAt h y 0)
    (dj : HasDerivAt j J 0) (dw : HasDerivAt w α 0) :
    HasDerivAt (fun t => pulled (g t) (h t) (j t) (w t) b)
      (α - cov (w 0) x J) 0 := by
  have e := inverseJet g h x y g0 h0 inv dg dh
  have hh := ((((dg.mul dw).sub dj).mul dh).sub_const b)
  rw [show α - cov (w 0) x J =
      (x*w 0 + g 0*α - J)*h 0 + ((g*w-j) 0)*y by
        simp [cov, g0, h0, j0, e]
        abel]
  exact hh

/- Integrated coefficients include the fixed metric and pairing.
   No symmetry is assumed for the bilinear and trilinear terms. -/
variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

structure Terms (V : Type*) [NormedAddCommGroup V] [NormedSpace ℝ V] where
  l : V →L[ℝ] ℝ
  b : V →L[ℝ] V →L[ℝ] ℝ
  c : V →L[ℝ] V →L[ℝ] V →L[ℝ] ℝ

def action (p : Terms V) (u : V) :=
  p.l u + p.b u u / 2 + p.c u u u / 3

def euler (p : Terms V) (u v : V) :=
  p.l v + (p.b v u + p.b u v)/2 +
    (p.c v u u + p.c u v u + p.c u u v)/3

theorem composeJet {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F]
    (l : V →L[ℝ] F) (u : ℝ → V) (v : V) (du : HasDerivAt u v 0) :
    HasDerivAt (fun t => l (u t)) (l v) 0 :=
  l.hasFDerivAt.comp_hasDerivAt 0 du

#print axioms composeJet

set_option synthInstance.maxHeartbeats 80000 in
set_option synthInstance.maxSize 512 in
set_option maxHeartbeats 800000 in
theorem variation (p : Terms V) (u : ℝ → V) (v : V)
    (du : HasDerivAt u v 0) :
    HasDerivAt (fun t => action p (u t)) (euler p (u 0) v) 0 := by
  have hl := (hasDerivAt_const (0 : ℝ) p.l).clm_apply du
  have hb := ((hasDerivAt_const (0 : ℝ) p.b).clm_apply du).clm_apply du
  have h1 := composeJet (F := V →L[ℝ] V →L[ℝ] ℝ) p.c u v du
  have hc := (h1.clm_apply du).clm_apply du
  simpa [action, euler, add_assoc, add_comm, add_left_comm] using
    (hl.add (hb.div_const 2)).add (hc.div_const 3)

theorem moving (p : Terms A) (g h j w : ℝ → A) (b x y J α : A)
    (g0 : g 0 = 1) (h0 : h 0 = 1) (j0 : j 0 = 0)
    (inv : ∀ t, g t * h t = 1)
    (dg : HasDerivAt g x 0) (dh : HasDerivAt h y 0)
    (dj : HasDerivAt j J 0) (dw : HasDerivAt w α 0) :
    HasDerivAt (fun t => action p (pulled (g t) (h t) (j t) (w t) b))
      (euler p (w 0-b) α - euler p (w 0-b) (cov (w 0) x J)) 0 := by
  have hp := pullJet g h j w b x y J α g0 h0 j0 inv dg dh dj dw
  have e := variation p _ _ hp
  rw [show pulled (g 0) (h 0) (j 0) (w 0) b = w 0-b by simp [pulled,g0,h0,j0]] at e
  convert e using 1
  simp [euler, map_sub]
  ring

/- Weak equation for test parameter x with derivative D x.
   D may include an arbitrary background connection. -/
variable {W : Type*} [AddCommGroup W] [Module ℝ W]

def joint (p : Terms V) (u : V) (D : W →ₗ[ℝ] V) (α : V) (x : W) :=
  euler p u α - euler p u (D x)

theorem noether (p : Terms V) (u : V) (D : W →ₗ[ℝ] V) (x : W) :
    joint p u D 0 x = -joint p u D (D x) 0 ∧ joint p u D (D x) x = 0 := by
  simp [joint, euler]

theorem stationary (p : Terms V) (u : V) (D : W →ₗ[ℝ] V) :
    (∀ α x, joint p u D α x = 0) ↔ (∀ v, euler p u v = 0) := by
  constructor
  · intro h v
    simpa [joint, euler] using h v 0
  · intro h α x
    simp [joint, h]

theorem vertical (D : W →ₗ[ℝ] V) (α β : V) (x y : W) :
    α - D x = β - D y ↔ ∃ z, α = β + D z ∧ x = y + z := by
  constructor
  · intro h
    refine ⟨x-y, ?_, by abel⟩
    rw [map_sub]
    calc
      α = (α - D x) + D x := by abel
      _ = _ := by rw [h]; abel
  · rintro ⟨z,rfl,rfl⟩
    rw [map_add]
    abel

#print axioms finitePull
#print axioms inverseJet
#print axioms pullJet
#print axioms variation
#print axioms moving
#print axioms noether
#print axioms stationary
#print axioms vertical
/- Positive transverse test in the degree-consistent (7,7) convention.
   raw is twice the transverse derivative block. -/
variable {R : Type*} [Ring R]

def block (caa : Bool) (k u x : R) :=
  let d := k*x - x*k
  let c := (k*u)*x - x*(k*u)
  let a := (k*u)*x + x*(k*u)
  (d+d) + if caa then u*a + a*u else -(u*c - c*u)

theorem directInput (k u : R) (hu : u*u = 1) (h : u*k = -(k*u)) :
    block false k u u = 8*(k*u) ∧ block true k u u = 4*(k*u) := by
  have a : (k*u)*u = k := by rw [mul_assoc,hu,mul_one]
  have b : u*(k*u) = -k := by rw [← mul_assoc,h,neg_mul,a]
  constructor <;> simp [block,a,b,h,mul_add,add_mul] <;> noncomm_ring

theorem reverseInput (k u : R) (hk : k*k = 1) (hu : u*u = 1) (h : u*k = -(k*u)) :
    block false k u (k*u) = 4*u ∧ block true k u (k*u) = 0 := by
  have a : (k*u)*k = -u := by rw [mul_assoc,h,mul_neg,← mul_assoc,hk,one_mul]
  have b : k*(k*u) = u := by rw [← mul_assoc,hk,one_mul]
  have d : (k*u)*(k*u) = -1 := by rw [← mul_assoc,a,neg_mul,hu]
  constructor <;> simp [block,a,b,d] <;> noncomm_ring

def rate (tr : R →+ ℝ) (caa : Bool) (k u : R) :=
  (tr ((k*u)*block caa k u u) - tr (u*block caa k u (k*u))) / 8

def shortcut (tr : R →+ ℝ) (caa : Bool) (k u : R) :=
  tr ((k*u)*block caa k u u) / 4

theorem mismatch (tr : R →+ ℝ) (one : tr 1 = 1)
    (k u : R) (hk : k*k = 1) (hu : u*u = 1) (h : u*k = -(k*u)) (caa : Bool) :
    rate tr caa k u - shortcut tr caa k u = 1/2 := by
  have a : (k*u)*k = -u := by rw [mul_assoc,h,mul_neg,← mul_assoc,hk,one_mul]
  have d : (k*u)*(k*u) = -1 := by rw [← mul_assoc,a,neg_mul,hu]
  have rep (x : R) : 4*x = (x+x)+(x+x) := by noncomm_ring
  have rep' (x : R) : 8*x = 4*x + 4*x := by noncomm_ring
  cases caa
  · rw [rate, shortcut, (directInput k u hu h).1, (reverseInput k u hk hu h).1]
    simp only [rep',rep,mul_add,hu,d,map_add,map_neg,one]
    norm_num
  · rw [rate, shortcut, (directInput k u hu h).2, (reverseInput k u hk hu h).2]
    simp only [rep,mul_add,mul_zero,d,map_add,map_neg,map_zero,one]
    norm_num

#print axioms directInput
#print axioms reverseInput
#print axioms mismatch
end
end StarWarp.Dressing
