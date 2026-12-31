# A curvature term that distinguishes normalized profiles

31 December 2026 · [P0-A4 / BS-01](https://github.com/SEVENSA-NL/star-warp-group/issues/41#issuecomment-8247360442) · [P0-A3 at the input revision](https://github.com/SEVENSA-NL/star-warp-group/blob/63406cf3084398cf4adf03eaed6191854db6579a/docs/Fiber.md) · [Lean](../formal/Fiber.lean)

**The quadratic cancellation does not extend to the full weak metric response for all fields in the specified family.** An induced curvature term survives even on a flat base. It distinguishes two profiles with disjoint supports, a profile and its negative, and one fixed shape transported with two different auxiliary time directions. An independent connection test also excludes the examples from the stationary set when the mass coefficient is nonzero. The question restricted to solutions stays open.

## What is projected

Take the first-order action in [Weinstein, working draft v1.0, pp. 43–45, (9.2–9.7)](https://geometricunity.nyc3.digitaloceanspaces.com/Geometric_Unity-Draft-April-1st-2021.pdf#page=43) with the [degree and trace conventions](Grade.md), [fixed shifted field variation](Metric.md) and [normalized profiles](Fiber.md) used in this project. The following is a test of that interpretation. Use dimensionless coordinates and coefficients. No physical time evolution is measured.

Let the base metric p be flat with diagonal (1,−1,−1,−1). At each fiber metric y the horizontal metric is y. For vertical symmetric forms H and A use

    V(H,A) = tr(Z H Z A) − tr(Z H) tr(Z A)/2,     Z = y⁻¹.

The fiber measure is proportional to |det y|⁻² in the ten independent coordinates. Use a smooth negative unit vertical vector A(y) on the support, with internal generator γ(A) in the Clifford model and normalized real trace. Choose c = κ tr(γ(A)²) = −κ nonzero. Take the coordinate one-form

    U = F(y) a γ(A),    a = yᵢⱼ Xʲ dxⁱ − (ρ/c) tr(Z Θ),
    ∫ F² dν = 1.

The base fields X and ρ are smooth with compact support. All profiles below are smooth and compactly supported in the signature cone. Choose one adapted frame on each needed neighborhood. The internal coefficients and coordinate components of U are held fixed in the variation. In particular we do not recompute the profile when changing the metric.

For a compact base perturbation w, let g_s be the lifted metric obtained from the splitting of p+s w. Write h for its derivative and β for the spin connection derivative in the same frame. As in [Metric](Metric.md), the volume is fixed and only the mixed block of h survives. In coordinates at the flat background,

    Cᵈᵢⱼ = pᵈᵏ(∂ᵢ wⱼₖ + ∂ⱼ wᵢₖ − ∂ₖ wᵢⱼ)/2,
    Sᵢ = −(Cᵢᵀ y + y Cᵢ),     h(∂ᵢ,A) = V(Sᵢ,A).

Use the [fourteen-dimensional curvature contraction](OPERATOR_SELECTION.md) after removing the common sign of the curvature operator. Thus D = Ric − b Scal g/2 with b = 0 for CCC and b = 1 for unit CAA. Use c in the same overall sign convention. A simultaneous reversal of the action sign leaves the comparisons unchanged.

1. **Curvature.** With L = g⁻¹a, the curvature pairing per unit volume is F D(L,A). Indeed the normalized trace against γ(A) extracts the metric pairing with A. Along the varied splitting, L changes by −g⁻¹h L and the frame vector A stays fixed because it is vertical. The linear coefficient of F therefore is

       H_w = D′(L,A) − D(g⁻¹h L,A),
       D′ = Ric′ − b (Scal′ g + Scal h)/2,
       Scal′ = tr_g Ric′ − ⟨h,Ric⟩,
       Ric′_ij = ∇ₖ Qᵏᵢⱼ − ∇ⱼ Qᵏᵢₖ,
       Qᵏᵢⱼ = gᵏˡ(∇ᵢ hⱼₗ + ∇ⱼ hᵢₗ − ∇ₗ hᵢⱼ)/2.

   Here the derivatives are on the full space of dimension fourteen. The last two lines follow by differentiating compatibility, torsion freedom and the curvature of the Levi-Civita connection. This differentiates the spin curvature through its contracted tensor identity at each s. In particular it includes the effect of D_B β. Freezing the reference connection would remove the decisive term below.

2. **Kinetic.** In this frame B and β are even in the Clifford grading. Both D_B U and [β,U] are odd, including derivatives of F and γ(A). The direct bracket with a vector and either nested bracket with a bivector followed by a vector map odd inputs to even outputs. Their traces against an odd field vanish by grade invariance. Frame insertions change no grades. This eliminates both the kinetic variation and the induced [β,U]/2 term for this family.
3. **Cubic.** All one-form components are scalar multiples of one generator. They commute, so the two-form [U,U] and all its frame insertions vanish. An independent variation need not preserve this property.
4. **Mass.** The previous contraction gives −ρ Xⁱ pʲᵏ after projection. Against the test derivative the fiber-independent coefficient is M_w = −ρ Xⁱ pʲᵏ ∂ᵢ wⱼₖ.

In particular the complete response, already paired with one common base test across the fiber, is

    T_F(w) = ∫_X [ ∫ H_w(x,y) F(y) dν(y) + M_w(x) ] dvol_p(x).

This projects the weak equation directly. It avoids choosing a representative of a current up to divergence-free additions. A difference on one compact test witnesses a difference of distributions after all integrations by parts. The formula requires a homogeneous vector generator, the assumed spin lift and fixed test domain. An arbitrary sum of Clifford grades need not obey it.

## Exact local coefficient and a weak test

Choose X = χ e₁ and ρ = χ ρ₀ with χ a smooth nonnegative base cutoff. Factor χ out of H_w, since the curvature pairing contains no derivatives of U. Write H₀ for the remaining coefficient. Near the origin take w₁₁ = (x⁰)³/6, all other entries zero, with a smooth cutoff farther away. At the origin h and its first derivatives vanish for every y. Second derivatives containing a fiber derivative vanish too. All lower-order terms drop out, leaving only two derivatives in x⁰. In particular all variations of the frame at the point vanish. The pure horizontal and pure vertical components of Ric′ vanish, as does Scal′. In the mixed component, Qᵏ₁A contributes only −gᵏ⁰ ∂₀ h₁A/2 and the derivative of the connection trace vanishes. Thus

    H₀(0,y) = Ric′(e₁,A) = −Z⁰⁰ ∂₀² h₁A / 2.

Here A is extended vertically with no base dependence. Both bracket choices give this coefficient. Use y with a possible off-diagonal entry only in the 02 plane. Denote the 00, 02, 11 entries by a₀, b₀, l and their inverse matrix entries by q, r, z. Choose A = d(E₀₁+E₁₀) with d positive and 2qzd² = −1. In nearby general fibers put N = E₀₁+E₁₀ and use A(y) = N/√(−V(N,N)).

The only nonzero entries of C₁ are C⁰₁₁ = C¹₁₀ = −(x⁰)²/4. Also C¹₀₁ = −(x⁰)²/4, so the 11 entry of S₀ is l ∂₀ w₁₁. This last shear does not enter the surviving mixed component. Its divergence contribution would require a derivative in direction 1 or a vertical derivative, and the full mixed perturbation has zero trace. The second derivative ∂₀² S₁ has entries (a₀+l)/2 and b₀/2 in positions 01 and 21 and their transposes. Both trace terms vanish on these matrices. Since q a₀ + r b₀ = z l = 1,

    ∂₀² h₁A = 2 z d [q(a₀+l)/2 + r b₀/2] = d(q+z),
    H₀(0,y) = −q d(q+z)/2.

At y = p this is zero. At y* = diag(1,−9/8,−1,−1), d = 3/4, the shear pairing is 1/12 and the coefficient is **−1/24**. The zeros at the section alone therefore give a misleading projection test.

The sign persists on an open product neighborhood by continuity. Choose χ nonzero with support in the base neighborhood and a nonnegative normalized bump F supported in the corresponding fiber neighborhood. The integrated linear term is strictly negative. Replacing F by −F changes its sign with the same quadratic contribution. This argument uses a genuine base test and localized fields. A density at one point alone would not have sufficed.

For disjoint nonnegative profiles, shrink the two neighborhoods until H₀ is below −1/32 near y* and above −1/64 near p on the same base support. Choose the bumps with equal positive integrals as well as unit squared integrals. To see existence, use a small Euclidean bump in each neighborhood, scale its radius and renormalize in L². Its L¹ integral varies continuously and tends to zero with the radius because the volume density is smooth and positive there. Choose any positive value below both initial integrals and apply continuity separately. The two linear responses are strictly ordered. This comparison holds at one fixed auxiliary direction.

## Changing only the direction

Keep the field rule, base axes, test, generator rule and a single offset shape fixed. In the frame adapted to a unit timelike T, center a small radial bump at

    y_T = p + p(T,·) ⊗ p(T,·)/8.

Use the positive metric 2p(T,·) ⊗ p(T,·) − p to measure radius as in [Fiber](Fiber.md). This is an allowed translated shape in the normalized class. It does not test the special centered bump alone. A Lorentz boost carrying T to another direction transports the shape by congruence, preserving dν and both the first and second profile integrals. Only the auxiliary profile direction changes, with the physical test axes held fixed.

For T = (t,0,u,0) with t²−u² = 1, the inverse metric is p⁻¹ − T ⊗ T/9. In particular z = −1 and q = 1−t²/9. The squared coefficient is q(1−q)²/8. At (t,u) = (1,0) and (5/4,3/4) the values of q are 8/9 and 119/144. The coefficients differ even in magnitude. Choose the common radius and base support small enough to preserve a strict gap by continuity. Equal positive first integrals then separate the weak responses just as above. This is dependence on an extra datum in the field. A simultaneous coordinate change of all fields would be a different test.

## Independent connection variation

At the flat base the background total metric is invariant under reflection of all base coordinates about any fixed base point, leaving y unchanged. Therefore every mixed component of its Ricci tensor vanishes there. Use the independent connection variation v equal to the horizontal part of U. It is smooth, compactly supported and odd. The curvature insertion pairs a horizontal vector with a vertical one and vanishes by reflection. The kinetic insertions vanish by parity. The cubic insertions vanish because v shares the same generator. The connection equation of [Dressing](Dressing.md) would require

    0 = E_U(v) = c ∫_X χ² dvol_p ∫ y₁₁ F² dν.

All chosen supports can be restricted to y₁₁ < −1/2. Normalization bounds the last integral above by −1/2, in conflict with c ≠ 0 and nonzero χ. The Lean statement `connectionFailure` takes the positive weight −y₁₁, removing a common minus sign and the strictly positive base integral. The same test applies to either sign of F. It requires the independent horizontal variation to be allowed. It does not require the noncompact induced β to be available as a separate test.

## Verification boundary

The [matrix test](../tests/test_profile_shear.py) recomputes the three contrasts from the vertical pairing. Run `python3 -m unittest discover -s tests -p test_profile_shear.py -v` with the pinned SymPy. See the [test output](../results/switch-20261231/profiles.txt).

The new statements in [Fiber.lean](../formal/Fiber.lean) cover collinearity and parity in a ring, the scalar shear contraction, the cubic test derivatives, induced mixed derivative and rational examples, the boosted inverse row and direction contrast, the normalized weak integral, sign reversal, separation under integral bounds and the nonzero weighted mass test. The derivation from the differential geometry, trace representation, reflection isometry, admissible variations, smooth support choices and passage from local bounds to a common base neighborhood are hand arguments. The Lean status is limited to the exact statements in the register. A check of these controls cannot establish the full draft equations.

Next, determine whether an admissible field with mixed grades solves the independent connection equation and still distinguishes transported profiles. Terms discarded by parity here can reappear in that test. There is no physical propagation claim.

Chris Klokkers / Sevensa with OpenAI Codex assistance. Internal analysis. External replication remains open.
