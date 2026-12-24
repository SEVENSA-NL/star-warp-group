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
