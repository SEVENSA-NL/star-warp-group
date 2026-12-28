# Finite boundaries and a flat interior test

28 December 2026 · [P0-D5](https://github.com/SEVENSA-NL/star-warp-group/issues/4) · [Lean](../formal/Junction.lean) · [Exterior](Bonnor.md) · [Mass comparison](Gain.md)

**A regular flat cavity with a material shell works on both stationary branches. During the pulse a smooth timelike axisymmetric radial graph must expand at q = 1 at midpulse and show net expansion there by shutdown.** An explicit moving boundary stays timelike everywhere. For that boundary and the parameters below, even an angle-dependent interior clock cannot match the induced metric to a flat cavity while preserving rotations. The active material source remains open.

## A material shell at rest

Use geometrized units and zero cosmological constant. In the rest frame of either round end take a regular Minkowski ball of radius R, a thin shell and a Schwarzschild exterior of mass m with 0 < 2m < R. Write s = √(1−2m/R). With exterior retarded time u and interior inertial time T, match dτ = s du = dT on the shell. Both induced metrics are −dτ² + R² dΩ².

Use the same outward normal direction on both sides, K given by half the normal Lie derivative of the induced metric and [K] = K₊ − K₋. For a static metric with lapse squared F and radial coefficient 1/F, the mixed principal curvatures are F′/(2√F), √F/R, √F/R. Substitute F₊ = 1−2m/r and F₋ = 1. Then R[K] has entries (a,w,w) with a = m/(Rs), w = s−1 and trace j = a+2w. The Israel equation 8πS = [tr K]I − [K] gives

    8πR σ = a−j = 2(1−s)
    8πR P = j−w = (1−s)²/(2s)
    μ = 4πR²σ = R(1−s),     m = μ−μ²/(2R).

Here σ is the local energy density, P is the tangential pressure and μ is proper shell mass. Compare [Martínez, equations (2.4)–(2.6)](https://arxiv.org/pdf/gr-qc/9601037#page=7). Both stresses are nonnegative. The dominant energy condition σ ≥ |P| holds precisely when s ≥ 1/5, equivalently 25m ≤ 12R. The theorems `jump`, `dominant` and `endpointShell` verify this algebra and the choice R = 4/m for 0 < m ≤ 1.

## The active boundary

Use the [control mass history](Switch.md) with initial mass one, 0 ≤ u ≤ 1, polar coordinate −1 ≤ q ≤ 1 and azimuth φ. For the [Bonnor metric](https://arxiv.org/pdf/0806.2966#page=3) put

    p = 4u(1−u),    L = p³,    m_u = −L,   m(0) = 1,   m(1) = 19/35
    k = h p⁴,       v = k_u = 16h L(1−2u),  0 < h ≤ 1/96,   0 ≤ c ≤ 2
    B = −L/(3m) − v − c k,    b = B − vq
    D = 1−k(1−q²),   G = (1−q²)/D,   H = G_q = −2q/D²
    J = G_qq = −2/D² + 8kq²/D³,    A = J/2 + 2m/R + R(−vG+bH).

A is a metric coefficient. The radiation coefficient N in the exterior field equation tests a different condition.

For a positive axisymmetric graph r = R(u,q), let d = R_u and x = R_q. The induced metric γ has

    γ_uu = A + b² G R² − 2d,    γ_uq = bR² − x
    γ_qq = R²/G,                γ_φφ = R²G.

In the open chart the determinant of its u,q block equals −(R²/G) C with

    C = 2d − A − 2bGx + Gx²/R².

Thus the tube is timelike exactly when C > 0. Assume smooth axes with finite x. At q = 1 the criterion becomes

    2d + 1 − 4k − 2m/R + 2R(B−v) > 0.

At u = 1/2 we have L = 1 and v = 0. Since 2m/R + 2R/(3m) ≥ 1, this forces d > 0 at the pole for every R. For the entire unit pulse the inequality m/R² − 1/(2R) ≥ −1/(16m) ≥ −35/304 gives

    d/R ≥ −B + v − 35/304
    log R(1,1) − log R(0,1) ≥ −a_f − 35/304,     a_f = ∫₀¹ B du.

The k endpoint terms cancel. With a_f ≤ log(19/35)/3 this rules out returning to the same pole radius at shutdown. At h = 1/96 and c = 2, a_f = log(19/35)/3 − 8/945, giving a lower bound on the radius ratio of about 1.102. This is a bound on the exterior radial coordinate. It does not measure local strain or constrain a later return in the stationary era. These claims use `induced`, `axis`, `midpoint`, `poleGrowth`, `accumulated` and `cannotReset`.

A moving witness is R(u) = 4/m(u) with d = 4L/m². It joins the two static radii 4 and 140/19. Indeed k ≤ L/96, |v| ≤ L/6 and 19/35 ≤ m ≤ 1 give

    95/96 ≤ D ≤ 1,    0 ≤ G ≤ 2,   |H| ≤ 21/10,    J/2 ≤ −3/4
    |mb| ≤ 3L/4,      m(−vG+bH) ≤ 2L.

As 2m/R ≤ 1/2, this gives C ≥ 1/4 everywhere by `geometry`, `motion`, `tube` and `tubeVelocity`. Causality alone leaves the interior metric and stress undetermined.

## Matching during motion

First allow any angle-independent R(u). Seek a smooth rotation-preserving immersion in flat cylindrical coordinates with metric −dT² + dρ² + dZ² + ρ² dφ². The angular coefficient fixes ρ = R√G. A shift in the interior azimuth by a function of u,q must be constant because γ_uφ and γ_qφ vanish. Suppose first that T depends only on u.

At u = 1/2, q = 0 write f = √G, z = Z_q, w = Z_qq, l = Z_u and y = Z_uq. Then ρ_q = 0, ρ_qq = −R/((1−k)² f) and ρ_u = d f. Matching γ_qq, its q and u derivatives and the q derivative of γ_uq requires

    z² = R²(1−k),     2zw = 0,     2zy = 2Rd(1−k)
    (d f)(−R/((1−k)² f)) + yz + lw = 0.

Thus dR[(1−k)−1/(1−k)²] = 0. This contradicts R > 0, d > 0 from the pole and 0 < k < 1 (`flatMismatch`). No choice of shell pressure repairs a mismatch in the induced metric.

### Allow interior time to vary with angle

Now specialize to R = 4/m, h = 1/96, c = 2. Allow arbitrary T(u,q) and Z(u,q). For S = R²G remove the known cylindrical radius contribution from the meridional metric

    j_ab = γ_ab − S_a S_b/(4S),    a,b ∈ {u,q}
    E = j_uu,    F = j_uq,    W = j_qq.

For U = (T,Z) with inner product of signature (−,+), matching would imply j_ab = ⟨U_a,U_b⟩. Define

    Q((a,b),(c,d)) = Wac − F(ad+bc) + Ebd
    X = (E_u, 2F_u−E_q),    Y = (E_q,W_u),    Z₁ = (2F_q−W_u,W_q)
    C₁ = 4F_uq − 2E_qq − 2W_uu
    P₁ = C₁(EW−F²) + Q(Y,Y) − Q(X,Z₁).

Each vector lists twice the inner products of U_u and U_q with U_uu, U_uq or U_qq respectively. Commuting partials cancels the third derivatives in C₁, leaving 4(⟨U_uu,U_qq⟩−⟨U_uq,U_uq⟩). Substitution gives P₁ = 0 identically by `flatJet`, without dividing by the determinant.

For reproduction evaluate at u = 1/2, q = 0. Put m = 27/35, k = 1/96, z = 1−k, K = k_uu = −32k, d = 4/m², e = R_uu = 8/m³, B = −1/(3m)−2k and V = B_u = −1/(3m²)−K. Differentiating the preceding metric gives

    E = −1/z² + 2m/R + R²B²/z − 2d − d²/z
    E_u = −2/R − 2md/R² − RK/z + 2RdB²/z + 2R²BV/z − 2e − 2de/z − dRK/z²
    E_q = −2RB/z²,     E_qq = 12k/z³ + 2(d²−R²B²)/z²
    F = R²B,    F_u = 2RdB + R²V,     F_q = Rd/z²
    F_uq = −R²K + (d²+Re)/z² + R²K/(2z³)
    W = R²z,    W_u = 2Rdz,   W_q = 0,   W_uu = 2(d²+Re)z − R²K.

Here P₁ = −22938807817074232082939 / 16562924830683180450 ≠ 0. The theorem `tiltedFails` checks nonvanishing. This is a local obstruction even with tilted interior time cuts. The calculation does not exclude other moving radii with tilted cuts, angle-dependent radii or curved interiors.

## What the mass margin can pay for

At a common stationary radius R, two shell masses associated with exterior masses m and n obey

    μ(m) − μ(n) = 2(m−n)/(√(1−2m/R)+√(1−2n/R)).

This accounts for binding energy at each end (`sameRadius`). At equal final rapidity, take m = 19/35 and the round ceiling n = m exp(−g) with g = 8/315 for the stated parameters. An additional asymptotic cost relative to that comparator must be strictly below m(1−exp(−g)) ≈ 0.01361325 in initial mass units to preserve a positive margin (`budget`). This is a sensitivity test at fixed target rapidity. A physical cost must be derived in a matched solution and counted only once.

The exterior pulse, endpoint momentum interpretation, geometric pullbacks, Israel equation and differentiation of the matching conditions are inputs to the Lean statements. The midpoint derivatives were also evaluated independently with SymPy. Lean checks the stated algebra, inequalities and pole integral. A viable source still needs a compatible interior throughout the pulse, the stress jump on that moving boundary, conservation including the outgoing flux and a test of material stability. There is no payload estimate.

Chris Klokkers / Sevensa with OpenAI Codex assistance. Internal model calculation. External replication remains open.
