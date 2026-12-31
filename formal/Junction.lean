import Mathlib.Tactic
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

namespace StarWarp.Junction
noncomputable section
open Real Set

/- The stationary shell has flat interior, Schwarzschild exterior,
s = sqrt(1-2m/R) and stress units 8πR. -/
def energy (s : ℝ) := 2*(1-s)
def pressure (s : ℝ) := (1-s)^2/(2*s)
def proper (R s : ℝ) := R*(1-s)

theorem jump (m R s : ℝ) (hr : 0 < R) (hs : 0 < s) (h : s^2=1-2*m/R) :
    let a := m/(R*s)
    let w := s-1
    let j := a+2*w
    a-j = energy s ∧ j-w = pressure s ∧
    proper R s - (proper R s)^2/(2*R) = m := by
  have x : R*s^2 = R-2*m := by
    rw [h]
    field_simp
  dsimp only
  unfold energy pressure proper
  refine ⟨by ring,?_,?_⟩
  · field_simp
    linarith
  · field_simp
    linarith

theorem dominant (m R s : ℝ) (hr : 0 < R) (hs : 0 < s) (hu : s < 1)
    (h : s^2=1-2*m/R) :
    (|pressure s| ≤ energy s ↔ 25*m ≤ 12*R) := by
  have h1 : 0 < 1-s := by linarith
  have x : R*s^2 = R-2*m := by
    rw [h]
    field_simp
  unfold pressure energy
  rw [abs_of_nonneg (by positivity), div_le_iff₀ (by positivity)]
  have c : (1-s)^2 ≤ 2*(1-s)*(2*s) ↔ 1/5 ≤ s := by
    constructor
    · intro hd
      by_contra! e
      nlinarith [mul_pos h1 (show 0 < 1-5*s by linarith)]
    · intro hd
      nlinarith [mul_nonneg h1.le (show 0 ≤ 5*s-1 by linarith)]
  rw [c]
  constructor
  · intro y
    have z : 1/25 ≤ s^2 := by nlinarith
    linarith [mul_le_mul_of_nonneg_left z hr.le]
  · intro y
    by_contra! e
    have z : s^2 < 1/25 := by nlinarith
    linarith [mul_lt_mul_of_pos_left z hr]

theorem endpointShell (m : ℝ) (hm : 0 < m) (hu : m ≤ 1) :
    let R := 4/m
    let s := Real.sqrt (1-2*m/R)
    0 < s ∧ s < 1 ∧ |pressure s| ≤ energy s ∧
      proper R s - (proper R s)^2/(2*R) = m := by
  let R := 4/m
  have hr : 0 < R := by unfold R; positivity
  have y : 25*m ≤ 12*R := by
    unfold R
    rw [← mul_div_assoc, le_div_iff₀ hm]
    nlinarith
  have p : 0 < 1-2*m/R := by
    rw [sub_pos, div_lt_iff₀ hr]
    linarith
  let s := Real.sqrt (1-2*m/R)
  have ps : 0 < s := Real.sqrt_pos.mpr p
  have hs : s^2 = 1-2*m/R := Real.sq_sqrt p.le
  have u : s < 1 := by nlinarith [show 0 < 2*m/R by positivity]
  exact ⟨ps,u,(dominant m R s hr ps u hs).2 y,(jump m R s hr ps hs).2.2⟩

/- Pull back the exterior to r = R(u,q), where x denotes R_q.
At a smooth axisymmetric pole the angular correction terms vanish. -/
def A (R m G H J b v : ℝ) := J/2 + 2*m/R + R*(-v*G+b*H)
def causal (R d x G b a : ℝ) := 2*d-a-2*b*G*x+G*x^2/R^2

theorem induced (R d x G b a : ℝ) (hr : 0 < R) (hg : 0 < G) :
    (a+b^2*G*R^2-2*d)*(R^2/G) - (b*R^2-x)^2 =
      -(R^2/G)*causal R d x G b a := by
  unfold causal
  field_simp
  ring

def pole (R d m k B v : ℝ) := 2*d + 1 - 4*k - 2*m/R + 2*R*(B-v)

theorem axis (R d x m k B v : ℝ) :
    causal R d x 0 (B-v) (A R m 0 (-2) (-2+8*k) (B-v) v) =
      pole R d m k B v := by
  unfold causal A pole
  ring

theorem midpoint (R d m k c : ℝ) (hr : 0 < R) (hm : 0 < m)
    (hk : 0 ≤ k) (hc : 0 ≤ c)
    (ht : 0 < pole R d m k (-1/(3*m)-c*k) 0) : 0 < d := by
  have x : 1 ≤ 2*m/R + 2*R/(3*m) := by
    field_simp
    nlinarith [sq_nonneg (R-m)]
  unfold pole at ht
  have a : 2*R*(-1/(3*m)-c*k-0) = -(2*R/(3*m))-2*R*c*k := by ring
  rw [a] at ht
  linarith [show 0 ≤ 2*R*c*k by positivity]

theorem poleGrowth (R d m k B v : ℝ) (hr : 0 < R)
    (hm : 19/35 ≤ m) (hk : 0 ≤ k) (ht : 0 < pole R d m k B v) :
    -B+v-35/304 ≤ d/R := by
  have a : 1 - 2*m/R ≤ 2*R*(35/304) := by
    rw [sub_le_comm, le_div_iff₀ hr]
    nlinarith [sq_nonneg (35*R-76)]
  rw [le_div_iff₀ hr]
  unfold pole at ht
  linarith

theorem accumulated (R d m k B v : ℝ → ℝ)
    (rpos : ∀ t ∈ Icc (0:ℝ) 1, 0 < R t)
    (rjet : ∀ t ∈ Icc (0:ℝ) 1, HasDerivAt R (d t) t)
    (kjet : ∀ t ∈ Icc (0:ℝ) 1, HasDerivAt k (v t) t)
    (cd : ContinuousOn d (Icc 0 1)) (cv : ContinuousOn v (Icc 0 1))
    (cb : ContinuousOn B (Icc 0 1)) (ends : k 0 = k 1)
    (hm : ∀ t ∈ Icc (0:ℝ) 1, 19/35 ≤ m t)
    (hk : ∀ t ∈ Icc (0:ℝ) 1, 0 ≤ k t)
    (ht : ∀ t ∈ Icc (0:ℝ) 1, 0 < pole (R t) (d t) (m t) (k t) (B t) (v t)) :
    -(∫ u in (0:ℝ)..1, B u) - 35/304 ≤ log (R 1) - log (R 0) := by
  have h : (0:ℝ) ≤ 1 := by norm_num
  have sub : uIcc (0:ℝ) 1 ⊆ Icc (0:ℝ) 1 := by rw [uIcc_of_le h]
  have cr : ContinuousOn R (Icc 0 1) :=
    fun t a => (rjet t a).continuousAt.continuousWithinAt
  have ir := ((cd.div cr (fun t a => (rpos t a).ne')).mono sub).intervalIntegrable
    (μ := MeasureTheory.volume)
  have ij := (cb.neg.add cv).mono sub
  have ic : ContinuousOn (fun _ : ℝ => (35:ℝ)/304) (uIcc 0 1) := continuousOn_const
  have iv := (cv.mono sub).intervalIntegrable (μ := MeasureTheory.volume)
  have im := intervalIntegral.integral_mono_on h
    (ij.sub ic).intervalIntegrable ir
    (fun t a => poleGrowth _ _ _ _ _ _ (rpos t a) (hm t a) (hk t a) (ht t a))
  have lr := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (f := fun t => log (R t)) (fun t a =>
      (rjet t (sub a)).log (rpos t (sub a)).ne') ir
  have lv := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun t a => kjet t (sub a)) iv
  change (∫ t in (0:ℝ)..1, -B t+v t-35/304) ≤ (∫ t in (0:ℝ)..1, d t/R t) at im
  rw [lr,intervalIntegral.integral_sub ij.intervalIntegrable ic.intervalIntegrable,
    intervalIntegral.integral_add (cb.neg.mono sub).intervalIntegrable iv,
    intervalIntegral.integral_neg, intervalIntegral.integral_const, lv, ends] at im
  simpa using im

theorem cannotReset (a R0 R1 : ℝ) (hr : 0 < R0)
    (ha : a ≤ log (19/35)/3)
    (hg : -a-35/304 ≤ log R1 - log R0) (hp : 0 < R1) :
    R0 < R1 := by
  have h := Real.log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 19/35)
  exact (Real.log_lt_log_iff hr hp).mp (by linarith)

/- At the equator and pulse midpoint the surface has cylindrical radius
ρ = R sqrt G. The variable f denotes sqrt G.
z,w,l,dz are Z_q, Z_qq, Z_u, Z_uq in the flat interior. -/
theorem flatMismatch (R d k f z w l dz : ℝ)
    (hr : 0 < R) (hd : 0 < d) (hk : 0 < k) (ku : k < 1) (hf : 0 < f)
    (qq : z^2=R^2*(1-k))
    (qqq : 2*z*w=0)
    (uqq : 2*z*dz=2*R*d*(1-k))
    (quq : (d*f)*(-R/((1-k)^2*f)) + dz*z + l*w = 0) : False := by
  have he : 0 < 1-k := by linarith
  have ne : z ≠ 0 := by
    intro ez
    rw [ez] at qq
    nlinarith [show 0 < R^2*(1-k) by positivity]
  have zw : w = 0 := by
    rcases mul_eq_zero.mp qqq with h|h
    · exfalso; exact ne (by linarith)
    · exact h
  have eq : (d*f)*(-R/((1-k)^2*f)) = -(R*d)/(1-k)^2 := by field_simp
  rw [eq,zw,mul_zero,add_zero] at quq
  have p : R*d*(1-k) = R*d/(1-k)^2 := by
    rw [neg_div] at quq
    linarith
  rw [eq_div_iff (by positivity)] at p
  have less : (1-k)^3 < 1 := by
    have h2 : (1-k)^2 < 1 := by nlinarith
    nlinarith [mul_lt_mul_of_pos_left h2 he]
  linarith [mul_lt_of_lt_one_right (show 0 < R*d by positivity) less]

/- A sufficient radial expansion on the unit interval. The four inequalities
below use k ≤ L/96, |v| ≤ L/6, 0 ≤ c ≤ 2 and m ≤ 1. -/
theorem geometry (k q t D : ℝ) (hk : 0 ≤ k) (ku : k ≤ 1/96) (hq : q^2 ≤ 1)
    (ht : t = 1-q^2) (hd : D = 1-k*t) :
    0 ≤ t/D ∧ t/D ≤ 2 ∧ |-2*q/D^2| ≤ 21/10 ∧
    (-2/D^2 + 8*k*q^2/D^3)/2 ≤ -3/4 := by
  have t0 : 0 ≤ t := by linarith
  have t1 : t ≤ 1 := by nlinarith
  have lo : 95/96 ≤ D := by nlinarith
  have hi : D ≤ 1 := by nlinarith
  have dp : 0 < D := by linarith
  have sq := pow_le_pow_left₀ (by norm_num) lo 2
  have cb := pow_le_pow_left₀ (by norm_num) lo 3
  refine ⟨by positivity, ?_, ?_, ?_⟩
  · rw [div_le_iff₀ dp]
    linarith
  · rw [abs_div, abs_of_pos (by positivity : 0 < D^2), div_le_iff₀ (by positivity), abs_le]
    have b : -1 ≤ q ∧ q ≤ 1 := by constructor <;> nlinarith
    constructor <;> linarith
  · have a : -2/D^2 ≤ -2 := by rw [div_le_iff₀ (by positivity)]; nlinarith
    have b : 8*k*q^2/D^3 ≤ 1/2 := by
      rw [div_le_iff₀ (by positivity)]
      nlinarith [mul_le_of_le_one_right hk hq]
    linarith

theorem motion (k q m L v c : ℝ) (hm : 0 < m) (mu : m ≤ 1) (hl : 0 ≤ L)
    (hk : 0 ≤ k) (ku : k ≤ L/96) (hv : |v| ≤ L/6)
    (hc : 0 ≤ c) (cu : c ≤ 2) (hq : q^2 ≤ 1) :
    |m*(-L/(3*m)-v-c*k-v*q)| ≤ 3*L/4 := by
  have eq : m*(-L/(3*m)-v-c*k-v*q) = -(L/3)-m*v-m*c*k-m*v*q := by
    field_simp
  have b : |q| ≤ 1 := by rw [abs_le];constructor <;> nlinarith
  have mv : |m*v| ≤ L/6 := by
    rw [abs_mul, abs_of_pos hm]
    nlinarith [abs_nonneg v]
  have mvq := (mul_le_of_le_one_right (abs_nonneg (m*v)) b).trans mv
  rw [← abs_mul] at mvq
  have x : m*c*k ≤ L/48 := by
    have mc : m*c ≤ 2 := by nlinarith
    nlinarith
  rw [eq,abs_le]
  rw [abs_le] at mv mvq
  constructor <;> linarith [show 0 ≤ m*c*k by positivity]

theorem tube (m L v b G H J : ℝ) (hm : 0 < m) (mu : m ≤ 1) (hl : 0 ≤ L)
    (hv : |v| ≤ L/6) (hb : |m*b| ≤ 3*L/4) (g : 0 ≤ G) (gu : G ≤ 2)
    (hu : |H| ≤ 21/10) (j : J/2 ≤ -3/4) :
    1/4 ≤ causal (4/m) (4*L/m^2) 0 G b (A (4/m) m G H J b v) := by
  have mv : |m*v| ≤ L/6 := by
    rw [abs_mul, abs_of_pos hm]
    nlinarith [abs_nonneg v]
  have a := mul_le_mul mv gu g (by positivity)
  have f := mul_le_mul hb hu (abs_nonneg _) (by positivity)
  rw [← abs_mul,abs_le] at f
  have x : m*(-v*G+b*H) ≤ 2*L := by
    linarith only [mul_le_mul_of_nonneg_right (neg_le_abs (m*v)) g,a,f.2,hl]
  have y : 4/m*(-v*G+b*H) ≤ 2*(4*L/m^2) := by
    field_simp
    linarith
  have z : 2*m/(4/m) ≤ 1/2 := by field_simp; nlinarith
  unfold causal A
  simp
  linarith

theorem tubeVelocity (m : ℝ → ℝ) (u L : ℝ) (hm : 0 < m u)
    (dm : HasDerivAt m (-L) u) :
    HasDerivAt (fun t => 4/m t) (4*L/(m u)^2) u := by
  convert (hasDerivAt_const u (4:ℝ)).div dm hm.ne' using 1
  ring

/- At the same terminal radius, distinguish asymptotic and local costs. -/
theorem sameRadius (R m n s t : ℝ)
    (hr : 0 < R) (hs : 0 < s) (ht : 0 < t)
    (hm : s^2=1-2*m/R) (hn : t^2=1-2*n/R) :
    proper R s - proper R t = 2*(m-n)/(s+t) := by
  have x : R*s^2 = R-2*m := by rw [hm];field_simp
  have y : R*t^2 = R-2*n := by rw [hn];field_simp
  unfold proper
  rw [eq_div_iff (by positivity)]
  linarith

theorem budget (m gain cost : ℝ) :
    m*exp (-gain) < m-cost ↔ cost < m*(1-exp (-gain)) := by
  constructor <;> intro h <;> linarith

/- If the rotation-preserving interior immersion uses arbitrary time T(u,q),
subtract dρ² from the (u,q) block to obtain j = -dT²+dZ². The following
polynomial in the derivatives of the entries (E,F,W) must vanish.
The final argument is 4F_uq - 2E_qq - 2W_uu. -/
def cof (E F W a b c d : ℝ) := W*a*c - F*(a*d+b*c) + E*b*d

def obstruction (E F W Eu Eq Fu Fq Wu Wq C : ℝ) :=
  C*(E*W-F^2) + cof E F W Eq Wu Eq Wu - cof E F W Eu (2*Fu-Eq) (2*Fq-Wu) Wq

/- The component pairs of U_u, U_q, U_uu, U_uq, U_qq for U=(T,Z)
are (a,b), (c,d), (e,f), (g,h), (i,j), respectively. -/
set_option maxHeartbeats 1000000 in
theorem flatJet (a b c d e f g h i j : ℝ) :
    obstruction (-a^2+b^2) (-a*c+b*d) (-c^2+d^2)
      (2*(-a*e+b*f)) (2*(-a*g+b*h))
      (-e*c+f*d-a*g+b*h) (-g*c+h*d-a*i+b*j)
      (2*(-c*g+d*h)) (2*(-c*i+d*j))
      (4*(-e*i+f*j+g^2-h^2)) = 0 := by
  unfold obstruction cof
  ring

/- At the pulse midpoint and equator, h=1/96, c=2, R=4/m.
The derivative formulas for the residual metric are external inputs.
d, e, K and V are R_u, R_uu, k_uu and B_u, respectively. -/
set_option maxHeartbeats 1000000 in
theorem tiltedFails :
    let m : ℝ := 27/35
    let k : ℝ := 1/96
    let z := 1-k
    let R := 4/m
    let d := 4/m^2
    let e := 8/m^3
    let K := -32*k
    let B := -1/(3*m)-2*k
    let V := -1/(3*m^2)-K
    let E := -1/z^2+2*m/R+R^2*B^2/z-2*d-d^2/z
    let Eu := -2/R-2*m*d/R^2-R*K/z+2*R*d*B^2/z+2*R^2*B*V/z-2*e-2*d*e/z-d*R*K/z^2
    let Eq := -2*R*B/z^2
    let Eqq := 12*k/z^3+2*(d^2-R^2*B^2)/z^2
    let F := R^2*B
    let Fu := 2*R*d*B+R^2*V
    let Fq := R*d/z^2
    let Fuq := -R^2*K+(d^2+R*e)/z^2+R^2*K/(2*z^3)
    let W := R^2*z
    let Wu := 2*R*d*z
    let Wuu := 2*(d^2+R*e)*z-R^2*K
    let P := obstruction E F W Eu Eq Fu Fq Wu 0 (4*Fuq-2*Eqq-2*Wuu)
    P = -22938807817074232082939 / 16562924830683180450 ∧ P ≠ 0 := by
  norm_num [obstruction, cof]

#print axioms flatJet
#print axioms tiltedFails
#print axioms geometry
#print axioms motion
#print axioms tube
#print axioms tubeVelocity
#print axioms sameRadius
#print axioms budget

#print axioms jump
#print axioms dominant
#print axioms endpointShell
#print axioms induced
#print axioms axis
#print axioms midpoint
#print axioms poleGrowth
#print axioms accumulated
#print axioms cannotReset
#print axioms flatMismatch

/- D7. At the equator z = 1-k. Keep R, d = R', e = R'' arbitrary.
   The metric differentiation is checked separately from the algebra. -/
def equatorC (R d e z B v K : ℝ) :=
  4*B^2*R^2/z^2 + 2*K*R^2*(1/z^3-1) - 4*d^2*z +
  4*R*e*(1/z^2-z) + R^2*v^2*(3/z^4-4/z) +
  v*(4*R*d/z^3-12*R/z^2) - 24*(1-z)/z^3

def shapeD (R d e z v K : ℝ) :=
  (1+z+z^2)*(2*K*R^4/z^2 + 4*R^3*e/z + 3*R^4*v^2/z^3 +
    4*R^3*d*v/z^2) - 24*R^2/z^2

theorem equatorMixed (R d z v : ℝ) (hz : z ≠ 0) :
    2*(R*d/z^2 + v*(-R^2 + R^2/(2*z^3))) - (2*R*d*z - R^2*v) =
      (1-z)*((1+z+z^2)*(2*R*d/z^2+R^2*v/z^3)) := by
  field_simp
  ring

set_option maxHeartbeats 1000000 in
theorem equatorCancel (R d e z B v K : ℝ) (hz : z ≠ 0) :
    R^2*z * equatorC R d e z B v K + (2*R*d*z-R^2*v)^2 =
      (1-z)*shapeD R d e z v K + B^2*(4*R^4/z) - 12*v*R^3/z := by
  unfold equatorC shapeD
  field_simp
  ring

/- Q = E_q / B and J = (2F_q - W_u) / k denote the factored
   coefficients, also defined when B or k vanishes. -/
theorem equatorSplit (E W Eu Fu Fq Wu C R z B Q J A : ℝ)
    (v : ℝ) (hm : 2*Fq-Wu = (1-z)*J)
    (hd : W*C+Wu^2 = (1-z)*A+B^2*(4*R^4/z)-12*v*R^3/z) :
    obstruction E (R^2*B) W Eu (B*Q) Fu Fq Wu 0 C =
      (1-z)*(E*A-(W*Eu-R^2*B*(2*Fu-B*Q))*J) +
      B^2*(E*(4*R^4/z)-R^4*C+W*Q^2-2*R^2*Q*Wu) +
      v*(-12*E*R^3/z) := by
  unfold obstruction cof
  rw [hm]
  linear_combination E * hd

theorem inactiveJet (E Eu Fu R d : ℝ) :
    obstruction E 0 (R^2) Eu 0 Fu (R*d) (2*R*d) 0 (-4*d^2) = 0 := by
  unfold obstruction cof
  ring

theorem initialSign (R d : ℝ) (hr : 0 < R) (ht : 0 < 1-2/R+2*d) :
    0 < -12*(-1+2/R-2*d-d^2)*R^3 := by
  have hp : 0 < -12*(-1+2/R-2*d-d^2) := by nlinarith [sq_nonneg d]
  exact mul_pos hp (by positivity)

open Filter Topology

/- The rescaled shift b, the shape coefficient a, the shift coefficient f
   and the slope s have continuous right extensions. Only s(0) matters. -/
def opening (h : ℝ) (a f b s : ℝ → ℝ) (u : ℝ) :=
  h*(4*u*(1-u))^4*a u + (u^3*b u)^2*f u +
    16*h*(4*u*(1-u))^3*(1-2*u)*s u

def openingRatio (h : ℝ) (a f b s : ℝ → ℝ) (u : ℝ) :=
  u*h*(4*(1-u))^4*a u + u^3*(b u)^2*f u +
    16*h*(4*(1-u))^3*(1-2*u)*s u

theorem openingFactor (h : ℝ) (a f b s : ℝ → ℝ) (u : ℝ) :
    opening h a f b s u = u^3 * openingRatio h a f b s u := by
  unfold opening openingRatio
  ring

theorem openingLimit (h : ℝ) (a f b s : ℝ → ℝ)
    (ha : ContinuousAt a 0) (hf : ContinuousAt f 0)
    (hb : ContinuousAt b 0) (hs : ContinuousAt s 0) :
    Tendsto (openingRatio h a f b s) (𝓝 0) (𝓝 (1024*h*s 0)) := by
  have hc : ContinuousAt (openingRatio h a f b s) 0 := by
    unfold openingRatio
    fun_prop
  have he : openingRatio h a f b s 0 = 1024*h*s 0 := by
    unfold openingRatio
    ring
  rw [← he]
  exact hc

theorem switchObstruction (h R d : ℝ) (a f b s : ℝ → ℝ)
    (hh : 0 < h) (hr : 0 < R) (ht : 0 < 1-2/R+2*d)
    (ha : ContinuousAt a 0) (hf : ContinuousAt f 0)
    (hb : ContinuousAt b 0) (hs : ContinuousAt s 0)
    (h0 : s 0 = -12*(-1+2/R-2*d-d^2)*R^3) :
    ∀ᶠ u in 𝓝[>] (0:ℝ), 0 < opening h a f b s u := by
  have hs0 : 0 < s 0 := by rw [h0]; exact initialSign R d hr ht
  have hp : 0 < 1024*h*s 0 := by positivity
  have lim : Tendsto (openingRatio h a f b s) (𝓝[>] (0:ℝ)) (𝓝 (1024*h*s 0)) :=
    (openingLimit h a f b s ha hf hb hs).mono_left nhdsWithin_le_nhds
  filter_upwards [self_mem_nhdsWithin, lim.eventually (lt_mem_nhds hp)] with u hu hx
  rw [openingFactor]
  exact mul_pos (pow_pos (show 0 < u from hu) 3) hx

theorem movingControl :
    1024*(1/96:ℝ)*(-12*(-1+2/4-2*0-0^2)*4^3) = 4096 := by norm_num

#print axioms equatorMixed
#print axioms equatorCancel
#print axioms equatorSplit
#print axioms inactiveJet
#print axioms initialSign
#print axioms openingFactor
#print axioms openingLimit
#print axioms switchObstruction
#print axioms movingControl

/- Cubic jet for an initially static, angular radius. In the scaled
   expression r²C, U is delta_uqq, V is delta_uu + q delta_uuq,
   T is r²(1 + 3q²)v', and H is delta_qq. Higher terms are external. -/
theorem angularDerivatives (r U V T H v : ℝ) :
    r^2*(4*(-U+r*V-T/2) - 2*(-2*U+6*r*v) - 2*(2*r*V-T)) + 4*H =
      4*H - 12*r^3*v := by
  ring

def angularLead (r h d : ℝ) := (1-2/r)*(12288*h*r^3-4*d)

theorem angularCoefficient (r h d : ℝ) :
    (-1+2/r)*(4*d-12*r^3*(1024*h)) = angularLead r h d := by
  unfold angularLead
  ring

theorem angularCondition (r h d : ℝ) (hr : 2 < r) :
    angularLead r h d = 0 ↔ d = 3072*h*r^3 := by
  have hp : 0 < 1-2/r := sub_pos.mpr
    ((div_lt_iff₀ (show 0 < r by linarith)).mpr (by linarith))
  unfold angularLead
  rw [mul_eq_zero, or_iff_right (ne_of_gt hp)]
  constructor <;> intro he <;> linarith

theorem angularProfile (r h A B q : ℝ) :
    HasDerivAt (fun x : ℝ => 1536*h*r^3*x^2 + A*x + B) (3072*h*r^3*q + A) q ∧
    HasDerivAt (fun x : ℝ => 3072*h*r^3*x + A) (3072*h*r^3) q := by
  constructor
  · convert (((((hasDerivAt_id' q).pow 2).const_mul (1536*h*r^3)).add
      ((hasDerivAt_id' q).const_mul A)).add_const B) using 1
    ring
  · simpa only [mul_one] using
      (((hasDerivAt_id' q).const_mul (3072*h*r^3)).add_const A)

theorem angularSmoothStart (r h : ℝ) (hr : 2 < r) (hh : 0 < h) :
    angularLead r h 0 ≠ 0 := by
  rw [Ne, angularCondition r h 0 hr]
  have hr0 : 0 < r := by linarith
  exact ne_of_lt (by positivity)

theorem angularControls :
    angularLead 4 (1/96) 0 = 4096 ∧ angularLead 4 (1/96) 2048 = 0 ∧
      angularLead 4 0 0 = 0 := by
  norm_num [angularLead]

#print axioms angularDerivatives
#print axioms angularCoefficient
#print axioms angularCondition
#print axioms angularProfile
#print axioms angularSmoothStart
#print axioms angularControls

/- P1-3. Right jets at a static round start. Here alpha is the initial
   squared lapse. f, d and e denote f(q), f'(q), f''(q). -/
def fourthTerm (r alpha h f d e z : ℝ) :=
  -4*alpha*(z + 1536*h*r^2*(10*r-1)) + 24*r*(3*d^2-2*f*e)

def fourthNonlinear (q f d e : ℝ) :=
  -36*f^2 - 24*q*f*d + 36*(1-q^2)*d^2 - 24*(1-q^2)*f*e

theorem fourthReduction (r alpha h q f d e z : ℝ)
    (hs : r*alpha = r-2) :
    -alpha*(4*z + 61440*h*r^3 - 6144*h*r^2 + r^2*fourthNonlinear q f d e) +
      36*r^2*(d^2-alpha*(f+q*d)^2) - 24*r^2*f*e +
      24*alpha*r^2*q*f*(2*d+q*e) = fourthTerm r alpha h f d e z := by
  unfold fourthTerm fourthNonlinear
  linear_combination (-36*r*d^2+24*r*f*e) * hs

theorem fourthProfile (r alpha h q e a b z : ℝ)
    (ha : alpha ≠ 0) :
    fourthTerm r alpha h (e*q^2/2+a*q+b) (e*q+a) e z = 0 ↔
      z = 6*r*(2*e^2*q^2+4*e*a*q+3*a^2-2*b*e)/alpha -
          1536*h*r^2*(10*r-1) := by
  unfold fourthTerm
  rw [eq_sub_iff_add_eq, eq_div_iff ha]
  constructor
  · intro hx
    linear_combination (-1/4) * hx
  · intro hx
    linear_combination -4 * hx

theorem fourthControls (q : ℝ) :
    fourthTerm 4 (1/2) (1/96) (1024*q^2) (2048*q) 2048
        (12*33554432*q^2-2*4992) = 0 ∧
    fourthTerm 4 (1/2) (1/96) (1024*q^2) (2048*q) 2048
        (12*33554432*q^2-2*4992+2) = -4 := by
  unfold fourthTerm
  constructor <;> ring

/- Scaled pressure derivative for the two prescribed normal acceleration rates. -/
theorem onsetPressure (r s f kp km : ℝ)
    (hp : s^3*kp = 6*f) (hm : s^2*km = 6*f) :
    s^3*(r*(kp-km)) = 6*r*(1-s)*f := by
  linear_combination r*hp - r*s*hm

theorem profileNonzero (e a b : ℝ) (he : 0 < e) :
    ∃ q ∈ Ioo (-1:ℝ) 1, e*q^2/2 + a*q + b ≠ 0 := by
  by_contra h
  push_neg at h
  have hm := h (-1/2) (by constructor <;> norm_num)
  have hz := h 0 (by constructor <;> norm_num)
  have hp := h (1/2) (by constructor <;> norm_num)
  have ez : e = 0 := by
    linear_combination 4*hm + 4*hp - 8*hz
  exact (ne_of_gt he) ez

/- The density below can be extended constantly to the inactive side.
   The right pressure rate p is a supplied jump condition. -/
theorem onsetLaw (r s f k p : ℝ) (law dens : ℝ → ℝ)
    (hr : 0 < r) (hs : s < 1) (hf : f ≠ 0)
    (flat : HasDerivAt dens 0 0) (hl : HasDerivAt law k (dens 0))
    (jumpRate : s^3*p = 6*r*(1-s)*f) :
    deriv (law ∘ dens) 0 ≠ p := by
  have hd : HasDerivAt (law ∘ dens) 0 0 := by
    simpa only [mul_zero] using hl.comp 0 flat
  have hn := mul_ne_zero (show 6*r*(1-s) ≠ 0 from
      ne_of_gt (mul_pos (by positivity) (sub_pos.mpr hs))) hf
  rw [hd.deriv]
  intro hp
  apply hn
  rw [← jumpRate, ← hp, mul_zero]

theorem dimPoleStart (h : ℝ) (hp : 0 < h) (hb : h ≤ 1/96) :
    0 < 6*(256*h)*(16-512*h) := by
  exact mul_pos (by positivity) (by linarith)

#print axioms fourthReduction
#print axioms fourthProfile
#print axioms fourthControls
#print axioms onsetPressure
#print axioms profileNonzero
#print axioms onsetLaw
#print axioms dimPoleStart

/- Time-component balance. The sphere operator on g is x, y = 1-3q^2,
   v3 = 4*k4, and b is the constant part of the order-three shift.
   Multiply the coefficient equation by r*s^3 and use 2/r = 1-s^2. -/
theorem firstTimeBalance (r s q f g x y b k : ℝ) :
    let density := -s^2*(1-s^2)*g - 2*s^3*(1-s)*g + s^2*(1-s)*x -
      32*s^2 + 2*r*s^2*(s-1)*y*k - 9*r*f^2*(1-s)
    let current := 4*s^2*(1-s)*x - 6*q*s^2*b + s^2*(2*r*s-2*r-3)*y*(4*k)
    let enthalpy := 2*s^3*(1-s) + s^2*(1-s)^2/2
    let pressureRate := 6*r*(1-s)*f
    let source := 64 - 3*q*b - 3*y*(4*k)/2
    (-4*density + current - 8*g*enthalpy - 6*f*pressureRate = 2*s^2*source) := by
  dsimp only
  ring

#print axioms firstTimeBalance
end
end StarWarp.Junction
