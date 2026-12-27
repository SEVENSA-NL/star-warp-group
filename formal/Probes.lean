import Mathlib.Tactic

namespace StarWarp.Probes
noncomputable section
open Finset

/- First-order action at fixed metric and dressing. The linear, quadratic
and cubic pairings absorb spatial integration and all fixed tensors. -/
variable {V : Type} [AddCommGroup V] [Module ℝ V]

def action (l : V →ₗ[ℝ] ℝ) (b : V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (c : V →ₗ[ℝ] V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (u : V) :=
  l u + b u u / 2 + c u u u / 3

def first (l : V →ₗ[ℝ] ℝ) (b : V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (c : V →ₗ[ℝ] V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (u v : V) :=
  l v + (b v u + b u v)/2 + (c v u u + c u v u + c u u v)/3

theorem variation (l : V →ₗ[ℝ] ℝ) (b : V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (c : V →ₗ[ℝ] V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (u v : V) :
    HasDerivAt (fun t : ℝ => action l b c (u + t • v)) (first l b c u v) 0 := by
  let d := first l b c u v
  let e := b v v/2 + (c u v v + c v u v + c v v u)/3
  let f := c v v v/3
  have eq : (fun t : ℝ => action l b c (u + t • v)) =
      (fun t => action l b c u + t*d + t^2*e + t^3*f) := by
    funext t
    simp [action, d, first, e, f, map_add, map_smul]
    ring
  rw [eq]
  have h := hasDerivAt_id' (0 : ℝ)
  convert (((hasDerivAt_const (0 : ℝ) (action l b c u)).add (h.mul_const d)).add
    ((h.pow 2).mul_const e)).add ((h.pow 3).mul_const f) using 1
  norm_num [d]

theorem shortcut_iff (l : V →ₗ[ℝ] ℝ) (b : V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (c : V →ₗ[ℝ] V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (u v : V) :
    deriv (fun t : ℝ => action l b c (u + t • v)) 0 = l v + b v u + c v u u ↔
    3*(b u v - b v u) + 2*(c u v u + c u u v - 2*c v u u) = 0 := by
  rw [(variation l b c u v).deriv, first]
  constructor <;> intro h <;> linarith

theorem cyclicSufficient (l : V →ₗ[ℝ] ℝ) (b : V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (c : V →ₗ[ℝ] V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (u v : V)
    (sym : b u v = b v u) (cyc : ∀ i j k, c i j k = c j k i) :
    first l b c u v = l v + b v u + c v u u := by
  unfold first
  linarith [cyc v u u, cyc u u v]

/-- On the line (1,t), the cubic with c(a,b,c)=a₁ b₁ c₂
    has a contribution only from the last insertion. -/
theorem missedSlot : deriv (fun t : ℝ => 1 * 1 * t / 3) 0 = 1/3 ∧ (1/3 : ℝ) ≠ 0 := by
  constructor
  · simp
  · norm_num

/-- An abstract redundant equation vanishes on shell, without
    proving that it vanishes on every input. -/
theorem redundancy : ∃ U D : ℝ → ℝ, (∀ z, U z = 0 → D (U z) = 0) ∧
    ∃ z, D (U z) ≠ 0 := by
  exact ⟨id, id, fun _ h => h, 1, one_ne_zero⟩

/- Separate the weight x and metric term L using an additional response. -/
def obs (S x L : ℝ) := L + (1-x)*S/2
def extra (a b x L : ℝ) := a*x + b*L

theorem identifiable (S a b : ℝ) :
    (∀ x L y M, obs S x L = obs S y M → extra a b x L = extra a b y M →
      x = y ∧ L = M) ↔ 2*a + b*S ≠ 0 := by
  unfold obs extra
  constructor
  · intro h hz
    have e := h 0 0 1 (S/2) (by ring) (by linarith)
    exact zero_ne_one e.1
  · intro h x L y M h₁ h₂
    have z : (2*a + b*S)*(x-y) = 0 := by linear_combination 2*h₂ - 2*b*h₁
    have eq := sub_eq_zero.mp ((mul_eq_zero.mp z).resolve_left h)
    subst y
    exact ⟨rfl, by linarith⟩

theorem recover (S a b x L : ℝ) (h : 2*a + b*S ≠ 0) :
    (2 * extra a b x L - b*(2*obs S x L-S))/(2*a+b*S) = x := by
  rw [div_eq_iff h]
  unfold extra obs
  ring

theorem blindAtZero (b x y L : ℝ) :
    obs 0 x L = obs 0 y L ∧ extra 0 b x L = extra 0 b y L := by simp [obs, extra]

/-- A calibrated change to curvature alone gives a second probe if the
    two coefficients are held fixed across the measurements. -/
theorem paired (S T x L : ℝ) (h : S ≠ T) :
    1 - 2*(obs S x L - obs T x L)/(S-T) = x := by
  unfold obs
  field_simp [sub_ne_zero.mpr h]
  ring

theorem drifting (S T x L M : ℝ) (h : S ≠ T) :
    1 - 2*(obs S x L - obs T x M)/(S-T) = x + 2*(M-L)/(S-T) := by
  unfold obs
  field_simp [sub_ne_zero.mpr h]
  ring

/- A flat symbol with one designated clock and nine other time labels. -/
abbrev X := Fin 10 → ℝ
abbrev Y := Fin 9 → ℝ
def power {n : ℕ} (x : Fin n → ℝ) : ℝ := ∑ i, (x i)^2
def freq (z : X × Y) := power z.1 - power z.2
def axis (n : ℕ) (a : ℝ) (i : Fin n) : ℝ := if i.val = 0 then a else 0

theorem axisPower (n : ℕ) (h : 0 < n) (a : ℝ) : power (axis n a) = a^2 := by
  let j : Fin n := ⟨0,h⟩
  unfold power
  rw [sum_eq_single j]
  · simp [j, axis]
  · intro i _ hi
    have e : i.val ≠ 0 := fun eq => hi (Fin.ext eq)
    simp [axis, e]
  · simp

theorem mixing (t : ℝ) :
    ∃ z w : X × Y, freq z = 3*t^2 ∧ freq w = 3*t^2 ∧ freq (z+w) = -4*t^2 := by
  refine ⟨(axis 10 (2*t),axis 9 t),(axis 10 (-2*t),axis 9 t),?_⟩
  have x : axis 10 (2*t) + axis 10 (-2*t) = axis 10 0 := by
    funext i; by_cases h : i = 0 <;> simp [h, axis]
  have y : axis 9 t + axis 9 t = axis 9 (2*t) := by
    funext i; by_cases h : i = 0 <;> simp [h, axis, two_mul]
  simp only [freq, Prod.fst_add, Prod.snd_add, x, y, axisPower 10 (by decide),
    axisPower 9 (by decide)]
  constructor
  · ring
  constructor <;> ring

theorem powerPos {n : ℕ} (x : Fin n → ℝ) (h : x ≠ 0) : 0 < power x := by
  obtain ⟨i,hi⟩ := Function.ne_iff.mp h
  change x i ≠ 0 at hi
  exact sum_pos' (fun j _ => sq_nonneg (x j)) ⟨i,mem_univ _,sq_pos_of_ne_zero hi⟩

def Stable (W : Submodule ℝ (X × Y)) := ∀ z ∈ W, 0 ≤ freq z
def project (W : Submodule ℝ (X × Y)) := (LinearMap.fst ℝ X Y).comp W.subtype

theorem noHidden (W : Submodule ℝ (X × Y)) (h : Stable W) :
    Function.Injective (project W) := by
  intro u v e
  have eq : ((u-v : W) : X × Y).1 = 0 := by
    change (u.val.1 - v.val.1) = 0
    exact sub_eq_zero.mpr e
  have p := h _ (u-v).property
  unfold freq at p
  rw [eq, show power (0 : X) = 0 by simp [power]] at p
  apply sub_eq_zero.mp
  apply Subtype.ext
  apply Prod.ext
  · exact eq
  · by_contra hn
    have z := powerPos ((u-v : W) : X × Y).2 hn
    linarith

theorem rankBound (W : Submodule ℝ (X × Y)) (h : Stable W) :
    Module.finrank ℝ W ≤ 10 := by
  have e := LinearMap.finrank_le_finrank_of_injective (noHidden W h)
  simpa [X] using e

theorem graphForm (W : Submodule ℝ (X × Y)) (h : Stable W)
    (full : Function.Surjective (project W)) :
    ∃ A : X →ₗ[ℝ] Y, (∀ x y, (x,y) ∈ W ↔ y = A x) ∧ ∀ x, power (A x) ≤ power x := by
  let E := LinearEquiv.ofBijective (project W) ⟨noHidden W h,full⟩
  let A := ((LinearMap.snd ℝ X Y).comp W.subtype).comp E.symm.toLinearMap
  have m (x : X) : (x,A x) ∈ W := by
    have ex : (E.symm x).val.1 = x := E.apply_symm_apply x
    have eq : (x,A x) = (E.symm x).val := Prod.ext ex.symm rfl
    rw [eq]
    exact (E.symm x).property
  refine ⟨A, ?_, fun x => sub_nonneg.mp (h _ (m x))⟩
  intro x y
  constructor
  · intro hy
    have e : (⟨(x,y),hy⟩ : W) = ⟨(x,A x),m x⟩ := noHidden W h rfl
    exact congrArg (fun z : W => z.val.2) e
  · rintro rfl
    exact m x

theorem closedSector (A : X →ₗ[ℝ] Y) (h : ∀ x, power (A x) ≤ power x) (x y : X) :
    0 ≤ freq ((x,A x)+(y,A y)) ∧ 0 ≤ freq ((x,A x)-(y,A y)) := by
  constructor
  · simpa only [freq, Prod.fst_add, Prod.snd_add, map_add] using sub_nonneg.mpr (h (x+y))
  · simpa only [freq, Prod.fst_sub, Prod.snd_sub, map_sub] using sub_nonneg.mpr (h (x-y))

theorem untouched (A : X →ₗ[ℝ] Y) :
    ∃ x : X, x ≠ 0 ∧ A x = 0 ∧ freq (x,A x) = power x := by
  have e : ¬Function.Injective A := by
    intro hi
    have z := LinearMap.finrank_le_finrank_of_injective hi
    simp [X,Y] at z
  unfold Function.Injective at e
  push_neg at e
  obtain ⟨x,y,h,ne⟩ := e
  have hz : A (x-y) = 0 := by rw [map_sub,h,sub_self]
  exact ⟨x-y,sub_ne_zero.mpr ne,hz,by simp [hz,freq,power]⟩

theorem isotropy (A : X →ₗ[ℝ] Y) (r : ℝ)
    (same : ∀ x, freq (x,A x) = r * power x) : r = 1 ∧ A = 0 := by
  obtain ⟨x,ne,_,e⟩ := untouched A
  have hr : r = 1 := mul_right_cancel₀ (powerPos x ne).ne' (by rw [one_mul,← same,e])
  refine ⟨hr,?_⟩
  apply LinearMap.ext
  intro z
  by_contra hn
  have p := powerPos (A z) hn
  have eq := same z
  rw [hr, one_mul] at eq
  change power z - power (A z) = power z at eq
  linarith

/-- Exact deviation from the unmodified symbol at one momentum. -/
theorem deficit (A : X →ₗ[ℝ] Y) (x : X) :
    power x - freq (x,A x) = power (A x) := by
  simp [freq]

/-- Every coupled full graph has at least two distinct normalized
    responses. The ratio is not defined at zero momentum. -/
theorem contrast (A : X →ₗ[ℝ] Y) (h : A ≠ 0) :
    ∃ x y : X, x ≠ 0 ∧ y ≠ 0 ∧ freq (x,A x)/power x = 1 ∧
      freq (y,A y)/power y < 1 := by
  obtain ⟨x,hx,_,e⟩ := untouched A
  have ne : ∃ y, A y ≠ 0 := by
    by_contra! hz
    exact h (LinearMap.ext hz)
  obtain ⟨y,hy⟩ := ne
  have ny : y ≠ 0 := by intro eq; apply hy; rw [eq,map_zero]
  refine ⟨x,y,hx,ny,by rw [e, div_self (powerPos x hx).ne'],?_⟩
  rw [div_lt_one (powerPos y ny)]
  exact sub_lt_self _ (powerPos _ hy)

/-- If support is closed under differences and stays in the cone, each
    spatial momentum has at most one hidden partner, even without linearity. -/
theorem uniquePartner (P : Set (X × Y)) (stable : ∀ z ∈ P, 0 ≤ freq z)
    (diff : ∀ z ∈ P, ∀ w ∈ P, z-w ∈ P) (x : X) (y z : Y)
    (hy : (x,y) ∈ P) (hz : (x,z) ∈ P) : y = z := by
  have p := stable _ (diff _ hy _ hz)
  change 0 ≤ power (x-x) - power (y-z) at p
  rw [sub_self, show power (0 : X) = 0 by simp [power]] at p
  by_contra hn
  linarith [powerPos _ (sub_ne_zero.mpr hn)]

/-- A moving background changes the coefficients of the polynomial.
    Coefficient derivatives include any metric and dressing changes. -/
theorem movingBackground (a b c t : ℝ → ℝ) (u da db dc dt : ℝ)
    (ha : HasDerivAt a da u) (hb : HasDerivAt b db u)
    (hc : HasDerivAt c dc u) (ht : HasDerivAt t dt u) :
    HasDerivAt (fun z => a z*t z + b z*t z^2/2 + c z*t z^3/3)
      ((a u + b u*t u + c u*t u^2)*dt +
       da*t u + db*t u^2/2 + dc*t u^3/3) u := by
  convert ((ha.mul ht).add ((hb.mul (ht.pow 2)).div_const 2)).add
    ((hc.mul (ht.pow 3)).div_const 3) using 1
  simp only [Pi.pow_apply]
  ring

/-- A rank-one hidden coupling. -/
def hidden : X →ₗ[ℝ] Y := (LinearMap.proj (R := ℝ) (φ := fun _ : Fin 10 => ℝ) 0).smulRight
  (axis 9 (1/2))

theorem hiddenPower (x : X) : power (hidden x) = (x 0/2)^2 := by
  have e : hidden x = axis 9 (x 0/2) := by
    funext j
    change x 0 * axis 9 (1/2) j = _
    by_cases h : j = 0 <;> simp [axis,h]
    ring
  rw [e,axisPower 9 (by decide)]

theorem strictControl (x : X) : 3 * power x / 4 ≤ freq (x,hidden x) := by
  have e : x 0 ^ 2 ≤ power x :=
    single_le_sum (f := fun i => x i ^ 2) (fun i _ => sq_nonneg _) (mem_univ 0)
  change _ ≤ power x - power (hidden x)
  rw [hiddenPower]
  linarith

theorem restrictedBlind :
    (∀ x : X, x 0 = 0 → freq (x,hidden x) = power x) ∧
    freq (axis 10 1,hidden (axis 10 1)) = 3/4 := by
  constructor
  · intro x h
    simp [freq,hiddenPower,h]
  · change power (axis 10 1) - power (hidden (axis 10 1)) = _
    rw [hiddenPower,axisPower 10 (by decide)]
    norm_num [axis]

#print axioms variation
#print axioms shortcut_iff
#print axioms cyclicSufficient
#print axioms missedSlot
#print axioms redundancy
#print axioms identifiable
#print axioms recover
#print axioms blindAtZero
#print axioms paired
#print axioms drifting
#print axioms axisPower
#print axioms mixing
#print axioms powerPos
#print axioms noHidden
#print axioms rankBound
#print axioms graphForm
#print axioms closedSector
#print axioms untouched
#print axioms isotropy
#print axioms deficit
#print axioms contrast
#print axioms uniquePartner
#print axioms movingBackground
#print axioms hiddenPower
#print axioms strictControl
#print axioms restrictedBlind

end
end StarWarp.Probes
