# A curvature obstruction outside a mixed field

31 December 2026 · P0-5 / BS-01 · SWG-F-0052 · [A4](Projection.md) · [Lean](../formal/Fiber.lean)

**No compactly supported shifted field, even with arbitrary mixed Clifford grades, solves the independent connection equation under the full test domain below.** The obstruction does not require the mass term. This is a restriction on one lifted action and test space. In particular it says nothing against localized perturbations of a nonzero stationary background.

## Scope

Use the dimensionless [flat-base lift](Metric.md) and [curvature pairing](OPERATOR_SELECTION.md) of A4, with the [independent connection equation](Dressing.md) for the first-order action. These are assumptions about [Weinstein, working draft v1.0, pp. 18–22 and 43–45](https://geometricunity.nyc3.digitaloceanspaces.com/Geometric_Unity-Draft-April-1st-2021.pdf#page=43). Take the whole signature cone over an open base chart. The field U is shifted by the reference spin connection B. Allow smooth compact independent tests with arbitrary internal vector components in any open patch, including outside the support of U. Use the same nondegenerate normalized vector trace as in A4. There is no background subtraction or extra source in this variation.

## A test independent of scalar curvature

Write y = exp(t) z with t = log|det y| / 4 and det z = −1. This is a fiber coordinate, not a physical clock. The matrix y⁻¹dy splits as I dt + z⁻¹dz, with the second summand traceless. The vertical trace pairing therefore gives

    g = −4 dt² + tr((z⁻¹dz)²) + exp(t) zᵢⱼ dxⁱ dxʲ.

For T = ∂ₜ all Christoffel symbols with both lower indices t vanish. The matrix M with entries Γⁱₜⱼ is g⁻¹ ∂ₜg / 2. Its only nonzero block is the horizontal identity divided by two. With the Ricci convention of A4,

    Ric(T,T) = −∂ₜ tr M − tr(M²) = −1.

The shape derivatives do not enter this component. For a general positive scale a(t), the four horizontal rates are a′/(2a). A constant scale gives zero as a control.

Let S denote the full scalar curvature and D = Ric − b S g / 2 with b = 0 for CCC or b = 1 for unit CAA. Take a nonnegative smooth bump φ with unit integral in the positive volume density. In a pseudo-orthonormal frame Eᵢ with dual coframe θⁱ test with the one-form

    v = φ [ T♭ γ(T) + (b/3) Σᵢ θⁱ γ(Eᵢ) ].

The pairing raises the one-form index. The second term thus gives the metric trace with the signature signs included. The reference contribution is exactly

    ℓ(v) = ∫ φ [D(T,T) + (b/3) tr_g D] dvol
         = ∫ φ [−1 + 2 b S + (b/3)(1−7b) S] dvol = −1.

The value uses the A4 normalization. An overall sign reversal still gives a nonzero result. When U is zero on this patch so is its covariant derivative. All the kinetic, mass and cubic variations vanish there, without any parity restriction. Thus E_U(v) cannot be zero. Every compact support misses such a patch since t is unbounded. In particular adding a second grade with compact support cannot repair A4.

## Extension to decaying fields

Choose the base origin inside a ball and put the initial bump inside that ball and 0 < t < 1/2. For each integer n ≥ 0 map (x,y) to (exp(−n/2)x, exp(n)y). This preserves the displayed metric and maps the patch into disjoint bands. Transport the tests and frames by these local isometries, assuming their local spin lifts and the same constant action coefficients. Let xₙ be the positive L² norm of the component array of U in each transported frame on the copied compact patch. This auxiliary norm is not the indefinite action or an energy measurement.

Write E_U(vₙ) = −1 + Lₙ + Qₙ, where L is linear and Q is quadratic in U. In the linear term move the single derivative of U onto smooth test coefficients by integration by parts. The support is interior. All resulting coefficients in the pulled frame are fixed smooth functions on the initial compact patch. Cauchy–Schwarz bounds the linear term by C xₙ and the finite quadratic pairing by C xₙ² for a common C ≥ 0. If every equation holds, then 1 ≤ (2C+1)xₙ by separating xₙ ≤ 1 and xₙ > 1. Hence the first N bands require a summed squared norm at least N/(2C+1)². No field with a finite sum in these frames can solve all the equations.

## Decision and limits

There is no pair of stationary profiles in this class to compare. The [F-0051 growing solutions](Constraints.md) solve a frozen flat tangent problem. Their second negative coordinate has not been identified with the scale variable here. Cutting them off to compact support in this lift fails the test above. The status of unrestricted growth on a nonzero background remains open.

The Lean checks cover the scale splitting arithmetic, Ricci expression from the scale jets, both trace contractions and the bound excluding summable bands. The metric lift, tensor and trace identification, variation domain, local isometries, integration by parts and uniform coefficient estimates remain hand arguments. The [matrix controls](../tests/test_mixed_connection.py) check a nondiagonal shape, three rates and an incorrect trace weight. No full theory, physical dynamics or outside replication is inferred.

Next, derive or exclude a scale-homogeneous nonzero background that meets all independent rows. Recompute the field and metric variations about it, including the induced spin variation. Restricting the tests or subtracting a source would require a separately justified model.

Chris Klokkers / Sevensa with OpenAI Codex assistance. English rendering and analysis of the 31 December 2026 follow-up, starting at [9e9379c2](https://github.com/SEVENSA-NL/star-warp-group/commit/9e9379c214cb70c672d89eaa2bab5aef9f9a1225).
