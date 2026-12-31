# A stationary isotropic connection fails two independent rows

P1-5 · BS-01 · SWG-F-0052 · [Registration](https://github.com/SEVENSA-NL/star-warp-group/issues/41#issuecomment-8251918826) · [Growth domain](https://github.com/SEVENSA-NL/star-warp-group/issues/29#issuecomment-8251919318)

The [earlier test](MixedTest.md) used the decay of the shifted connection. Try instead a nonzero, everywhere parallel, algebraically isotropic shift. **The scale and shape projections differ by 3/2 after normalization.** No choice of its two constants, the mass coefficient or the scalar trace adjustment can cancel both projections.

## The proposed background

Retain the [flat-base lift](Metric.md) in dimension fourteen, the [normalized curvature rule](OPERATOR_SELECTION.md) for CCC or unit CAA and the independent [first variation](Dressing.md). These are explicit choices in interpreting [Weinstein, working draft v1.0, pp. 18–22, 43–45](https://geometricunity.nyc3.digitaloceanspaces.com/Geometric_Unity-Draft-April-1st-2021.pdf#page=43). No external source or background subtraction is present. Use the fixed orientation and Levi-Civita spin reference B on a chart. Denote the Clifford map by γ and the parallel oriented volume element by Γ. Test

    U(X) = a γ(X) + b γ(X)Γ

with constant coefficients in an allowed real representation. If a grade is unavailable, restrict the corresponding coefficient to zero. This ansatz mixes vector and dual vector, both odd. No assumption of compact support on U is made. We ask about local stationarity against arbitrary compact tests, even when the action over the entire space diverges.

Clifford compatibility makes U covariantly constant. The same holds for the coefficients of K built from Clifford generators, Hodge maps and the metric. Both derivative insertions in the connection equation vanish, the second by integration by parts with a compact test. In the vector projection, the mass term and the three cubic insertions supply only an isotropic tensor. Indeed, at a point every algebraic input except the curvature is invariant under simultaneous oriented frame changes. In a pseudo-orthonormal frame pairwise sign flips remove any off-diagonal entry. Rotations within the two definite blocks and a boost between them then force a common multiple of the metric. This argument assumes the invariant normalized trace and unconstrained vector tests. It would fail for a background incorporating preferred projectors.

Consequently the vector equation requires Ric + H g = 0 for some scalar H, with the scalar curvature adjustment absorbed in H. We can test that condition without assigning H a value. A failure is sufficient even if other internal projections also fail.

## Two vertical entries

At y = diag(1,−1,−1,−1) write a tangent as δy = yA. Its squared vertical norm is tr(A²)−tr(A)²/2. Take T with A=I and D with A=diag(1,−1,0,0). Their norms are −4 and 2. Through this point the paths y(s)=y exp(sA) are vertical geodesics. The trace and determinant-one factors form a direct product. Changing the constant coefficient of the trace line from positive to negative does not change their connection. The determinant-one factor has Ricci tensor −n/4 times its metric for n=4 by [Dolcetti and Pertici, Propositions 2.5–2.6](https://arxiv.org/pdf/1807.01113#page=7). Thus the vertical fiber contributes 0 for T and −2 for D. Equivalently, on each of the six off-diagonal self-adjoint generators the curvature endomorphism has eigenvalue −(Aᵢ−Aⱼ)²/4. The diagonal block contributes zero. The endomorphism trace already includes the signature signs.

The full metric also contains the horizontal block y. For a vertical unit-parameter geodesic with tangent V, use a coordinate horizontal frame. The horizontal rate matrix is M = y⁻¹∂ₛy/2 = A/2. The horizontal contribution to Ric(V,V) is −tr(∂ₛM+M²). This follows by contracting the mixed curvature in a block metric independent of horizontal coordinates, with zero horizontal component of the vertical acceleration. It gives −1 for T and −1/2 for D. Hence

    Ric(T,T)/g(T,T) = 1/4,      Ric(D,D)/g(D,D) = −5/4.

A vector test formed from T♭γ(T)/(−4) minus D♭γ(D)/2 removes H. Extend the directions smoothly around the point and multiply by a sufficiently localized nonnegative bump. The residual is positive near the chosen point and the integrated equation fails. For the control with an entirely constant horizontal block the gap falls to 1 from 3/2. Omitting the trace-line reversal would give a different scale value. Keeping only an isotropic source yields zero gap.

## Limits and next test

[Lean](../formal/Fiber.lean) checks the finite eigenvalue sum, arithmetic of the two projections, incompatibility for every common scalar, product control and a necessary anisotropic correction. [Exact tests](../tests/test_parallel_rows.py) compute the commutator trace with Lorentzian self-adjoint generators and check the shape, scale, product and isotropic controls. Neither reconstructs the bundle, holonomy, adjoint, trace pairing or analytic test space.

A homogeneous field that distinguishes the horizontal, shape and scale directions need not be parallel. Its noncurvature vector contributions would need to differ by −3/2 in the same normalization. Such an ansatz must retain both derivative insertions. No admissible replacement background, physical clock, metric variation on a solution or exclusion of the growing tangent modes has been obtained.

Chris Klokkers / Sevensa requested continuation in Dutch. OpenAI Codex translated the research scope and provided the analysis, based on [3b67b88d](https://github.com/SEVENSA-NL/star-warp-group/tree/3b67b88d341e9831394addbc7546222577f2501a). Internal model check only.
