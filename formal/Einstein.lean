import Mathlib.Tactic

namespace StarWarp.GeometricUnity.Gate
noncomputable section

abbrev Idx := Fin 4
abbrev Tensor := Idx → Idx → Idx → Idx → ℝ

/-- All four curvature indices are upper. The frame has signature (+++−). -/
def eta : Idx → ℝ := fun i => if i.val = 3 then -1 else 1
def metric (i j : Idx) : ℝ := if i = j then eta i else 0
def ric (R : Tensor) (i j : Idx) : ℝ := ∑ a, eta a * R a i a j
def scal (R : Tensor) : ℝ := ∑ i, eta i * ric R i i

structure Curvature (R : Tensor) : Prop where
  skewLeft : ∀ a b c d, R a b c d = -R b a c d
  skewRight : ∀ a b c d, R a b c d = -R a b d c
  exchange : ∀ a b c d, R a b c d = R c d a b
  cyclic : ∀ a b c d, R a b c d + R b c a d + R c a b d = 0

/-- The simple bivector e₀ ∧ e₁ gives unit curvature on exactly one plane. -/
def u : Idx → ℝ := fun i => if i.val = 0 then 1 else 0
def v : Idx → ℝ := fun i => if i.val = 1 then 1 else 0
def blade (i j : Idx) := u i * v j - v i * u j
def plane : Tensor := fun a b c d => blade a b * blade c d

theorem planeCurvature : Curvature plane := by
  constructor <;> intros <;> unfold plane blade <;> ring

set_option maxHeartbeats 800000 in
theorem planeValues :
    ric plane 0 0 = 1 ∧ ric plane 2 2 = 0 ∧ scal plane = 2 := by
  norm_num [scal, ric, Fin.sum_univ_succ, eta, plane, blade, u, v]

/-- After removal of the common minus sign, true means i times the
    anticommutator. The slots are the Ricci, inner and outer products. -/
def response (fstA inner outer : Bool) (x r g s : ℝ) : ℝ :=
  (if fstA then 0 else r) - (if inner && outer then x * s * g / 2 else 0)

theorem einstein_iff (fstA inner outer : Bool) (x c : ℝ) :
    (c ≠ 0 ∧ ∀ R : Tensor, Curvature R → ∀ i j : Idx,
      response fstA inner outer x (ric R i j) (metric i j) (scal R) =
        c * (ric R i j - scal R * metric i j / 2)) ↔
    fstA = false ∧ inner = true ∧ outer = true ∧ x = 1 ∧ c = 1 := by
  constructor
  · rintro ⟨hc, h⟩
    obtain ⟨r0, r2, s⟩ := planeValues
    have h0 := h plane planeCurvature 0 0
    have h2 := h plane planeCurvature 2 2
    rw [r0, s, show metric 0 0 = 1 by norm_num [metric, eta]] at h0
    rw [r2, s, show metric 2 2 = 1 by norm_num [metric, eta]] at h2
    cases fstA <;> cases inner <;> cases outer <;>
      simp only [response, Bool.false_and, Bool.true_and, Bool.false_eq_true, if_true, if_false] at h0 h2 <;>
      simp <;> (try constructor) <;> (try linarith) <;> exfalso <;> apply hc <;> linarith
  · rintro ⟨rfl, rfl, rfl, rfl, rfl⟩
    refine ⟨one_ne_zero, ?_⟩
    intro R _ i j
    simp [response]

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
  have hn : 2 * eta b ≠ 0 := by unfold eta; split <;> norm_num
  exact sub_eq_zero.mp ((mul_eq_zero.mp t).resolve_right hn)

/-- Uniqueness up to a nonzero common scale in the pure, matched frame model.
    The input is the three ordered brackets, with no Ricci term inserted. -/
theorem slot_iff [Nontrivial A] {G : Idx → A} (g : Clifford G)
    {J : A} (sq : J * J = -1) (central : ∀ X, J * X = X * J)
    (fstA inner outer : Bool) (x c : ℝ) :
    (c ≠ 0 ∧ ∀ R : Tensor, Curvature R → ∀ b : Idx,
      output G R b fstA inner outer J x =
        ∑ d, (c * (ric R b d - scal R * metric b d / 2)) • G d) ↔
    fstA = false ∧ inner = true ∧ outer = true ∧ x = 1 ∧ c = 1 := by
  rw [← einstein_iff]
  constructor
  · rintro ⟨hc, eq⟩
    refine ⟨hc, ?_⟩
    intro R h b
    have e := eq R h b
    rw [outputValue g h b fstA inner outer sq central] at e
    exact faithful g _ _ e
  · rintro ⟨hc, eq⟩
    refine ⟨hc, ?_⟩
    intro R h b
    rw [outputValue g h b fstA inner outer sq central]
    exact sum_congr rfl fun d _ => by rw [eq R h b d]

/-- The difference between equal curvatures on two spatial planes. -/
def traceFree : Tensor :=
  let w : Idx → ℝ := fun i => if i.val = 2 then 1 else 0
  let B := fun i j => u i * w j - w i * u j
  fun a b c d => plane a b c d - B a b * B c d

theorem traceFreeCurvature : Curvature traceFree := by
  constructor <;> intros <;> simp only [traceFree, plane, blade] <;> ring

set_option maxHeartbeats 1000000 in
theorem traceFreeValues :
    ric traceFree 1 1 = 1 ∧ ric traceFree 2 2 = -1 ∧ scal traceFree = 0 := by
  norm_num [scal, ric, Fin.sum_univ_succ, eta, traceFree, plane, blade, u, v]

/-- Concrete witnesses ensure that the algebraic assumptions can hold together. -/
abbrev Mat := Matrix Idx Idx ℂ
def intFrame : Idx → Matrix Idx Idx ℤ := ![
  !![0,0,1,0; 0,0,0,1; 1,0,0,0; 0,1,0,0],
  !![1,0,0,0; 0,1,0,0; 0,0,-1,0; 0,0,0,-1],
  !![0,0,0,1; 0,0,-1,0; 0,-1,0,0; 1,0,0,0],
  !![0,0,0,1; 0,0,1,0; 0,-1,0,0; -1,0,0,0]]

def phase : Mat := Complex.I • (1 : Mat)

theorem phaseLaws : phase * phase = -1 ∧ ∀ X : Mat, phase * X = X * phase := by
  constructor
  · rw [phase, smul_mul_assoc, one_mul, ← mul_smul, Complex.I_mul_I, neg_one_smul]
  · intro X
    rw [phase, smul_mul_assoc, mul_smul_comm, one_mul, mul_one]

def frame (a : Idx) : Mat := (Int.castRingHom ℂ).mapMatrix (intFrame a)

set_option maxHeartbeats 1600000 in
theorem frameClifford : Clifford frame := by
  have check : ∀ a c : Idx,
      intFrame a * intFrame c + intFrame c * intFrame a =
        if a = c then (if a.val = 3 then -(1 + 1) else 1 + 1) else 0 := by
    decide +kernel
  intro a c
  unfold frame
  rw [← map_mul, ← map_mul, ← map_add, check]
  by_cases eq : a = c
  · rw [if_pos eq]
    by_cases timelike : a.val = 3
    · rw [if_pos timelike, map_neg, map_add, map_one]
      simp [metric, eq.symm, eta, timelike, two_smul]
    · rw [if_neg timelike, map_add, map_one]
      simp [metric, eq.symm, eta, timelike, two_smul]
  · simp [eq, metric]

theorem realized : ∃ (G : Idx → Mat) (J : Mat),
    Clifford G ∧ J * J = -1 ∧ ∀ X, J * X = X * J :=
  ⟨frame, phase, frameClifford, phaseLaws⟩

abbrev RankTwo := Idx → Idx → ℝ

def signedTrace (T : RankTwo) := ∑ b, eta b * T b b

def reverseTrace (T : RankTwo) : RankTwo :=
  fun b d => T b d - signedTrace T * metric b d / 2

/-- The factor four includes the timelike direction. -/
theorem metricTrace : signedTrace metric = 4 := by
  norm_num [signedTrace, Fin.sum_univ_succ, metric, eta]

theorem traceShift (T : RankTwo) (k l : ℝ) :
    signedTrace (fun b d => k * T b d - l * metric b d) = k * signedTrace T - 4 * l := by
  rw [← metricTrace]
  unfold signedTrace
  rw [Finset.mul_sum, Finset.sum_mul, ← sum_sub_distrib]
  exact sum_congr rfl fun b _ => by ring

theorem reverseTwice (T : RankTwo) : reverseTrace (reverseTrace T) = T := by
  have eq : reverseTrace T = fun b d => 1 * T b d - (signedTrace T / 2) * metric b d := by
    funext b d
    unfold reverseTrace
    ring
  have h : signedTrace (reverseTrace T) = -signedTrace T := by
    rw [eq, traceShift]
    ring
  funext b d
  change reverseTrace T b d - signedTrace (reverseTrace T) * metric b d / 2 = _
  rw [h, eq]
  ring

/-- A supplied source is an input. This equivalence does not derive its dynamics. -/
theorem source_iff [Nontrivial A] {G : Idx → A} (g : Clifford G)
    {J : A} (sq : J * J = -1) (central : ∀ X, J * X = X * J)
    {R : Tensor} (h : Curvature R) (T : RankTwo) (κ Λ : ℝ) :
    (∀ b, output G R b false true true J 1 =
      ∑ d, (κ * T b d - Λ * metric b d) • G d) ↔
    ∀ b d, ric R b d = κ * (T b d - signedTrace T * metric b d / 2) + Λ * metric b d := by
  let src : RankTwo := fun b d => κ * T b d - Λ * metric b d
  have encoded (b : Idx) : output G R b false true true J 1 =
      ∑ d, reverseTrace (ric R) b d • G d := by
    rw [outputValue g h b false true true sq central]
    simp [response, reverseTrace, signedTrace, scal]
  have source (b d : Idx) : reverseTrace src b d =
      κ * (T b d - signedTrace T * metric b d / 2) + Λ * metric b d := by
    unfold reverseTrace src
    rw [traceShift]
    ring
  constructor
  · intro eq
    have e : reverseTrace (ric R) = src := by
      funext b
      exact funext (faithful g _ _ ((encoded b).symm.trans (eq b)))
    have f := congrArg reverseTrace e
    rw [reverseTwice] at f
    intro b d
    rw [f, source]
  · intro eq
    have e : ric R = reverseTrace src := by
      funext b d
      rw [eq, source]
    intro b
    rw [encoded, e, reverseTwice]

#print axioms planeCurvature
#print axioms planeValues
#print axioms einstein_iff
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
#print axioms slot_iff
#print axioms traceFreeCurvature
#print axioms traceFreeValues
#print axioms phaseLaws
#print axioms frameClifford
#print axioms realized
#print axioms metricTrace
#print axioms traceShift
#print axioms reverseTwice
#print axioms source_iff

end
end StarWarp.GeometricUnity.Gate
