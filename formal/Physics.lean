import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace StarWarp.Physics
open Matrix

/-- K and L represent the branches and their duals. For a quantum channel
    specialize L to the adjoints. Only completeness is needed for this identity. -/
theorem channelTrace {n α : Type} [Fintype n] [DecidableEq n]
    {R : Type} [CommRing R] (s : Finset α) (K L : α → Matrix n n R)
    (ρ : Matrix n n R) (complete : ∑ i ∈ s, L i * K i = 1) :
    trace (∑ i ∈ s, K i * ρ * L i) = trace ρ := by
  rw [trace_sum]
  have cyc (i : α) := trace_mul_cycle (K i) ρ (L i)
  simp_rw [cyc]
  rw [← trace_sum, ← Finset.sum_mul, complete, one_mul]

/-- Diagonal bilinear form evaluated twice on one vector in an orthonormal frame. -/
def contract (a b c d t x y z : ℚ) : ℚ :=
  a*t^2 + b*x^2 + c*y^2 + d*z^2

def metric := contract (-1) 1 1 1
def stress := contract 1 (-2) 0 0

theorem observerCounterexample :
    0 < stress 1 0 0 0 ∧ metric 1 1 0 0 = 0 ∧ stress 1 1 0 0 = -1 ∧
    metric (5/3) (4/3) 0 0 = -1 ∧ stress (5/3) (4/3) 0 0 = -7/9 := by
  norm_num [stress, metric, contract]

/-- Unit-lapse axial line element with shift v*f, using c=1. -/
noncomputable def clockSq (u v f : ℝ) := 1 - (u - v*f)^2

/-- Tangent of the relative coordinate along the prescribed centre curve. -/
theorem centreCurve (x centre : ℝ → ℝ) (t v : ℝ)
    (hx : HasDerivAt x v t) (hc : HasDerivAt centre v t) :
    HasDerivAt (fun s => x s - centre s) 0 t ∧ clockSq v v 1 = 1 := by
  exact ⟨by simpa using hx.sub hc, by simp [clockSq]⟩

theorem unitRate (u v f : ℝ) : clockSq u v f = 1 ↔ u = v*f := by
  simp [clockSq, sub_eq_self, sub_eq_zero]

/-- Equal signal speed u in each sender frame, unit initial separation,
    instantaneous response. β is frame speed. -/
noncomputable def returnTime (u β : ℝ) :=
  (2*u - β*(1+u^2)) / (u-β)^2

theorem causalBoundary (u β : ℝ) (hu : 1 < u) (hb : β < 1) :
    returnTime u β < 0 ↔ 2*u / (1+u^2) < β := by
  have hd : 0 < (u-β)^2 := pow_pos (by linarith) _
  have hp : 0 < 1+u^2 := by linarith [sq_nonneg u]
  unfold returnTime
  rw [div_lt_iff₀ hd, div_lt_iff₀ hp]
  simp only [zero_mul, sub_lt_zero]

theorem antiTelephone : returnTime 2 (9/10) = -50/121 := by
  norm_num [returnTime]

/-- Trace reversal in four dimensions preserves null contractions.
    In an orthonormal frame the Lorentz trace is -a+b+c+d. -/
theorem traceReversal (a b c d t x y z : ℚ) (hk : metric t x y z = 0) :
    let τ := -a+b+c+d
    contract (a+τ/2) (b-τ/2) (c-τ/2) (d-τ/2) t x y z =
      contract a b c d t x y z := by
  dsimp only
  have correction := congrArg (fun q : ℚ => ((-a+b+c+d)/2)*q) hk
  unfold metric contract at correction
  unfold contract
  dsimp at correction
  linarith

#print axioms channelTrace
#print axioms observerCounterexample
#print axioms centreCurve
#print axioms unitRate
#print axioms causalBoundary
#print axioms antiTelephone
#print axioms traceReversal
end StarWarp.Physics

/- SWG-F-0053. Static spherical inputs only. See docs/Verlinde.md. -/
namespace StarWarp.Verlinde
noncomputable section

/-- Screen normalization after rescaling temperature to acceleration units. -/
theorem screenForce (α β θ G M m r F : ℝ)
    (screen : β * θ * r^2 = G*M) (force : F = α*m*θ) :
    β * r^2 * F = α * G * M * m := by
  rw [force]
  linear_combination α*m*screen

/-- A cumulative upper bound does not imply the corresponding slope bound. -/
theorem cumulativeControl :
    (∀ x : ℝ, 0 ≤ x → x ≤ 1 → x*x ≤ x) ∧
    deriv (fun x : ℝ => x*x) (3/4) > deriv (fun x : ℝ => x) (3/4) := by
  constructor
  · intro x lo hi
    calc
      x*x ≤ x*1 := mul_le_mul_of_nonneg_left hi lo
      _ = x := mul_one x
  · have d := hasDerivAt_id' (3/4 : ℝ)
    have q : HasDerivAt (fun x : ℝ => x*x) (3/2) (3/4) := by
      convert d.fun_mul d using 1
      norm_num
    rw [q.deriv, d.deriv]
    norm_num

/-- At a regular radius the first derivative of the saturated right side
    determines the integrand. The fundamental theorem input is explicit. -/
theorem saturatedResponse (b : ℝ → ℝ) (r p G D a : ℝ)
    (db : HasDerivAt b p r)
    (sat : HasDerivAt (fun x => a * (x * b x)) (G*D^2/r^2) r) :
    G*D^2/r^2 = a * (b r + r*p) := by
  have d := ((hasDerivAt_id' r).mul db).const_mul a
  simpa only [one_mul] using sat.unique d

/-- The extra contribution is four times as large in squared units for
    a uniform interior as for an equal enclosed mass in vacuum. -/
theorem coreContrast (M r p : ℝ) (uniform : r*p = 3*M) :
    M + r*p = 4*(M + r*0) := by
  rw [uniform]
  ring

def stepMass (t : ℝ) := 3*t^2 - 2*t^3
def wallResponse (w t : ℝ) :=
  (1+w*t)^2 * (1 + stepMass t + (1+w*t)*(6*t*(1-t))/w)

theorem stepSlope (t : ℝ) : HasDerivAt stepMass (6*t*(1-t)) t := by
  have d := hasDerivAt_id' t
  unfold stepMass
  convert ((d.pow 2).const_mul 3).sub ((d.pow 3).const_mul 2) using 1
  ring

theorem stepIncreasing (t : ℝ) (lo : 0 ≤ t) (hi : t ≤ 1) :
    0 ≤ deriv stepMass t := by
  rw [(stepSlope t).deriv]
  exact mul_nonneg (by positivity) (sub_nonneg.mpr hi)

theorem wallGap (w : ℝ) (hw : 0 < w) :
    16*w*(wallResponse w (1/2) - wallResponse w 1) =
      7 + (1-w)*(23*w^2+45*w+17) := by
  unfold wallResponse stepMass
  field_simp
  ring

theorem wallDrop (w : ℝ) (hw : 0 < w) (hi : w ≤ 1) :
    wallResponse w 1 < wallResponse w (1/2) := by
  have pos : 0 ≤ (1-w)*(23*w^2+45*w+17) :=
    mul_nonneg (sub_nonneg.mpr hi) (by positivity)
  by_contra! h
  have neg := mul_nonpos_of_nonneg_of_nonpos
    (show 0 ≤ 16*w by positivity) (sub_nonpos.mpr h)
  linarith [wallGap w hw]

theorem noPositiveMassProfile (w : ℝ) (hw : 0 < w) (hi : w ≤ 1)
    (mid edge : ℝ) (hm : 0 ≤ mid) (he : mid ≤ edge)
    (m : mid^2 = wallResponse w (1/2)) (e : edge^2 = wallResponse w 1) : False := by
  have k := wallDrop w hw hi
  rw [← m, ← e] at k
  exact (not_lt_of_ge (pow_le_pow_left₀ hm he 2)) k

theorem constantMassControl (w : ℝ) (hw : 0 < w) :
    2*(1+w/2)^2 < 2*(1+w)^2 := by
  nlinarith [sq_nonneg w]

#print axioms screenForce
#print axioms cumulativeControl
#print axioms saturatedResponse
#print axioms coreContrast
#print axioms stepSlope
#print axioms stepIncreasing
#print axioms wallGap
#print axioms wallDrop
#print axioms noPositiveMassProfile
#print axioms constantMassControl

/- The Navarro–Frenk–White profile here describes the apparent excess mass.
   The inverse formula uses the equality in Verlinde (7.40). -/
def nfwMass (x : ℝ) := Real.log (1+x) - x/(1+x)

def nfwPrimitive (x : ℝ) :=
  x/(1+x) - Real.log (1+x) * Real.log (1+x) / x

def nfwBaryon (x : ℝ) := nfwPrimitive x / x

def nfwSign (x L : ℝ) := 2*L^2/x - 2*L/(1+x) - (x/(1+x))^2

theorem nfwPrimitiveJet (x : ℝ) (hx : 0 < x) :
    HasDerivAt nfwPrimitive (nfwMass x ^ 2 / x^2) x := by
  have h : 1 + x ≠ 0 := by positivity
  have d := hasDerivAt_id' x
  have t : HasDerivAt (fun y : ℝ => 1+y) 1 x := d.const_add 1
  have l : HasDerivAt (fun y : ℝ => Real.log (1+y)) (1/(1+x)) x := t.log h
  have alg (u : ℝ) :
      (u - x/(1+x))^2 / x^2 =
        (1*(1+x)-x*1)/(1+x)^2 -
        ((1/(1+x)*u + u*(1/(1+x)))*x - u*u*1)/x^2 := by
    field_simp
    ring
  unfold nfwMass
  rw [alg (Real.log (1+x))]
  exact (d.fun_div t h).fun_sub ((l.fun_mul l).fun_div d hx.ne')

theorem nfwPrimitiveBounds (x : ℝ) (hx : 0 < x) :
    -x ≤ nfwPrimitive x ∧ nfwPrimitive x ≤ x := by
  have lo : 0 ≤ Real.log (1+x) := Real.log_nonneg (by linarith)
  have hi : Real.log (1+x) ≤ x := by
    linarith [Real.log_le_sub_one_of_pos (show 0 < 1+x by positivity)]
  have h : Real.log (1+x) * Real.log (1+x) / x ≤ x :=
    (div_le_iff₀ hx).mpr (mul_self_le_mul_self lo hi)
  have k : x/(1+x) ≤ x := by
    rw [div_le_iff₀ (by positivity)]
    nlinarith [sq_nonneg x]
  unfold nfwPrimitive
  constructor
  · linarith [show 0 ≤ x/(1+x) by positivity]
  · linarith [show 0 ≤ Real.log (1+x) * Real.log (1+x) / x by positivity]

theorem nfwSlope (x : ℝ) (hx : 0 < x) :
    HasDerivAt nfwBaryon (nfwSign x (Real.log (1+x)) / x^2) x := by
  have alg : nfwSign x (Real.log (1+x)) / x^2 =
      (nfwMass x ^ 2 / x^2 * x - nfwPrimitive x * 1) / x^2 := by
    unfold nfwMass nfwSign nfwPrimitive
    field_simp
    ring
  rw [alg]
  exact (nfwPrimitiveJet x hx).fun_div (hasDerivAt_id' x) hx.ne'

theorem nfwMargins (u : ℝ) (lo : 69/100 < u) (hi : u < 7/10) :
    171/10000 < nfwSign 3 (2*u) ∧ nfwSign 7 (3*u) < -(49/1600) := by
  unfold nfwSign
  constructor
  · nlinarith [sq_nonneg (u-69/100)]
  · nlinarith [mul_pos (sub_pos.mpr hi) (sub_pos.mpr lo)]

theorem nfwDerivativeSigns :
    0 < deriv nfwBaryon 3 ∧ deriv nfwBaryon 7 < 0 := by
  have lo : 69/100 < Real.log 2 := by
    have p : (139/138 : ℝ)^96 < 2 := by norm_num
    have l := Real.log_lt_log (by positivity) p
    have b := Real.log_le_sub_one_of_pos (show (0:ℝ) < (139/138 : ℝ)⁻¹ by norm_num)
    rw [Real.log_pow] at l
    rw [Real.log_inv] at b
    norm_num at l b
    linarith
  have hi : Real.log 2 < 7/10 := by
    have p : (2 : ℝ) < (144/143 : ℝ)^100 := by norm_num
    have l := Real.log_lt_log (by norm_num) p
    have b := Real.log_le_sub_one_of_pos (show (0:ℝ) < 144/143 by norm_num)
    rw [Real.log_pow] at l
    norm_num at l b
    linarith
  have bounds := nfwMargins (Real.log 2) lo hi
  have four : Real.log (1+3) = 2 * Real.log 2 := by
    have h := Real.log_pow (2 : ℝ) 2
    norm_num at h ⊢
    exact h
  have eight : Real.log (1+7) = 3 * Real.log 2 := by
    have h := Real.log_pow (2 : ℝ) 3
    norm_num at h ⊢
    exact h
  rw [(nfwSlope 3 (by norm_num)).deriv, (nfwSlope 7 (by norm_num)).deriv, four, eight]
  constructor
  · exact div_pos (lt_trans (by norm_num) bounds.1) (by norm_num)
  · exact div_neg_of_neg_of_pos (lt_trans bounds.2 (by norm_num)) (by norm_num)

theorem nfwDensityAtSeven (ρ : ℝ)
    (link : deriv nfwBaryon 7 = 4 * Real.pi * 7^2 * ρ) : ρ < 0 := by
  by_contra! h
  have d := nfwDerivativeSigns.2
  rw [link] at d
  exact (not_lt_of_ge (by positivity)) d

#print axioms nfwPrimitiveJet
#print axioms nfwPrimitiveBounds
#print axioms nfwSlope
#print axioms nfwMargins
#print axioms nfwDerivativeSigns
#print axioms nfwDensityAtSeven

end
end StarWarp.Verlinde

/- SWG-EG-02. Local scalar completion test in docs/EGTest.md. -/
namespace StarWarp.EGTest

/-- Derivative of the enclosed source. k is 4 pi in this statement. -/
theorem sourceJet (M ρ : ℝ → ℝ) (r k d b : ℝ)
    (mass : HasDerivAt M (k*r^2*ρ r) r) (density : HasDerivAt ρ d r) :
    HasDerivAt (fun x => M x + b*k*(x^3*ρ x))
      (k*r^2*((1+3*b)*ρ r + b*r*d)) r := by
  have cube : HasDerivAt (fun x : ℝ => x^3) (3*r^2) r := by
    convert (hasDerivAt_id' r).pow 3 using 1
    ring
  have alg : k*r^2*((1+3*b)*ρ r + b*r*d) =
      k*r^2*ρ r + b*k*((3*r^2)*ρ r + r^3*d) := by ring
  rw [alg]
  exact mass.add ((cube.fun_mul density).const_mul (b*k))

/-- The reciprocal potential includes the gradient of the field. -/
theorem potentialJet (φ q : ℝ → ℝ) (r d b : ℝ)
    (grad : HasDerivAt φ (q r) r) (slope : HasDerivAt q d r) :
    HasDerivAt (fun x => φ x - b*(x*q x)) (q r - b*(q r+r*d)) r := by
  simpa only [one_mul] using grad.sub (((hasDerivAt_id' r).mul slope).const_mul b)

/-- Local energy balance after expanding the product rules in the fixed frame.
    B is the flux divergence, P the flux paired with grad v, k is 4 pi G. -/
theorem energyExchange (χ v w P B k ρ b D X kin J dρ dj U : ℝ)
    (field : χ*w = B-k*(ρ+b*D)) (continuity : dρ+dj = 0)
    (work : kin = -J) :
    χ*v*w+P-(v*B+P)+k*b*(D*v+ρ*X) +
      k*(kin+(dρ+dj)*U+ρ*(v-b*X)+J) = 0 := by
  rw [work, continuity]
  linear_combination v * field

theorem exteriorForce (q r d b : ℝ) (jet : r*d = -q) :
    q - b*(q+r*d) = q := by
  rw [jet]
  ring

theorem coreForce (q r d b : ℝ) (jet : 2*(r*d) = q) :
    2*(q - b*(q+r*d)) = (2-3*b)*q := by
  linear_combination -b * jet

/-- With s = a times baryonic acceleration, the saturated target is 4s.
    No positive-gradient member with nonnegative inward force can reach it. -/
theorem coreObstruction (b s q h : ℝ) (hs : 0 < s) (hq : 0 < q) (hh : 0 ≤ h)
    (source : q^2 = (1+3*b)*s) (force : 2*h = (2-3*b)*q) :
    h^2 ≤ s ∧ h^2 < 4*s := by
  have hb : 0 ≤ 1-b := by
    by_contra! contra
    have neg := mul_neg_of_neg_of_pos (show 2-3*b < 0 by linarith) hq
    linarith
  have loss : 0 ≤ 27*b^2*(1-b)*s :=
    mul_nonneg (mul_nonneg (mul_nonneg (by norm_num) (sq_nonneg b)) hb) hs.le
  have balance : 4*h^2 + 27*b^2*(1-b)*s = 4*s := by
    have sq : (2*h)^2 = ((2-3*b)*q)^2 := congrArg (fun t : ℝ => t^2) force
    rw [mul_pow (2-3*b) q 2, source] at sq
    linear_combination sq
  constructor <;> linarith only [balance, loss, hs]

/-- Equality of the sums of squared magnitudes would require a zero factor. -/
theorem additionGap (g h : ℝ) (hg : 0 < g) (hh : 0 < h) :
    g^2+h^2 < (g+h)^2 := by
  linarith [mul_pos hg hh]

/-- Squared parallel and transverse wavenumbers are R and T.
    The positive inertia scale is a times chi. -/
theorem metricCone (q I : ℝ) (hq : 0 ≤ q) :
    (∀ R T : ℝ, 0 ≤ R → 0 ≤ T → q*(4*R+T) ≤ I*(2*R+T)) ↔ 2*q ≤ I := by
  constructor
  · intro test
    have radial := test 1 0 (by norm_num) (by norm_num)
    linarith
  · intro bound R T hR hT
    have scale := mul_le_mul_of_nonneg_right bound (show 0 ≤ 2*R+T by linarith)
    linarith [mul_nonneg hq hT]

theorem spacelikeFailure (q : ℝ) (hq : 0 < q) :
    ¬ (∀ R T : ℝ, 0 ≤ R → 0 ≤ T → q*(4*R+T) ≤ q*(2*R+T)) := by
  rw [metricCone q q hq.le]
  linarith

#print axioms sourceJet
#print axioms potentialJet
#print axioms energyExchange
#print axioms exteriorForce
#print axioms coreForce
#print axioms coreObstruction
#print axioms additionGap
#print axioms metricCone
#print axioms spacelikeFailure

end StarWarp.EGTest

/- SWG-EG-03. Chemical work, normal speed tests and a static reciprocity
   obstruction. The scalar and fluid equations are model inputs. -/
namespace StarWarp.EGFluid

/-- After expanding divergences, W is the partial density derivative
    of the field energy. J is current paired with the potential gradient. -/
theorem energyBalance (F M ρ v W dρ dj φ J : ℝ)
    (field : F = -ρ*v + W*dρ) (matter : M = -J) (mass : dρ + dj = 0) :
    F + M + ρ*v + φ*dρ + (φ+W)*dj + J = 0 := by
  rw [field, matter]
  linear_combination (φ+W) * mass

/-- One spatial component. P and Q denote gradients of the potential
    and of the density derivative W. D is the full field energy gradient
    excluding kinetic energy. F includes the field kinetic pressure. -/
theorem momentumBalance (F M ρ W dρ P Q D : ℝ)
    (field : F = D-W*dρ+ρ*P) (matter : M = -ρ*(P+Q)) :
    F + M + W*dρ + ρ*Q - D = 0 := by
  rw [field, matter]
  ring

/-- f = 1 + u y + v y². The reciprocal force in a uniform core
    is q minus y f'(y) times the reference gradient divided by three. -/
theorem coreRatio (u v y q g h : ℝ)
    (flux : q = (1+u*y+v*y^2)*g)
    (reciprocal : 3*h = 3*q-y*(u+2*v*y)*g) :
    3*h = (3+2*u*y+v*y^2)*g := by
  rw [reciprocal, flux]
  ring

theorem coreControls :
    (3+2*(3/2:ℝ))/3 = 2 ∧ (3+(4/3:ℝ)*(3/2)^2)/3 = 2 ∧
    (3+2*(1:ℝ))/3 = 5/3 ∧ (3+(4/3:ℝ)*1^2)/3 = 13/9 := by
  norm_num

theorem diluteProbe (g c d : ℝ) (hc : 0 < c) :
    g+c*d = g ↔ d = 0 := by
  constructor
  · intro h
    have hz : c*d = 0 := by linarith
    exact (mul_eq_zero.mp hz).resolve_left hc.ne'
  · intro h
    rw [h, mul_zero, add_zero]

/-- Difference of the density stiffness and mixed-mode correction,
    given f and its first two density derivatives d and e. -/
theorem stiffness (f d e : ℝ) (hf : f ≠ 0) :
    (6*d^2-2*f*e)/(3*f^4) - 2*d^2/f^4 = -(2*e)/(3*f^3) := by
  field_simp
  ring

/-- A is the radial field speed squared, D the fluid diagonal,
    and A*T the squared radial mixing. z is a squared direction cosine.
    Check the determinant of the symbol and of its complement. -/
theorem normalBounds (A D T : ℝ) (ha : 0 ≤ A) (ht : 0 ≤ T) (hd : D ≤ 1) :
    (∀ z : ℝ, 0 ≤ z → z ≤ 1 →
      0 ≤ A*(1+z)/2*D - A*T*z ∧
      0 ≤ (1-A*(1+z)/2)*(1-D) - A*T*z) ↔
      0 ≤ A*(D-T) ∧ 0 ≤ (1-A)*(1-D)-A*T := by
  constructor
  · intro h
    obtain ⟨hl,hu⟩ := h 1 (by norm_num) le_rfl
    constructor
    · linarith only [hl]
    · linarith only [hu]
  · rintro ⟨hl,hu⟩ z hz hz1
    have hu1 : 0 ≤ 1-z := sub_nonneg.mpr hz1
    have hD : 0 ≤ 1-D := sub_nonneg.mpr hd
    have h1 := mul_nonneg hl (show 0 ≤ 1+z by linarith)
    have h2 := mul_nonneg (mul_nonneg ha ht) hu1
    have h3 := mul_nonneg (mul_nonneg ha hD) hu1
    constructor
    · linarith only [h1,h2]
    · linarith only [hu,h2,h3]

theorem radialMargins (A s T K : ℝ) :
    A*(s+T-K)-A*T = A*(s-K) ∧
    (1-A)*(1-(s+T-K))-A*T = (1-A)*(1-s+K)-T := by
  constructor <;> ring

/-- Given real squared speeds, the cold radial product for K > 0
    cannot describe two propagating or marginal modes. -/
theorem coldFailure (A K x y : ℝ) (ha : 0 < A) (hk : 0 < K)
    (prod : x*y = A*(0-K)) : x < 0 ∨ y < 0 := by
  by_contra! h
  have hn := mul_nonneg h.1 h.2
  linarith only [prod, hn, mul_pos ha hk]

theorem coneControls :
    0 < (1-1/2:ℝ)*(1-1/4)-1/4 ∧
    (1-1/2:ℝ)*(1-1/4)-3/8 = 0 ∧
    (1-1/2:ℝ)*(1-1/4)-1/2 < 0 ∧ (1/4:ℝ)+1/2 < 1 := by
  norm_num

/-- Vary the radius by p and x*p, with x a translated mass coordinate.
    The coefficient B of the mass derivative has a fixed negative sign. -/
theorem skewVariation (A B x p d : ℝ) (hb : B < 0) (hp : 0 < p) :
    p*(A*(x*p)+B*(p+x*d)) - x*p*(A*p+B*d) < 0 := by
  have h : p*(A*(x*p)+B*(p+x*d)) - x*p*(A*p+B*d) = B*p^2 := by ring
  rw [h]
  exact mul_neg_of_neg_of_pos hb (by positivity)

/-- The area and differentiation under the integral are external.
    Symmetry is impossible for this pair of compact variations. -/
theorem mixedWork (ε first second : ℝ) (he : 0 < ε)
    (pair : first-second = (-8*ε/9)*(1/12012)) :
    first-second = -2*ε/27027 ∧ first < second := by
  constructor
  · rw [pair]
    ring
  · linarith only [pair, he]

#print axioms energyBalance
#print axioms momentumBalance
#print axioms coreRatio
#print axioms coreControls
#print axioms diluteProbe
#print axioms stiffness
#print axioms normalBounds
#print axioms radialMargins
#print axioms coldFailure
#print axioms coneControls
#print axioms skewVariation
#print axioms mixedWork
end StarWarp.EGFluid
