# Metric variation and the restricted change of splitting

28 December 2026 · [P0-A2](https://github.com/SEVENSA-NL/star-warp-group/issues/41) · [Lean](../formal/Metric.lean) · [Moving dressing](Dressing.md) · [Kinetic convention](Grade.md)

**Result.** In the split model below the metric induced on the 14-dimensional space changes by a shear. Its volume stays fixed. The inverse frame, reference curvature and covariant derivative still vary. Adding the resulting metric equation leaves the normalized discrepancy of 1/2 in the frozen, linearized transverse test when the independent connection variations are admissible. Locking the connection to the metric would change the available tests and requires a separate argument.

## Which metric can vary?

Use [Weinstein, working draft v1.0, §§3.1–3.5 and 9, especially (3.7–10), (3.17) and (9.4)](https://geometricunity.nyc3.digitaloceanspaces.com/Geometric_Unity-Draft-April-1st-2021.pdf#page=21). The metric p on the four-dimensional base X first selects its Levi-Civita connection Γ. A horizontal splitting then determines a metric g on the bundle Y of base metrics. The restriction on p matters. Treating every g as an independent field would introduce extra equations.

Here is an explicit realization. At fixed y over x use coordinates (x,y) with y a bilinear form at x. Hold the horizontal metric y and the signed vertical trace pairing V_y fixed at this point. Count positive directions first and take y of signature (1,3). Realize the sign freedom of (3.8–9) and §3.5 by the explicit choice

    V_y(v,z) = tr(y⁻¹v y⁻¹z) − tr(y⁻¹v) tr(y⁻¹z)/2.

This reverses the trace line. In a diagonal unit frame the six independent off-diagonal entries have three positive and three negative squares. For the four diagonal entries of y⁻¹v, the three pair differences and the trace give mutually orthogonal rows of length two. The identity `traceLine` gives three positive squares and a negative trace square. The vertical signature (6,4) and horizontal signature (1,3) therefore sum to (7,7). A single overall sign on the unmodified trace pairing would fail this test. The connection splits a tangent vector into horizontal and vertical components using the symmetric tensor of one-forms

    Θ_ab = dy_ab − (Γᶜ_ia y_cb + Γᶜ_ib y_ac) dxⁱ.

Use y on the horizontal block and V_y on Θ, with orthogonal blocks. For the base perturbation w = δp put C = δΓ, lower the output with p and write ∇ for the base derivative. Torsion freedom and compatibility give

    C_ajb = (∇ⱼ w_ab + ∇_b w_aj − ∇_a w_jb)/2
    δΘ_ab = −(Cᶜ_ia y_cb + Cᶜ_ib y_ac) dxⁱ.

At the point y = p(x), held fixed during differentiation, δΘ_ab = −(∇ᵢ w_ab) dxⁱ. Following the moving section y = p(t,x) would add terms. The present variation concerns the integral on Y at fixed coordinates.

For two tangent vectors with split components (X,v) and (Z,z), the induced h = δg acts by

    h((X,v),(Z,z)) = V_y(δΘ(X),z) + V_y(v,δΘ(Z)).

In particular, both diagonal blocks vanish. In a vertical-first adapted coframe the finite change of connection adds a horizontal one-form to each vertical one. This triangular change has unit diagonal, determinant one and an inverse obtained by reversing the addition. Consequently the volume on Y is unchanged even for finite changes of splitting with these block metrics. Of the 105 entries of a symmetric 14-dimensional perturbation only the 40 mixed entries can occur at first order. They are linked across the fiber by the same C(x). Nor does a constant scaling of p induce a scaling of g, since it leaves Γ unchanged. These statements concern this lift of the metric, without a moving observation or boundary.

## A general frame calculation

Before imposing the mixed-block restriction take any symmetric h at an adapted point. Use a pseudo-orthonormal frame with signs sᵢ = ±1. The coframe jet θ = I + tS realizes h when S is upper triangular with

    Sⁱ_j = sᵢ h_ij for i < j,     Sⁱ_i = sᵢ h_ii/2      (no sum).

Indeed g = θᵀ diag(s) θ has derivative h. The inverse frame E = θ⁻¹ has derivative −S, the inverse metric varies by −sᵢsⱼ h_ij and the volume derivative in unit volume is τ = Σ sᵢ h_ii/2. For the lift above S is confined to the vertical-by-horizontal block, S² = 0 and τ = 0.

Write γ_a for fixed internal Clifford generators in the orthonormal frame. The coordinate generators θᵃ_i γ_a vary by Sᵃ_i γ_a. Differentiating their anticommutator gives 2h_ij times the identity. Reciprocal generators Eⁱ_a γᵃ in a convention with the corresponding signs vary by the inverse frame derivative. For a fixed p-form the Hodge derivative in coordinate components is the star applied to τ times the form minus the sum of insertions of g⁻¹h on its p covariant slots. This follows by varying volume and each inverse metric in the pairing. In an orthonormal frame all those sign contractions are constant. The following calculation uses the frame version throughout, so generator and Hodge changes are counted only once.

## Metric equation of the reduced action

Use the shifted torsion U and reference connection B in the initial dressed frame of [the first variation](Dressing.md). Work at fixed relative dressing for the metric test. Write

    Z = F_B + D_B U/2 + [U,U]/3.

Let R(A,Z) denote the signed trace contraction of a one-form A and the reduced Shiab output on a two-form Z, and P(A,U) the metric trace pairing. In an orthonormal frame R has constant bilinear coefficients for either [bracket convention](Grade.md). For example each component of its coordinate expansion is a constant multiple of

    Eⁱ_a Eʲ_b Eᵏ_c U_i^χ Z_jk^ψ

with χ,ψ internal coefficient indices. This includes the nested term. P has only two E factors. Define S⋅A by inserting S on each covariant form slot in turn and summing. The density per unit volume is L = R(U,Z) + κP(U,U)/2.

Let β = δB. Apply the same torsion and compatibility formula as above on Y with h in place of w to get Q, the variation of its Levi-Civita connection with output lowered. In a normal background frame the change of orthonormal connection is

    δω_iaj = Q_iaj − sᵢ ∇ₐ Sⁱ_j       (no sum on i).

Here ∇ is now the derivative on Y. The result is skew in i,j by differentiated compatibility. Here ∇S is the derivative of the actual smooth change of splitting, including derivatives of the adapted splitting. Absorb the fixed initial dressing into the generators and reference frame. Use its spin lift β_a = Σ δω_iaj γⁱγʲ/4 in the chosen convention. For fixed coordinate U the induced change in Z is D_B β + [β,U]/2. With the graded bracket, variation of the cubic term at fixed U enters through its three frame factors. Thus the integrated metric response T at fixed U is the integral against the original volume of

    τL − R(S⋅U,Z) − R(U,S⋅Z) − κP(S⋅U,U)
       + R(U, D_B β + [β,U]/2).

For the base equation set h = h(w) from the lift, omit the zero volume term and require T(h(w)) = 0 for every allowed base test w. One must integrate over Y with the same w across the fibers. Testing each mixed entry independently at every y could impose spurious constraints.

Let E_U denote the weak derivative with respect to U. At fixed total connection W, U = W − B gives an extra term −E_U(β). For a connection test α the joint derivative is E_U(α−β) + T(h). Independent tests give E_U = 0. To separate T = 0 we also require β(h) to be an admissible connection test, or a limit on which the weak identity extends. Compact support on X alone gives no such control on the fiber. Taking h = 0 retains the earlier transverse discrepancy between the Euler response and the direct curvature expression, regardless of the metric equation. This applies also to the linearized comparison with the metric test set to zero. If the total connection were instead constrained by α = P₀ h, the equation on this graph would be T(h) = E_U(β−P₀ h). A cancellation there would not establish equality on independent tests. Whether the transverse input is a physical wave is a different question.

## Projection back to the base

Conditionally one can reduce the weak equation further. Assume that after integration by parts on Y the entire response T is the integral of J₀ⁱᵃᵇ δΘ_iab, with J₀ symmetric in a,b. This step transfers derivatives from the test onto the coefficients. Take vanishing boundary terms, sufficient integrability and a fixed domain. Use the background base volume and absorb the relative volume density into the fiber integral. By the symmetry of the two lower connection slots the effective current is

    J_d^{ia} = −∫fiber (J₀^{iab} + J₀^{aib}) y_db
    J^{kia} = p^{kd} J_d^{ia}.

Indeed J₀ contracted with δΘ gives −2J₀^{iab} y_db C^d_ia. Symmetrizing i,a yields exactly the stated current. The base integral becomes the contraction of J^{ijk} with C_ijk. Write D_ijk = ∇ᵢ w_jk. Using symmetry of each final pair, the cyclic sum in `projected` gives

    Σ J^{ijk} C_ijk = Σ K^{ijk} D_ijk
    K^{ijk} = (J^{jki} + J^{kij} − J^{ijk})/2.

Here K is symmetric in its last two indices. With arbitrary compactly supported base tests, sufficient smoothness and no leftover boundary terms, the resulting metric equation is ∇ᵢ K^{ijk} = 0. This conservation form constrains the projected current. It does not imply conservation of a separate matter tensor. Existence of a finite fiber integral needs independent justification. The equation also assumes the only base dependence enters through the splitting. An explicit pullback to the moving section can supply further terms.

## Dilation as a control

As an unrestricted check only, allow the entire metric on Y to scale by r², r > 0. Keep the coordinate forms fixed, the spin frame rescaled uniformly and the domain unchanged. The connection stays fixed. Volume contributes r¹⁴ and each inverse frame contributes 1/r. Let A,B₁,C₁,M denote the integrated curvature, derivative, cubic and mass contributions including their numerical coefficients. A further independent scaling U ↦ tU gives

    I(r,t) = r¹¹(tA + t²B₁ + t³C₁) + r¹²t²M.

If both constant variations are admissible and the integrals finite, stationarity at r = t = 1 implies

    11(A+B₁+C₁) + 12M = 0,       A + 2B₁ + 3C₁ + 2M = 0
    C₁ = A + 2M/11,     B₁ = −2A − 14M/11,     I = −M/11.

For A = C₁ = 0 both remaining integrated contributions must vanish. An indefinite pairing precludes inferring a zero field from this alone. The discrepancy for the same fixed coordinate test scales to r¹¹/2 for either rule and stays nonzero. The restricted lift excludes nonzero uniform dilation of g. These trace identities are controls on the enlarged model only.

## Proof boundary

Lean checks the trace-line identity, coframe, inverse and inverse metric jets, diagonal volume product, derivatives of the scalar density factors and finite sums. It checks the Levi-Civita coefficient identity from linearized compatibility and torsion freedom, skewness, the contact and shear algebra, the mixed-block volume test, the distinction between independent and locked variations, the cyclic contraction in the base projection and the two scaling tests. The inverse jet uses differentiability and the differentiated inverse constraint. The raised metric relation is coefficient algebra. The obstruction uses the previous normalized gap as an input. The triangular determinant rule, geometric lift, spin representation, reduction of Hodge and bracket contractions to scalar factors and passage to integrated weak equations are hand inputs. The program does not construct a global spin bundle, establish integrability over the noncompact fibers, select physical boundary conditions or prove equality of this interpretation with the full draft. A next test is to fix a covariant fiber integration prescription and compute the resulting finite current directly for a nonzero test field.

Chris Klokkers / Sevensa with OpenAI Codex assistance. Internal model analysis.
