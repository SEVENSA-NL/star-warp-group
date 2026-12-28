import Mathlib.Tactic

namespace StarWarp.Grade

variable {A : Type*} [Ring A]

def C (a x : A) := a*x - x*a
def P (a x : A) := a*x + x*a

/- Two factors of i in the CAA term are included in the sign.
   The first argument of nest is the outer generator. -/
def nest (caa : Bool) (a b x : A) :=
  if caa then P a (P b x) else -C a (C b x)

/- For a fixed derivative direction, k is its Clifford generator.
   u indexes the input form and v indexes the output form.
   g is the generator of the direct contraction, possibly zero.
   a and b are the input and output bivectors. -/
def raw (caa : Bool) (g v a x : A) :=
  (C g x + C g x) + nest caa v a x

def dual (caa : Bool) (g u b x : A) :=
  -(C g x + C g x) + nest caa b u x

def symbol (caa : Bool) (g v a u b x : A) :=
  raw caa g v a x - dual caa g u b x

section Pairing
variable (tr : A →+ ℝ) (cyc : ∀ a b, tr (a*b) = tr (b*a))

include cyc in
theorem moveC (a x y : A) : tr (y * C a x) = -tr (x * C a y) := by
  have rot (p q r : A) : tr (p * (q*r)) = tr (r * (p*q)) := by
    rw [← mul_assoc, cyc (p*q) r]
  simp only [C, mul_sub, map_sub]
  rw [rot y a x, rot x a y]
  ring

include cyc in
theorem moveP (a x y : A) : tr (y * P a x) = tr (x * P a y) := by
  have rot (p q r : A) : tr (p * (q*r)) = tr (r * (p*q)) := by
    rw [← mul_assoc, cyc (p*q) r]
  simp only [P, mul_add, map_add]
  rw [rot y a x, rot x a y]
  ring

include cyc in
theorem reverseNest (caa : Bool) (a b x y : A) :
    tr (y * nest caa a b x) = tr (x * nest caa b a y) := by
  cases caa
  · simp only [nest, Bool.false_eq_true, if_false, mul_neg, map_neg]
    rw [moveC tr cyc a (C b x) y, cyc (C b x) (C a y), moveC tr cyc b x (C a y)]
    ring
  · simp only [nest, if_true]
    rw [moveP tr cyc a (P b x) y, cyc (P b x) (P a y), moveP tr cyc b x (P a y)]

include cyc in
theorem transposeBlock (caa : Bool) (g u b x y : A) :
    tr (y * raw caa g u b x) = tr (x * dual caa g u b y) := by
  simp only [raw, dual, mul_add, mul_neg, map_add, map_neg]
  rw [moveC tr cyc g x y, reverseNest tr cyc caa u b x y]
  ring

/- Real cosine and sine amplitudes with unit derivative frequency.
   Both insertions are kept before using the transpose. -/
include cyc in
theorem vary (caa : Bool) (g v a u b x y : A) :
    HasDerivAt (fun t : ℝ =>
      t * (tr (x * raw caa g v a y) - tr (y * raw caa g u b x)) / 8)
      (tr (x * symbol caa g v a u b y) / 8) 0 := by
  rw [transposeBlock tr cyc caa g u b x y]
  simp only [symbol, mul_sub, map_sub]
  simpa [mul_sub] using (((hasDerivAt_id' (0 : ℝ)).mul_const
    (tr (x * raw caa g v a y) - tr (x * dual caa g u b y))).div_const 8)

end Pairing

theorem flip (s : A →+* A) (caa : Bool) (g v a u b x : A)
    (hg : s g = -g) (hv : s v = -v) (hu : s u = -u)
    (ha : s a = a) (hb : s b = b) :
    s (symbol caa g v a u b x) = -symbol caa g v a u b (s x) := by
  cases caa <;>
    simp [symbol, raw, dual, nest, C, P, hg, hv, hu, ha, hb] <;> noncomm_ring

theorem sameGrade (s : A →+* A) (tr : A →+ ℝ) (inv : ∀ z, tr (s z) = tr z)
    (caa : Bool) (g v a u b x y : A)
    (hg : s g = -g) (hv : s v = -v) (hu : s u = -u)
    (ha : s a = a) (hb : s b = b)
    (h : (s x = x ∧ s y = y) ∨ (s x = -x ∧ s y = -y)) :
    tr (x * symbol caa g v a u b y) = 0 := by
  have hz : s (x * symbol caa g v a u b y) = -(x * symbol caa g v a u b y) := by
    rw [map_mul, flip s caa g v a u b y hg hv hu ha hb]
    rcases h with ⟨hx,hy⟩ | ⟨hx,hy⟩
    · rw [hx, hy, mul_neg]
    · rw [hx, hy]
      cases caa <;>
        simp [symbol, raw, dual, nest, C, P] <;> noncomm_ring
  have t := inv (x * symbol caa g v a u b y)
  rw [hz, map_neg] at t
  linarith

theorem commDiff (caa : Bool) (u a x : A) :
    nest caa u a x - nest caa a u x =
      if caa then C (C u a) x else -C (C u a) x := by
  cases caa <;> simp [nest, C, P] <;> noncomm_ring

theorem diagonal (k u x : A) (hu : u*u = 1) (h : u*k = -(k*u)) :
    symbol false k u (k*u) u (k*u) x = 6 * C k x ∧
    symbol true k u (k*u) u (k*u) x = 2 * C k x := by
  have e : C u (k*u) = -(k+k) := by
    unfold C
    rw [← mul_assoc u k u, h, neg_mul, mul_assoc k u u, hu, mul_one]
    noncomm_ring
  have aux (caa : Bool) :
      symbol caa k u (k*u) u (k*u) x =
      4*C k x + (nest caa u (k*u) x - nest caa (k*u) u x) := by
    unfold symbol raw dual
    noncomm_ring
  rw [aux false, aux true, commDiff false, commDiff true, e]
  constructor <;> simp [C] <;> noncomm_ring

theorem mixed (tr : A →+ ℝ) (norm : tr 1 = 1)
    (k u : A) (hk : k*k = 1) (hu : u*u = 1) (h : u*k = -(k*u)) :
    tr ((k*u) * symbol false k u (k*u) u (k*u) u) = -12 ∧
    tr ((k*u) * symbol true k u (k*u) u (k*u) u) = -4 := by
  have sq : (k*u)*(k*u) = -1 := by
    rw [mul_assoc k u (k*u), ← mul_assoc u k u, h, neg_mul, mul_assoc k u u,
      hu, mul_one, mul_neg, hk]
  have e : C k u = 2*(k*u) := by
    rw [C, h]; noncomm_ring
  have d := diagonal k u u hu h
  have a : (k*u) * symbol false k u (k*u) u (k*u) u = -(12 : A) := by
    rw [d.1, e]
    calc
      _ = 12 * ((k*u)*(k*u)) := by noncomm_ring
      _ = _ := by rw [sq, mul_neg, mul_one]
  have b : (k*u) * symbol true k u (k*u) u (k*u) u = -(4 : A) := by
    rw [d.2, e]
    calc
      _ = 4 * ((k*u)*(k*u)) := by noncomm_ring
      _ = _ := by rw [sq, mul_neg, mul_one]
  rw [a,b]
  have nat (n : ℕ) : tr (n : A) = n := by
    induction n with
    | zero => simp
    | succ n ih => rw [Nat.cast_succ, map_add, ih, norm, Nat.cast_succ]
  rw [map_neg, map_neg, show (12 : A) = ((12 : ℕ) : A) by norm_num,
    show (4 : A) = ((4 : ℕ) : A) by norm_num, nat, nat]
  norm_num

/- Raw longitudinal input vanishes, but the opposite row survives. -/
theorem longitudinal (k u : A) (hk : k*k = 1) (h : u*k = -(k*u)) :
    raw false (-u) k (k*u) k = 8*(k*u) ∧
    raw true (-u) k (k*u) k = 4*(k*u) ∧
    ∀ (caa : Bool) (x : A), raw caa 0 u 0 x = 0 := by
  have a : (k*u)*k = -u := by rw [mul_assoc, h, mul_neg, ← mul_assoc, hk, one_mul]
  have b : k*(k*u) = u := by rw [← mul_assoc, hk, one_mul]
  refine ⟨?_, ?_, ?_⟩
  · unfold raw
    simp [nest, C, a, b, h]
    noncomm_ring
    rw [h]
    abel
  · unfold raw
    simp [nest, C, P, a, b, h]
    noncomm_ring
  · intro caa x
    cases caa <;> simp [raw, nest, C, P]

#print axioms moveC
#print axioms moveP
#print axioms reverseNest
#print axioms transposeBlock
#print axioms vary
#print axioms flip
#print axioms sameGrade
#print axioms commDiff
#print axioms diagonal
#print axioms mixed
#print axioms longitudinal


/- Frame transformations at one point. The derivative of the frame
is an independent first jet. Components transform by the same shift. -/
def rotate (g : Aˣ) (x : A) : A := (↑g⁻¹ : A) * x * ↑g

theorem shifted (g : Aˣ) (j w b : A) :
    (rotate g w + (↑g⁻¹ : A)*j) - (rotate g b + (↑g⁻¹ : A)*j) =
      rotate g (w-b) := by
  simp [rotate, mul_sub, sub_mul]

theorem rotateMul (g : Aˣ) (x y : A) :
    rotate g x * rotate g y = rotate g (x*y) := by
  simp only [rotate, mul_assoc]
  rw [← mul_assoc (↑g : A) (↑g⁻¹ : A), g.mul_inv, one_mul]

theorem traceFrame (tr : A →+ ℝ) (cyc : ∀ a b, tr (a*b) = tr (b*a))
    (g : Aˣ) (x : A) : tr (rotate g x) = tr x := by
  unfold rotate
  rw [cyc, ← mul_assoc, g.mul_inv, one_mul]

theorem derivativeFrame (g : Aˣ) (j x dx b : A) :
    (rotate g dx + C (rotate g x) ((↑g⁻¹ : A)*j)) +
      C (rotate g b + (↑g⁻¹ : A)*j) (rotate g x) =
    rotate g (dx + C b x) := by
  have add (a c : A) : rotate g (a+c) = rotate g a + rotate g c := by
    simp [rotate, mul_add, add_mul]
  have sub (a c : A) : rotate g (a-c) = rotate g a - rotate g c := by
    simp [rotate, mul_sub, sub_mul]
  unfold C
  rw [add, sub, ← rotateMul, ← rotateMul]
  noncomm_ring

theorem blockFrame (z : Aˣ) (caa : Bool) (g v a x : A) :
    raw caa (rotate z g) (rotate z v) (rotate z a) (rotate z x) =
      rotate z (raw caa g v a x) := by
  have cc (j y : A) : C (rotate z j) (rotate z y) = rotate z (C j y) := by
    rw [C, rotateMul, rotateMul]
    simp [rotate, C, mul_sub, sub_mul]
  have pp (j y : A) : P (rotate z j) (rotate z y) = rotate z (P j y) := by
    rw [P, rotateMul, rotateMul]
    simp [rotate, P, mul_add, add_mul]
  cases caa <;> simp only [raw, nest, Bool.false_eq_true, if_false, if_true, cc, pp] <;>
    simp [rotate, mul_add, add_mul]

theorem invariantBlock (tr : A →+ ℝ) (cyc : ∀ a b, tr (a*b) = tr (b*a))
    (z : Aˣ) (caa : Bool) (g v a x y : A) :
    tr (rotate z y * raw caa (rotate z g) (rotate z v) (rotate z a) (rotate z x)) =
      tr (y * raw caa g v a x) := by
  rw [blockFrame, rotateMul, traceFrame tr cyc]

#print axioms shifted
#print axioms rotateMul
#print axioms traceFrame
#print axioms derivativeFrame
#print axioms blockFrame
#print axioms invariantBlock
/- Compare a literal single star after the wedge with a metric pairing. -/
theorem degreeCheck (n : ℕ) (h : 2 < n) :
    1 + (n - (n-1)) = 2 ∧ 1 + (n - (n-1)) ≠ n ∧
    1 + (n - (n - (n-1))) = n ∧ (-1 : ℤ)^(13*(14-13)+7) = 1 := by
  refine ⟨by omega, by omega, by omega, by norm_num⟩

#print axioms degreeCheck
end StarWarp.Grade
