import Mathlib.Tactic
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

namespace StarWarp.Quadrupole
noncomputable section

/- Podolsky (18), (20), (21), zero cosmological term.
   b is the coefficient of r^2 in g_uq. The source is 4π n². -/
def shape (c q : ℝ) : ℝ := (1-q^2)*(1+c*(1-q^2))
def slope (c q : ℝ) : ℝ := -2*q*(1+2*c*(1-q^2))
def curvature (c q : ℝ) : ℝ := -2-4*c+12*c*q^2

def source (G b : ℝ → ℝ) (m dm q : ℝ) :=
  -deriv (fun x => G x * deriv (deriv (deriv G)) x) q / 8 +
    3*m*deriv (fun x => b x * G x) q / 2 - dm

theorem angular (c q : ℝ) :
    HasDerivAt (shape c) (slope c q) q ∧
    HasDerivAt (slope c) (curvature c q) q ∧
    HasDerivAt (curvature c) (24*c*q) q := by
  have d := hasDerivAt_id' q
  have w := (d.pow 2).const_sub (1 : ℝ)
  simp only [Pi.pow_apply] at w
  refine ⟨?_, ?_, ?_⟩
  · unfold shape slope
    convert w.mul ((w.const_mul c).const_add 1) using 1
    ring
  · unfold slope curvature
    convert (d.const_mul (-2)).mul ((w.const_mul (2*c)).const_add 1) using 1
    ring
  · unfold curvature
    convert ((d.pow 2).const_mul (12*c)).const_add (-2-4*c) using 1
    ring

theorem evaluate (c B D m dm q : ℝ) :
    source (shape c) (fun x => B-D*x) m dm q =
      -3*c*(shape c q + q*slope c q) +
      3*m*((B-D*q)*slope c q - D*shape c q)/2 - dm := by
  have d1 : deriv (shape c) = slope c := funext fun x => (angular c x).1.deriv
  have d2 : deriv (slope c) = curvature c := funext fun x => (angular c x).2.1.deriv
  have d3 : deriv (curvature c) = fun x => 24*c*x :=
    funext fun x => (angular c x).2.2.deriv
  have d := hasDerivAt_id' q
  have g := (angular c q).1
  unfold source
  have gd := (g.mul (d.const_mul (24*c))).deriv
  have db := (((d.const_mul D).const_sub B).mul g).deriv
  simp only [Pi.mul_def] at gd db
  rw [d1, d2, d3, gd, db]
  ring

/- At a round instant h=0, h_u=D forces b_q=-D. -/
theorem roundSlice (m S q : ℝ) (hm : 0 < m) :
    source (shape 0) (fun x => -2*S/(3*m)-2*S/(9*m)*x) m (-4*S/3) q =
      S*(1+q)^2 := by
  rw [evaluate]
  unfold shape slope
  field_simp
  ring

theorem rigidFails (m dm B S : ℝ)
    (h : ∀ q : ℝ, -1 ≤ q → q ≤ 1 →
      source (shape 0) (fun x => B-0*x) m dm q = S*(1+q)^2) :
    S = 0 := by
  have p := h 1 (by norm_num) (by norm_num)
  have n := h (-1) (by norm_num) (by norm_num)
  have z := h 0 (by norm_num) (by norm_num)
  rw [evaluate] at p n z
  unfold shape slope at p n z
  linarith

/- A non-round family on the open interval where mass is positive. -/
def loss (c : ℝ) := 12*c/(1-4*c)
def tilt (c : ℝ) := 2*c*(3-4*c)/(1-4*c)
def angularLaw (c q : ℝ) :=
  (1+q)^2*(3+3*c+4*c^2-(2*c+24*c^2)*q-5*c*(1-4*c)*q^2)/4

theorem massLaw (c M u : ℝ) :
    HasDerivAt (fun x => M-loss c*x) (-loss c) u := by
  simpa using (((hasDerivAt_id' u).const_mul (loss c)).const_sub M)

theorem regular (c q : ℝ) (hc : 0 < c) (hn : -1 < q) (hp : q < 1) :
    0 < shape c q ∧ shape c (-1) = 0 ∧ shape c 1 = 0 ∧
    slope c (-1) = 2 ∧ slope c 1 = -2 := by
  have hw : 0 < 1-q^2 := by nlinarith
  unfold shape slope
  refine ⟨by positivity, ?_, ?_, ?_, ?_⟩ <;> ring

theorem finiteSource (m c q : ℝ) (hm : 0 < m) (hc : c < 1/4) :
    source (shape c) (fun x => -tilt c/m-0*x) m (-loss c) q =
      loss c * angularLaw c q := by
  rw [evaluate]
  have h : 0 < 1-4*c := by linarith
  have t : tilt c * (1-4*c) = 2*c*(3-4*c) := div_mul_cancel₀ _ h.ne'
  have e : loss c * (1-4*c) = 12*c := div_mul_cancel₀ _ h.ne'
  rw [show 3*m*((-tilt c/m-0*q)*slope c q - 0*shape c q)/2 =
      -3*tilt c*slope c q/2 by field_simp; ring]
  apply mul_right_cancel₀ h.ne'
  unfold shape slope angularLaw
  linear_combination 3*q*(1+2*c*(1-q^2))*t +
    (1-(1+q)^2*(3+3*c+4*c^2-(2*c+24*c^2)*q-5*c*(1-4*c)*q^2)/4)*e

theorem positiveLaw (c q : ℝ) (hc : 0 < c) (hu : c < 1/4)
    (hn : -1 ≤ q) (hp : q ≤ 1) :
    0 < loss c ∧ 0 ≤ loss c * angularLaw c q := by
  have h : 0 < 1-4*c := by linarith
  have hl : 0 < loss c := by unfold loss; positivity
  have hw : 0 ≤ 1-q^2 := by nlinarith
  have hk : 0 < 3+3*c+4*c^2-(2*c+24*c^2)*q-5*c*(1-4*c)*q^2 := by
    have e : 3+3*c+4*c^2-(2*c+24*c^2)*q-5*c*(1-4*c)*q^2 =
        (3-4*c)+(2*c+24*c^2)*(1-q)+5*c*(1-4*c)*(1-q^2) := by ring
    rw [e]
    have : 0 < 3-4*c := by linarith
    have : 0 ≤ 1-q := by linarith
    positivity
  unfold angularLaw
  exact ⟨hl, by positivity⟩

theorem shapeLimit (q : ℝ) :
    Filter.Tendsto (fun c => angularLaw c q) (nhds 0) (nhds (3*(1+q)^2/4)) ∧
    Filter.Tendsto loss (nhds 0) (nhds 0) := by
  have h : Continuous (fun c => angularLaw c q) := by unfold angularLaw; fun_prop
  have hl : ContinuousAt loss 0 := by unfold loss; fun_prop (disch := norm_num)
  have h0 : angularLaw 0 q = 3*(1+q)^2/4 := by unfold angularLaw; ring
  have hl0 : loss 0 = 0 := by norm_num [loss]
  constructor
  · rw [← h0]
    exact h.continuousAt.tendsto
  · simpa only [hl0] using hl.tendsto

theorem polynomial (A B C D E F : ℝ) :
    (∫ q in (-1 : ℝ)..1, A+B*q+C*q^2+D*q^3+E*q^4+F*q^5) = 2*A+2*C/3+2*E/5 := by
  let f := fun x : ℝ => A*x+B/2*x^2+C/3*x^3+D/4*x^4+E/5*x^5+F/6*x^6
  have hd : ∀ x : ℝ, HasDerivAt f (A+B*x+C*x^2+D*x^3+E*x^4+F*x^5) x := by
    intro x
    have d := hasDerivAt_id' x
    convert (((((d.const_mul A).add ((d.pow 2).const_mul (B/2))).add
      ((d.pow 3).const_mul (C/3))).add ((d.pow 4).const_mul (D/4))).add
      ((d.pow 5).const_mul (E/5))).add ((d.pow 6).const_mul (F/6)) using 1
    ring
  have hc : Continuous (fun x : ℝ => A+B*x+C*x^2+D*x^3+E*x^4+F*x^5) := by fun_prop
  have hi := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (f := f) (f' := fun x : ℝ => A+B*x+C*x^2+D*x^3+E*x^4+F*x^5)
    (a := -1) (b := 1) (fun x _ => hd x) (hc.intervalIntegrable _ _)
  rw [hi]
  unfold f
  ring

def firstMoment (c : ℝ) := (3-4*c)*(5+4*c)/30

theorem moments (c : ℝ) :
    (∫ q in (-1 : ℝ)..1, angularLaw c q) = 2 ∧
    (∫ q in (-1 : ℝ)..1, q * angularLaw c q) = 2 * firstMoment c := by
  let A := c^2+3*c/4+3/4
  let B := -4*c^2+c+3/2
  let C := -6*c^2-3*c/2+3/4
  let D := 4*c^2-3*c
  let E := 5*c^2-5*c/4
  have e : angularLaw c = fun q => A+B*q+C*q^2+D*q^3+E*q^4+0*q^5 := by
    funext q
    unfold angularLaw A B C D E
    ring
  have p : (fun q => q * angularLaw c q) =
      fun q => 0+A*q+B*q^2+C*q^3+D*q^4+E*q^5 := by
    funext q
    unfold angularLaw A B C D E
    ring
  constructor
  · rw [e, polynomial]
    unfold A C E
    ring
  · rw [p, polynomial]
    unfold firstMoment B D
    ring

theorem window (c : ℝ) (hc : 0 < c) (hu : c < 1/4) :
    2/5 < firstMoment c ∧ firstMoment c < 1/2 := by
  unfold firstMoment
  constructor <;> nlinarith

#print axioms angular
#print axioms evaluate
#print axioms roundSlice
#print axioms rigidFails
#print axioms massLaw
#print axioms regular
#print axioms finiteSource
#print axioms positiveLaw
#print axioms shapeLimit
#print axioms polynomial
#print axioms moments
#print axioms window

end
end StarWarp.Quadrupole
