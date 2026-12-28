# A finite pulse between two unpowered exteriors

28 December 2026 · [P0-D3](https://github.com/SEVENSA-NL/star-warp-group/issues/4) · [Lean](../formal/Switch.lean) · [Previous continuation](Bonnor.md)

**Result.** In the axisymmetric Bonnor model we can start and stop a directed pulse without negative radiation. Its angular metric departs from roundness during emission and returns to a round metric. The earlier quadratic opening does not survive in this family. The construction uses a pulse that is strictly positive even at the dimmer pole while it is active.

## Exterior and time law

Use [Podolský, equations (18), (20) and (21)](https://arxiv.org/pdf/0806.2966#page=3), zero cosmological constant, geometrized units and the [local reduction](Bonnor.md). Measure time and mass in units of initial mass. In the exterior r > 0 write W = 1−q², −1 ≤ q ≤ 1 and take

    D = 1−k W,    G = W/D,    b = B−v q,
    N = −(G G_qqq)_q/8 + 3m(bG)_q/2 − m_u.

Here N/(4πr²) is the null radiation density. On 0 ≤ u ≤ 1 choose

    p = 4u(1−u),    L = p³,    k = p⁴/4096,    v = L(1−2u)/256,
    m = 1 − (16/35)u⁴(35−84u+70u²−20u³),    B = −L/(4m).

Before u = 0 hold m at 1. After u = 1 hold m at 19/35. Set k, v, L and B to zero on both inactive intervals. Both exteriors are then Schwarzschild in their respective outgoing charts. This says nothing by itself about the relative motion of the two asymptotic frames.

The identities m_u = −L and k_u = v give G_u = v G² = −G² b_q. Thus the metric obeys the compatibility equation throughout the active interval. The parameter k is strictly positive throughout its interior. Since D ≥ 99/100 and m ≥ 19/35 the denominators are bounded away from zero. The [angular derivatives and pole slopes](../formal/Launch.lean) apply at each time. The coordinate singularity of the metric at the poles is distinct from the limiting value of the radiation there.

## Why the switch has no jump

The shape k vanishes to fourth order at each end. The loss L and rate v vanish to third order. Their values and first two derivatives therefore join the zero branches. The mass has vanishing first three derivatives at the joins. The theorem `glue` proves differentiability of a constant extension when the endpoint derivatives vanish. Theorems `higher` and `joins` apply it repeatedly to the explicit polynomial functions, including at the two joins.

As a result, b and the exterior metric components in the open chart are at least twice continuously differentiable in u. This last regularity statement uses the elementary closure of the piecewise polynomials under sums, products and quotients with nonzero denominator. It is an interpretation of the checked jets. No differentiability of a material surface or matching to an interior is assumed.

## Radiation bound

Since 0 ≤ p ≤ 1, the curvature term is at least −6k ≥ −6L/4096 by [the previous bound](../formal/Launch.lean). Write H = G_q. The uniform estimates

    0 ≤ G ≤ 2,    |H| ≤ 21/10,
    |mv| ≤ L/256,    |mb| ≤ L/4 + L/256

imply 3m(−vG+bH)/2 ≥ −27L/32. Adding the loss term gives the simpler strict margin

    N ≥ L/8   for all angles on 0 ≤ u ≤ 1.

The theorem `duration` also gives N(u,1) − N(u,−1) = 3L/2. Both poles emit, so N cannot be proportional to (1+q)² during the pulse. Theorems `outside` and `globalBounds` include both inactive intervals. The profile is anisotropic without a change of sign anywhere.

## Coordinate integral and drift

The primitive −G G_qqq/8 + 3mbG/2 + Lq has angular derivative N and values ±L at the poles q = ±1. The theorem `measure` proves

    ∫ N dq from −1 to 1 = 2L.

In these coordinates the integral of the null radiation per unit time over dq dφ, including the factor 1/(4π), therefore equals the loss L = −m_u. A distinct transformation and momentum balance are needed to identify the Bondi mass loss in an inertial frame.

Since B = m_u/(4m), the theorem `integral` gives

    ∫ B du from 0 to 1 = log(19/35)/4.

This is the signed integral of the angular shift's constant term in the chosen coordinates. The [asymptotic frame calculation](Bondi.md) relates this integral to the rapidity of the Bondi momentum. The pole contrast alone does not establish a momentum balance. The result gives no material source model, stability theorem, interior junction, persistent quadratic profile or propulsion advantage.

Chris Klokkers / Sevensa with OpenAI Codex assistance. Internal model analysis.
