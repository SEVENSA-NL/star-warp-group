import Mathlib.Tactic

namespace StarWarp.Blades
noncomputable section
open Finset

/- λ = -1 for CCC and +1 for CAA. The signs a,b,c commute the common
blade through the momentum, input and test generators. -/
def entry (l a b c : ℝ) :=
  -2*l*(1+a*b*c) + (1-a)*(c-b)

theorem transverse (l a b c : ℝ) (hl : l^2 = 1) :
    l*((-1+l*c)*(1-l*a*b)-(1+l*b)*(1+l*a*c)) = entry l a b c := by
  unfold entry
  linear_combination (a*b+c-b-a*c-2*l*a*b*c)*hl

theorem sameAxis (l a b : ℝ) (hb : b^2 = 1) :
    entry l a b b + 4*(1+a) = (4-2*l)*(1+a) := by
  unfold entry
  linear_combination -2*l*a*hb

theorem axial (l a b c : ℝ) (hl : l^2 = 1) (ha : a^2 = 1) :
    -2*(1-b)+l*(1-l*a*b)*(1+l*a) = (l+a-2)*(1-b) ∧
    2*(1+c)-l*(1+l*a)*(1+l*a*c) = (2-l-a)*(1+c) := by
  constructor
  · linear_combination (a-a*b-l*b)*hl - l^3*b*ha
  · linear_combination (-a-a*c-l*c)*hl - l^3*c*ha

/- Grouped rows divided by four. P,Q sum signed amplitudes on the
two transverse sign classes. z is the signed axial amplitude. -/
def row (l a c P Q z x : ℝ) : ℝ :=
  (4*(1+a)*x + entry l a 1 c * P + entry l a (-1) c * Q +
    (2-l-a)*(1+c)*z)/4

def axialRow (l a Q : ℝ) : ℝ := (l+a-2)*Q/2

abbrev I := Fin 13
abbrev Vec := I → ℝ

def passes (l a : ℝ) (u v : Finset I) (y : Vec) (z : ℝ) : Prop :=
  let P := ∑ i ∈ u, y i
  let Q := ∑ i ∈ v, y i
  axialRow l a Q = 0 ∧
  (∀ i ∈ u, row l a 1 P Q z (y i) = 0) ∧
  (∀ i ∈ v, row l a (-1) P Q z (y i) = 0)

variable (u v : Finset I) (y : Vec) (z : ℝ)

theorem uniformSum (t : ℝ) (h : ∀ i ∈ u, 2*y i = t) :
    2*(∑ i ∈ u, y i) = (u.card:ℝ)*t := by
  rw [mul_sum, sum_congr (rfl : u = u) h, sum_const, nsmul_eq_mul]

theorem resonance :
    (∀ i ∈ u, 2*y i = ∑ j ∈ u, y j) ↔
    (∀ i ∈ u, y i = 0) ∨ (u.card = 2 ∧ ∃ t, ∀ i ∈ u, y i = t) := by
  constructor
  · intro h
    by_cases hc : u.card = 2
    · exact Or.inr ⟨hc, (∑ j ∈ u, y j)/2, fun i hi => by linarith [h i hi]⟩
    have hc' : (u.card:ℝ) ≠ 2 := by exact_mod_cast hc
    have hs := uniformSum u y _ h
    have he : (∑ j ∈ u, y j) = 0 := by
      apply (mul_eq_zero.mp (show ((u.card:ℝ)-2)*(∑ j ∈ u, y j) = 0 by linarith)).resolve_left
      exact sub_ne_zero.mpr hc'
    exact Or.inl (fun i hi => by linarith [h i hi])
  · rintro (h|⟨hc,t,h⟩) i hi
    · rw [sum_eq_zero h,h i hi,mul_zero]
    · rw [sum_congr (rfl : u = u) h,sum_const,nsmul_eq_mul,hc,h i hi]
      norm_num

theorem cccPlus :
    passes (-1) 1 u v y z ↔
    (∀ i ∈ u, y i = -z / ((u.card:ℝ)+2)) ∧ (∀ i ∈ v, y i = 0) := by
  have hp : (u.card:ℝ)+2 ≠ 0 := by positivity
  unfold passes
  dsimp only [axialRow,row,entry]
  constructor
  · rintro ⟨hv,hu,hw⟩
    have h : ∀ i ∈ u, 2*y i = -(∑ j ∈ u, y j)-z := by
      intro i hi
      linarith [hu i hi]
    have hs := uniformSum u y _ h
    refine ⟨?_, fun i hi => by linarith [hw i hi]⟩
    intro i hi
    rw [eq_div_iff hp]
    linear_combination ((u.card:ℝ)+2)/2 * h i hi - 1/2 * hs
  · rintro ⟨hu,hv⟩
    rw [sum_eq_zero hv, sum_congr (rfl : u = u) hu, sum_const, nsmul_eq_mul]
    refine ⟨by norm_num, ?_, ?_⟩
    · intro i hi
      rw [hu i hi]
      field_simp
      ring
    · intro i hi
      rw [hv i hi]
      ring

theorem caaPlus :
    passes 1 1 u v y z ↔
    (∀ i ∈ u, 2*y i = ∑ j ∈ u, y j) ∧
    (∀ i ∈ v, 2*y i = ∑ j ∈ v, y j) := by
  unfold passes
  dsimp only [axialRow,row,entry]
  constructor
  · rintro ⟨_,hu,hv⟩
    exact ⟨fun i hi => by linarith [hu i hi], fun i hi => by linarith [hv i hi]⟩
  · rintro ⟨hu,hv⟩
    exact ⟨by ring, fun i hi => by linarith [hu i hi], fun i hi => by linarith [hv i hi]⟩

theorem cccMinus :
    passes (-1) (-1) u v y z ↔
    (∑ i ∈ v, y i) = 0 ∧ (u.Nonempty → z = 0) := by
  unfold passes
  dsimp only [axialRow,row,entry]
  constructor
  · rintro ⟨h,hu,_⟩
    refine ⟨by linarith, ?_⟩
    rintro ⟨i,hi⟩
    linarith [hu i hi]
  · rintro ⟨h,hu⟩
    exact ⟨by linarith, fun i hi => by linarith [hu ⟨i,hi⟩], fun _ _ => by ring⟩

theorem caaMinus :
    passes 1 (-1) u v y z ↔
    (∑ i ∈ v, y i) = 0 ∧ (u.Nonempty → z = 0) ∧
    (v.Nonempty → (∑ i ∈ u, y i) = 0) := by
  unfold passes
  dsimp only [axialRow,row,entry]
  constructor
  · rintro ⟨h,hu,hv⟩
    refine ⟨by linarith, ?_, ?_⟩
    · rintro ⟨i,hi⟩
      linarith [hu i hi]
    · rintro ⟨i,hi⟩
      linarith [hv i hi]
  · rintro ⟨h,hu,hv⟩
    exact ⟨by linarith, fun i hi => by linarith [hu ⟨i,hi⟩],
      fun i hi => by linarith [hv ⟨i,hi⟩]⟩

theorem nonNullCounts :
    2^14 * 14 = (229376 : ℕ) ∧
    2^13 + 12*2^13 + 2 = (106498 : ℕ) ∧
    2^13 + 2*78 + 11*2^13 + 4 = (98464 : ℕ) := by decide

/- Paired null blocks. u and v now partition twelve spectator axes.
A,B,C,D are the axial entries of the two blades. X,Z on u and Y,W
on v denote spectator entries. P,Q,R,S are their respective sums.
Each predicate keeps empty classes empty. -/
variable (A B C D P Q R S : ℝ) (X Y Z W : Vec)

theorem cccOpposite :
    (-B+3*C-Q+S = 0 ∧ 3*B-C+Q-S = 0 ∧
     2*B+2*Q-2*S = 0 ∧ 2*C-2*Q+2*S = 0 ∧
     (∀ i ∈ u, A-D+P-R+2*X i-2*Z i = 0 ∧ 2*B-2*C+2*Q-2*S = 0) ∧
     (∀ i ∈ v, B-C+Q-S-2*W i+2*Y i = 0)) ↔
    (B = 0 ∧ C = 0 ∧ Q = S ∧
     (∀ i ∈ u, 2*(X i-Z i) = D-A-P+R) ∧
     (∀ i ∈ v, Y i = W i)) := by
  constructor
  · rintro ⟨h,j,k,n,f,g⟩
    exact ⟨by linarith, by linarith, by linarith,
      fun i hi => by linarith [(f i hi).1], fun i hi => by linarith [g i hi]⟩
  · rintro ⟨h,j,k,f,g⟩
    exact ⟨by linarith, by linarith, by linarith, by linarith,
      fun i hi => ⟨by linarith [f i hi], by linarith⟩, fun i hi => by linarith [g i hi]⟩

theorem cccSame :
    (-Q = 0 ∧ A+3*B-2*C+P-2*S = 0 ∧ 3*A+B-2*D+P-2*S = 0 ∧
     (∀ i ∈ u, A+B-2*C-2*D+P-2*S+2*X i = 0) ∧
     (∀ i ∈ v, Q+2*Y i = 0)) ↔
    (Q = 0 ∧ 2*C = A+3*B+P-2*S ∧ 2*D = 3*A+B+P-2*S ∧
     (∀ i ∈ u, 2*X i = 3*(A+B)+P-2*S) ∧
     (∀ i ∈ v, Y i = 0)) := by
  constructor <;> rintro ⟨h,j,k,f,g⟩ <;>
    exact ⟨by linarith, by linarith, by linarith,
      fun i hi => by linarith [f i hi], fun i hi => by linarith [g i hi]⟩

theorem caaOpposite :
    (C-S = 0 ∧ B-Q = 0 ∧ B-S = 0 ∧ C-Q = 0 ∧
     (∀ i ∈ u, -P+R+2*X i-2*Z i = 0 ∧ B-C = 0) ∧
     (∀ i ∈ v, -B+C-Q+S-2*W i+2*Y i = 0 ∧ -2*A+2*D-2*P+2*R = 0)) ↔
    (B = Q ∧ C = Q ∧ Q = S ∧
     (∀ i ∈ u, 2*(X i-Z i) = P-R) ∧
     (∀ i ∈ v, Y i = W i) ∧ (v.Nonempty → A = D-P+R)) := by
  constructor
  · rintro ⟨h,j,k,n,f,g⟩
    refine ⟨by linarith, by linarith, by linarith,
      fun i hi => by linarith [(f i hi).1], fun i hi => by linarith [(g i hi).1], ?_⟩
    rintro ⟨i,hi⟩
    linarith [(g i hi).2]
  · rintro ⟨h,j,k,f,g,n⟩
    exact ⟨by linarith, by linarith, by linarith, by linarith,
      fun i hi => ⟨by linarith [f i hi], by linarith⟩,
      fun i hi => ⟨by linarith [g i hi], by linarith [n ⟨i,hi⟩]⟩⟩

theorem caaSame :
    (-2*R = 0 ∧ B-C-P-S = 0 ∧ A-D-P-S = 0 ∧
     (∀ i ∈ u, -B-D-P+2*X i = 0 ∧ -A-C-P+2*X i = 0) ∧
     (∀ i ∈ v, -Q+2*R+2*Y i = 0)) ↔
    (R = 0 ∧ B = C+P+S ∧ A = D+P+S ∧
     (∀ i ∈ u, 2*X i = C+D+2*P+S) ∧
     (∀ i ∈ v, 2*Y i = Q)) := by
  constructor
  · rintro ⟨h,j,k,f,g⟩
    exact ⟨by linarith, by linarith, by linarith,
      fun i hi => by linarith [(f i hi).1], fun i hi => by linarith [g i hi]⟩
  · rintro ⟨h,j,k,f,g⟩
    exact ⟨by linarith, by linarith, by linarith,
      fun i hi => ⟨by linarith [f i hi], by linarith [f i hi]⟩,
      fun i hi => by linarith [g i hi]⟩

theorem nullCounts :
    2*14*2^12 = (114688 : ℕ) ∧ 2*13*2^12 + 2*66 + 2 = (106630 : ℕ) ∧
    114688-106498 = (8190 : ℕ) ∧ 106630-98464 = (8166 : ℕ) := by decide

#print axioms cccOpposite
#print axioms cccSame
#print axioms caaOpposite
#print axioms caaSame
#print axioms nullCounts

#print axioms transverse
#print axioms sameAxis
#print axioms axial
#print axioms uniformSum
#print axioms resonance
#print axioms cccPlus
#print axioms caaPlus
#print axioms cccMinus
#print axioms caaMinus
#print axioms nonNullCounts
end
end StarWarp.Blades
