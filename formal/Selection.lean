import Mathlib.Tactic

namespace StarWarp.Selection
noncomputable section
open Finset

/-- Both products commute with every algebra automorphism fixing the phase. -/
theorem covariance {A : Type} [Ring A] (f : A ≃+* A) (J X Y : A) (hj : f J = J) :
    f (X * Y - Y * X) = f X * f Y - f Y * f X ∧
    f (J * (X * Y + Y * X)) = J * (f X * f Y + f Y * f X) := by
  simp [hj]

/-- Skew-adjoint closure does not distinguish the two products either. -/
theorem closure {A : Type} [Ring A] [StarRing A] (J X Y : A)
    (hj : star J = -J) (cent : ∀ Z, J * Z = Z * J)
    (hx : star X = -X) (hy : star Y = -Y) :
    star (X * Y - Y * X) = -(X * Y - Y * X) ∧
    star (J * (X * Y + Y * X)) = -(J * (X * Y + Y * X)) := by
  simp only [star_sub, star_add, star_mul, hj, hx, hy, mul_neg, neg_mul, neg_neg]
  rw [cent (X * Y + Y * X), add_comm (Y * X), neg_sub]
  exact ⟨rfl, rfl⟩

theorem signFreedom {V : Type} [AddCommGroup V] [Module ℝ V]
    (F : V) (hne : F ≠ 0) (Q : V → ℝ) (evenQ : ∀ v, Q (-v) = Q v)
    (action : Set (V →ₗ[ℝ] V)) (fixed : ∀ f ∈ action, f F = F) :
    -F ≠ F ∧ Q (-F) = Q F ∧ ∀ f ∈ action, f (-F) = -F := by
  refine ⟨?_, evenQ F, fun f hf => by rw [map_neg, fixed f hf]⟩
  intro e
  have z : (2 : ℝ) • F = 0 := by rw [two_smul, ← neg_eq_iff_add_eq_zero]; exact e
  exact hne ((smul_eq_zero.mp z).resolve_left (by norm_num))

abbrev I := Fin 14
def s (a : I) : ℝ := if a.val < 7 then 1 else -1
abbrev Jet := I → I → I → I → I → ℝ

/-- The derivative index comes first. Every index is down. -/
structure Laws (D : Jet) : Prop where
  left : ∀ i a b c d, D i a b c d = -D i b a c d
  right : ∀ i a b c d, D i a b c d = -D i a b d c
  pair : ∀ i a b c d, D i a b c d = D i c d a b
  first : ∀ i a b c d, D i a b c d + D i b c a d + D i c a b d = 0
  second : ∀ i a b c d, D i a b c d + D a b i c d + D b i a c d = 0

def grad (D : Jet) (k : I) := ∑ a, ∑ b, s a * s b * D k a b a b
def divRic (D : Jet) (k : I) := ∑ a, ∑ b, s a * s b * D a b a b k

theorem contracted {D : Jet} (h : Laws D) (k : I) : grad D k = 2 * divRic D k := by
  rw [two_mul]
  unfold divRic grad
  conv => rhs; rhs; rw [sum_comm]
  simp only [← sum_add_distrib]
  refine sum_congr rfl fun a _ => sum_congr rfl fun b _ => ?_
  have t := h.second k a b a b
  rw [h.pair a b k a b, h.left a a b b k, h.left b k a a b, h.pair b a k a b] at t
  rw [mul_comm (s b) (s a), ← mul_add]
  congr 1
  linarith

def u (i : I) : ℝ := if i = 0 then 1 else 0
def v (i : I) : ℝ := if i = 1 then 1 else 0
def blade (i j : I) := u i * v j - v i * u j
def probe : Jet := fun i a b c d => u i * blade a b * blade c d

theorem probeLaws : Laws probe := by
  constructor <;> intros <;> unfold probe blade <;> ring

theorem probeDiv : divRic probe 0 = 1 := by
  unfold divRic
  rw [sum_eq_single 0]
  · rw [sum_eq_single 1]
    · norm_num [s, probe, blade, u, v]
    · intro b _ hb
      simp [probe, blade, u, v, hb]
    · simp
  · intro a _ ha
    simp [probe, u, ha]
  · simp

theorem probeGrad : grad probe 0 = 2 := by rw [contracted probeLaws, probeDiv, mul_one]

/-- Divergence of the two-term response, in a metric-compatible normal frame. -/
def residual (D : Jet) (k : I) (r y : ℝ) := r * divRic D k - y * grad D k / 2

theorem conserved (r y : ℝ) :
    (∀ D, Laws D → ∀ k, residual D k r y = 0) ↔ y = r := by
  constructor
  · intro all
    have e := all probe probeLaws 0
    rw [residual, probeDiv, probeGrad] at e
    linarith
  · rintro rfl D h k
    rw [residual, contracted h]
    ring

/-- Conditional on the specified response weights. True means i times the symmetric product. -/
theorem selection (firstA innerA outerA : Bool) (x : ℝ) :
    ((if firstA then (0 : ℝ) else 1) ≠ 0 ∧ ∀ D, Laws D → ∀ k,
      residual D k (if firstA then 0 else 1) (if innerA && outerA then x else 0) = 0) ↔
    firstA = false ∧ innerA = true ∧ outerA = true ∧ x = 1 := by
  rw [conserved]
  cases firstA <;> cases innerA <;> cases outerA <;> simp

/-- Adapted from Einstein.lean. Keep that published four-dimensional proof intact.
    Here curvature indices are lower and generators carry upper indices. -/
abbrev Idx := I
abbrev eta := s
abbrev Tensor := Idx → Idx → Idx → Idx → ℝ
def metric (i j : Idx) : ℝ := if i = j then eta i else 0
def ric (R : Tensor) (i j : Idx) : ℝ := ∑ a, eta a * R a i a j
def scal (R : Tensor) : ℝ := ∑ i, eta i * ric R i i

structure Curvature (R : Tensor) : Prop where
  skewLeft : ∀ a b c d, R a b c d = -R b a c d
  skewRight : ∀ a b c d, R a b c d = -R a b d c
  exchange : ∀ a b c d, R a b c d = R c d a b
  cyclic : ∀ a b c d, R a b c d + R b c a d + R c a b d = 0

/-- After removal of the common minus sign, true means i times the
    anticommutator. The slots are the Ricci, inner and outer products. -/
def response (fstA inner outer : Bool) (x r g s : ℝ) : ℝ :=
  (if fstA then 0 else r) - (if inner && outer then x * s * g / 2 else 0)

open Finset
variable {A : Type} [Ring A] [Algebra ℝ A]

/-- Clifford relations in an orthonormal frame. -/
def Clifford (G : Idx → A) : Prop :=
  ∀ a c, G a * G c + G c * G a = (2 * metric a c) • (1 : A)

def sumR (R : Tensor) (b : Idx) (f : Idx → Idx → Idx → A) :=
  ∑ a, ∑ c, ∑ d, R a b c d • f a c d

def vector (G : Idx → A) (R : Tensor) (b : Idx) :=
  ∑ d, ric R b d • G d

theorem flipSum {R : Tensor} (h : Curvature R) (b : Idx)
    (f : Idx → Idx → Idx → A) :
    sumR R b (fun a c d => f a d c) = -sumR R b f := by
  unfold sumR
  simp only [← sum_neg_distrib]
  apply sum_congr rfl
  intro a _
  conv => lhs; rw [sum_comm]
  exact sum_congr rfl fun c _ => sum_congr rfl fun d _ => by
    rw [h.skewRight a b d c, neg_smul]

theorem cycleSum {R : Tensor} (h : Curvature R) (b : Idx)
    (f : Idx → Idx → Idx → A) (cyc : ∀ a c d, f a c d = f c d a) :
    sumR R b f = 0 := by
  have rot (w : Idx → Idx → Idx → ℝ) :
      (∑ a, ∑ c, ∑ d, w c d a • f a c d) = ∑ a, ∑ c, ∑ d, w a c d • f a c d := by
    rw [sum_comm]
    apply sum_congr rfl
    intro c _
    conv => lhs; rw [sum_comm]
    exact sum_congr rfl fun d _ => sum_congr rfl fun a _ => by rw [cyc a c d]
  have r1 := rot (fun a c d => R a b c d)
  have r2 := rot (fun a c d => R c b d a)
  have hz : (3 : ℝ) • sumR R b f = 0 := by
    rw [show (3:ℝ) = 1 + 1 + 1 by norm_num, add_smul, add_smul, one_smul]
    unfold sumR
    conv => lhs; lhs; rhs; rw [← r1]
    conv => lhs; rhs; rw [← r1, ← r2]
    simp only [← sum_add_distrib, ← add_smul]
    refine sum_eq_zero fun a _ => sum_eq_zero fun c _ => sum_eq_zero fun d _ => ?_
    rw [h.exchange a b c d, h.exchange c b d a, h.exchange d b a c, h.cyclic c d a b, zero_smul]
  exact (smul_eq_zero.mp hz).resolve_left (by norm_num)

def alt3 (x y z : A) := x * (y*z - z*y) + (y*z - z*y) * x

theorem altCycle {G : Idx → A} (g : Clifford G) (a c d : Idx) :
    alt3 (G a) (G c) (G d) = alt3 (G c) (G d) (G a) := by
  have eq : (G a * G c + G c * G a) * G d = G d * (G a * G c + G c * G a) := by
    rw [g, smul_mul_assoc, mul_smul_comm, one_mul, mul_one]
  unfold alt3
  apply sub_eq_zero.mp
  calc
    _ = (G a * G c + G c * G a) * G d - G d * (G a * G c + G c * G a) := by noncomm_ring
    _ = 0 := sub_eq_zero.mpr eq

def leftWord (G : Idx → A) (R : Tensor) (b : Idx) :=
  sumR R b fun a c d => G a * (G c * G d)

def rightWord (G : Idx → A) (R : Tensor) (b : Idx) :=
  sumR R b fun a c d => G c * G d * G a

theorem wordsAdd {G : Idx → A} (g : Clifford G) {R : Tensor} (h : Curvature R)
    (b : Idx) : leftWord G R b + rightWord G R b = 0 := by
  let f := fun a c d => G a * (G c * G d) + G c * G d * G a
  have zz := cycleSum h b (fun a c d => alt3 (G a) (G c) (G d)) (altCycle g)
  have he : (fun a c d => alt3 (G a) (G c) (G d)) =
      (fun a c d => f a c d - f a d c) := by
    funext a c d
    unfold f alt3
    noncomm_ring
  rw [he] at zz
  have eq : sumR R b (fun a c d => f a c d - f a d c) =
      sumR R b f - sumR R b (fun a c d => f a d c) := by
    simp only [sumR, smul_sub, sum_sub_distrib]
  rw [eq, flipSum h b f, sub_neg_eq_add, ← two_smul ℝ] at zz
  have z := (smul_eq_zero.mp zz).resolve_left (by norm_num)
  simpa only [f, leftWord, rightWord, sumR, smul_add, sum_add_distrib] using z

theorem cliffMove {G : Idx → A} (g : Clifford G) (a c d : Idx) :
    G a * (G c * G d) - G c * G d * G a =
      (2 * metric a c) • G d - (2 * metric a d) • G c := by
  calc
    _ = (G a * G c + G c * G a) * G d - G c * (G a * G d + G d * G a) := by noncomm_ring
    _ = _ := by rw [g, g, smul_mul_assoc, mul_smul_comm, one_mul, mul_one]

theorem reduceRic (G : Idx → A) (R : Tensor) (b : Idx) :
    sumR R b (fun a c d => (2 * metric a c) • G d) = (2 : ℝ) • vector G R b := by
  unfold sumR vector ric
  simp only [Finset.smul_sum, Finset.sum_smul]
  conv => rhs; rw [sum_comm]
  apply sum_congr rfl
  intro a _
  rw [sum_eq_single a]
  · apply sum_congr rfl
    intro d _
    rw [← mul_smul, ← mul_smul]
    simp only [metric, if_true]
    rw [mul_comm (R a b a d), mul_assoc]
  · intro c _ h
    simp [metric, Ne.symm h]
  · simp

theorem wordsSub {G : Idx → A} (g : Clifford G) {R : Tensor} (h : Curvature R)
    (b : Idx) : leftWord G R b - rightWord G R b = (4 : ℝ) • vector G R b := by
  let f := fun a c d => (2 * metric a c) • G d
  calc
    _ = sumR R b (fun a c d => G a * (G c * G d) - G c * G d * G a) := by
      simp only [leftWord, rightWord, sumR, smul_sub, sum_sub_distrib]
    _ = sumR R b f - sumR R b (fun a c d => f a d c) := by
      simp only [f, sumR, cliffMove g, smul_sub, sum_sub_distrib]
    _ = _ := by
      rw [flipSum h b f, sub_neg_eq_add, ← two_smul ℝ]
      change (2 : ℝ) • sumR R b (fun a c d => (2 * metric a c) • G d) = _
      rw [reduceRic, ← mul_smul]; norm_num

theorem leftValue {G : Idx → A} (g : Clifford G) {R : Tensor} (h : Curvature R)
    (b : Idx) : leftWord G R b = (2 : ℝ) • vector G R b := by
  have add := wordsAdd g h b
  have sub := wordsSub g h b
  have neg : rightWord G R b = -leftWord G R b := by
    rw [eq_neg_iff_add_eq_zero, add_comm, add]
  rw [neg, sub_neg_eq_add, ← two_smul ℝ] at sub
  have eq : (2 : ℝ) • (leftWord G R b - (2 : ℝ) • vector G R b) = 0 := by
    rw [smul_sub, sub, ← mul_smul, show (2:ℝ)*2 = 4 by norm_num, sub_self]
  exact sub_eq_zero.mp ((smul_eq_zero.mp eq).resolve_left (by norm_num))

theorem ricSym {R : Tensor} (h : Curvature R) (b d : Idx) :
    ric R b d = ric R d b := by
  apply sum_congr rfl
  intro a _
  rw [h.exchange a b a d]

theorem traceValue {G : Idx → A} (g : Clifford G) {R : Tensor} (h : Curvature R) :
    ∑ b, G b * vector G R b = scal R • (1 : A) := by
  let f := fun b d => ric R b d • (G b * G d)
  have sw : (∑ b, ∑ d, f b d) = ∑ b, ∑ d, ric R b d • (G d * G b) := by
    rw [sum_comm]
    exact sum_congr rfl fun b _ => sum_congr rfl fun d _ => by
      dsimp only [f]; rw [ricSym h d b]
  unfold Clifford at g
  have z : (2 : ℝ) • ((∑ b, ∑ d, f b d) - scal R • (1 : A)) = 0 := by
    rw [smul_sub, sub_eq_zero, two_smul]
    conv => lhs; rhs; rw [sw]
    simp only [f, ← sum_add_distrib, ← smul_add, g, ← mul_smul]
    unfold scal
    simp only [Finset.mul_sum, Finset.sum_smul]
    apply sum_congr rfl
    intro b _
    rw [sum_eq_single b]
    · simp only [metric, if_true]
      rw [mul_comm (ric R b b), mul_assoc]
    · intro d _ hd
      simp [metric, Ne.symm hd]
    · simp
  have t := sub_eq_zero.mp ((smul_eq_zero.mp z).resolve_left (by norm_num))
  simpa only [f, vector, Finset.mul_sum, mul_smul_comm] using t

/-- Ordered products in the inner contraction, before taking the bracket. -/
def quad (G : Idx → A) (R : Tensor) : A :=
  ∑ a, ∑ b, ∑ c, ∑ d, R a b c d • ((G a * G b) * (G c * G d))

def revQuad (G : Idx → A) (R : Tensor) : A :=
  ∑ a, ∑ b, ∑ c, ∑ d, R a b c d • ((G c * G d) * (G a * G b))

theorem revValue (G : Idx → A) {R : Tensor} (h : Curvature R) :
    revQuad G R = quad G R := by
  let f := fun a b c d => R a b c d • ((G a * G b) * (G c * G d))
  have sw (a b : Idx) :
      (∑ c, ∑ d, R a b c d • ((G c * G d) * (G a * G b))) =
        ∑ c, ∑ d, f c d a b :=
    sum_congr rfl fun c _ => sum_congr rfl fun d _ => by
      dsimp only [f]; rw [h.exchange a b c d]
  unfold revQuad
  simp_rw [sw]
  let k := fun (x y : Idx × Idx) => f x.1 x.2 y.1 y.2
  have z : (∑ y, ∑ x, k x y) = ∑ x, ∑ y, k x y := sum_comm
  simpa only [Fintype.sum_prod_type, k, f, quad] using z

theorem quadValue {G : Idx → A} (g : Clifford G) {R : Tensor} (h : Curvature R) :
    quad G R = (-2 * scal R) • (1 : A) := by
  calc
    _ = -(∑ b, G b * leftWord G R b) := by
      unfold quad
      simp only [leftWord, sumR, Finset.mul_sum, mul_smul_comm, ← sum_neg_distrib, mul_assoc]
      exact sum_congr rfl fun a _ => sum_congr rfl fun b _ =>
        sum_congr rfl fun c _ => sum_congr rfl fun d _ => by
          rw [h.skewLeft a b c d, neg_smul]
    _ = _ := by
      simp_rw [leftValue g h, mul_smul_comm]
      rw [← Finset.smul_sum, traceValue g h, ← mul_smul, neg_mul, neg_smul]

/-- False selects the commutator. True selects J times the anticommutator.
    The inputs are the ordered products, already summed by bilinearity. -/
def pick (k : Bool) (J p q : A) := if k then J * (p + q) else p - q

def firstTerm (G : Idx → A) (R : Tensor) (b : Idx) (k : Bool) (J : A) :=
  (1 / 4 : ℝ) • pick k J (leftWord G R b) (rightWord G R b)

def inside (G : Idx → A) (R : Tensor) (k : Bool) (J : A) (x : ℝ) :=
  (-x / 8) • pick k J (quad G R) (revQuad G R)

/-- Pointwise model after Hodge reduction and removal of the common sign. -/
def output (G : Idx → A) (R : Tensor) (b : Idx) (fstA inner outer : Bool)
    (J : A) (x : ℝ) :=
  let U := eta b • G b
  let Q := inside G R inner J x
  firstTerm G R b fstA J + (1 / 2 : ℝ) • pick outer J (U * Q) (Q * U)

theorem firstValue {G : Idx → A} (g : Clifford G) {R : Tensor} (h : Curvature R)
    (b : Idx) (k : Bool) (J : A) :
    firstTerm G R b k J = if k then 0 else vector G R b := by
  cases k
  · simp [firstTerm, pick, wordsSub g h, ← mul_smul]
  · simp [firstTerm, pick, wordsAdd g h]

theorem insideValue {G : Idx → A} (g : Clifford G) {R : Tensor} (h : Curvature R)
    (k : Bool) (J : A) (x : ℝ) :
    inside G R k J x = if k then (x * scal R / 2) • J else 0 := by
  unfold inside
  rw [revValue G h, quadValue g h]
  cases k
  · simp [pick]
  · simp only [pick, if_true, ← add_smul, mul_smul_comm, mul_one, ← mul_smul]
    congr 1
    ring

theorem outerValue (J U : A) (sq : J * J = -1) (central : ∀ X, J * X = X * J)
    (u : ℝ) (k : Bool) :
    (1 / 2 : ℝ) • pick k J (U * (u • J)) ((u • J) * U) =
      if k then -(u • U) else 0 := by
  rw [mul_smul_comm, smul_mul_assoc, ← central U]
  cases k
  · simp [pick]
  · simp only [pick, if_true, ← add_smul, mul_smul_comm, ← mul_assoc, sq, neg_one_mul]
    rw [← mul_smul, show (1 / 2 : ℝ) * (u + u) = u by ring, smul_neg]

theorem metricValue (G : Idx → A) (b : Idx) (x s : ℝ) :
    (∑ d, (x * s * metric b d / 2) • G d) = (x * s / 2) • (eta b • G b) := by
  rw [sum_eq_single b]
  · simp only [metric, if_true, ← mul_smul]
    congr 1
    ring
  · intro d _ hd
    simp [metric, Ne.symm hd]
  · simp

theorem outputValue {G : Idx → A} (g : Clifford G) {R : Tensor} (h : Curvature R)
    (b : Idx) (fstA inner outer : Bool) {J : A} (sq : J * J = -1)
    (central : ∀ X, J * X = X * J) (x : ℝ) :
    output G R b fstA inner outer J x =
      ∑ d, response fstA inner outer x (ric R b d) (metric b d) (scal R) • G d := by
  simp only [output, firstValue g h, insideValue g h, response, sub_smul, sum_sub_distrib]
  cases inner
  · cases fstA <;> cases outer <;> simp [pick, vector]
  · simp only [if_true, outerValue J _ sq central, Bool.true_and]
    cases fstA <;> cases outer <;> simp [metricValue, vector, sub_eq_add_neg]

/-- Pairing with one generator recovers the corresponding component. -/
theorem recover {G : Idx → A} (g : Clifford G) (w : Idx → ℝ) (b : Idx) :
    G b * (∑ d, w d • G d) + (∑ d, w d • G d) * G b =
      (w b * (2 * eta b)) • (1 : A) := by
  unfold Clifford at g
  simp only [mul_sum, sum_mul, mul_smul_comm, smul_mul_assoc, ← sum_add_distrib,
    ← smul_add, g, ← mul_smul]
  rw [sum_eq_single b]
  · simp [metric]
  · intro d _ hd
    simp [metric, Ne.symm hd]
  · simp

theorem faithful [Nontrivial A] {G : Idx → A} (g : Clifford G) (w v : Idx → ℝ)
    (e : (∑ d, w d • G d) = ∑ d, v d • G d) (b : Idx) : w b = v b := by
  have z := recover g (fun d => w d - v d) b
  simp only [sub_smul, sum_sub_distrib, e, sub_self, mul_zero, zero_mul, add_zero] at z
  have t := (smul_eq_zero.mp z.symm).resolve_right one_ne_zero
  have hn : 2 * eta b ≠ 0 := by unfold eta s; split <;> norm_num
  exact sub_eq_zero.mp ((mul_eq_zero.mp t).resolve_right hn)


theorem sliceLaws {D : Jet} (h : Laws D) (b : I) : Curvature (D b) :=
  ⟨h.left b, h.right b, h.pair b, h.first b⟩

theorem scalarDerivative (D : Jet) (k : I) : scal (D k) = grad D k := by
  unfold scal grad ric
  rw [sum_comm]
  simp only [Finset.mul_sum, mul_assoc]
  exact sum_congr rfl fun b _ => sum_congr rfl fun a _ => by ring

theorem metricDerivative (D : Jet) (k : I) (x : ℝ) :
    (∑ b, s b * (x * scal (D b) * metric b k / 2)) = x * grad D k / 2 := by
  rw [sum_eq_single k]
  · rw [scalarDerivative]
    simp only [metric, if_true, eta, s]
    split <;> ring
  · intro b _ hb
    simp [metric, hb]
  · simp

theorem residualValue (D : Jet) (k : I) (p q t : Bool) (x : ℝ) :
    (∑ b, s b * response p q t x (ric (D b) b k) (metric b k) (scal (D b))) =
      residual D k (if p then 0 else 1) (if q && t then x else 0) := by
  have e : (∑ b, s b * ric (D b) b k) = divRic D k := by
    simp only [divRic, ric, eta, Finset.mul_sum, mul_assoc]
  cases p <;> cases q <;> cases t <;>
    simp [response, residual, mul_sub, sum_sub_distrib, metricDerivative, e]

/-- Covariant divergence in a normal frame with parallel generators and constant x. -/
def divergence (G : I → A) (J : A) (p q t : Bool) (x : ℝ) (D : Jet) :=
  ∑ b, s b • output G (D b) b p q t J x

theorem divergenceValue {G : I → A} (g : Clifford G) {J : A} (sq : J * J = -1)
    (cent : ∀ X, J * X = X * J) (p q t : Bool) (x : ℝ) {D : Jet} (h : Laws D) :
    divergence G J p q t x D =
      ∑ k, residual D k (if p then 0 else 1) (if q && t then x else 0) • G k := by
  unfold divergence
  have e (b : I) := outputValue g (sliceLaws h b) b p q t sq cent x
  simp_rw [e, Finset.smul_sum, ← mul_smul]
  rw [sum_comm]
  exact sum_congr rfl fun k _ => by rw [← sum_smul, residualValue]

theorem operatorSelection [Nontrivial A] {G : I → A} (g : Clifford G)
    {J : A} (sq : J * J = -1) (cent : ∀ X, J * X = X * J)
    (p q t : Bool) (x : ℝ) :
    ((if p then (0 : ℝ) else 1) ≠ 0 ∧ ∀ D, Laws D → divergence G J p q t x D = 0) ↔
      p = false ∧ q = true ∧ t = true ∧ x = 1 := by
  rw [← selection]
  apply and_congr_right
  intro _
  constructor
  · intro all D h
    have e := all D h
    rw [divergenceValue g sq cent p q t x h] at e
    exact faithful g _ (fun _ => 0) (e.trans (by simp))
  · intro all D h
    rw [divergenceValue g sq cent p q t x h]
    exact sum_eq_zero fun k _ => by rw [all D h k, zero_smul]


/-- Seven binary indices give a 128-component complex fibre. -/
abbrev Bits := Fin 7 → Bool
abbrev Fibre := Bits → ℂ
abbrev Op := Module.End ℂ Fibre

theorem dimension : Fintype.card Bits = 128 := by simp [Bits]

def pos (a : I) : Fin 7 := ⟨a.val % 7, Nat.mod_lt _ (by decide)⟩
def toggle (a : I) (z : Bits) : Bits := fun i => if i = pos a then !(z i) else z i
def mask (a : I) (i : Fin 7) : Bool :=
  decide (i < pos a ∨ (i = pos a ∧ 7 ≤ a.val))
def coeff (a : I) (z : Bits) : ℂ :=
  ∏ i : Fin 7, if mask a i && z i then (-1 : ℂ) else 1

theorem flipSign (a b : I) (z : Bits) :
    coeff b (toggle a z) = (if mask b (pos a) then -1 else 1) * coeff b z := by
  let f := fun (i : Fin 7) => if i = pos a ∧ mask b i then (-1 : ℂ) else 1
  have e : (∏ i, f i) = if mask b (pos a) then -1 else 1 := by
    rw [prod_eq_single (pos a)]
    · simp [f]
    · intro i _ hi
      simp [f, hi]
    · simp
  rw [← e]
  unfold coeff
  rw [← prod_mul_distrib]
  refine prod_congr rfl fun i _ => ?_
  by_cases eq : i = pos a
  · subst i
    cases hm : mask b (pos a) <;> cases hz : z (pos a) <;> simp [f, toggle, hm, hz]
  · simp [f, toggle, eq]

theorem coeffSq (a : I) (z : Bits) : coeff a z * coeff a z = 1 := by
  unfold coeff
  rw [← prod_mul_distrib]
  exact prod_eq_one fun i _ => by split <;> simp

def gamma (a : I) : Op where
  toFun w z := coeff a z * w (toggle a z)
  map_add' w v := by funext z; simp [mul_add]
  map_smul' c w := by funext z; simp; ring

theorem maskOrder : ∀ a b : I, a ≠ b → mask b (pos a) = !(mask a (pos b)) := by
  decide +kernel

theorem maskSelf : ∀ a : I, mask a (pos a) = decide (7 ≤ a.val) := by
  decide +kernel

theorem gammaRelations : Clifford gamma := by
  intro a b
  apply LinearMap.ext
  intro w
  funext z
  change coeff a z * (coeff b (toggle a z) * w (toggle b (toggle a z))) +
    coeff b z * (coeff a (toggle b z) * w (toggle a (toggle b z))) =
      (2 * metric a b) • (w z)
  rw [flipSign, flipSign]
  by_cases eq : a = b
  · subst b
    have e : toggle a (toggle a z) = z := by
      funext i
      by_cases h : i = pos a <;> simp [toggle, h]
    rw [e, maskSelf, Complex.real_smul]
    have hs := coeffSq a z
    by_cases h : a.val < 7
    · simp [metric, eta, s, h, Nat.not_le.mpr h]
      linear_combination 2 * w z * hs
    · simp [metric, eta, s, h, Nat.le_of_not_gt h]
      linear_combination -2 * w z * hs
  · have e : toggle b (toggle a z) = toggle a (toggle b z) := by
      funext i
      unfold toggle; split_ifs <;> simp
    rw [e, maskOrder a b eq]
    cases hm : mask a (pos b) <;> simp [metric, eq] <;> ring

def imaginary : Op := Complex.I • (1 : Op)

theorem imaginaryLaws : imaginary * imaginary = -1 ∧ ∀ X : Op, imaginary * X = X * imaginary := by
  constructor
  · rw [imaginary, smul_mul_assoc, one_mul, ← mul_smul, Complex.I_mul_I, neg_one_smul]
  · intro X
    rw [imaginary, smul_mul_assoc, mul_smul_comm, one_mul, mul_one]

/-- In the diagonal frame the Hodge square on a p-form is
    (-1)^(p*(14-p)) times the product of the metric signs. -/
def starParity (p : ℕ) : ℝ := (-1 : ℝ) ^ (p * (14 - p)) * ∏ i : I, s i

theorem hodgeSigns : starParity 0 = -1 ∧ starParity 1 = 1 ∧ starParity 2 = -1 := by
  norm_num [starParity, Fin.prod_univ_succ, s]

/-- The extra minus on the inner contraction comes from star of the volume. -/
theorem orderedFactors (x : ℝ) :
    (1 / 2 : ℝ) / 2 = 1 / 4 ∧
    starParity 0 * (x / 2) / 2 / 2 = -x / 8 ∧ starParity 1 / 2 = 1 / 2 := by
  rw [hodgeSigns.1, hodgeSigns.2.1]
  constructor
  · norm_num
  constructor <;> ring

def opposite (z : Bits) : Bits := fun i => !(z i)
def weight (z : Bits) : ℂ := ∏ i : Fin 7, if i.val % 2 = 0 && z i then (-1 : ℂ) else 1
def parity (a : I) := ∏ i : Fin 7, if mask a i then (-1 : ℂ) else 1

theorem oppCoeff (a : I) (z : Bits) : coeff a (opposite z) = parity a * coeff a z := by
  unfold coeff parity
  rw [← prod_mul_distrib]
  refine prod_congr rfl fun i _ => ?_
  cases hm : mask a i <;> cases hz : z i <;> simp [opposite, hz]

theorem weightFlip (a : I) (z : Bits) :
    weight (toggle a z) = (if (pos a).val % 2 = 0 then -1 else 1) * weight z := by
  let f := fun (i : Fin 7) => if i = pos a ∧ i.val % 2 = 0 then (-1 : ℂ) else 1
  have e : (∏ i, f i) = if (pos a).val % 2 = 0 then -1 else 1 := by
    rw [prod_eq_single (pos a)]
    · simp [f]
    · intro i _ hi
      simp [f, hi]
    · simp
  rw [← e]
  unfold weight
  rw [← prod_mul_distrib]
  refine prod_congr rfl fun i _ => ?_
  by_cases eq : i = pos a
  · subst i
    by_cases h : (pos a).val % 2 = 0 <;> cases hz : z (pos a) <;> simp [f, toggle, h, hz]
  · simp [f, toggle, eq]

set_option maxHeartbeats 900000 in
theorem parityCheck (a : I) :
    (if mask a (pos a) then (-1 : ℂ) else 1) *
      (if (pos a).val % 2 = 0 then -1 else 1) = -parity a := by
  have check : ∀ b : I, (if mask b (pos b) then (-1 : ℤ) else 1) *
      (if (pos b).val % 2 = 0 then -1 else 1) =
      -(∏ i : Fin 7, if mask b i then (-1 : ℤ) else 1) := by decide +kernel
  have e := congrArg (Int.castRingHom ℂ) (check a)
  simpa only [parity, map_mul, map_neg, map_one, map_prod, apply_ite] using e

def form (v w : Fibre) : ℂ := ∑ z, star (v z) * weight z * w (opposite z)

theorem skewGamma (a : I) (v w : Fibre) : form (gamma a v) w = -form v (gamma a w) := by
  have inv : Function.Involutive (toggle a) := by
    intro z
    funext i
    by_cases h : i = pos a <;> simp [toggle, h]
  have commute (z : Bits) : opposite (toggle a z) = toggle a (opposite z) := by
    funext i
    by_cases h : i = pos a <;> simp [opposite, toggle, h]
  have realC (z : Bits) : star (coeff a z) = coeff a z := by
    unfold coeff
    rw [star_prod]
    exact prod_congr rfl fun i _ => by split <;> simp
  unfold form
  rw [← Equiv.sum_comp (inv.toPerm) (fun z => star ((gamma a v) z) * weight z * w (opposite z)),
    ← sum_neg_distrib]
  refine sum_congr rfl fun z _ => ?_
  change star (coeff a (toggle a z) * v (toggle a (toggle a z))) *
    weight (toggle a z) * w (opposite (toggle a z)) =
    -(star (v z) * weight z * (coeff a (opposite z) * w (toggle a (opposite z))))
  rw [star_mul, realC, inv z, commute, weightFlip, flipSign, oppCoeff]
  linear_combination star (v z) * coeff a z * weight z * w (toggle a (opposite z)) * parityCheck a

theorem weightOpp (z : Bits) : weight (opposite z) = weight z := by
  let f := fun i : Fin 7 => if i.val % 2 = 0 then (-1 : ℂ) else 1
  have e : (∏ i, f i) = 1 := by norm_num [f, Fin.prod_univ_succ]
  calc
    _ = (∏ i, f i) * weight z := by
      unfold weight
      rw [← prod_mul_distrib]
      refine prod_congr rfl fun i _ => ?_
      by_cases h : i.val % 2 = 0 <;> cases hz : z i <;> simp [opposite, f, h, hz]
    _ = _ := by rw [e, one_mul]

theorem hermitian (v w : Fibre) : star (form v w) = form w v := by
  have inv : Function.Involutive opposite := by intro z; funext i; simp [opposite]
  unfold form
  rw [star_sum, ← Equiv.sum_comp inv.toPerm (fun z => star (w z) * weight z * v (opposite z))]
  refine sum_congr rfl fun z _ => ?_
  have e : star (weight z) = weight z := by
    unfold weight
    rw [star_prod]
    exact prod_congr rfl fun i _ => by split <;> simp
  change _ = star (w (opposite z)) * weight (opposite z) * v (opposite (opposite z))
  rw [weightOpp, inv z, star_mul, star_mul, e, star_star]
  ring

theorem nondegenerate (w : Fibre) (h : ∀ v, form v w = 0) : w = 0 := by
  funext z
  have e := h (fun i => if i = opposite z then 1 else 0)
  have hn : weight (opposite z) ≠ 0 := by
    unfold weight
    exact prod_ne_zero_iff.mpr fun i _ => by split <;> simp
  have inv : opposite (opposite z) = z := by funext i; simp [opposite]
  unfold form at e
  rw [sum_eq_single (opposite z)] at e
  · simpa [inv, hn] using e
  · intro b _ hb
    simp [hb]
  · simp

theorem instantiated (p q t : Bool) (x : ℝ) :
    ((if p then (0 : ℝ) else 1) ≠ 0 ∧
      ∀ D, Laws D → divergence gamma imaginary p q t x D = 0) ↔
    p = false ∧ q = true ∧ t = true ∧ x = 1 :=
  operatorSelection gammaRelations imaginaryLaws.1 imaginaryLaws.2 p q t x

theorem zeroBranch (D : Jet) (h : Laws D) (x : ℝ) :
    divergence gamma imaginary true false false x D = 0 := by
  rw [divergenceValue gammaRelations imaginaryLaws.1 imaginaryLaws.2 _ _ _ _ h]
  simp [residual]

def broken : Jet := fun i a b c d => (if i = 2 then 1 else 0) * blade a b * blade c d

theorem brokenControl : (∀ i, Curvature (broken i)) ∧ ¬Laws broken ∧
    residual broken 2 1 1 = -1 := by
  have e : grad broken 2 = 2 := by
    rw [← probeGrad]
    unfold grad
    simp [broken, probe, u]
  have z : divRic broken 2 = 0 := by
    unfold divRic
    simp [broken, blade, u, v]
  refine ⟨?_, ?_, ?_⟩
  · intro i
    constructor <;> intros <;> unfold broken blade <;> ring
  · intro h
    linarith [contracted h 2]
  · norm_num [residual, e, z]

theorem variableScale (S dx : ℝ) (hs : S ≠ 0) (hd : dx ≠ 0) :
    (1 : ℝ) * (S * dx) / 2 ≠ 0 := by
  exact div_ne_zero (mul_ne_zero one_ne_zero (mul_ne_zero hs hd)) (by norm_num)

#print axioms covariance
#print axioms closure
#print axioms signFreedom
#print axioms contracted
#print axioms probeLaws
#print axioms probeDiv
#print axioms probeGrad
#print axioms conserved
#print axioms selection
#print axioms flipSum
#print axioms cycleSum
#print axioms altCycle
#print axioms wordsAdd
#print axioms cliffMove
#print axioms reduceRic
#print axioms wordsSub
#print axioms leftValue
#print axioms ricSym
#print axioms traceValue
#print axioms revValue
#print axioms quadValue
#print axioms firstValue
#print axioms insideValue
#print axioms outerValue
#print axioms metricValue
#print axioms outputValue
#print axioms recover
#print axioms faithful
#print axioms sliceLaws
#print axioms scalarDerivative
#print axioms metricDerivative
#print axioms residualValue
#print axioms divergenceValue
#print axioms operatorSelection
#print axioms dimension
#print axioms flipSign
#print axioms coeffSq
#print axioms maskOrder
#print axioms maskSelf
#print axioms gammaRelations
#print axioms imaginaryLaws
#print axioms hodgeSigns
#print axioms orderedFactors
#print axioms oppCoeff
#print axioms weightFlip
#print axioms parityCheck
#print axioms skewGamma
#print axioms weightOpp
#print axioms hermitian
#print axioms nondegenerate
#print axioms instantiated
#print axioms zeroBranch
#print axioms brokenControl
#print axioms variableScale

end
end StarWarp.Selection


namespace StarWarp.Dual
noncomputable section
open StarWarp.Selection Finset

/-- An orientation operator on the existing seven-bit fibre. -/
def signBit (z : Bits) : ℂ := ∏ i : Fin 7, if z i then (-1 : ℂ) else 1

def volOp : Op where
  toFun w z := signBit z * w z
  map_add' w v := by funext z; simp [mul_add]
  map_smul' c w := by funext z; simp; ring

theorem flipBit (a : I) (z : Bits) : signBit (toggle a z) = -signBit z := by
  let f := fun (i : Fin 7) => if i = pos a then (-1 : ℂ) else 1
  have e : (∏ i, f i) = -1 := by simp [f]
  rw [← neg_one_mul, ← e]
  unfold signBit
  rw [← prod_mul_distrib]
  refine prod_congr rfl fun i _ => ?_
  by_cases eq : i = pos a
  · subst i
    cases hz : z (pos a) <;> simp [toggle, f, hz]
  · simp [toggle, f, eq]

theorem volSquare : volOp * volOp = 1 := by
  apply LinearMap.ext
  intro w
  funext z
  have e : signBit z * signBit z = 1 := by
    unfold signBit
    rw [← prod_mul_distrib]
    exact prod_eq_one fun i _ => by split <;> simp
  change signBit z * (signBit z * w z) = w z
  rw [← mul_assoc, e, one_mul]

theorem volOdd (a : I) : volOp * gamma a = -(gamma a * volOp) := by
  apply LinearMap.ext
  intro w
  funext z
  change signBit z * (coeff a z * w (toggle a z)) =
    -(coeff a z * (signBit (toggle a z) * w (toggle a z)))
  rw [flipBit]
  ring

theorem volSkew (v w : Fibre) : form (volOp v) w = -form v (volOp w) := by
  unfold form
  rw [← sum_neg_distrib]
  refine sum_congr rfl fun z _ => ?_
  have realSign : star (signBit z) = signBit z := by
    unfold signBit
    rw [star_prod]
    exact prod_congr rfl fun i _ => by split <;> simp
  have e : signBit (opposite z) = -signBit z := by
    have m : (∏ _i : Fin 7, (-1 : ℂ)) = -1 := by norm_num [Fin.prod_univ_succ]
    rw [← neg_one_mul, ← m]
    unfold signBit
    rw [← prod_mul_distrib]
    exact prod_congr rfl fun i _ => by cases h : z i <;> simp [opposite, h]
  change star (signBit z * v z) * weight z * w (opposite z) =
    -(star (v z) * weight z * (signBit (opposite z) * w (opposite z)))
  rw [star_mul, realSign, e]
  ring

/-- Two odd factors commute with the orientation operator. -/
theorem evenWord {A : Type} [Ring A] (W U V : A)
    (hu : W * U = -(U * W)) (hv : W * V = -(V * W)) :
    W * (U * V) = U * V * W := by
  rw [← mul_assoc, hu, neg_mul, mul_assoc, hv, mul_neg, neg_neg, mul_assoc]

/-- The unphased dual is self-adjoint. Multiplication by J restores skewness. -/
theorem dualPhase {A : Type} [Ring A] [StarRing A] (J W B : A)
    (hj : star J = -J) (hw : star W = -W) (hb : star B = -B)
    (cent : ∀ X, J * X = X * J) (evenB : W * B = B * W) :
    star (W * B) = W * B ∧ star (J * (W * B)) = -(J * (W * B)) := by
  have e : star (W * B) = W * B := by rw [star_mul, hb, hw, neg_mul_neg, evenB]
  exact ⟨e, by rw [star_mul, e, hj, mul_neg, cent (W * B)]⟩

theorem dualSquare {A : Type} [Ring A] (J W : A)
    (hj : J * J = -1) (hw : W * W = 1) (cent : ∀ X, J * X = X * J) :
    J * W * (J * W) = -1 := by
  rw [mul_assoc, ← mul_assoc W J W, ← cent W, mul_assoc J W W, hw, mul_one, hj]

theorem dualCovariance {A : Type} [Ring A] (f : A ≃+* A) (J W B : A)
    (hj : f J = J) (hw : f W = W) :
    f (J * (W * B)) = J * (W * f B) := by rw [map_mul, map_mul, hj, hw]

/-- The dual factor pulls through both ordered products of the inner A slot. -/
theorem dualInner {A : Type} [Ring A] (J D B C : A)
    (cent : ∀ X, J * X = X * J) (evenC : D * C = C * D) :
    J * (D * B * C + C * (D * B)) = D * (J * (B * C + C * B)) := by
  rw [mul_assoc D B C, ← mul_assoc C D B, ← evenC, mul_assoc D C B,
    ← mul_add, ← mul_assoc, cent D, mul_assoc]

variable {A : Type} [Ring A] [Algebra ℝ A]

/-- Keep the spin curvature fixed and vary the contracting two-form alone. -/
def mixed (G : I → A) (R : Tensor) (b : I) (J W : A) (x y : ℝ) :=
  let U := eta b • G b
  let Q := inside G R true J x + J * W * inside G R true J y
  firstTerm G R b false J + (1 / 2 : ℝ) • pick true J (U * Q) (Q * U)

theorem invisible {G : I → A} (g : Clifford G) {R : Tensor} (h : Curvature R)
    (b : I) {J W : A} (sq : J * J = -1) (cent : ∀ X, J * X = X * J)
    (oddW : ∀ a, W * G a = -(G a * W)) (x y : ℝ) :
    mixed G R b J W x y = output G R b false true true J x := by
  let U : A := eta b • G b
  let V : A := J * W * inside G R true J y
  have hu : W * U = -(U * W) := by
    change W * (eta b • G b) = -((eta b • G b) * W)
    rw [mul_smul_comm, smul_mul_assoc, oddW b, smul_neg]
  have hsource : inside G R true J y = (y * scal R / 2) • J :=
    insideValue g h true J y
  have phase : J * W * J = -W := by rw [cent W, mul_assoc, sq, mul_neg_one]
  have scaled : V = (-(y * scal R / 2)) • W := by
    change J * W * inside G R true J y = _
    rw [hsource, mul_smul_comm, phase, neg_smul, smul_neg]
  have scaleOdd (p : ℝ) (X Y : A) (a : X * Y = -(Y * X)) :
      (p • X) * Y = -(Y * (p • X)) := by
    rw [smul_mul_assoc, mul_smul_comm, a, smul_neg]
  have hv : V * U = -(U * V) := by
    rw [scaled]
    exact scaleOdd _ W U hu
  have cancel (Q : A) :
      U * (Q + V) + (Q + V) * U = U * Q + Q * U := by
    rw [mul_add, add_mul, hv]
    abel
  exact congrArg (fun Z : A => firstTerm G R b false J + (1 / 2 : ℝ) • (J * Z))
    (cancel (inside G R true J x))

theorem scaledOdd {R : Type} [Ring R] (U q W : R)
    (comm : U * q = q * U) (anti : U * W = -(W * U)) :
    U * (q * W) + q * W * U = 0 := by
  rw [← mul_assoc U q W, comm, mul_assoc q U W, anti, mul_neg, ← mul_assoc q W U, neg_add_cancel]

theorem wrongParity (U W : A) (comm : W * U = U * W) (nz : U * W ≠ 0) :
    U * W + W * U ≠ 0 := by
  rw [comm, ← two_smul ℝ]
  intro h
  exact nz ((smul_eq_zero.mp h).resolve_left (by norm_num))

/-- A cyclic functional kills D if a unit positive generator reverses D. -/
theorem traceOdd (t : A →ₗ[ℝ] ℝ) (cyc : ∀ a b : A, t (a * b) = t (b * a))
    (U D : A) (sq : U * U = 1) (anti : U * D = -(D * U)) : t D = 0 := by
  have e := cyc U (D * U)
  have left : U * (D * U) = -D := by rw [← mul_assoc, anti, neg_mul, mul_assoc, sq, mul_one]
  have right : D * U * U = D := by rw [mul_assoc, sq, mul_one]
  rw [left, right, map_neg] at e
  linarith

/-- Relative bilinear trace on a positive coordinate plane. -/
theorem traceScale (t : A →ₗ[ℝ] ℝ) (D B : A)
    (unit : t 1 = 1) (zero : t D = 0) (sq : D * D = -1)
    (planeSq : B * B = -1) (comm : D * B = B * D) (x y : ℝ) :
    -t ((x • B + y • (D * B)) * (x • B + y • (D * B))) = x^2 - y^2 := by
  have cross : B * (D * B) = -D := by rw [← mul_assoc, ← comm, mul_assoc, planeSq, mul_neg_one]
  have diag : D * B * (D * B) = 1 := by rw [mul_assoc, cross, mul_neg, sq, neg_neg]
  have op : D * B * B = -D := by rw [mul_assoc, planeSq, mul_neg_one]
  simp only [mul_add, add_mul, smul_mul_assoc, mul_smul_comm, diag, cross, op,
    planeSq, map_add, map_smul, map_neg, smul_eq_mul, unit, zero]
  ring

/-- Extra condition if the map is also required to respect a nonzero Lie
    bracket with independent original and dual directions. -/
theorem idempotentCondition (x y : ℝ) :
    (x^2 - y^2 = x ∧ 2*x*y = y) ↔ (x = 0 ∨ x = 1) ∧ y = 0 := by
  constructor
  · rintro ⟨hx, hy⟩
    have z : y = 0 := by
      have e : (2*x - 1)*y = 0 := by linarith
      rcases mul_eq_zero.mp e with h | h
      · have he : x = 1/2 := by linarith
        rw [he] at hx
        nlinarith [sq_nonneg y]
      · exact h
    subst y
    have e : x*(x - 1) = 0 := by nlinarith
    rcases mul_eq_zero.mp e with h | h
    · exact ⟨Or.inl h, rfl⟩
    · exact ⟨Or.inr (sub_eq_zero.mp h), rfl⟩
  · rintro ⟨rfl | rfl, rfl⟩ <;> norm_num

def pinAxis (k i : I) : ℝ := if i = k then 1 else 0
def area (k a b : I) := pinAxis 0 a * pinAxis k b - pinAxis k a * pinAxis 0 b
def planeR (k : I) : Tensor := fun a b c d => area k a b * area k c d
def sample (z : ℝ) : Tensor := fun a b c d => planeR 1 a b c d + z * planeR 2 a b c d

set_option maxHeartbeats 600000 in
theorem sampleLaws (z : ℝ) : Curvature (sample z) := by
  constructor <;> intros <;> unfold sample planeR area <;> ring

theorem planeDiag (k : I) (hk : k ≠ 0) (h : eta k = 1) (b : I) :
    ric (planeR k) b b = pinAxis k b + pinAxis 0 b := by
  have e (a : I) : eta a * planeR k a b a b =
      (if a = 0 then pinAxis k b else 0) + (if a = k then pinAxis 0 b else 0) := by
    by_cases h0 : a = 0
    · subst a
      by_cases hb : b = k <;> simp [planeR, area, pinAxis, hb, Ne.symm hk, eta, s]
    · by_cases ha : a = k
      · subst a
        by_cases hb : b = 0 <;> simp [planeR, area, pinAxis, hb, hk, h]
      · simp [planeR, area, pinAxis, h0, ha]
  unfold ric
  simp_rw [e]
  simp [sum_add_distrib]

theorem planeScalar (k : I) (hk : k ≠ 0) (h : eta k = 1) : scal (planeR k) = 2 := by
  have hz : eta 0 = 1 := by norm_num [eta, s]
  unfold scal
  simp_rw [planeDiag k hk h]
  norm_num [pinAxis, mul_add, sum_add_distrib, mul_ite, h, hz]

theorem sampleValues (z : ℝ) :
    scal (sample z) = 2 + z * 2 ∧ ric (sample z) 1 1 = 1 ∧ ric (sample z) 3 3 = 0 := by
  have h1 : eta 1 = 1 := by unfold eta s; rw [if_pos (by decide)]
  have h2 : eta 2 = 1 := by unfold eta s; rw [if_pos (by decide)]
  have e (b : I) : ric (sample z) b b = ric (planeR 1) b b + z * ric (planeR 2) b b := by
    unfold ric sample
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun a _ => ?_
    ring
  have t : scal (sample z) = scal (planeR 1) + z * scal (planeR 2) := by
    unfold scal
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun b _ => ?_
    rw [e b]
    ring
  have p (i j : I) (h : j ≠ i) : pinAxis i j = 0 := by rw [pinAxis, if_neg h]
  refine ⟨?_, ?_, ?_⟩
  · rw [t, planeScalar 1 (by decide) h1, planeScalar 2 (by decide) h2]
  · have one : pinAxis 1 1 = 1 := by rw [pinAxis, if_pos rfl]
    rw [e 1, planeDiag 1 (by decide) h1 1, planeDiag 2 (by decide) h2 1,
      one, p 0 1 (by decide), p 2 1 (by decide)]
    ring
  · rw [e 3, planeDiag 1 (by decide) h1 3, planeDiag 2 (by decide) h2 3,
      p 0 3 (by decide), p 1 3 (by decide), p 2 3 (by decide)]
    ring

def reading (R : Tensor) (b : I) (r x : ℝ) :=
  response false true true x (r * ric R b b) (metric b b) (scal R)

theorem twoOutputs (r x : ℝ) :
    reading (sample (-1)) 1 r x = r ∧ reading (sample 1) 3 r x = -2*x := by
  constructor
  · change r * ric (sample (-1)) 1 1 - x * scal (sample (-1)) * metric 1 1 / 2 = r
    rw [(sampleValues (-1)).2.1, (sampleValues (-1)).1]
    ring
  · have m : metric 3 3 = 1 := by rw [metric, if_pos rfl]; unfold eta s; rw [if_pos (by decide)]
    change r * ric (sample 1) 3 3 - x * scal (sample 1) * metric 3 3 / 2 = -2*x
    rw [(sampleValues 1).2.2, (sampleValues 1).1, m]
    ring

/-- Compare the full mixed output at both probes with the unit CAA output. -/
theorem pairClassifies (x y : ℝ) :
    (mixed gamma (sample (-1)) 1 imaginary volOp x y =
      output gamma (sample (-1)) 1 false true true imaginary 1 ∧
     mixed gamma (sample 1) 3 imaginary volOp x y =
      output gamma (sample 1) 3 false true true imaginary 1) ↔ x = 1 := by
  rw [invisible gammaRelations (sampleLaws (-1)) 1 imaginaryLaws.1 imaginaryLaws.2 volOdd,
    invisible gammaRelations (sampleLaws 1) 3 imaginaryLaws.1 imaginaryLaws.2 volOdd]
  constructor
  · intro h
    let weights (t : ℝ) (d : I) := response false true true t
      (ric (sample 1) 3 d) (metric 3 d) (scal (sample 1))
    have expansion (t : ℝ) :
        output gamma (sample 1) 3 false true true imaginary t =
        ∑ d, weights t d • gamma d :=
      outputValue gammaRelations (sampleLaws 1) 3 false true true imaginaryLaws.1 imaginaryLaws.2 t
    have atThree (t : ℝ) : weights t 3 = -2*t := by
      have e := (twoOutputs 1 t).2
      unfold reading at e
      rw [one_mul] at e
      exact e
    have q := faithful gammaRelations (weights x) (weights 1)
      ((expansion x).symm.trans (h.2.trans (expansion 1))) 3
    rw [atThree x, atThree 1] at q
    linarith
  · rintro rfl
    exact ⟨rfl, rfl⟩

theorem traceAndResponse (x y : ℝ) :
    (x^2 - y^2 = 1 ∧ reading (sample 1) 3 1 x = -2) ↔ x = 1 ∧ y = 0 := by
  rw [(twoOutputs 1 x).2]
  constructor
  · rintro ⟨h, e⟩
    have hx : x = 1 := by linarith
    rw [hx] at h
    have e0 : y * y = 0 := by nlinarith
    exact ⟨hx, (mul_eq_zero.mp e0).elim id id⟩
  · rintro ⟨rfl, rfl⟩
    norm_num

theorem controlWeights :
    (5/4 : ℝ)^2 - (3/4 : ℝ)^2 = 1 ∧ (5/4 : ℝ)^2 + (3/4 : ℝ)^2 ≠ 1 ∧
    reading (sample 1) 3 1 (5/4) - (-2) = -1/2 ∧
    reading (sample 1) 3 1 1 = -2 := by
  rw [(twoOutputs 1 (5/4)).2, (twoOutputs 1 1).2]
  norm_num

#print axioms flipBit
#print axioms volSquare
#print axioms volOdd
#print axioms volSkew
#print axioms evenWord
#print axioms dualPhase
#print axioms dualSquare
#print axioms dualCovariance
#print axioms dualInner
#print axioms invisible
#print axioms scaledOdd
#print axioms wrongParity
#print axioms traceOdd
#print axioms traceScale
#print axioms idempotentCondition
#print axioms sampleLaws
#print axioms planeDiag
#print axioms planeScalar
#print axioms sampleValues
#print axioms twoOutputs
#print axioms pairClassifies
#print axioms traceAndResponse
#print axioms controlWeights

end
end StarWarp.Dual
