import Mathlib.Tactic
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

namespace StarWarp.Balance
noncomputable section
open Real

/- G is the angular shape. H,J,K,L are its q derivatives. b,c are b and
b_q. W is either light-cone weight, X and Y its first two q derivatives. -/
def C (G H J : ℝ) := 2*G*J-H^2+4
def source (G H K L b c m dm : ℝ) :=
  -(H*K+G*L)/8 + 3*m*(c*G+b*H)/2-dm
def wave (G H J : ℝ) := (C G H J/(8*G))^2

theorem measure (y V G : ℝ) (hv : V ≠ 0) (hy : 1-y^2 = V^2*G) :
    (1-y^2)/V^2 = G ∧ ∀ s : ℝ, ((1+s*y)/V^3)*V^2 = (1+s*y)/V := by
  constructor
  · rw [hy]; field_simp
  · intro s; field_simp

/- From y_q=(1-y²)/G and z=1/V. The time derivative of y is b(1-y²). -/
theorem first (G H y z s b c : ℝ) (hg : G ≠ 0) (hs : s^2=1) :
    G*((1+s*y)*(z*(H/2+y)/G) + s*((1-y^2)/G)*z) =
      (1+s*y)*z*(H/2+s) ∧
    (1+s*y)*z*(-G*c/2+y*b) + s*b*(1-y^2)*z =
      (1+s*y)*z*(s*b-G*c/2) := by
  constructor
  · field_simp
    linear_combination -2*z*y*hs
  · linear_combination -(z*b*y)*hs

theorem second (G H J W X Y s : ℝ) (hs : s^2 = 1)
    (hx : G*X = W*(H/2+s)) (hy : H*X+G*Y = X*(H/2+s)+W*J/2) :
    4*G^2*Y = W*C G H J := by
  unfold C
  linear_combination 4*G*hy + (4*s-2*H)*hx + 4*W*hs

theorem signal (G H J z zqq : ℝ) (hg : G ≠ 0) (hz : z ≠ 0)
    (hy : 4*G^2*zqq = z*C G H J) :
    (G*zqq/(2*z))^2 = wave G H J := by
  unfold wave
  congr 1
  field_simp
  linarith

theorem curvatureJet {g h j : ℝ → ℝ} {q G H J K : ℝ}
    (dg : HasDerivAt g H q) (dh : HasDerivAt h J q) (dj : HasDerivAt j K q)
    (gq : g q = G) (hq : h q = H) (jq : j q = J) :
    HasDerivAt (fun x => C (g x) (h x) (j x)) (2*G*K) q := by
  unfold C
  convert ((((dg.const_mul 2).mul dj).sub (dh.pow 2)).add_const 4) using 1
  rw [gq,hq,jq]
  ring

/- Product-rule expansion of the derivative of the angular boundary term. -/
theorem divergence (G H J K L b c m dm W X Y s : ℝ) (hg : G ≠ 0)
    (hx : G*X = W*(H/2+s)) (hy : 4*G^2*Y = W*C G H J) :
    dm*W + m*W*(s*b-G*c/2) + W*(source G H K L b c m dm + wave G H J) =
      (Y*C G H J - W*2*(H*K+G*L))/16 + m*(X*b*G+W*c*G+W*b*H) := by
  have hw : W*wave G H J = Y*C G H J/16 := by
    unfold wave
    field_simp
    linear_combination -16*(C G H J)*hy
  rw [mul_add W (source ..), hw]
  unfold source
  linear_combination -m*b*hx

def edge (m G H J K b W X : ℝ) :=
  (X*C G H J-W*2*G*K)/16 + m*W*b*G

theorem pole (m H J K b W X : ℝ) (hp : H^2=4) : edge m 0 H J K b W X = 0 := by
  simp [edge,C,hp]

theorem edgeJet (m : ℝ) {g h j k b w x : ℝ → ℝ} {q L c Y : ℝ}
    (dg : HasDerivAt g (h q) q) (dh : HasDerivAt h (j q) q)
    (dj : HasDerivAt j (k q) q) (dk : HasDerivAt k L q)
    (db : HasDerivAt b c q) (dw : HasDerivAt w (x q) q) (dx : HasDerivAt x Y q) :
    HasDerivAt (fun t => edge m (g t) (h t) (j t) (k t) (b t) (w t) (x t))
      ((Y*C (g q) (h q) (j q)-w q*2*(h q*k q+g q*L))/16 +
      m*(x q*b q*g q+w q*c*g q+w q*b q*h q)) q := by
  have dc := curvatureJet dg dh dj rfl rfl rfl
  unfold edge
  convert (((dx.mul dc).sub (((dw.mul_const 2).mul dg).mul dk)).div_const 16).add
    (((dw.const_mul m).mul db).mul dg) using 1
  simp only [Pi.mul_apply]
  ring

/- Endpoint values of the edge are zero at both regular poles. This
integral theorem uses continuous extensions of the interior derivatives. -/
theorem integrated (p n e : ℝ → ℝ) (hp : Continuous p) (hn : Continuous n)
    (he : ∀ q ∈ Set.uIcc (-1:ℝ) 1, HasDerivAt e (p q+n q) q)
    (lo : e (-1) = 0) (hi : e 1 = 0) :
    (∫ q in (-1:ℝ)..1, p q) = -(∫ q in (-1:ℝ)..1, n q) := by
  have h := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (f := e) (f' := fun q => p q+n q) he ((hp.add hn).intervalIntegrable _ _)
  rw [hi,lo,intervalIntegral.integral_add (hp.intervalIntegrable _ _)
    (hn.intervalIntegrable _ _)] at h
  linarith

theorem equator (k : ℝ) (hu : k ≤ 1/10) :
    wave (1/(1-k)) 0 (-2/(1-k)^2) =
      (k*(k^2-3*k+3)/(2*(1-k)^2))^2 := by
  have he : 0 < 1-k := by linarith
  unfold wave C
  field_simp
  ring

theorem radiating (k : ℝ) (hk : 0 < k) (hu : k ≤ 1/10) :
    0 < wave (1/(1-k)) 0 (-2/(1-k)^2) := by
  rw [equator k hu]
  have hp : 0 < k^2-3*k+3 := by nlinarith
  have he : 0 < 1-k := by linarith
  positivity

def amplitude (k t : ℝ) :=
  k*t*(3-6*k+4*k^2*t-k^3*t^2)/(2*(1-k*t)^3)

theorem angularSignal (k q t d : ℝ) (ht : t=1-q^2) (hd : d=1-k*t) (hn : d ≠ 0) :
    C (t/d) (-2*q/d^2) (-2/d^2+8*k*q^2/d^3) =
      -8*(t/d)*amplitude k t := by
  unfold C amplitude
  rw [← hd]
  field_simp [hn]
  subst d
  subst t
  ring

theorem signalInside (k t : ℝ) (hk : 0 < k) (ku : k ≤ 1/10) (ht : 0 < t)
    (hu : t ≤ 1) : 0 < amplitude k t := by
  have hd : 0 < 1-k*t := by nlinarith
  have hn : 0 < 3-6*k+4*k^2*t-k^3*t^2 := by
    have hh : 0 ≤ k^2*t*(4-k*t) := by
      have : 0 < 4-k*t := by linarith
      positivity
    linarith
  unfold amplitude
  positivity

#print axioms angularSignal
#print axioms signalInside

#print axioms measure
#print axioms first
#print axioms second
#print axioms signal
#print axioms curvatureJet
#print axioms divergence
#print axioms pole
#print axioms edgeJet
#print axioms integrated
#print axioms equator
#print axioms radiating
end
end StarWarp.Balance
