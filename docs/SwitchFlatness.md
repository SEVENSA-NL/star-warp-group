# A flat interior fails immediately after switch-on

31 December 2026 · [P0-D7 registration](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-8247363322) · [D5 conventions](Junction.md) · [Lean](../formal/Junction.lean) · [Derivative checks](../tests/test_switch_flatness.py)

The obstruction for the single moving radius in D5 extends to **every smooth positive angle-independent radius timelike at switch-on** for the specified nonround pulses. The failure occurs on an open interval just to the right of the switch. Interior time slices may tilt with latitude. The result requires ordinary rotational symmetry of the matching. It puts no bound on a material stress in a different interior.

## Matching condition

Use [Podolský, v1, Eq. (18)](https://arxiv.org/pdf/0806.2966#page=3) with zero cosmological constant. Follow [Envelope](Envelope.md) in initial mass units with light speed and Newton's constant one. Retarded time u is an exterior coordinate. It is not shell proper time. Write

    p = 4u(1−u),    m(0) = 1,    m' = −p³,   k = h p⁴,    v = k',    K = v'
    B = −p³/(3m) − v − c k,      b = B − vq,     0 < h ≤ 1/96,    0 ≤ c ≤ 2
    G = (1−q²)/(1−k(1−q²)),     S = R²G,      d = R',   e = R''.

Here primes differentiate with respect to u on the active side. The radial function R(u) can have arbitrary finite derivatives. The azimuthal norm fixes the flat cylindrical radius to √S. Vanishing mixed azimuthal entries force a constant azimuthal shift, up to orientation. Subtract the square of the radius differential from the meridional metric. Its three remaining coefficients are

    E = G_qq/2 + 2m/R + R(bG)_q + b²S − 2d − S_u²/(4S)
    F = bR² − S_u S_q/(4S)
    W = R²/G − S_q²/(4S).

A smooth local flat filling would give this two-dimensional form as −dT²+dZ² for some T(u,q), Z(u,q). Assume enough derivatives to commute third partials on the active interval. The polynomial P of [D5](Junction.md#allow-interior-time-to-vary-with-angle) must then vanish by the Gram identity `flatJet`, even at a singular meridional projection. No determinant is divided out.

## Equatorial factorization

All subsequent entries are evaluated at q = 0 after differentiating. Put z = 1−k, so z stays positive. Then

    E = −1/z² + 2m/R − 2d − Rv/z + B²R²/z − d²/z − Rdv/z² − R²v²/(4z³)
    F = R²B,    W = R²z,    W_q = 0,    W_u = 2Rdz − R²v
    E_q = BQ,   Q = −2R/z² − 2R²v/z
    F_q = Rd/z² + v(−R² + R²/(2z³)).

With C = 4F_uq − 2E_qq − 2W_uu, direct differentiation gives

    C = 4B²R²/z² + 2KR²(1/z³−1) − 4d²z + 4Re(1/z²−z)
        + R²v²(3/z⁴−4/z) + v(4Rd/z³−12R/z²) − 24k/z³.

The terms involving K alone cancel at z = 1. More strongly, the following two exact identities isolate all potentially leading terms.

    2F_q − W_u = kJ
    J = (1+z+z²)(2Rd/z² + R²v/z³)
    WC + W_u² = kA + 4B²R⁴/z − 12vR³/z
    A = (1+z+z²)(2KR⁴/z² + 4R³e/z + 3R⁴v²/z³ + 4R³dv/z²) − 24R²/z².

Expanding the D5 polynomial now yields

    P = k a + B² f + v s
    a = EA − (W E_u − R²B(2F_u−BQ)) J
    f = 4ER⁴/z − R⁴C + WQ² − 2R²Q W_u
    s = −12ER³/z.

The functions a, f and s extend continuously from the right because R(0) > 0, m(0) = z(0) = 1 and the input functions on the active side are smooth. For the two-sided continuity statements in Lean, extend each coefficient to negative u by its right limit. This auxiliary extension need not describe the inactive exterior. E_u and F_u occur only inside the coefficient of k. Thus no special choice of acceleration or initial drift is required.

## Why changing radius cannot cancel the leading term

Write r = R(0) and D = R'(0). The switch gives k = O(u⁴), B = O(u³) and v/u³ → 1024h. Indeed B/u³ extends by −64/3 − 1024h. Consequently

    lim (u → 0+) P/u³ = 12288 h r³ (1 − 2/r + 2D + D²).

The original timelike condition at switch-on is 1 − 2/r + 2D > 0. The coefficient is therefore strictly positive. Although P is zero at the switch itself, it cannot vanish throughout any right neighborhood. A matching surface cannot be recovered by choosing a new angle-independent R or adjusting the time tilt or shell pressure.

For the earlier witness R = 4/m and h = 1/96 this limit is 4096. In the static round control k = v = B = 0 throughout, the polynomial vanishes. At h = 0 the cubic coefficient alone vanishes even with loss, which does not establish a match. A null start is outside this proof. A useful next test is to allow R(u,q) and determine whether its angular derivatives can cancel the leading coefficient while preserving regular poles and timelikeness.

## Reproduction and limits

Run `python3 -m unittest discover -s tests -p test_switch_flatness.py -v` with the pinned SymPy. The first test differentiates the pullback with independent radial jets. The second checks the one-sided limits and controls. The [saved output](../results/switch-20261231/derivatives.txt) records this calculation. No campaign or numerical fit was used.

In Lean, `equatorMixed`, `equatorCancel` and `equatorSplit` prove the factorization from the stated entries. `openingFactor` and `openingLimit` use continuous extensions of a, f, B/u³ and s at zero. `initialSign` and `switchObstruction` give eventual strict positivity. `inactiveJet` and `movingControl` are algebraic checks. The geometric pullback, differential identities, identification with the input functions and their smooth extensions remain outside Lean. The scalar-tensor junction laws of [Eiroa et al.](https://arxiv.org/abs/2612.49066v1) concern a different action and are not used. No curved filling, material evolution, vehicle or transport effect follows.

Chris Klokkers / Sevensa with OpenAI Codex assistance. Internal model analysis. External replication remains open.
