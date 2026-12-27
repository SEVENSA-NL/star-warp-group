import Mathlib.Tactic

/-! BS-01. Pointwise algebra of the inner contraction in the second term
of (9.3). The frame, pair symmetry, signs and generator dictionary are
inputs. All variables below are coefficients, with no spacetime dynamics. -/
namespace StarWarp.GeometricUnity

open Finset
noncomputable section

variable {I A : Type} [Fintype I] [Ring A] [Algebra ℝ A]

/-- Raise the second bivector index in a diagonal frame. -/
def raised (s : I → ℝ) (R : I → I → ℝ) (G : I → A) (i : I) : A :=
  ∑ j, (s j * R i j) • G j

/-- Coefficient of the volume form. The outer bracket is not included. -/
def contract (s : I → ℝ) (T F : I → A) : A :=
  ∑ i, s i • (T i * F i - F i * T i)

/-- Both signs enter the double sum, even for an indefinite metric. -/
theorem expand (s : I → ℝ) (R : I → I → ℝ) (T G : I → A) :
    contract s T (raised s R G) =
      ∑ i, ∑ j, (s i * (s j * R i j)) • (T i * G j - G j * T i) := by
  simp only [contract, raised, Finset.mul_sum, Finset.sum_mul, ← Finset.sum_sub_distrib,
    Finset.smul_sum, smul_mul_assoc, mul_smul_comm, smul_sub, mul_smul]

/-- Pair exchange cancels a skew response, including mixed generators
    whenever they satisfy the displayed infinitesimal relation. -/
theorem exchange (s : I → ℝ) (R : I → I → ℝ) (T G : I → A)
    (pair : ∀ i j, R i j = R j i)
    (skew : ∀ i j, T i * G j - G j * T i = -(T j * G i - G i * T j)) :
    contract s T (raised s R G) = 0 := by
  rw [expand]
  let f := fun i j => (s i * (s j * R i j)) • (T i * G j - G j * T i)
  have anti (i j : I) : f i j = -f j i := by
    dsimp only [f]
    rw [pair i j, mul_left_comm (s i), skew i j, smul_neg]
  have z : (2 : ℝ) • (∑ i, ∑ j, f i j) = 0 := by
    rw [two_smul]
    conv => rhs; rw [← sub_self (∑ i, ∑ j, f i j)]
    rw [sub_eq_add_neg]
    congr 1
    conv => lhs; rw [Finset.sum_comm]
    simp only [← Finset.sum_neg_distrib]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => anti j i
  exact (smul_eq_zero.mp z).resolve_left (by norm_num)

/-- A single generator map supplies skewness without an additional hypothesis. -/
theorem matched (s : I → ℝ) (R : I → I → ℝ) (G : I → A)
    (pair : ∀ i j, R i j = R j i) :
    contract s G (raised s R G) = 0 := by
  apply exchange s R G G pair
  intro i j
  rw [neg_sub]

/-- More generally, an intertwiner for the commutator action suffices.
    Compatibility is required only on the supplied generators. -/
theorem intertwined (s : I → ℝ) (R : I → I → ℝ) (G : I → A)
    (pair : ∀ i j, R i j = R j i) (L : A →ₗ[ℝ] A)
    (compat : ∀ i j, L (G i * G j - G j * G i) = L (G i) * G j - G j * L (G i)) :
    contract s (L ∘ G) (raised s R G) = 0 := by
  apply exchange s R (L ∘ G) G pair
  intro i j
  simp only [Function.comp_apply, ← compat, ← map_neg, neg_sub]

/-- Six ordered basis labels for the unordered pairs 01, 02, 03, 12, 13, 23
    in the (+++-) convention. Unit sectional curvature has R_ii = s_i. -/
def signs : Fin 6 → ℝ := ![1, 1, -1, 1, -1, -1]
def unitR (i j : Fin 6) : ℝ := if i = j then signs i else 0

/-- In this convention the scalar trace counts each bivector twice. -/
theorem unitTrace : 2 * ∑ i, signs i * unitR i i = 12 := by
  norm_num [Fin.sum_univ_succ, unitR, signs]

theorem unitContract (G : Fin 6 → A) :
    contract signs G (raised signs unitR G) = 0 := by
  apply matched
  intro i j
  by_cases h : i = j
  · subst j
    rfl
  · simp [unitR, h, Ne.symm h]

theorem unitRaised (G : Fin 6 → A) (i : Fin 6) :
    raised signs unitR G i = G i := by
  have sq : signs i * signs i = 1 := by fin_cases i <;> norm_num [signs]
  unfold raised
  rw [Finset.sum_eq_single i]
  · simp [unitR, sq]
  · intro j _ h
    simp [unitR, Ne.symm h]
  · simp

/-- Replace only the inner commutator by the symmetric sum. The factor
    of imaginary i in (12.27) is stripped off. Generator squares are inputs. -/
theorem symmetricControl (G : Fin 6 → A)
    (square : ∀ i, G i * G i = (-(signs i) / 4) • (1 : A)) :
    (∑ i, signs i • (G i * raised signs unitR G i + raised signs unitR G i * G i)) =
      (-3 : ℝ) • (1 : A) := by
  have single (i : Fin 6) :
      signs i • (G i * raised signs unitR G i + raised signs unitR G i * G i) =
        (-1/2 : ℝ) • (1 : A) := by
    rw [unitRaised, square, ← add_smul, ← mul_smul]
    congr 1
    fin_cases i <;> norm_num [signs]
  simp_rw [single]
  rw [Fin.sum_univ_succ, Fin.sum_univ_succ, Fin.sum_univ_succ, Fin.sum_univ_succ,
    Fin.sum_univ_succ, Fin.sum_univ_one]
  simp only [← add_smul]
  norm_num

/-- Two noncommuting matrix units. Indices here are a two-channel probe. -/
def probe : Fin 2 → Matrix (Fin 2) (Fin 2) ℝ :=
  ![!![0, 1; 0, 0], !![0, 0; 1, 0]]

/-- Off-diagonal control with both signs present and both indices raised. -/
theorem mixedControl :
    contract ![1, -1] probe (raised ![1, -1] !![0, 1; 1, 0] probe) = 0 := by
  apply matched
  intro i j
  fin_cases i <;> fin_cases j <;> rfl

/-- A one-way off-diagonal entry breaks pair symmetry. -/
theorem brokenPair :
    (contract ![1, -1] probe (raised ![1, -1] !![0, 1; 0, 0] probe)) 0 0 = -1 := by
  norm_num [contract, raised, probe, Fin.sum_univ_succ, Matrix.mul_apply]

/-- Keep the matrix symmetric but omit the minus sign on the raised index. -/
theorem brokenSign :
    (contract ![1, -1] probe (raised ![1, 1] !![0, 1; 1, 0] probe)) 0 0 = 2 := by
  norm_num [contract, raised, probe, Fin.sum_univ_succ, Matrix.mul_apply]

/-- Symmetric coefficients alone are insufficient for unrelated maps.
    Use different matrix units on the left and right of a single channel. -/
theorem unrelatedMaps :
    (contract (fun _ : Fin 1 => 1) (fun _ => probe 0)
      (raised (fun _ => 1) (fun _ _ => 1) (fun _ => probe 1))) 0 0 = 1 := by
  norm_num [contract, raised, probe, Fin.sum_univ_succ, Matrix.mul_apply]

/-- Concrete matrices witnessing only the six square identities.
    These are not asserted to represent the spin algebra. -/
def squareProbe (i : Fin 6) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![0, 1/2; -(signs i)/2, 0]

theorem probeSquares (i : Fin 6) :
    squareProbe i * squareProbe i = (-(signs i) / 4) • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
  ext j k
  fin_cases j <;> fin_cases k <;>
    simp [squareProbe, Matrix.mul_apply, Fin.sum_univ_succ] <;> ring

/-- An explicit nonzero entry for the symmetric sum before the complex phase. -/
theorem symmetricEntry :
    (∑ i, signs i • (squareProbe i * raised signs unitR squareProbe i +
                      raised signs unitR squareProbe i * squareProbe i)) 0 0 = -3 := by
  rw [symmetricControl squareProbe probeSquares]
  norm_num

#print axioms expand
#print axioms exchange
#print axioms matched
#print axioms intertwined
#print axioms unitTrace
#print axioms unitContract
#print axioms unitRaised
#print axioms symmetricControl
#print axioms mixedControl
#print axioms brokenPair
#print axioms brokenSign
#print axioms unrelatedMaps
#print axioms probeSquares
#print axioms symmetricEntry

end
end StarWarp.GeometricUnity
