import Mathlib.Tactic

namespace StarWarp.Metric
noncomputable section
open Finset

/- Diagonal entries of the raised vertical tensor in dimension four.
The three pair differences and the trace are independent Hadamard rows. -/
theorem traceLine (a b c d : ℝ) :
    a^2+b^2+c^2+d^2-(a+b+c+d)^2/2 =
      ((a+b-c-d)^2+(a-b+c-d)^2+(a-b-c+d)^2-(a+b+c+d)^2)/4 := by
  ring

#print axioms traceLine

abbrev I := Fin 14
abbrev Mat := I → I → ℝ
abbrev Vec := I → ℝ

/- Triangular coframe gauge at an adapted point. No Euclidean
   positivity is used. The lower metric perturbation is h. -/
def shift (s : Vec) (h : Mat) (i j : I) :=
  if i < j then s i * h i j else if i = j then s i * h i i / 2 else 0

def coframe (s : Vec) (h : Mat) (i j : I) (t : ℝ) :=
  (if i = j then 1 else 0) + t * shift s h i j

theorem finiteJet {J : Type*} (p : Finset J) (f : J → ℝ → ℝ) (v : J → ℝ)
    (df : ∀ i, HasDerivAt (f i) (v i) 0) :
    HasDerivAt (fun t => ∑ i ∈ p, f i t) (∑ i ∈ p, v i) 0 := by
  classical
  induction p using Finset.induction_on with
  | empty => simpa using (hasDerivAt_const (0 : ℝ) (0 : ℝ))
  | @insert a p ha ih => simpa [sum_insert ha] using (df a).add ih

theorem realize (s : Vec) (h : Mat) (sign : ∀ i, s i * s i = 1)
    (sym : ∀ i j, h i j = h j i) (i j : I) :
    s i * shift s h i j + s j * shift s h j i = h i j := by
  rcases lt_trichotomy i j with l | rfl | l
  · simp [shift,l,not_lt.mpr l.le,l.ne.symm,← mul_assoc,sign]
  · simp [shift,← mul_div_assoc,← mul_assoc,sign]
  · simp [shift,l,not_lt.mpr l.le,l.ne.symm,← mul_assoc,sign,sym j i]

theorem metricJet (s : Vec) (h : Mat) (sign : ∀ i, s i * s i = 1)
    (sym : ∀ i j, h i j = h j i) (i j : I) :
    HasDerivAt (fun t => ∑ a, s a * (coframe s h a i t * coframe s h a j t)) (h i j) 0 := by
  have dc (a b : I) : HasDerivAt (coframe s h a b) (shift s h a b) 0 := by
    simpa only [one_mul] using (((hasDerivAt_id' (0:ℝ)).mul_const (shift s h a b)).const_add
      (if a = b then (1:ℝ) else 0))
  rw [← realize s h sign sym i j, add_comm]
  have e := finiteJet univ (fun a t => s a * (coframe s h a i t * coframe s h a j t))
    (fun a => s a * (shift s h a i * coframe s h a j 0 + coframe s h a i 0 * shift s h a j))
    (fun a => ((dc a i).mul (dc a j)).const_mul (s a))
  simpa [coframe, mul_add, Finset.sum_add_distrib, mul_ite, ite_mul] using e

theorem inverseJet (s : Vec) (h : Mat) (E : I → I → ℝ → ℝ) (V : Mat)
    (e0 : ∀ i a, E i a 0 = if i = a then 1 else 0)
    (de : ∀ i a, HasDerivAt (E i a) (V i a) 0)
    (inv : ∀ i a, HasDerivAt (fun t => ∑ j, coframe s h i j t * E j a t) 0 0)
    (i a : I) : V i a = -shift s h i a := by
  have dc (j : I) : HasDerivAt (coframe s h i j) (shift s h i j) 0 := by
    simpa only [one_mul] using (((hasDerivAt_id' (0:ℝ)).mul_const (shift s h i j)).const_add
      (if i = j then (1:ℝ) else 0))
  have e := finiteJet univ (fun j t => coframe s h i j t * E j a t)
    (fun j => shift s h i j * E j a 0 + coframe s h i j 0 * V j a)
    (fun j => (dc j).mul (de j a))
  have v := e.unique (inv i a)
  simp [coframe,e0,Finset.sum_add_distrib,mul_ite,ite_mul] at v
  linarith

theorem raised (s : Vec) (h : Mat) (sign : ∀ i, s i * s i = 1)
    (sym : ∀ i j, h i j = h j i) (i j : I) :
    -shift s h i j * s j - s i * shift s h j i = -(s i * h i j * s j) := by
  rw [← realize s h sign sym i j]
  linear_combination s j * shift s h i j * sign i + s i * shift s h j i * sign j

theorem volumeJet (s : Vec) (h : Mat) (p : Finset I) :
    HasDerivAt (fun t => ∏ i ∈ p, coframe s h i i t) (∑ i ∈ p, s i * h i i / 2) 0 := by
  induction p using Finset.induction_on with
  | empty => simpa using (hasDerivAt_const (0 : ℝ) (1 : ℝ))
  | @insert a p ha ih =>
    have d := (((hasDerivAt_id' (0:ℝ)).mul_const (s a * h a a / 2)).const_add 1)
    simpa [coframe, shift, prod_insert ha, sum_insert ha] using d.mul ih

/- One coefficient of either signed contraction. x,y,z are the inverse
   frame factors, with z = 1 for the mass term. f includes the fields. -/
theorem densityJet (d x y z f : ℝ → ℝ) (r a b c w : ℝ)
    (dd : HasDerivAt d r 0) (dx : HasDerivAt x (-a) 0) (dy : HasDerivAt y (-b) 0)
    (dz : HasDerivAt z (-c) 0) (df : HasDerivAt f w 0) (start : d 0 = 1) :
    HasDerivAt (fun t => d t * x t * y t * z t * f t)
      ((r*f 0+w)*x 0*y 0*z 0 -
      (a*y 0*z 0+x 0*b*z 0+x 0*y 0*c)*f 0) 0 := by
  convert ((((dd.mul dx).mul dy).mul dz).mul df) using 1
  simp only [Pi.mul_apply,start]
  ring

/- At the level of scalar components, every bracket is a finite sum
   of two-slot products with constant structure coefficients. -/
theorem curvatureJet (d x y : ℝ → ℝ) (a b c : ℝ)
    (dd : HasDerivAt d a 0) (dx : HasDerivAt x b 0) (dy : HasDerivAt y c 0) :
    HasDerivAt (fun t => d t + x t * y t) (a + b * y 0 + x 0 * c) 0 := by
  rw [add_assoc]
  exact dd.add (dx.mul dy)

theorem loadJet (f d c : ℝ → ℝ) (x y z : ℝ)
    (df : HasDerivAt f x 0) (dd : HasDerivAt d y 0) (dc : HasDerivAt c z 0) :
    HasDerivAt (fun t => f t + d t / 2 + c t / 3) (x + y/2 + z/3) 0 :=
  (df.add (dd.div_const 2)).add (dc.div_const 3)

/- Independent connection and metric tests. The reference response
   B changes the torsion coordinate at fixed total connection. -/
variable {V H : Type*} [AddCommGroup V] [Module ℝ V] [AddCommGroup H] [Module ℝ H]

def total (E : V →ₗ[ℝ] ℝ) (T : H →ₗ[ℝ] ℝ) (B : H →ₗ[ℝ] V) (a : V) (h : H) :=
  E (a - B h) + T h

theorem independent (E : V →ₗ[ℝ] ℝ) (T : H →ₗ[ℝ] ℝ) (B : H →ₗ[ℝ] V) :
    (∀ a h, total E T B a h = 0) ↔ (∀ a, E a = 0) ∧ (∀ h, T h = 0) := by
  constructor
  · intro j
    exact ⟨fun a => by simpa [total] using j a 0, fun h => by simpa [total] using j (B h) h⟩
  · rintro ⟨e,t⟩ a h
    simp [total,e,t]

theorem locked (E : V →ₗ[ℝ] ℝ) (T : H →ₗ[ℝ] ℝ) (B P : H →ₗ[ℝ] V) :
    (∀ h, total E T B (P h) h = 0) ↔ ∀ h, T h = E (B h - P h) := by
  simp only [total,map_sub]
  exact forall_congr' (fun h => by constructor <;> intro k <;> linarith)

theorem obstruction (E F : V →ₗ[ℝ] ℝ) (T S : H →ₗ[ℝ] ℝ) (B : H →ₗ[ℝ] V)
    (a : V) (gap : E a - F a = 1/2) : ¬ ∀ v h, total E T B v h = total F S B v h := by
  intro eq
  have e := eq a 0
  simp [total] at e
  linarith


/- Lowered connection change at either Levi-Civita step.
   Q i j k has derivative direction j. D j i k is ∇ⱼ hᵢₖ. -/
theorem koszul {J : Type*} (Q D : J → J → J → ℝ)
    (torsion : ∀ i j k, Q i j k = Q i k j)
    (compat : ∀ i j k, D j i k = Q i j k + Q k j i)
    (i j k : J) :
    Q i j k = (D j i k + D k i j - D i j k) / 2 := by
  rw [compat, compat, compat]
  linarith [torsion i j k, torsion j i k, torsion k i j]

theorem spinSkew (q r a b d : ℝ) (compat : d = q + r) (frame : d = a + b) :
    (q-a) + (r-b) = 0 := by linarith

/- Shear of the vertical contact forms at a fixed fiber metric.
   At the observed point, the lowered connection variation uses the
   very same metric as the fiber. -/
theorem contact (q r d : ℝ) (compat : d = q+r) :
    -q-r = -d := by linarith

theorem shear (v w a b t : ℝ) :
    (v+t*a)*(w+t*b) = v*w + t*(a*w+v*b) + t^2*a*b ∧
    (v+t*a)-t*a = v := by
  constructor <;> ring

def crossOnly (h : Mat) (vertical : I → Prop) : Prop :=
  ∀ i j, (vertical i ↔ vertical j) → h i j = 0

theorem shearVolume (s : Vec) (h : Mat) (vertical : I → Prop)
    (cross : crossOnly h vertical) (t : ℝ) :
    (∏ i, coframe s h i i t) = 1 ∧ (∑ i, s i * h i i / 2) = 0 := by
  have zero (i : I) := cross i i Iff.rfl
  simp [coframe,shift,zero]

theorem noDilation (s : Vec) (h : Mat) (vertical : I → Prop)
    (cross : crossOnly h vertical) (r : ℝ)
    (diag : ∀ i, h i i = r * s i) (unit : s 0 ≠ 0) : r = 0 := by
  exact (mul_eq_zero.mp ((diag 0).symm.trans (cross 0 0 Iff.rfl))).resolve_right unit

#print axioms koszul
#print axioms spinSkew
#print axioms contact
#print axioms shear
#print axioms shearVolume
#print axioms noDilation


/- Cyclic adjoint of twice the Levi-Civita response. When J and D
   are symmetric in their final pair, D is the derivative of the
   base test and J the raised current after integration over a fiber. -/
theorem rotateSum {N : Type*} [Fintype N] (f : N → N → N → ℝ) :
    (∑ i, ∑ j, ∑ k, f j k i) = ∑ i, ∑ j, ∑ k, f i j k := by
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl ?_
  intro i _
  exact Finset.sum_comm

theorem projected {N : Type*} [Fintype N] (J D : N → N → N → ℝ) :
    (∑ i, ∑ j, ∑ k, J i j k * (D j k i + D k i j - D i j k)) =
    ∑ i, ∑ j, ∑ k, (J j k i + J k i j - J i j k) * D i j k := by
  have a := rotateSum (fun i j k => J k i j * D i j k)
  have b := rotateSum (fun i j k => J i j k * D k i j)
  simp only [mul_add,mul_sub,sub_mul,add_mul,Finset.sum_add_distrib,Finset.sum_sub_distrib]
  linarith

#print axioms rotateSum
#print axioms projected

/- Integrated terms A,B,C,M include their numerical factors. -/
def scaled (A B C M r t : ℝ) :=
  r^11*(t*A + t^2*B + t^3*C) + r^12*t^2*M

theorem dilation (A B C M : ℝ) :
    HasDerivAt (fun r => scaled A B C M r 1) (11*(A+B+C)+12*M) 1 ∧
    HasDerivAt (fun t => scaled A B C M 1 t) (A+2*B+3*C+2*M) 1 := by
  have d := hasDerivAt_id' (1:ℝ)
  constructor
  · convert (((d.pow 11).mul_const (A+B+C)).add ((d.pow 12).mul_const M)) using 1
    · funext r
      simp [scaled]
    · norm_num
  · convert ((((d.mul_const A).add ((d.pow 2).mul_const B)).add
      ((d.pow 3).mul_const C)).add ((d.pow 2).mul_const M)) using 1
    · funext t
      simp [scaled]
    · norm_num

theorem traceTest (A B C M : ℝ) (g : 11*(A+B+C)+12*M = 0)
    (u : A+2*B+3*C+2*M = 0) :
    C = A+2*M/11 ∧ B = -2*A-14*M/11 ∧ A+B+C+M = -M/11 := by
  constructor
  · linarith
  constructor <;> linarith

theorem flatTest (B M : ℝ) (g : 11*B+12*M = 0)
    (u : 2*B+2*M = 0) : B = 0 ∧ M = 0 := by
  constructor <;> linarith

theorem gapScale (r : ℝ) (hr : 0 < r) :
    r^11 * (-3/2) - r^11 * (-2) = r^11 / 2 ∧
    r^11 * (-1/2) - r^11 * (-1) = r^11 / 2 ∧ 0 < r^11/2 := by
  refine ⟨by ring, by ring, ?_⟩
  positivity

#print axioms finiteJet
#print axioms realize
#print axioms metricJet
#print axioms inverseJet
#print axioms raised
#print axioms volumeJet
#print axioms densityJet
#print axioms curvatureJet
#print axioms loadJet
#print axioms independent
#print axioms locked
#print axioms obstruction
#print axioms dilation
#print axioms traceTest
#print axioms flatTest
#print axioms gapScale
end
end StarWarp.Metric
