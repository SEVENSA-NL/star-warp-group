# From the Bonnor metric to a finite radiation interval

28 December 2026 · [P0-D](https://github.com/SEVENSA-NL/star-warp-group/issues/4) · [Contractions](../formal/Bonnor.lean) · [Time evolution](../formal/Launch.lean) · [Quadratic target](Quadrupole.md)

For a unit initial mass the exact profile 3(1+q)² admits a one-sided continuation at finite emission. The outgoing density is strictly positive in every direction for 0 < u ≤ 3/20. Its angular integral stays constant in these coordinates. The profile changes immediately and extrapolating the same law backwards violates nonnegativity.

## Local reduction

Use the metric, coordinates and geometrized units of [the angular calculation](Quadrupole.md) and [Podolský, equations (18), (20) and (21)](https://arxiv.org/pdf/0806.2966v1#page=3). This section checks a published equation. Set the cosmological constant to zero and take r > 0 and G > 0 in the open chart. Assume smooth functions m(u), G(u,q), b(u,q), independent of the azimuth. With A = G_qq/2 + 2m/r + r(bG)_q the metric has g_uu = A + b²Gr². Its determinant is −r⁴. The independent nonzero inverse entries are

    g^ur = −1     g^rr = −A     g^rq = bG
    g^qq = G/r²   g^φφ = 1/(Gr²).

For reproduction, use indices 0,1,2,3 in order u,r,q,φ. In Bonnor.lean, G,H,J,K,L stand for G and its first four q derivatives. The variable J here is a derivative, so write the radiation coefficient as N. The symbols b,c,d,e are b and its first three q derivatives. Set dm = m_u, t = b_u and v = b_uq. Compatibility gives G_u = −G²c. Commute derivatives to obtain

    H_u = −2GHc − G²d
    J_u = −2(H²+GJ)c − 4GHd − G²e.

Denote ordinary coordinate differentiation by ∂. Sum over the repeated i and l in the appropriate contractions. The three steps after matrix inversion are

    2Γⁱ_jk = gⁱˡ(∂ₖg_lj + ∂ⱼg_lk − ∂ₗg_jk)
    Z_j = Γⁱ_ji = (0, 2/r, 0, 0)_j
    R_jk = ∂ᵢΓⁱ_jk − ∂ₖZ_j + (2/r)Γ¹_jk − Γⁱ_jl Γˡ_ki.

The only nonzero Ricci entry in general is

    R_uu = 2N/r²
    N = −(HK + GL)/8 + 3m(cG + bH)/2 − dm.

Azimuthal reflection removes components with one azimuthal index. With g^uu = 0 the scalar curvature vanishes. Einstein's equation in these units gives T_uu = N/(4πr²) for the outgoing null source. In the round case G = 1−q², b_q = 0 this reduces to −3mbq − m_u for N, with bq here denoting the product b times q.

The sparse index expansion and differentiation used SymPy 1.14.0. The Lean file states both sides of each nontrivial algebraic check explicitly, omitting zero terms, identities with identical sides and duplicate lower-index permutations. Its 36 proofs check the displayed contractions after transcription. Tensor definitions, transcription, smoothness and the physical field equation remain inputs. The result is local to the exterior.

## Finite emission from the exact profile

Scale u and m by the initial mass in geometrized units. Set

    k = 2u/3,     W = 1−q²,     D = 1−kW
    G = W/D,      b = −2−2q/3, m = 1−4u = 1−6k.

This gives the deformation h = k/D in the notation of the angular calculation. The time derivative G_u = 2G²/3 equals −G² b_q. The first angular derivative is −2q/D², hence the standard pole slopes. In Launch.lean the local name h denotes this first derivative. The next derivatives needed for N are

    G_qqq  = 24kq/D³ − 48k²q³/D⁴
    G_qqqq = 24k/D³ − 288k²q²/D⁴ + 384k³q⁴/D⁵.

The theorems `temporal` and `angular` differentiate the functions. The theorem `start` gives N(0,q) = 3(1+q)². For 0 ≤ k ≤ 1/10 and |q| ≤ 1, the bounds m ≥ 2/5 and D ≥ 9/10 keep the solution away from zero mass and the denominator away from zero. The angular function is positive in the interior and zero at the poles.

To control N near the initial zero, `bend` bounds the curvature term below by −6k. The rest is

    4 + (1−6k)[3(1+q)² + kW² − 4]/D² ≥ 16k.

This follows from D² ≥ 1−2k and nonnegativity of the first two terms in brackets. Thus `positive` and `interval` yield N ≥ 10k = 20u/3 over the full interval. Integrating a derivative with respect to q gives

    ∫ N dq = [−G G_qqq/8 + 3mbG/2 + 4q] from −1 to 1 = 8.

The proofs `primitiveJet` and `total` include the endpoint evaluation. Accordingly the integral of n² over dq dφ equals 4, consistent with −m_u in this chart. This coordinate balance does not establish a Bondi momentum flux or an efficiency.

## What fails at the initial surface

At q = −1 the coefficient becomes 30k − 12k². It is positive just after u = 0 and negative for all k < 0 (`backward`). This rules out simply extending this family into the past with a nonnegative source. It also rules out persistence of any profile proportional to (1+q)² on the stated positive interval. A regular start from an unpowered state, matching to an interior, the inertial momentum map and shutdown remain open. No mass or speed bound is revised here.

Chris Klokkers / Sevensa with OpenAI Codex assistance. Internal model analysis only.
