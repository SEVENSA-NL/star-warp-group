import Mathlib.Tactic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv

namespace StarWarp.Constraints
noncomputable section
open Finset

/- Entries for H/4 after identifying the output with an input using the
signed one-form pairing. The partner blade reverses all spectator signs. -/
def e (l a b c : ℝ) := -2*l*(1+a*b*c)+(1-a)*(c-b)
def off (l a b c : ℝ) := -e l a b c / 4
def toAxis (l a b : ℝ) := (l+a-2)*(1-b)/4
def fromAxis (l a c : ℝ) := -(2-l-a)*(1+c)/4

theorem partner (l a b c : ℝ) :
    off l a (-c) (-b) = off l a b c ∧
    toAxis l a (-c) = fromAxis l a c ∧ fromAxis l a (-b) = toAxis l a b := by
  unfold off e toAxis fromAxis
  constructor
  · ring
  constructor <;> ring

def ax (l a Q : ℝ) := (l+a-2)*Q/2
def row (l a c z P Q x : ℝ) :=
  fromAxis l a c*z + off l a 1 c*P + off l a (-1) c*Q - (1+a)*x

theorem contrast (l a c x : ℝ) :
    ax l a 0 = 0 ∧ row l a c 0 0 0 x = -(1+a)*x := by
  unfold ax row
  constructor <;> ring

/- Individual coordinates x and y belong to the positive and negative
commutation classes of sizes p and q. P and Q are their class sums.
First apply B, then the sign-swapped partner B transposed. -/
def gram (l a p q z P Q x y : ℝ) : ℝ × ℝ × ℝ :=
  let Z := ax l a Q
  let X := row l a 1 z P Q x
  let Y := row l a (-1) z P Q y
  let F := p*row l a 1 z P Q 0 - (1+a)*P
  let G := q*row l a (-1) z P Q 0 - (1+a)*Q
  (ax l a F, row l a (-1) Z G F X, row l a 1 Z G F Y)

theorem cccPlus (p q z P Q x y : ℝ) :
    gram (-1) 1 p q z P Q x y =
      (p*z+(p+2)*P, 4*x+(p+2)*z+(p+4)*P, 4*y+(q+5)*Q) := by
  simp only [gram,row,ax,off,e,fromAxis,Prod.mk.injEq]
  constructor
  · ring
  constructor <;> ring

theorem cccMinus (p q z P Q x y : ℝ) :
    gram (-1) (-1) p q z P Q x y =
      (4*p*(z+Q), 0, 4*p*z+4*(p+1)*Q) := by
  simp only [gram,row,ax,off,e,fromAxis,Prod.mk.injEq]
  constructor
  · ring
  constructor <;> ring

theorem caaPlus (p q z P Q x y : ℝ) :
    gram 1 1 p q z P Q x y = (0, 4*x+(p-4)*P, 4*y+(q-4)*Q) := by
  simp only [gram,row,ax,off,e,fromAxis,Prod.mk.injEq]
  constructor
  · ring
  constructor <;> ring

theorem caaMinus (p q z P Q x y : ℝ) :
    gram 1 (-1) p q z P Q x y = (p*z, 4*q*P, Q) := by
  simp only [gram,row,ax,off,e,fromAxis,Prod.mk.injEq]
  constructor
  · ring
  constructor <;> ring

theorem twoRoots (p q u : ℝ) :
    (u-4*p)*(u-4*q*(p+1))-4*p*(4*p*q) =
      u^2-4*(p+q+p*q)*u+16*p*q := by ring

theorem splitRoots (p q : ℝ) (hp : 0 < p) (hq : 0 < q) :
    0 < (4*(p+q+p*q))^2-4*16*p*q := by
  have h : 0 < 16*p*q*(2*p+2*q+p*q) := by positivity
  linarith only [h, sq_nonneg (p-q)]

abbrev I := Fin 14
abbrev Vec := I → ℝ
abbrev Block := I → I → ℝ
def trB (B : Block) : Block := fun i j => B j i
def act (B : Block) (x : Vec) : Vec := fun i => ∑ j, B i j * x j
def dot (x y : Vec) : ℝ := ∑ i, x i * y i

theorem adjoint (B : Block) (x y : Vec) :
    dot x (act (trB B) y) = dot (act B x) y := by
  simp only [dot,act,trB,mul_sum,sum_mul]
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  ring

/- X sin(theta), Y cos(theta), with theta differentiated along a unit
axis of squared length s at frequency w. -/
def pair (B : Block) (k w s : ℝ) (x y : Vec) : Prop :=
  (∀ i, k*x i = s*w*act (trB B) y i) ∧ (∀ i, k*y i = -w*act B x i)

theorem eliminate (B : Block) (k w s : ℝ) (x y : Vec) (hk : k ≠ 0) :
    pair B k w s x y ↔
      (∀ i, k^2*x i + s*w^2*act (trB B) (act B x) i = 0) ∧
      (∀ i, k*y i = -w*act B x i) := by
  have key (h : ∀ i, k*y i = -w*act B x i) (i : I) :
      k*act (trB B) y i = -w*act (trB B) (act B x) i := by
    change k*(∑ j, trB B i j * y j) = -w*(∑ j, trB B i j * act B x j)
    rw [mul_sum,mul_sum]
    apply sum_congr rfl
    intro j _
    linear_combination trB B i j * h j
  constructor
  · rintro ⟨f,h⟩
    refine ⟨fun i => ?_,h⟩
    linear_combination k*f i + s*w*key h i
  · rintro ⟨f,h⟩
    refine ⟨fun i => mul_left_cancel₀ hk ?_,h⟩
    linear_combination f i - s*w*key h i

theorem quadratic (B : Block) (k w s : ℝ) (x y : Vec) (hk : k ≠ 0)
    (h : pair B k w s x y) :
    k^2*dot x x + s*w^2*dot (act B x) (act B x) = 0 := by
  rw [← adjoint B x (act B x)]
  unfold dot
  rw [mul_sum,mul_sum,← sum_add_distrib]
  apply sum_eq_zero
  intro i _
  linear_combination x i * ((eliminate B k w s x y hk).mp h).1 i

theorem timelike (B : Block) (k w s : ℝ) (x y : Vec) (hk : k ≠ 0)
    (h : pair B k w s x y) (hx : ∃ i, x i ≠ 0) : s < 0 := by
  have nn (v : Vec) : 0 ≤ dot v v := sum_nonneg fun i _ => mul_self_nonneg (v i)
  have xp : 0 < dot x x := by
    obtain ⟨i,hi⟩ := hx
    apply sum_pos' (fun j _ => mul_self_nonneg (x j))
    exact ⟨i,mem_univ i,by simpa only [sq] using sq_pos_of_ne_zero hi⟩
  by_contra! a
  exact (ne_of_gt (add_pos_of_pos_of_nonneg
    (mul_pos (sq_pos_of_ne_zero hk) xp) (mul_nonneg (mul_nonneg a (sq_nonneg w)) (nn (act B x)))))
      (quadratic B k w s x y hk h)

theorem shell (B : Block) (k w s u : ℝ) (x y : Vec) (hk : k ≠ 0)
    (hx : ∃ i, x i ≠ 0) (he : ∀ i, act (trB B) (act B x) i = u*x i)
    (hy : ∀ i, k*y i = -w*act B x i) :
    pair B k w s x y ↔ k^2 + s*w^2*u = 0 := by
  rw [eliminate B k w s x y hk]
  constructor
  · rintro ⟨h,_⟩
    obtain ⟨i,hi⟩ := hx
    have t := h i
    rw [he i] at t
    exact (mul_eq_zero.mp (show (k^2+s*w^2*u)*x i = 0 by linear_combination t)).resolve_right hi
  · intro h
    refine ⟨fun i => ?_,hy⟩
    rw [he i]
    linear_combination x i*h

/- Apply to the determinant of the real sine-cosine system along the
positive ray of a null momentum. Boost covariance is an input. -/
theorem nullRay (d : ℝ → ℝ) (hd : Continuous d) (h0 : d 0 ≠ 0)
    (hs : ∀ t : ℝ, 0 < t → d t = d 1) : d 1 ≠ 0 := by
  have sub : Set.Ioi (0 : ℝ) ⊆ {t | d t = d 1} := fun t ht => hs t ht
  have inc := closure_minimal sub (isClosed_eq hd continuous_const)
  rw [closure_Ioi] at inc
  have e : d 0 = d 1 := inc (show (0:ℝ) ∈ Set.Ici 0 by simp)
  exact e ▸ h0

theorem frequencies :
    (229376 - 106498 : ℕ) = 2*61439 ∧ (229376 - 98464 : ℕ) = 2*65456 := by decide

/- At fixed spatial frequency x is the time-kernel component, y is the
range component and v its velocity. Invertibility of the compressed
algebraic block A and the time block E is supplied separately. -/
theorem constrainedFlow {X Y : Type*} [AddCommGroup X] [AddCommGroup Y]
    (A : X ≃ X) (B : Y → X) (C : X → Y) (D : Y → Y) (E : Y ≃ Y)
    (x : X) (y v : Y) :
    (A x + B y = 0 ∧ E v + (C x + D y) = 0) ↔
      x = A.symm (-B y) ∧ v = E.symm (-(C (A.symm (-B y)) + D y)) := by
  have hx : A x + B y = 0 ↔ x = A.symm (-B y) := by
    rw [add_eq_zero_iff_eq_neg, A.eq_symm_apply]
  rw [hx]
  constructor
  · rintro ⟨rfl,h⟩
    exact ⟨rfl, E.eq_symm_apply.mpr (add_eq_zero_iff_eq_neg.mp h)⟩
  · rintro ⟨rfl,rfl⟩
    exact ⟨rfl, by rw [Equiv.apply_symm_apply, neg_add_cancel]⟩

/- The two negative-axis equations use a transverse signed contrast.
f multiplies the vector, g and h its two bivector partners. -/
def system (k : ℝ) (f g h : ℝ → ℝ → ℝ) : Prop :=
  ∀ t u : ℝ,
    k*f t u + 2*deriv (fun x => g x u) t + 2*deriv (h t) u = 0 ∧
    k*g t u = 2*deriv (fun x => f x u) t ∧
    k*h t u = 2*deriv (f t) u

open Real
def mode (r n t u : ℝ) := exp (r*t)*cos (n*u)
def first (k r n t u : ℝ) := (2*r/k)*mode r n t u
def other (k r n t u : ℝ) := (-2*n/k)*exp (r*t)*sin (n*u)

theorem exactWave (k r n : ℝ) (hk : k ≠ 0) (hn : 4*n^2 = k^2 + 4*r^2) :
    system k (mode r n) (first k r n) (other k r n) := by
  intro t u
  have de : HasDerivAt (fun x : ℝ => exp (r*x)) (exp (r*t)*r) t := by
    simpa using ((hasDerivAt_id' t).const_mul r).exp
  have dc : HasDerivAt (fun x : ℝ => cos (n*x)) (-sin (n*u)*n) u := by
    simpa using ((hasDerivAt_id' u).const_mul n).cos
  have ds : HasDerivAt (fun x : ℝ => sin (n*x)) (cos (n*u)*n) u := by
    simpa using ((hasDerivAt_id' u).const_mul n).sin
  have dt : HasDerivAt (fun x => mode r n x u) (exp (r*t)*r*cos (n*u)) t :=
    de.mul_const (cos (n*u))
  have du : HasDerivAt (mode r n t) (exp (r*t)*(-sin (n*u)*n)) u :=
    dc.const_mul (exp (r*t))
  have dg : HasDerivAt (fun x => first k r n x u)
      ((2*r/k)*(exp (r*t)*r*cos (n*u))) t := dt.const_mul (2*r/k)
  have dh : HasDerivAt (other k r n t)
      ((-2*n/k)*exp (r*t)*(cos (n*u)*n)) u := ds.const_mul ((-2*n/k)*exp (r*t))
  rw [dg.deriv,dh.deriv,dt.deriv,du.deriv]
  unfold first other mode
  refine ⟨?_,?_,?_⟩
  · apply mul_left_cancel₀ hk
    field_simp
    linear_combination -(exp (r*t)*cos (n*u))*hn
  · field_simp
  · field_simp

theorem arbitraryGrowth (k r : ℝ) (hk : k ≠ 0) :
    ∃ n : ℝ, system k (mode r n) (first k r n) (other k r n) ∧
      ∀ t : ℝ, mode r n t 0 = exp (r*t) := by
  refine ⟨√(k^2/4+r^2), exactWave _ _ _ hk ?_, ?_⟩
  · rw [Real.sq_sqrt (by positivity)]
    ring
  · intro t
    simp [mode]

theorem threshold (k n r : ℝ) (hn : 4*n^2 = k^2+4*r^2) :
    k^2 < 4*n^2 ↔ r ≠ 0 := by
  constructor
  · rintro h rfl
    linarith
  · intro h
    linarith [sq_pos_of_ne_zero h]

/- A grade-seven or grade-eight blade times a word of length at most
five has both a surviving axis and an omitted axis. -/
theorem unusedAxis (A B : Finset I) (ha : 7 ≤ A.card) (hu : A.card ≤ 8) (hb : B.card ≤ 5) :
    (∃ i : I, i ∈ A ∧ i ∉ B) ∧ (∃ i : I, i ∉ A ∧ i ∉ B) := by
  constructor
  · by_contra! h
    have hs : A ⊆ B := fun i hi => h i hi
    have hz := card_le_card hs
    omega
  · by_contra! h
    have hs : (univ : Finset I) ⊆ A ∪ B := by
      intro i _
      by_cases hi : i ∈ A
      · exact mem_union.mpr (Or.inl hi)
      · exact mem_union.mpr (Or.inr (h i hi))
    have hz := card_le_card hs
    have hu' := card_union_le A B
    have hn : (univ : Finset I).card = 14 := by simp [I]
    omega

theorem traceZero {R : Type*} [Ring R] (tr : R →+ ℝ)
    (cyc : ∀ a b, tr (a*b) = tr (b*a)) (j : Rˣ) (x : R)
    (h : (j:R)*x = -(x*(j:R))) : tr x = 0 := by
  have he : tr x = tr (-x) := calc
    tr x = tr ((↑j⁻¹:R)*((j:R)*x)) := by rw [← mul_assoc]; simp
    _ = tr (((j:R)*x)*(↑j⁻¹:R)) := cyc _ _
    _ = tr (-x) := by rw [h]; simp [mul_assoc]
  rw [map_neg] at he
  linarith

#print axioms constrainedFlow
#print axioms unusedAxis
#print axioms traceZero
#print axioms nullRay
#print axioms frequencies
#print axioms exactWave
#print axioms arbitraryGrowth
#print axioms threshold
#print axioms partner
#print axioms contrast
#print axioms cccPlus
#print axioms cccMinus
#print axioms caaPlus
#print axioms caaMinus
#print axioms twoRoots
#print axioms splitRoots
#print axioms adjoint
#print axioms eliminate
#print axioms quadratic
#print axioms timelike
#print axioms shell
end
end StarWarp.Constraints
