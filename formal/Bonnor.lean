import Mathlib.Tactic

/- Explicit local contractions in the Bonnor chart. Indices 0 to 3
are u, r, q, φ. Variables G,H,J,K,L are the successive angular jets
of G through order four. b,c,d,e are those of b through order three.
t and v are b_u and b_uq. The inputs impose G_u = -G² c.
For the coordinate transcription and domain see docs/Bonnor.md. -/
namespace StarWarp.Bonnor
noncomputable section
set_option maxHeartbeats 2400000

/- Inverse times metric. -/
theorem inverse00 :
    (-1 : ℝ)*(-1) =
    1 := by
  ring

theorem inverse10 (r m G H J b c : ℝ) (hr : r ≠ 0) :
    (-1)*(G*b^2*r^2 + J/2 + 2*m/r + r*(G*c + H*b)) + (-J/2 - 2*m/r - r*(G*c + H*b))*(-1) + (G*b)*(b*r^2) =
    0 := by
  field_simp; ring

theorem inverse11 :
    (-1 : ℝ)*(-1) =
    1 := by
  ring

theorem inverse12 (r G b : ℝ) (hG : G ≠ 0) :
    (-1)*(b*r^2) + (G*b)*(r^2/G) =
    0 := by
  field_simp; ring

theorem inverse20 (r G b : ℝ) (hr : r ≠ 0) :
    (G*b)*(-1) + (G/r^2)*(b*r^2) =
    0 := by
  field_simp; ring

theorem inverse22 (r G : ℝ) (hr : r ≠ 0) (hG : G ≠ 0) :
    (G/r^2)*(r^2/G) =
    1 := by
  field_simp

theorem inverse33 (r G : ℝ) (hr : r ≠ 0) (hG : G ≠ 0) :
    (1/(G*r^2))*(G*r^2) =
    1 := by
  field_simp

/- Twice the symmetric connection with first index raised. -/
theorem connection000 (r m G H b c : ℝ) (hr : r ≠ 0) :
    (-1)*(-2*G*b^2*r - G*c - H*b + 2*m/r^2) =
    2*G*b^2*r + G*c + H*b - 2*m/r^2 := by
  field_simp; ring

theorem connection002 (r b : ℝ) :
    (-1)*(-2*b*r) =
    2*b*r := by
  ring

theorem connection022 (r G : ℝ) (hG : G ≠ 0) :
    (-1)*(-2*r/G) =
    2*r/G := by
  field_simp

theorem connection033 (r G : ℝ) :
    (-1)*(-2*G*r) =
    2*G*r := by
  ring

theorem connection100 (r m dm G H J K b c d e t v : ℝ) (hr : r ≠ 0) :
    (-1)*(-G^2*c*(b^2*r^2 + c*r) - G^2*e/2 - G*H*d - G*J*c + G*r*v + H*(-2*G*d - 2*H*c)/2 + b*r*(-G^2*d - 2*G*H*c) + 2*dm/r + t*(2*G*b*r^2 + H*r)) + (-J/2 - 2*m/r - r*(G*c + H*b))*(-2*G*b^2*r - G*c - H*b + 2*m/r^2) + (G*b)*(-G*d*r - H*(b^2*r^2 + c*r) - J*b*r - K/2 - c*(2*G*b*r^2 + H*r) + 2*r^2*t) =
    G^2*b^2*c*r^2 + 2*G^2*c^2*r + G^2*e/2 + G*H*b^3*r^2 + 2*G*H*b*c*r + 2*G*H*d + 3*G*J*c/2 - G*K*b/2 + 4*G*b^2*m - G*r*v + H^2*b^2*r + H^2*c + H*J*b/2 - H*r*t - J*m/r^2 - 2*dm/r - 4*m^2/r^3 := by
  field_simp; ring

theorem connection101 (r m G H b c : ℝ) (hr : r ≠ 0) :
    (-1)*(2*G*b^2*r + G*c + H*b - 2*m/r^2) + (G*b)*(2*b*r) =
    -G*c - H*b + 2*m/r^2 := by
  field_simp; ring

theorem connection102 (r m G H J K b c d : ℝ) (hr : r ≠ 0) :
    (-1)*(G*d*r + H*(b^2*r^2 + c*r) + J*b*r + K/2 + c*(2*G*b*r^2 + H*r)) + (-J/2 - 2*m/r - r*(G*c + H*b))*(-2*b*r) + (G*b)*(c*r^2) =
    G*b*c*r^2 - G*d*r + H*b^2*r^2 - 2*H*c*r - K/2 + 4*b*m := by
  field_simp; ring

theorem connection112 (r G b : ℝ) (hG : G ≠ 0) :
    (-1)*(2*b*r) + (G*b)*(2*r/G) =
    0 := by
  field_simp; ring

theorem connection122 (r m G H J b c : ℝ) (hr : r ≠ 0) (hG : G ≠ 0) :
    (-1)*(c*r^2) + (-J/2 - 2*m/r - r*(G*c + H*b))*(-2*r/G) + (G*b)*(-H*r^2/G^2) =
    c*r^2 + H*b*r^2/G + J*r/G + 4*m/G := by
  field_simp; ring

theorem connection133 (r m G H J b c : ℝ) (hr : r ≠ 0) :
    (-1)*(G^2*c*r^2) + (-J/2 - 2*m/r - r*(G*c + H*b))*(-2*G*r) + (G*b)*(-H*r^2) =
    G^2*c*r^2 + G*H*b*r^2 + G*J*r + 4*G*m := by
  field_simp; ring

theorem connection200 (r m G H J K b c d t : ℝ) (hr : r ≠ 0) :
    (G*b)*(-2*G*b^2*r - G*c - H*b + 2*m/r^2) + (G/r^2)*(-G*d*r - H*(b^2*r^2 + c*r) - J*b*r - K/2 - c*(2*G*b*r^2 + H*r) + 2*r^2*t) =
    -2*G^2*b^3*r - 3*G^2*b*c - G^2*d/r - 2*G*H*b^2 - 2*G*H*c/r - G*J*b/r - G*K/(2*r^2) + 2*G*b*m/r^2 + 2*G*t := by
  field_simp; ring

theorem connection201 (r G b : ℝ) (hr : r ≠ 0) :
    (G/r^2)*(2*b*r) =
    2*G*b/r := by
  field_simp

theorem connection202 (r G b c : ℝ) (hr : r ≠ 0) :
    (G*b)*(-2*b*r) + (G/r^2)*(c*r^2) =
    -2*G*b^2*r + G*c := by
  field_simp

theorem connection212 (r G : ℝ) (hr : r ≠ 0) (hG : G ≠ 0) :
    (G/r^2)*(2*r/G) =
    2/r := by
  field_simp

theorem connection222 (r G H b : ℝ) (hr : r ≠ 0) (hG : G ≠ 0) :
    (G*b)*(-2*r/G) + (G/r^2)*(-H*r^2/G^2) =
    -2*b*r - H/G := by
  field_simp; ring

theorem connection233 (r G H b : ℝ) (hr : r ≠ 0) :
    (G*b)*(-2*G*r) + (G/r^2)*(-H*r^2) =
    -2*G^2*b*r - G*H := by
  field_simp; ring

theorem connection303 (r G c : ℝ) (hr : r ≠ 0) (hG : G ≠ 0) :
    (1/(G*r^2))*(-G^2*c*r^2) =
    -G*c := by
  field_simp

theorem connection313 (r G : ℝ) (hr : r ≠ 0) (hG : G ≠ 0) :
    (1/(G*r^2))*(2*G*r) =
    2/r := by
  field_simp

theorem connection323 (r G H : ℝ) (hr : r ≠ 0) (hG : G ≠ 0) :
    (1/(G*r^2))*(H*r^2) =
    H/G := by
  field_simp

/- Trace of the connection. -/
theorem trace0 (r m G H b c : ℝ) (hr : r ≠ 0) :
    (G*b^2*r + G*c/2 + H*b/2 - m/r^2) + (-G*c/2 - H*b/2 + m/r^2) + (-G*b^2*r + G*c/2) + (-G*c/2) =
    0 := by
  field_simp; ring

theorem trace1 (r : ℝ) (hr : r ≠ 0) :
    (1/r) + (1/r) =
    2/r := by
  field_simp; ring

theorem trace2 (r G H b : ℝ) (hG : G ≠ 0) :
    (b*r) + (-b*r - H/(2*G)) + (H/(2*G)) =
    0 := by
  field_simp; ring

/- Ricci = divergence minus trace derivative plus trace product minus matrix product. -/
theorem ricci00 (r m dm G H J K L b c d e t v : ℝ) (hr : r ≠ 0) :
    (-G^2*c*(b^2*r + c/2) + G*v/2 + b*(-G^2*d - 2*G*H*c)/2 - dm/r^2 + t*(2*G*b*r + H/2)) + (G^2*b^2*c*r + G^2*c^2 + G*H*b^3*r + G*H*b*c - G*v/2 + H^2*b^2/2 - H*t/2 + J*m/r^3 + dm/r^2 + 6*m^2/r^4) + (-G^2*e/(2*r) - G*K*b/(2*r) - G*L/(4*r^2) + G*v + H*(-2*G*b^3*r - 3*G*b*c - G*d/r - H*b^2 - H*c/r - J*b/(2*r) - K/(4*r^2) + b*m/r^2 + t) + J*(-G*b^2 - G*c/r) + c*(-3*G^2*b^2*r - 3*G^2*c/2 - 2*G*H*b - G*J/(2*r) + G*m/r^2) + d*(-3*G^2*b/2 - G*H/r)) + (2/r)*(G^2*b^2*c*r^2/2 + G^2*c^2*r + G^2*e/4 + G*H*b^3*r^2/2 + G*H*b*c*r + G*H*d + 3*G*J*c/4 - G*K*b/4 + 2*G*b^2*m - G*r*v/2 + H^2*b^2*r/2 + H^2*c/2 + H*J*b/4 - H*r*t/2 - J*m/(2*r^2) - dm/r - 2*m^2/r^3) - ((G*b^2*r + G*c/2 + H*b/2 - m/r^2)*(G*b^2*r + G*c/2 + H*b/2 - m/r^2) + (b*r)*(-G^2*b^3*r - 3*G^2*b*c/2 - G^2*d/(2*r) - G*H*b^2 - G*H*c/r - G*J*b/(2*r) - G*K/(4*r^2) + G*b*m/r^2 + G*t) + (-G*c/2 - H*b/2 + m/r^2)*(-G*c/2 - H*b/2 + m/r^2) + (G*b*c*r^2/2 - G*d*r/2 + H*b^2*r^2/2 - H*c*r - K/4 + 2*b*m)*(G*b/r) + (-G^2*b^3*r - 3*G^2*b*c/2 - G^2*d/(2*r) - G*H*b^2 - G*H*c/r - G*J*b/(2*r) - G*K/(4*r^2) + G*b*m/r^2 + G*t)*(b*r) + (G*b/r)*(G*b*c*r^2/2 - G*d*r/2 + H*b^2*r^2/2 - H*c*r - K/4 + 2*b*m) + (-G*b^2*r + G*c/2)*(-G*b^2*r + G*c/2) + (-G*c/2)*(-G*c/2)) =
    2*(-(H*K+G*L)/8 + 3*m*(c*G+b*H)/2 - dm)/r^2 := by
  field_simp; ring

theorem ricci01 (r m G H b c : ℝ) (hr : r ≠ 0) :
    (-2*m/r^3) + (G*c/r + H*b/r) + (2/r)*(-G*c/2 - H*b/2 + m/r^2) - ((b*r)*(G*b/r) + (-G*b^2*r + G*c/2)*(1/r) + (-G*c/2)*(1/r)) =
    0 := by
  field_simp; ring

theorem ricci02 (r m G H J K b c d t : ℝ) (hr : r ≠ 0) (hG : G ≠ 0) :
    (r*t) + (G*b*c*r - G*d/2 + H*b^2*r - H*c) + (-2*G*b*c*r + G*d/2 + H*(-b^2*r + c/2)) + (2/r)*(G*b*c*r^2/2 - G*d*r/2 + H*b^2*r^2/2 - H*c*r - K/4 + 2*b*m) - ((G*b^2*r + G*c/2 + H*b/2 - m/r^2)*(b*r) + (b*r)*(-G*b^2*r + G*c/2) + (G*b*c*r^2/2 - G*d*r/2 + H*b^2*r^2/2 - H*c*r - K/4 + 2*b*m)*(1/r) + (-G^2*b^3*r - 3*G^2*b*c/2 - G^2*d/(2*r) - G*H*b^2 - G*H*c/r - G*J*b/(2*r) - G*K/(4*r^2) + G*b*m/r^2 + G*t)*(r/G) + (G*b/r)*(c*r^2/2 + H*b*r^2/(2*G) + J*r/(2*G) + 2*m/G) + (-G*b^2*r + G*c/2)*(-b*r - H/(2*G)) + (-G*c/2)*(H/(2*G))) =
    0 := by
  field_simp; ring

theorem ricci11 (r : ℝ) (hr : r ≠ 0) :
    (2/r^2) - ((1/r)*(1/r) + (1/r)*(1/r)) =
    0 := by
  field_simp; ring

theorem ricci12 (r G H b : ℝ) (hr : r ≠ 0) (hG : G ≠ 0) :
    0 - ((G*b/r)*(r/G) + (1/r)*(-b*r - H/(2*G)) + (1/r)*(H/(2*G))) =
    0 := by
  field_simp; ring

theorem ricci22 (r m G H J b c : ℝ) (hr : r ≠ 0) (hG : G ≠ 0) :
    (c*r) + (c*r + H*b*r/G + J/(2*G)) + (-c*r - J/(2*G) + H^2/(2*G^2)) + (2/r)*(c*r^2/2 + H*b*r^2/(2*G) + J*r/(2*G) + 2*m/G) - ((b*r)*(b*r) + (r/G)*(-G*b^2*r + G*c/2) + (c*r^2/2 + H*b*r^2/(2*G) + J*r/(2*G) + 2*m/G)*(1/r) + (-G*b^2*r + G*c/2)*(r/G) + (1/r)*(c*r^2/2 + H*b*r^2/(2*G) + J*r/(2*G) + 2*m/G) + (-b*r - H/(2*G))*(-b*r - H/(2*G)) + (H/(2*G))*(H/(2*G))) =
    0 := by
  field_simp; ring

theorem ricci33 (r m G H J b c : ℝ) (hr : r ≠ 0) (hG : G ≠ 0) :
    (-G^2*c*r) + (G^2*c*r + G*H*b*r + G*J/2) + (-G^2*c*r - G*J/2 + H*(-2*G*b*r - H/2)) + (2/r)*(G^2*c*r^2/2 + G*H*b*r^2/2 + G*J*r/2 + 2*G*m) - ((G*r)*(-G*c/2) + (G^2*c*r^2/2 + G*H*b*r^2/2 + G*J*r/2 + 2*G*m)*(1/r) + (-G^2*b*r - G*H/2)*(H/(2*G)) + (-G*c/2)*(G*r) + (1/r)*(G^2*c*r^2/2 + G*H*b*r^2/2 + G*J*r/2 + 2*G*m) + (H/(2*G))*(-G^2*b*r - G*H/2)) =
    0 := by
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
#print axioms connection303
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
end
end StarWarp.Bonnor
