# The first obstruction admits one angular curvature

31 December 2026 · P0-4 · SWG-F-0049 · [Registration](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-8250124643) · [D7](SwitchFlatness.md) · [D5](Junction.md)

**A cubic displacement can remove the first obstruction for a twice continuously differentiable start. A third continuously differentiable join to a static past cannot do so in this class.** Passing this test gives no interior solution.

Use the same exterior, rotations, retarded coordinate u and initial mass units as D7, with q the cosine of polar angle. Take a static round past of radius r > 2. On the active side set R = r + δ, with δ = u³ f(q) + O(u⁴). Assume a smooth one-sided expansion up to both poles with remainders differentiable to the orders used below. In particular a time derivative reduces the stated order by at most one. Set s = 1−q², G = s/(1−ks), S = R²G, b = B−vq, v = k′. For the D7 pulse, k = O(u⁴), v = 1024h u³ + O(u⁴), B = O(u³), m = 1 + O(u⁴).

## Pullback at varying radius

In the two-dimensional form remaining after subtracting the differential square of √S, the term −2 du dR now contributes **−R_q** to the off-diagonal entry. All subscripts on S include the varying R. In the open angular chart,

    E = G_qq/2 + 2m/R + R(bG)_q + b²S − 2R_u − S_u²/(4S)
    F = bR² − R_q − S_u S_q/(4S)
    W = R²/G − S_q²/(4S).

Here (bG)_q is an exterior partial derivative, with the factor R outside. Despite the coordinate denominators the entries have regular limits. For example, with D=1−ks the term (1−G_q²/4)/G equals [1−k(1+D+D²+D³)]/D³. Terms with G_u/G = vs/D are regular as well. A smooth polynomial in q is smooth at the axes. In ordinary polar angle θ the angular derivative of R contains a factor sin θ. The original tube has induced metric −(1−2/r)du²+r²dΩ² at u=0. In regular charts continuity and compactness of the sphere preserve timelikeness for sufficiently small u. This argument gives no bound later in the pulse.

Keeping enough powers before differentiating gives

    E = −1+2/r − 2δ/r² − 2δ_u + r(−v−2Bq+3vq²) + O(u⁴)
    F = −δ_q + rqδ_u + r²[B−vq+qsv/2] + O(u⁵)
    W = r² + 2r(δ+qδ_q) − r²(1+3q²)k + O(u⁶).

In C = 4F_uq−2E_qq−2W_uu the two terms in δ_uqq cancel. So do those in δ_uu+qδ_uuq and (1+3q²)v′. Hence r²C = 4δ_qq−12r³v + O(u⁴). For the polynomial P of D5, X=(E_u,2F_u−E_q) is O(u), Y=(E_q,W_u) is O(u²) and Z=(2F_q−W_u,W_q) is O(u³). The first entry of Z loses its quadratic term. Thus both cofactor pairings are O(u⁴) and EW−F² tends to (−1+2/r)r². It follows that

    lim P/u³ = (1−2/r)(12288hr³−4 f″(q)),     u → 0+.

## Decision

A flat matching needs this limit to vanish at every latitude. Therefore f″ = 3072hr³ and f(q) = 1536hr³q² + A q + B₀. At r=4 and h=1/96 the round control gives 4096. The choice f=1024q² gives zero at this order, including the regular pole limits. The inactive static control gives zero. For positive h a C³ join to the constant past would instead require f=0, since the right third derivative is 6f. At C² the quadratic profile is allowed. The next test is the fourth-order equation including the free constants and a regular quartic displacement. No claim follows about extrinsic stress, stability, a curved interior, or travel.

[Lean](../formal/Junction.lean) checks the linear cancellation, leading coefficient, necessary and sufficient scalar condition for that coefficient alone, polynomial derivatives, smooth-start incompatibility given f″=0, and controls. The metric derivation, order estimates, regularity, integration of the angular equation and timelike extension are external. See the [symbolic controls](../tests/test_angular_jet.py).

English rendering of the request from Chris Klokkers / Sevensa with derivation and checks by OpenAI Codex based on [9e9379c2](https://github.com/SEVENSA-NL/star-warp-group/tree/9e9379c214cb70c672d89eaa2bab5aef9f9a1225). Internal analytic test only.
