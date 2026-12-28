import Mathlib.Tactic

/- Sparse coordinate certificates. Indices 0,1,2,3 stand for u,r,q,φ.
Each equality retains all nonzero terms of the indicated contraction.
The inputs are explicit coordinate derivatives, not a manifold library. -/
namespace StarWarp.Exterior
noncomputable section
set_option maxHeartbeats 1600000

/- Inverse times metric. -/
theorem inverse00 :
    (-1 : ℝ)*(-1) =
    1 := by
  ring

theorem inverse10 (r m a q : ℝ) (hr : r ≠ 0) :
    (-1)*(a^2*r^2*(1 - q^2) - 2*a*q*r + 2*m/r - 1) + ((2*a*q*r^2 - 2*m + r)/r)*(-1) + (-a*q^2 + a)*(a*r^2) =
    0 := by
  field_simp; ring

theorem inverse11 :
    (-1 : ℝ)*(-1) =
    1 := by
  ring

theorem inverse12 (r a q : ℝ) (hw : q^2 - 1 ≠ 0) :
    (-1)*(a*r^2) + (-a*q^2 + a)*(-r^2/(q^2 - 1)) =
    0 := by
  field_simp; ring

theorem inverse20 (r a q : ℝ) (hr : r ≠ 0) :
    (-a*q^2 + a)*(-1) + ((1 - q^2)/r^2)*(a*r^2) =
    0 := by
  field_simp; ring

theorem inverse22 (r q : ℝ) (hr : r ≠ 0) (hw : q^2 - 1 ≠ 0) :
    ((1 - q^2)/r^2)*(-r^2/(q^2 - 1)) =
    1 := by
  field_simp; ring

theorem inverse33 (r q : ℝ) (hr : r ≠ 0) (hw : q^2 - 1 ≠ 0) :
    (-1/(r^2*(q^2 - 1)))*(r^2*(1 - q^2)) =
    1 := by
  field_simp; ring

/- Twice the symmetric connection with first index raised. -/
theorem connection000 (r m a q : ℝ) (hr : r ≠ 0) :
    (-1)*(-2*a^2*r*(1 - q^2) + 2*a*q + 2*m/r^2) =
    -2*a^2*q^2*r + 2*a^2*r - 2*a*q - 2*m/r^2 := by
  field_simp; ring

theorem connection002 (r a : ℝ) :
    (-1)*(-2*a*r) =
    2*a*r := by
  ring

theorem connection022 (r q : ℝ) (hw : q^2 - 1 ≠ 0) :
    (-1)*(2*r/(q^2 - 1)) =
    -2*r/(q^2 - 1) := by
  field_simp

theorem connection033 (r q : ℝ) :
    (-1)*(-2*r*(1 - q^2)) =
    -2*q^2*r + 2*r := by
  ring

theorem connection100 (r m a q dm da : ℝ) (hr : r ≠ 0) :
    (-1)*(da*(2*a*r^2*(1 - q^2) - 2*q*r) + 2*dm/r) + ((2*a*q*r^2 - 2*m + r)/r)*(-2*a^2*r*(1 - q^2) + 2*a*q + 2*m/r^2) + (-a*q^2 + a)*(2*a^2*q*r^2 + 2*a*r + 2*da*r^2) =
    2*a^3*q^3*r^2 - 2*a^3*q*r^2 - 4*a^2*m*q^2 + 4*a^2*m + 4*a^2*q^2*r + 2*a*q + 2*da*q*r - 2*dm/r - 4*m^2/r^3 + 2*m/r^2 := by
  field_simp; ring

theorem connection101 (r m a q : ℝ) (hr : r ≠ 0) :
    (-1)*(2*a^2*r*(1 - q^2) - 2*a*q - 2*m/r^2) + (-a*q^2 + a)*(2*a*r) =
    2*a*q + 2*m/r^2 := by
  field_simp; ring

theorem connection102 (r m a q : ℝ) (hr : r ≠ 0) :
    (-1)*(-2*a^2*q*r^2 - 2*a*r) + ((2*a*q*r^2 - 2*m + r)/r)*(-2*a*r) =
    -2*a^2*q*r^2 + 4*a*m := by
  field_simp; ring

theorem connection112 (r a q : ℝ) (hw : q^2 - 1 ≠ 0) :
    (-1)*(2*a*r) + (-a*q^2 + a)*(-2*r/(q^2 - 1)) =
    0 := by
  field_simp; ring

theorem connection122 (r m a q : ℝ) (hr : r ≠ 0) (hw : q^2 - 1 ≠ 0) :
    ((2*a*q*r^2 - 2*m + r)/r)*(2*r/(q^2 - 1)) + (-a*q^2 + a)*(2*q*r^2/(q^2 - 1)^2) =
    2*a*q*r^2/(q^2 - 1) - 4*m/(q^2 - 1) + 2*r/(q^2 - 1) := by
  field_simp; ring

theorem connection133 (r m a q : ℝ) (hr : r ≠ 0) :
    ((2*a*q*r^2 - 2*m + r)/r)*(-2*r*(1 - q^2)) + (-a*q^2 + a)*(2*q*r^2) =
    2*a*q^3*r^2 - 2*a*q*r^2 - 4*m*q^2 + 4*m + 2*q^2*r - 2*r := by
  field_simp; ring

theorem connection200 (r m a q da : ℝ) (hr : r ≠ 0) :
    (-a*q^2 + a)*(-2*a^2*r*(1 - q^2) + 2*a*q + 2*m/r^2) + ((1 - q^2)/r^2)*(2*a^2*q*r^2 + 2*a*r + 2*da*r^2) =
    -2*a^3*q^4*r + 4*a^3*q^2*r - 2*a^3*r - 4*a^2*q^3 + 4*a^2*q - 2*a*m*q^2/r^2 + 2*a*m/r^2 - 2*a*q^2/r + 2*a/r - 2*da*q^2 + 2*da := by
  field_simp; ring

theorem connection201 (r a q : ℝ) (hr : r ≠ 0) :
    ((1 - q^2)/r^2)*(2*a*r) =
    -2*a*q^2/r + 2*a/r := by
  field_simp; ring

theorem connection202 (r a q : ℝ) :
    (-a*q^2 + a)*(-2*a*r) =
    2*a^2*q^2*r - 2*a^2*r := by
  ring

theorem connection212 (r q : ℝ) (hr : r ≠ 0) (hw : q^2 - 1 ≠ 0) :
    ((1 - q^2)/r^2)*(-2*r/(q^2 - 1)) =
    2/r := by
  field_simp; ring

theorem connection222 (r a q : ℝ) (hr : r ≠ 0) (hw : q^2 - 1 ≠ 0) :
    (-a*q^2 + a)*(2*r/(q^2 - 1)) + ((1 - q^2)/r^2)*(2*q*r^2/(q^2 - 1)^2) =
    -2*a*q^2*r/(q^2 - 1) + 2*a*r/(q^2 - 1) - 2*q/(q^2 - 1) := by
  field_simp; ring

theorem connection233 (r a q : ℝ) (hr : r ≠ 0) :
    (-a*q^2 + a)*(-2*r*(1 - q^2)) + ((1 - q^2)/r^2)*(2*q*r^2) =
    -2*a*q^4*r + 4*a*q^2*r - 2*a*r - 2*q^3 + 2*q := by
  field_simp; ring

theorem connection313 (r q : ℝ) (hr : r ≠ 0) (hw : q^2 - 1 ≠ 0) :
    (-1/(r^2*(q^2 - 1)))*(2*r*(1 - q^2)) =
    2/r := by
  field_simp; ring

theorem connection323 (r q : ℝ) (hr : r ≠ 0) (hw : q^2 - 1 ≠ 0) :
    (-1/(r^2*(q^2 - 1)))*(-2*q*r^2) =
    2*q/(q^2 - 1) := by
  field_simp

/- Trace of the connection. -/
theorem trace0 (r m a q : ℝ) (hr : r ≠ 0) :
    (-a^2*q^2*r + a^2*r - a*q - m/r^2) + (a*q + m/r^2) + (a^2*q^2*r - a^2*r) =
    0 := by
  field_simp; ring

theorem trace1 (r : ℝ) (hr : r ≠ 0) :
    (1/r) + (1/r) =
    2/r := by
  field_simp; ring

theorem trace2 (r a q : ℝ) (hw : q^2 - 1 ≠ 0) :
    (a*r) + (-a*q^2*r/(q^2 - 1) + a*r/(q^2 - 1) - q/(q^2 - 1)) + (q/(q^2 - 1)) =
    0 := by
  field_simp; ring

/- Ricci = divergence minus trace derivative plus trace product minus matrix product. -/
theorem ricci00 (r m a q dm da : ℝ) (hr : r ≠ 0) :
    (da*(-2*a*q^2*r + 2*a*r - q) - dm/r^2) + (2*a^3*q^3*r - 2*a^3*q*r + 2*a^2*q^2 + da*q + dm/r^2 + 6*m^2/r^4 - 2*m/r^3) + (-4*a^3*q^3*r + 4*a^3*q*r - 6*a^2*q^2 + 2*a^2 - 2*a*m*q/r^2 - 2*a*q/r - 2*da*q) + (2/r)*(a^3*q^3*r^2 - a^3*q*r^2 - 2*a^2*m*q^2 + 2*a^2*m + 2*a^2*q^2*r + a*q + da*q*r - dm/r - 2*m^2/r^3 + m/r^2) - ((-a^2*q^2*r + a^2*r - a*q - m/r^2)*(-a^2*q^2*r + a^2*r - a*q - m/r^2) + (a*r)*(-a^3*q^4*r + 2*a^3*q^2*r - a^3*r - 2*a^2*q^3 + 2*a^2*q - a*m*q^2/r^2 + a*m/r^2 - a*q^2/r + a/r - da*q^2 + da) + (a*q + m/r^2)*(a*q + m/r^2) + (-a^2*q*r^2 + 2*a*m)*(-a*q^2/r + a/r) + (-a^3*q^4*r + 2*a^3*q^2*r - a^3*r - 2*a^2*q^3 + 2*a^2*q - a*m*q^2/r^2 + a*m/r^2 - a*q^2/r + a/r - da*q^2 + da)*(a*r) + (-a*q^2/r + a/r)*(-a^2*q*r^2 + 2*a*m) + (a^2*q^2*r - a^2*r)*(a^2*q^2*r - a^2*r)) =
    -2*(dm + 3*m*a*q)/r^2 := by
  field_simp; ring

theorem ricci01 (r m a q : ℝ) (hr : r ≠ 0) :
    (-2*m/r^3) + (-2*a*q/r) + (2/r)*(a*q + m/r^2) - ((a*r)*(-a*q^2/r + a/r) + (a^2*q^2*r - a^2*r)*(1/r)) =
    0 := by
  field_simp; ring

theorem ricci02 (r m a q da : ℝ) (hr : r ≠ 0) (hw : q^2 - 1 ≠ 0) :
    (da*r) + (-2*a^2*q*r) + (2*a^2*q*r) + (2/r)*(-a^2*q*r^2 + 2*a*m) - ((-a^2*q^2*r + a^2*r - a*q - m/r^2)*(a*r) + (a*r)*(a^2*q^2*r - a^2*r) + (-a^2*q*r^2 + 2*a*m)*(1/r) + (-a^3*q^4*r + 2*a^3*q^2*r - a^3*r - 2*a^2*q^3 + 2*a^2*q - a*m*q^2/r^2 + a*m/r^2 - a*q^2/r + a/r - da*q^2 + da)*(-r/(q^2 - 1)) + (-a*q^2/r + a/r)*(a*q*r^2/(q^2 - 1) - 2*m/(q^2 - 1) + r/(q^2 - 1)) + (a^2*q^2*r - a^2*r)*(-a*q^2*r/(q^2 - 1) + a*r/(q^2 - 1) - q/(q^2 - 1))) =
    0 := by
  field_simp; ring

theorem ricci11 (r : ℝ) (hr : r ≠ 0) :
    (2/r^2) - ((1/r)*(1/r) + (1/r)*(1/r)) =
    0 := by
  field_simp; ring

theorem ricci12 (r a q : ℝ) (hr : r ≠ 0) (hw : q^2 - 1 ≠ 0) :
    0 - ((-a*q^2/r + a/r)*(-r/(q^2 - 1)) + (1/r)*(-a*q^2*r/(q^2 - 1) + a*r/(q^2 - 1) - q/(q^2 - 1)) + (1/r)*(q/(q^2 - 1))) =
    0 := by
  field_simp; ring

theorem ricci22 (r m a q : ℝ) (hr : r ≠ 0) (hw : q^2 - 1 ≠ 0) :
    (2*a*q*r/(q^2 - 1) + 1/(q^2 - 1)) + (2*a*q^3*r/(q^2 - 1)^2 - 2*a*q*r/(q^2 - 1) - 2*a*q*r/(q^2 - 1)^2 + 2*q^2/(q^2 - 1)^2 - 1/(q^2 - 1)) + (2/r)*(a*q*r^2/(q^2 - 1) - 2*m/(q^2 - 1) + r/(q^2 - 1)) - ((a*r)*(a*r) + (-r/(q^2 - 1))*(a^2*q^2*r - a^2*r) + (a*q*r^2/(q^2 - 1) - 2*m/(q^2 - 1) + r/(q^2 - 1))*(1/r) + (a^2*q^2*r - a^2*r)*(-r/(q^2 - 1)) + (1/r)*(a*q*r^2/(q^2 - 1) - 2*m/(q^2 - 1) + r/(q^2 - 1)) + (-a*q^2*r/(q^2 - 1) + a*r/(q^2 - 1) - q/(q^2 - 1))*(-a*q^2*r/(q^2 - 1) + a*r/(q^2 - 1) - q/(q^2 - 1)) + (q/(q^2 - 1))*(q/(q^2 - 1))) =
    0 := by
  field_simp; ring

theorem ricci33 (r m a q : ℝ) (hr : r ≠ 0) (hw : q^2 - 1 ≠ 0) :
    (2*a*q^3*r - 2*a*q*r + q^2 - 1) + (-4*a*q^3*r + 4*a*q*r - 3*q^2 + 1) + (2/r)*(a*q^3*r^2 - a*q*r^2 - 2*m*q^2 + 2*m + q^2*r - r) - ((a*q^3*r^2 - a*q*r^2 - 2*m*q^2 + 2*m + q^2*r - r)*(1/r) + (-a*q^4*r + 2*a*q^2*r - a*r - q^3 + q)*(q/(q^2 - 1)) + (1/r)*(a*q^3*r^2 - a*q*r^2 - 2*m*q^2 + 2*m + q^2*r - r) + (q/(q^2 - 1))*(-a*q^4*r + 2*a*q^2*r - a*r - q^3 + q)) =
    0 := by
  field_simp; ring

theorem einsteinDensity (r m a q dm : ℝ) (hr : r ≠ 0) :
    (-2*(dm + 3*m*a*q)/r^2) / (8*Real.pi) =
    (-dm - 3*m*a*q)/(4*Real.pi*r^2) := by
  have hp := Real.pi_pos
  field_simp; ring

#print axioms inverse00
#print axioms inverse10
#print axioms inverse11
#print axioms inverse12
#print axioms inverse20
#print axioms inverse22
#print axioms inverse33
#print axioms connection000
#print axioms connection002
#print axioms connection022
#print axioms connection033
#print axioms connection100
#print axioms connection101
#print axioms connection102
#print axioms connection112
#print axioms connection122
#print axioms connection133
#print axioms connection200
#print axioms connection201
#print axioms connection202
#print axioms connection212
#print axioms connection222
#print axioms connection233
#print axioms connection313
#print axioms connection323
#print axioms trace0
#print axioms trace1
#print axioms trace2
#print axioms ricci00
#print axioms ricci01
#print axioms ricci02
#print axioms ricci11
#print axioms ricci12
#print axioms ricci22
#print axioms ricci33
#print axioms einsteinDensity
end
end StarWarp.Exterior
