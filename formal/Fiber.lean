import Mathlib.Tactic
import Mathlib.MeasureTheory.Integral.Bochner.Basic

namespace StarWarp.Fiber
noncomputable section
open MeasureTheory

/- Coordinates of a symmetric covariant tensor in a frame with
   p = diag(1,-1,-1,-1). No nondegeneracy needed for the support test. -/
structure Form where
  tt : ℝ
  tx : ℝ
  ty : ℝ
  tz : ℝ
  xx : ℝ
  yy : ℝ
  zz : ℝ
  xy : ℝ
  xz : ℝ
  yz : ℝ

def evalN (y : Form) (a b c : ℝ) :=
  y.tt + 2*(a*y.tx+b*y.ty+c*y.tz) + a^2*y.xx + b^2*y.yy + c^2*y.zz +
    2*(a*b*y.xy+a*c*y.xz+b*c*y.yz)

def ray (y : Form) : Prop :=
  y.tx = 0 ∧ y.ty = 0 ∧ y.tz = 0 ∧ y.xx = -y.tt ∧ y.yy = -y.tt ∧
  y.zz = -y.tt ∧ y.xy = 0 ∧ y.xz = 0 ∧ y.yz = 0

def test (t : ℝ) := t^2/(1+t^2)

theorem boost (t x : ℝ) :
    ((5*t+3*x)/4)^2 - ((3*t+5*x)/4)^2 = t^2-x^2 ∧
    (5*t+3*t)/4 = 2*t ∧ (3*t+5*t)/4 = 2*t := by
  constructor
  · ring
  · constructor <;> ring

theorem bounded (t : ℝ) : 0 ≤ test t ∧ test t < 1 := by
  unfold test
  exact ⟨by positivity, (div_lt_one (by positivity)).mpr (by linarith)⟩

theorem monotoneTest (t : ℝ) : test t ≤ test (4*t) ∧
    (test t = test (4*t) → t = 0) := by
  have a : 0 < 1+t^2 := by positivity
  have b : 0 < 1+(4*t)^2 := by positivity
  unfold test
  rw [div_le_div_iff₀ a b, div_eq_div_iff a.ne' b.ne']
  constructor
  · nlinarith [sq_nonneg t]
  · intro e
    nlinarith [sq_nonneg t]

variable {Ω : Type*} [MeasurableSpace Ω]

def fixed (μ : Measure Ω) (t : Ω → ℝ) : Prop :=
  Integrable (fun y => test (t y)) μ ∧ Integrable (fun y => test (4*t y)) μ ∧
    (∫ y, test (t y) ∂μ) = ∫ y, test (4*t y) ∂μ

theorem supported {μ : Measure Ω} {t : Ω → ℝ} (hf : fixed μ t) :
    ∀ᵐ y ∂μ, t y = 0 := by
  obtain ⟨hi,hj,he⟩ := hf
  have e := (integral_eq_iff_of_ae_le hi hj
    (Filter.Eventually.of_forall (fun y => (monotoneTest (t y)).1))).mp he
  filter_upwards [e] with y hy
  exact (monotoneTest (t y)).2 hy

theorem axial (a b c : ℝ) (hp : a+2*b+c = 0) (hn : a-2*b+c = 0) :
    b = 0 ∧ c = -a := by constructor <;> linarith

theorem supportRay (μ : Measure Ω) (Y : Ω → Form)
    (inv : ∀ a b c : ℝ, a^2+b^2+c^2 = 1 →
      fixed μ (fun y => evalN (Y y) a b c)) :
    ∀ᵐ y ∂μ, ray (Y y) := by
  filter_upwards [supported (inv 1 0 0 (by norm_num)), supported (inv (-1) 0 0 (by norm_num)),
    supported (inv 0 1 0 (by norm_num)), supported (inv 0 (-1) 0 (by norm_num)),
    supported (inv 0 0 1 (by norm_num)), supported (inv 0 0 (-1) (by norm_num)),
    supported (inv (3/5) (4/5) 0 (by norm_num)),
    supported (inv (3/5) 0 (4/5) (by norm_num)),
    supported (inv 0 (3/5) (4/5) (by norm_num))]
    with y ax bx ay by' az bz hxy hxz hyz
  simp only [evalN] at ax bx ay by' az bz hxy hxz hyz
  have x := axial (Y y).tt (Y y).tx (Y y).xx (by linarith only [ax]) (by linarith only [bx])
  have v := axial (Y y).tt (Y y).ty (Y y).yy (by linarith only [ay]) (by linarith only [by'])
  have z := axial (Y y).tt (Y y).tz (Y y).zz (by linarith only [az]) (by linarith only [bz])
  exact ⟨x.1,v.1,z.1,x.2,v.2,z.2,by linarith only [hxy,x.1,v.1,x.2,v.2],
    by linarith only [hxz,x.1,z.1,x.2,z.2],by linarith only [hyz,v.1,z.1,v.2,z.2]⟩

theorem boostFixed (μ : Measure Ω) [IsFiniteMeasure μ] (t : Ω → ℝ)
    (ht : Measurable t) (g : Ω → Ω) (hg : MeasurePreserving g μ μ)
    (scale : ∀ y, t (g y) = 4*t y) : fixed μ t := by
  have hm : Measurable test := by unfold test; fun_prop
  have hint (u : Ω → ℝ) (hu : Measurable u) : Integrable (fun y => test (u y)) μ := by
    refine (integrable_const (1:ℝ)).mono' (hm.comp hu).aestronglyMeasurable ?_
    exact Filter.Eventually.of_forall fun y => by
      rw [Real.norm_eq_abs,abs_of_nonneg (bounded (u y)).1]
      exact (bounded (u y)).2.le
  refine ⟨hint t ht, hint (fun y => 4*t y) (by fun_prop), ?_⟩
  have h := integral_map (μ := μ) hg.measurable.aemeasurable
    (f := fun z => test (t z)) (hm.comp ht).aestronglyMeasurable
  simp only [hg.map_eq,scale] at h
  exact h

theorem noDiffuse (μ : Measure Ω) [IsProbabilityMeasure μ] (Y : Ω → Form)
    (inv : ∀ a b c : ℝ, a^2+b^2+c^2 = 1 →
      Measurable (fun y => evalN (Y y) a b c) ∧
      ∃ g : Ω → Ω, MeasurePreserving g μ μ ∧
        ∀ y, evalN (Y (g y)) a b c = 4 * evalN (Y y) a b c)
    (diffuse : ∀ᵐ y ∂μ, ¬ray (Y y)) : False := by
  have hr : ∀ᵐ y ∂μ, ray (Y y) := by
    apply supportRay
    intro a b c hu
    obtain ⟨ht,g,hg,hs⟩ := inv a b c hu
    exact boostFixed μ _ ht g hg hs
  obtain ⟨y,hy,hn⟩ := (hr.and diffuse).exists
  exact hn hy

/- Scaling a ten-component chart by two multiplies |det y| by 16.
   The combined 14-dimensional volume has density proportional to |det y|⁻². -/
theorem scaleFactor (d : ℝ) (hd : d ≠ 0) :
    2^10 * (1/(2^4*d)^2) = 4*(1/d^2) := by
  field_simp
  ring

theorem unboundedBands (mass bound : ℝ) (hm : 0 < mass) :
    ¬ ∀ n : ℕ, 4^n * mass ≤ bound := by
  intro h
  obtain ⟨n,hn⟩ := pow_unbounded_of_one_lt (bound/mass) (by norm_num : (1:ℝ) < 4)
  exact (not_lt.mpr (h n)) ((div_lt_iff₀ hm).mp hn)

abbrev I := Fin 4
abbrev Pair := I → I → ℝ
abbrev Vector := I → ℝ
abbrev Current := I → I → I → ℝ

/- Inverse-metric current with normalized scalar profile f on the fiber.
   h is the inverse base metric, Y the metric field, Z its inverse. -/
def response (f : Ω → ℝ) (ρ : ℝ) (X : Vector) (Z : Ω → Pair)
    (y : Ω) (i a b : I) := ρ*X i*f y*Z y a b

def raised (μ : Measure Ω) (h : Pair) (Y : Ω → Pair)
    (r : Ω → Current) (k i a : I) :=
  -(∫ y, ∑ d, h k d * (∑ b, (r y i a b + r y a i b)*Y y d b) ∂μ)

def projected (J : Current) (i j k : I) :=
  (J j k i + J k i j - J i j k)/2

theorem contract (Y Z : Pair) (x v : ℝ)
    (inv : ∀ d a, (∑ b, Z a b * Y d b) = if d = a then 1 else 0)
    (i a d : I) :
    (∑ b, (x * Z a b + v * Z i b)*Y d b) =
      x * (if d = a then 1 else 0) + v * (if d = i then 1 else 0) := by
  simp only [add_mul,Finset.sum_add_distrib,mul_assoc,← Finset.mul_sum,inv]

theorem integrated (μ : Measure Ω) (h : Pair) (Y Z : Ω → Pair) (f : Ω → ℝ)
    (ρ : ℝ) (X : Vector) (hf : (∫ y, f y ∂μ) = 1)
    (inv : ∀ y d a, (∑ b, Z y a b * Y y d b) = if d = a then 1 else 0)
    (k i a : I) :
    raised μ h Y (response f ρ X Z) k i a = -ρ*(X i*h k a+X a*h k i) := by
  have e (y : Ω) :
      (∑ d, h k d * (∑ b, (response f ρ X Z y i a b + response f ρ X Z y a i b)*Y y d b)) =
        (ρ*(X i*h k a+X a*h k i))*f y := by
    unfold response
    simp_rw [contract (Y y) (Z y) _ _ (inv y)]
    simp [mul_add,mul_ite,Finset.sum_add_distrib]
    ring
  unfold raised
  simp_rw [e]
  rw [integral_const_mul, hf]
  ring

theorem reduce (μ : Measure Ω) (h : Pair) (Y Z : Ω → Pair) (f : Ω → ℝ)
    (ρ : ℝ) (X : Vector) (hf : (∫ y, f y ∂μ) = 1)
    (inv : ∀ y d a, (∑ b, Z y a b * Y y d b) = if d = a then 1 else 0)
    (sym : ∀ i j, h i j = h j i) (i j k : I) :
    projected (raised μ h Y (response f ρ X Z)) i j k = -ρ*X i*h j k := by
  unfold projected
  rw [integrated μ h Y Z f ρ X hf inv, integrated μ h Y Z f ρ X hf inv,
    integrated μ h Y Z f ρ X hf inv, sym k j,sym k i,sym j i]
  ring

theorem normalFrame (h : Pair) (dh : I → Pair) (r : ℝ) (dr X : Vector) (dX : Pair)
    (parallel : ∀ i j k, dh i j k = 0) (unit : h 0 0 = 1) :
    (∀ j k, (∑ i, (-(dr i*X i + r*dX i i)*h j k - r*X i*dh i j k)) = 0) ↔
      (∑ i, (dr i*X i + r*dX i i)) = 0 := by
  simp only [parallel,mul_zero,sub_zero,← Finset.sum_mul,Finset.sum_neg_distrib]
  constructor
  · intro e
    simpa [unit] using e 0 0
  · intro e
    simp [e]

theorem normalize (μ : Measure Ω) (g : Ω → ℝ)
    (hp : 0 < ∫ y, g y ∂μ) :
    (∫ y, (∫ z, g z ∂μ)⁻¹*g y ∂μ) = 1 := by
  rw [integral_const_mul,inv_mul_cancel₀ hp.ne']

theorem currentJet (r x h : ℝ → ℝ) (t a b c : ℝ) (dr : HasDerivAt r a t)
    (dx : HasDerivAt x b t) (dh : HasDerivAt h c t) :
    HasDerivAt (fun u => -r u*x u*h u)
      (-(a*x t + r t*b)*h t - r t*x t*c) t := by
  convert (dr.neg.mul dx).mul dh using 1
  simp only [Pi.mul_apply,Pi.neg_apply]
  ring

/- A traveling density f(t-x) with transport speed v. -/
theorem wave (f : ℝ → ℝ) (t x v d : ℝ) (hf : HasDerivAt f d (t-x)) :
    deriv (fun s => f (s-x)) t + deriv (fun s => v*f (t-s)) x = (1-v)*d := by
  have a : HasDerivAt (fun s => f (s-x)) d t := by
    simpa only [Function.comp_def,mul_one] using hf.comp t ((hasDerivAt_id' t).sub_const x)
  have b : HasDerivAt (fun s => v*f (t-s)) (v*(d*(-1))) x :=
    (hf.comp x ((hasDerivAt_id' x).const_sub t)).const_mul v
  rw [a.deriv,b.deriv]
  ring

theorem control (v d : ℝ) (hd : d ≠ 0) : (1-v)*d = 0 ↔ v = 1 := by
  rw [mul_eq_zero,or_iff_left hd,sub_eq_zero,eq_comm]

/- The quadratic pairing with combined coefficient c. In a moving
   splitting its horizontal components change by minus the vertical
   one-form applied to the coframe displacement. -/
theorem massJet (c z x y u v : ℝ) :
    HasDerivAt (fun t => c*z/2*(x-t*u)*(y-t*v))
      (-(c*z/2)*(u*y+x*v)) 0 := by
  have t := hasDerivAt_id' (0:ℝ)
  convert ((((t.mul_const u).const_sub x).const_mul (c*z/2)).mul
    ((t.mul_const v).const_sub y)) using 1
  ring

theorem massSum (c : ℝ) (Z : Pair) (x u : Vector) (sym : ∀ i j, Z i j = Z j i) :
    (∑ i, ∑ j, -(c*Z i j/2)*(u i*x j+x i*u j)) =
      ∑ i, -c*u i*(∑ j, Z i j*x j) := by
  have h : (∑ i, ∑ j, -(c*Z i j/2)*(x i*u j)) =
      ∑ i, ∑ j, -(c*Z i j/2)*(u i*x j) := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [sym j i,mul_comm (x j)]
  simp only [mul_add,Finset.sum_add_distrib,h]
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← Finset.sum_add_distrib,Finset.mul_sum]
  exact Finset.sum_congr rfl fun j _ => by ring

theorem massTrace (c F ρ : ℝ) (X : Vector) (Y Z : Pair) (hc : c ≠ 0)
    (inv : ∀ i k, (∑ j, Z i j * Y k j) = if i = k then 1 else 0)
    (i a b : I) :
    -c * (∑ j, Z i j * (∑ k, Y k j * (X k * F))) * (-ρ*F*Z a b/c) =
      ρ*X i*F^2*Z a b := by
  have l : (∑ j, Z i j * (∑ k, Y k j * (X k * F))) = X i * F := by
    simp only [Finset.mul_sum,← mul_assoc (Z i _) (Y _ _) (X _ * F)]
    rw [Finset.sum_comm]
    simp [← Finset.sum_mul,inv]
  rw [l]
  field_simp

#print axioms massJet
#print axioms massSum
#print axioms massTrace
#print axioms normalize
#print axioms currentJet
#print axioms wave
#print axioms control
#print axioms boost
#print axioms bounded
#print axioms monotoneTest
#print axioms boostFixed
#print axioms noDiffuse
#print axioms supported
#print axioms axial
#print axioms supportRay
#print axioms scaleFactor
#print axioms unboundedBands
#print axioms contract
#print axioms integrated
#print axioms reduce
#print axioms normalFrame
end
end StarWarp.Fiber
