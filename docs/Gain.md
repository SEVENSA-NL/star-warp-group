# A switched exterior above the round affine mass ceiling

28 December 2026 · [P0-D2 and P0-D3](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-8146446234) · [Lean](../formal/Gain.lean) · [Control pulse](Switch.md) · [Asymptotic momentum](Bondi.md)

**For a specified outward leg the final invariant mass exceeds the round affine ceiling by a factor exp(1/3360).** This is about 0.02977 percent relative to the ceiling at equal final rapidity. The comparison uses a unit initial mass, geometrized units, the asymptotic translation momentum and the nonnegative null matter condition in the exterior. It includes a time-dependent angular deformation that returns to zero. There is no material interior in this calculation.

## Change only the drift

Use the zero cosmological constant [Bonnor exterior](Bonnor.md) and [Podolský, equations (18)–(21)](https://arxiv.org/pdf/0806.2966#page=3). Reuse the control pulse with 0 ≤ u ≤ 1 and −1 ≤ q ≤ 1. In terms of retarded time u set

    p = 4u(1−u),    L = p³,    m_u = −L,    m(0) = 1
    k = p⁴/4096,    v = k_u = L(1−2u)/256
    T = 1−q²,       D = 1−kT,  G = T/D.

Replace the drift −L/(4m) by

    B = −L/(3m) − v − k,       b = B − vq.

The first term saturates the instantaneous round affine bound. The second keeps the v term out of the shift at q = −1, where the round saturated law would vanish. The third spends part of the positive angular curvature contribution at that pole on additional drift. Since b_q = −v, the same compatibility G_u = −G² b_q holds. The shift and its first two time derivatives vanish at both ends by the [control jets](../formal/Switch.lean) and the positive lower bound on m. Continue with constant m and zero k, L and b outside. This preserves the twice continuously differentiable join of the exterior coefficients on the open chart. Round endpoint data and zero news there do not imply zero gravitational memory in the original frame.

## All directions, including the dim pole

Write N = 4πn² as in the earlier calculation. At q = −1 it equals 3k(2−m−4k). To check the entire sphere put x = 1+q and r₁ = mv, with r₁ unrelated to the radial coordinate. The cleared field equation in `expansion` is

    D⁶ N = C₀ + D⁴ H₀
    C₀ = 6kq²D − 12k²q⁴ − 3kTD² + 36k²Tq²D − 48k³Tq⁴
    H₀ = L(D²+q) + 3mkq + 3r₁xq − 3r₁TD/2.

Here 0 ≤ k ≤ L/4096, k ≤ 1/100, 99/100 ≤ D ≤ 1, |r₁| ≤ L/256, 19/35 ≤ m ≤ 1 and 0 ≤ T ≤ 2x. The curvature estimate uses q²D ≥ 1−T−k, while the motion estimate uses D²+q ≥ 24x/25. Theorems `curveFloor` and `motionFloor` give

    C₀ ≥ 5k − 10kT,     H₀ ≥ 9Lx/10 − 3k.

Since D⁴ ≥ 9/10, the remaining angular error is absorbed by the x term. Theorems `floor`, `positive`, `inactive` and `allTimes` yield

    N ≥ 2k + L(1+q)/2    on the active interval,
    N = 0                outside and at the joins.

In particular the density is strictly positive in every direction for 0 < u < 1. The outgoing null density stays nonnegative throughout the exterior. It need not keep a quadratic profile. The earlier quadratic family motivated this analysis but is a different history.

## Compare equal final rapidities

Use the [Bondi calculation](Bondi.md) with a_u = B, a(0) = 0. The angular map, regular null infinity and interpretation of the resulting four-momentum are assumptions of the comparison. The same translation axes apply throughout. At the two round ends A(0)=1, so the final invariant mass M is m(1)=19/35. The time integral of v vanishes and the integral of k is 1/10080. Hence

    a_f = log(19/35)/3 − 1/10080 < 0
    P₊ = M exp(a_f),     P₋ = M exp(−a_f).

On the stationary branches the angular conformal factors are V_initial = 1 and V_final = cosh(a_f) − y sinh(a_f). Both are linear in y. The news and the cut-dependent corrections in [von der Gönna and Kramer, (49)–(50)](https://arxiv.org/pdf/gr-qc/9711001#page=6) vanish there even if an angular time offset remains. With the same translation axes P_z = M sinh(a_f) < 0.

For an initially resting round affine solution with nonnegative radiation the bound in [Trip.leg](../formal/FluxTrip.lean) at sign −1 gives log M_round ≤ 3a_f. There is also a round witness at the ceiling. Hold a(u) fixed, put k_round = 0, b_round = B and m_round = exp(3a(u)). The bound |v| ≤ L/256 implies B ≤ −(1/3−1/256)L−k ≤ 0. Then N_round = −3m_round B(1+q) ≥ 0, with a zero at one pole, consistent with [Flux.saturated](../formal/FluxTrip.lean). This is a hand identification with the affine law and its acceleration convention. The two histories share the endpoint rapidity and may use different inertial time cuts.

By `boostIntegral`, `boostComparison` and `finalFrame`,

    M / exp(3a_f) = exp(1/3360) > 1.

The comparison uses total endpoint momentum and therefore includes both matter and gravitational contributions under the stated asymptotic flux law. The gravitational term is positive in the open interval away from the poles. Dropping it would give a different balance. The difference is a relative excess in final mass, not a percentage of the initial mass or a speed increase.

## What this establishes

The comparison shows why an affine bound cannot simply be carried over to this larger exterior family. The hypotheses change during the pulse. This is a one-leg comparison at equal final rapidity. The two drift choices need different round comparators because their final rapidities differ. No universal efficiency optimum, regular interior, positive material stress tensor, attainable acceleration, stable body, round trip or engineering gain has been proved. A decisive next step is to match to a finite timelike world tube with controlled stresses, compare the complete mass budget and check whether its costs erase the small margin.

Chris Klokkers / Sevensa with OpenAI Codex assistance. Internal model calculation. External replication remains open.
