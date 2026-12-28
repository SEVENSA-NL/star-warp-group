# A finite four-dimensional current and a restriction on fiber averages

28 December 2026 · [P0-A3](https://github.com/SEVENSA-NL/star-warp-group/issues/41) · [Lean](../formal/Fiber.lean) · [Lift and projection](Metric.md)

**A finite positive average built covariantly from the pointwise base metric alone must concentrate on its conformal ray.** The ten-dimensional volume cannot be normalized this way. For a test field with a localized fiber profile the quadratic part of the metric response does admit an explicit four-dimensional reduction. Its projected equation is a continuity equation. The rest of the action must still be included.

## What must be integrated?

Use [Weinstein, working draft v1.0, pp. 18–22 and 43–45](https://geometricunity.nyc3.digitaloceanspaces.com/Geometric_Unity-Draft-April-1st-2021.pdf#page=21), especially (3.17) and (9.4), with the specific vertical pairing and variational conventions of [the metric note](Metric.md). Fix a point on the base, its Lorentzian metric p and an adapted frame in which p = diag(1,−1,−1,−1). The variable y ranges over all symmetric forms of the same signature in this frame. We analyze integration over this fiber. Evaluating a field on the section y=p is a different operation.

The splitting is triangular with unit determinant. The horizontal volume contributes |det y|^(1/2). On the vertical block the congruence v ↦ AᵀvA has absolute Jacobian |det A|⁵ on symmetric four-by-four matrices. Indeed for diagonal A each entry scales by the product of its two axis factors. Each axis occurs five times counting its diagonal twice. The general formula follows by singular value decomposition and orthogonal invariance of the Frobenius norm. Congruence from p to y preserves the vertical trace pairing when both arguments transform. Since |det A|² = |det y|, vertical volume in the ten independent coordinates contributes a constant times |det y|^(−5/2). Thus, relative to the background base volume at this point,

    dν(y) = const · |det y|^(−2) d¹⁰y.

This is a positive volume density. The indefinite metric is used separately in the contractions. Doubling y multiplies the measure of a region by four. A compact band with nonempty interior entirely in the signature cone and 1 ≤ |det y| ≤ 2 has finite positive volume. Its successive doubles are disjoint, with volumes growing as 4ⁿ. Theorems `scaleFactor` and `unboundedBands` check the scaling arithmetic and lack of an upper bound. An integrable field can still have a finite response on this infinite measure space.

## Why a scalar cutoff based on p alone cannot work

Consider any finite positive measure μ invariant under all proper orthochronous Lorentz transformations of p acting by congruence. Any covariantly assigned finite positive measure depending only on the pointwise value of p must have this invariance. For a unit spatial direction u take n = (1,u). The boost on the time and u axes with diagonal 5/4 and off-diagonal 3/4 preserves p and maps n to 2n. It leaves perpendicular directions fixed. Therefore the distribution of t=y(n,n) is unchanged by t ↦ 4t.

One cannot assume that the distribution has a second moment. Instead use the bounded function

    f(t) = t²/(1+t²).

The difference f(4t)−f(t) is nonnegative, with equality only at zero. The two integrals exist by finiteness and boundedness, and coincide by invariance. Hence y(n,n)=0 almost everywhere. Only nine choices of u are needed.

1. For each of the three coordinate axes use both signs. The six equations kill y₀ᵢ and give yᵢᵢ = −y₀₀.
2. In each of the three coordinate planes use the unit direction with entries 3/5 and 4/5. These three equations kill all remaining off-diagonal entries.

Thus y = y₀₀ p almost everywhere, with y₀₀ positive by the chosen signature. The ray has zero ten-dimensional volume. In particular any finite invariant μ absolutely continuous with respect to ν must be zero. Singular measures such as a unit atom at p are allowed. The argument does not exclude additional fields selecting a preferred direction, conditionally convergent integrals or a different variational prescription.

The theorem `boostFixed` derives integrability and equality of the test integrals from measurable evaluations, finite mass and a measure-preserving map scaling the given evaluation by four. Theorems `supported` and `supportRay` prove the almost-everywhere claims. The theorem `noDiffuse` excludes a probability satisfying those boost laws and giving zero mass to the ray. The identification of the Lorentz action and the geometric zero-volume argument are external.

## A current from the quadratic term

Choose a single internal generator of nonzero real norm. Absorb that norm into the nonzero coefficient c of the quadratic term. Write the one-form in the split basis as xᵢ dxⁱ + Vᵃᵇ Θ_ab, using the full symmetric contraction. At fixed coordinate field a change δΘ_iab alters xᵢ by −Vᵃᵇ δΘ_iab. The vertical components and both block pairings stay fixed at this point. Only the horizontal part c yⁱʲ xᵢ xⱼ / 2 varies. Its coefficient against δΘ_iab is

    J₀ⁱᵃᵇ = −c (yⁱʲ xⱼ) Vᵃᵇ.

Here upper indices on y denote the inverse. Take a base scalar ρ, a base vector X and a real fiber profile F with ∫ F² dν = 1. Set the field values at the background to

    xⱼ = yⱼₖ Xᵏ F,       Vᵃᵇ = −ρ F yᵃᵇ / c.

Then J₀ⁱᵃᵇ = ρ Xⁱ F² yᵃᵇ. Theorems `massJet`, `massSum` and `massTrace` check the derivative, symmetric sum and algebra of this example. This specifies a field at which the variation is evaluated. We hold its coordinate values fixed during the test. Varying a metric-dependent profile inside an action would add terms.

For a concrete full-dimensional profile choose an auxiliary unit timelike vector T. The positive metric h = 2 p(T,·) ⊗ p(T,·) − p defines a Euclidean norm on symmetric forms. Put s = 4‖y−p‖²_h. Take ψ = exp(−1/(1−s)) for s < 1 and zero otherwise. In a p-orthonormal frame with time axis T the perturbation has operator norm at most 1/2 on the support. No eigenvalue can cross zero, and this compact support stays inside the signature cone. Choose F = ψ / √(∫ ψ² dν). The integral is positive and finite by continuity and compact support. The construction is covariant when T is transformed along with p. It has additional data and therefore does not contradict the obstruction. The normalized profile belongs to the field, leaving the volume law unchanged.

For a compactly supported base test in a smooth local frame the full fixed-U metric response in [the metric note](Metric.md) has a useful domain property. Take smooth ρ, X, T and internal generator on a neighborhood of the test support. In frames adapted to T the bump occupies a common compact set and its normalization is constant because the volume law has the same expression. Over a compact base set a finite cover by such frames gives compact support in the total space. Each term in that response contains U or an insertion into U. Derivatives transferred off the metric test still have a coefficient containing U or one of its derivatives. Thus smooth local data suffice for absolute convergence and vanishing fiber boundary terms for this test. This argument does not show that the induced variation β of the reference connection is admissible as a separate connection test. The term pairing β directly with background curvature need not contain U.

## Projection and control

Using the previous projection, with i,j,k ranging over the four base indices, gives

    J^{kia} = −∫ p^{kd} (J₀^{iab} + J₀^{aib}) y_db dν
            = −ρ (Xⁱ p^{ka} + Xᵃ p^{ki})
    K^{ijk} = (J^{jki} + J^{kij} − J^{ijk})/2 = −ρ Xⁱ p^{jk}.

The inverse tensor cancels y before integration. Thus the result is independent of the normalized profile for this family. Theorems `integrated` and `reduce` evaluate the integral and cyclic contraction. Metric compatibility gives

    ∇ᵢ K^{ijk} = −p^{jk} ∇ᵢ(ρ Xⁱ).

The quadratic contribution alone is stationary under the restricted tests precisely when ∇ᵢ(ρ Xⁱ)=0, assuming the integration by parts and test domains in the metric note. Theorems `currentJet` and `normalFrame` check the product derivative and pointwise reduction. If all other terms give a projected current K_rest under those same assumptions, their required divergence is p^{jk} ∇ᵢ(ρ Xⁱ). In particular its traceless part must vanish in this family.

For a nonzero flat example take ρ=f(t−x) and X=(1,v,0,0). The divergence is (1−v) f′(t−x) by `wave`. A nonconstant profile with a nonzero slope somewhere requires v=1 by `control`. For example f(s)=1+s² gives a nonzero current at the origin and detects every other velocity at s=1. This is a prescribed transport profile. It does not derive a propagation speed from the full equations.

## Remaining assumptions

Lean does not construct the geometric volume, prove compact support of the given bump, build a spin bundle or identify the specified field with a solution of the connection equation. The projection uses the quadratic term at fixed shifted torsion. The compact support argument for the full fixed-U response is analytic, outside Lean. Computing the remaining curvature, kinetic and cubic contributions and resolving the domain of independent connection tests are still required before inferring any full equation.

Chris Klokkers / Sevensa with OpenAI Codex assistance. Internal model analysis.
