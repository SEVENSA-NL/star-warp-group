import Endpoint
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Tactic

/-! CENTER-TIME-01, SWG-F-0016. One list of spherical contractions covers both legs.
Radii and both clock coordinates are in metres until the final division by c.
The source equations, identification of the central clock and endpoint law are inputs. -/
namespace StarWarp.CenterTime
open Set Finset

noncomputable def cap : ℝ := 1 / (2 ^ 32 * 10 ^ 120)

/-- The constants in Eq. 61 with M = 10^30 and b₀ = c₀ η₀². -/
theorem capValue :
    (1 / (512 * (10 : ℝ)^30)^2) * (1 / (128 * (10 : ℝ)^30))^2 = cap := by
  norm_num [cap]

/-- At rest the clock runs at unit rate and a zero boost preserves the scale. -/
theorem controls (r : ℝ) :
    Real.sqrt (1 + (0 : ℝ)^2) = 1 ∧ r * Real.exp (-3 * 0) = r := by
  simp

/-- Flat-interior time increment on one wall proper-time interval. -/
theorem clockStep {d : ℝ} (hd : 0 < d) (T v : ℝ → ℝ)
    (hc : ContinuousOn T (Icc 0 d))
    (hv : ∀ s ∈ Ioo 0 d, HasDerivAt T (Real.sqrt (1 + v s ^ 2)) s) :
    d ≤ T d - T 0 := by
  obtain ⟨s, _, hs⟩ := exists_hasDerivAt_eq_slope T
    (fun t => Real.sqrt (1 + v t ^ 2)) hd hc hv
  have rate : 1 ≤ Real.sqrt (1 + v s ^ 2) := by
    simpa only [Real.sqrt_one] using
      (Real.sqrt_le_sqrt (le_add_of_nonneg_right (sq_nonneg (v s)) :
        (1 : ℝ) ≤ 1 + v s ^ 2))
  rw [hs, sub_zero, le_div_iff₀ hd, one_mul] at rate
  exact rate

/-- The tangent bound on exp limits how much radius a step can lose. -/
theorem lossStep {r k b : ℝ} (hr : 0 ≤ r) (hk : k ≤ b) :
    r - r * Real.exp (-3 * k) ≤ 3 * b * r := by
  have h : 1 - 3 * b ≤ Real.exp (-3 * k) := by
    linarith only [hk, Real.add_one_le_exp (-3 * k)]
  linarith only [mul_le_mul_of_nonneg_left h hr]

/-- Each intermediate radius cancels once, including the scale at the cruise. -/
theorem totalLoss (r : ℕ → ℝ) (n : ℕ) :
    ∑ j ∈ range n, (r j - r (j + 1)) = r 0 - r n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih]
    ring

/-- The endpoint test, in metres, fixes the minimum loss for the combined legs. -/
theorem endpointLoss {a z : ℝ} (he : z = Endpoint.finalRadius a (9 / 10))
    (hz : 1 ≤ z) : 6858 ≤ a - z := by
  rw [Endpoint.nineTenths] at he
  linarith only [he, hz]

/-- Exact conservative constant, using the upper bound on c in metres per second. -/
theorem secondsFloor {length c : ℝ} (hc : 0 < c) (hmax : c ≤ 300000000)
    (h : 1000 * 6858 ≤ 3 * cap * length) :
    327 * 10 ^ 125 < length / c := by
  rw [lt_div_iff₀ hc]
  have low : (327 : ℝ) * 10 ^ 125 * 300000000 < 1000 * 6858 / (3 * cap) := by
    norm_num [cap]
  exact lt_of_le_of_lt (mul_le_mul_of_nonneg_left hmax (by norm_num : (0 : ℝ) ≤ 327 * 10 ^ 125))
    (low.trans_le ((div_le_iff₀ (by norm_num [cap] : (0 : ℝ) < 3 * cap)).2
      (by rw [mul_comm length]; exact h)))

/-- The contraction-only component of central elapsed seconds, at peak β = 9/10.
    Each index labels a distinct contraction, in order, across acceleration and braking.
    No contribution from the pulses, cruise or other waiting time enters this sum. -/
theorem contractionBound (n : ℕ) (r k : ℕ → ℝ) (T v : ℕ → ℝ → ℝ)
    {c : ℝ} (hc : 0 < c) (hmax : c ≤ 300000000)
    (he : r n = Endpoint.finalRadius (r 0) (9 / 10)) (hz : 1 ≤ r n)
    (hr : ∀ j < n, 0 < r j)
    (hk : ∀ j < n, k j ∈ Icc 0 cap)
    (step : ∀ j < n, r (j + 1) = r j * Real.exp (-3 * k j))
    (cont : ∀ j < n, ContinuousOn (T j) (Icc 0 (1000 * r j)))
    (rate : ∀ j < n, ∀ s ∈ Ioo 0 (1000 * r j),
      HasDerivAt (T j) (Real.sqrt (1 + v j s ^ 2)) s) :
    327 * 10 ^ 125 < (∑ j ∈ range n, (T j (1000 * r j) - T j 0)) / c := by
  apply secondsFloor hc hmax
  have hcap : 0 ≤ 3 * cap := by norm_num [cap]
  calc
    1000 * 6858 ≤ 1000 * (r 0 - r n) :=
      mul_le_mul_of_nonneg_left (endpointLoss he hz) (by norm_num)
    _ = ∑ j ∈ range n, 1000 * (r j - r (j + 1)) := by rw [← mul_sum, totalLoss]
    _ ≤ ∑ j ∈ range n, 3 * cap * (T j (1000 * r j) - T j 0) := by
      apply sum_le_sum
      intro j hj
      have jn := mem_range.mp hj
      have loss := lossStep (hr j jn).le (hk j jn).2
      have tick := clockStep (show 0 < 1000 * r j from
        mul_pos (by norm_num) (hr j jn)) (T j) (v j) (cont j jn) (rate j jn)
      rw [step j jn]
      calc
        _ ≤ 1000 * (3 * cap * r j) := mul_le_mul_of_nonneg_left loss (by norm_num)
        _ = 3 * cap * (1000 * r j) := by ring
        _ ≤ _ := mul_le_mul_of_nonneg_left tick hcap
    _ = _ := by rw [mul_sum]

#print axioms capValue
#print axioms controls
#print axioms clockStep
#print axioms lossStep
#print axioms totalLoss
#print axioms endpointLoss
#print axioms secondsFloor
#print axioms contractionBound
end StarWarp.CenterTime
