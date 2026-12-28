# Braking, return and shear memory

28 December 2026 · [P0-D6](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-8146946579) · [Lean](../formal/Cycle.lean) · [Pulse](Envelope.md) · [Asymptotic frame](Bondi.md)

**Four reflected and rescaled pulses return the exterior to zero spatial momentum. They leave a nonzero change in Bondi shear (the time-integrated news) in every interior sky direction under the specified news law.** A separate kinematic model permits closure in position. No body or payload trajectory has been constructed.

## Scaling and reversal

Take the [optimal member of the two-parameter family](Envelope.md), with a = 1/96 and c = 2. Denote the unit functions by m, G, k, b, B. The ratio r and positive rapidity change H are

    r = 19/35,    H = −log(r)/3 + 8/945 ≈ 0.212102.

The incoming invariant mass M is positive. Use local elapsed retarded time u, τ = u/M and orientation s = ±1. The rescaled exterior is

    m̃ = M m(τ),    G̃ = G(τ,sq),    b̃ = s b(τ,sq)/M,    0 ≤ u ≤ M.

G is even in q. The derivative b̃_q is b_q(τ,sq)/M and m̃_u = m_τ. The two odd angular derivatives in the curvature contribution carry the same sign. Thus the matter coefficient N is the original one at (τ,sq) and the wave power R is unchanged there. Also G̃_u = −G̃² b̃_q. These statements use the [exterior equation](Bonnor.md) and its coordinate convention. Theorem `rescale` checks the algebra for the supplied derivatives. Changing the duration without rescaling mass would not give this cancellation.

Keep one inertial sky. Integrate χ_u = s B(τ)/M from the incoming χ. Each pulse changes χ by −sH and mass by a factor r. See `dilation`, `positive` and `single`. The round ends and vanishing jets let us insert coasts with constant m, zero k and b, and constant χ. The joins are understood in the [same exterior chart](Switch.md).

## Endpoints and comparator

Start with unit mass at rest. The signs in order are +1, −1, −1, +1.

| After | Mass | Rapidity |
| --- | --- | --- |
| Outbound acceleration | r | −H |
| Outbound braking | r² | 0 |
| Inbound acceleration | r³ | H |
| Inbound braking | r⁴ | 0 |

At each round endpoint the light-cone components are M exp(±χ). By `milestones`, `telescoping` and `rest` the summed losses in the two components each equal 1−r⁴. Under the asymptotic balance assumptions this gives total radiated energy 1−r⁴ and zero net radiated axial momentum. Axial symmetry removes the transverse components. About 8.684% of the initial mass remains.

Apply the [round affine bound](../formal/FluxTrip.lean) separately at each step, with the appropriate sign and normalized by the incoming mass. The matched round histories have the same rapidity milestones, including the two stops. They can saturate each bound by the reflected monotone round law. For n steps the round ceiling is exp(−3nH). Theorems `ratio` and `gain` give

    r² / exp(−6H)  = exp(16/315)
    r⁴ / exp(−12H) = exp(32/315) ≈ 1.10693.

The second excess is about 10.69% relative to the round remainder, or about 0.84% of the initial mass. This compares a prescribed sequence of four rapidity changes. With only a final rest constraint a round exterior could stay at rest and consume nothing. The calculation does not optimize travel time, distance or source costs.

For a separate position proxy, assume a common inertial clock and velocity tanh χ. Let d be the sum of the signed displacements accumulated on the four active segments in that clock. A coast of duration max(d,0)/β at velocity −β after the first pulse and max(−d,0)/β at velocity β after the third closes this proxy exactly, where β = tanh H > 0. Equal extra coast durations preserve closure. See `closure` and `velocity`. This construction assumes free coast duration and an assigned trajectory. Retarded time has not been identified with that clock.

## A sign test for memory

Use the [Bondi transformation](Bondi.md), a fixed polar dyad and a fixed inertial direction −1 < y < 1. In that convention the real polarization is chosen with ð²V = (1−y²)V_yy/2. Use [Dain, Moreschi and Gleiser, (7)–(9)](https://arxiv.org/pdf/gr-qc/0203064) and the formulas immediately following (9). Compare [von der Gönna and Kramer, (49)–(54)](https://arxiv.org/pdf/gr-qc/9711001#page=6) for the squared normalization. The inputs are the news ð²V/V and du_B = V du at fixed y. The sign of the real component can flip with the dyad convention.

    atanh y = atanh q + χ − kq,    T = 1−q²,    D = 1−kT,    z = 1/V > 0
    A = V ð²V = −(2G G_qq − G_q² + 4)/(8G)
      = kT (3−6k+4k²T−k³T²)/(2D³)
    Δσ = ∫ (ð²V/V) du_B = ∫ A z du.

The right side of the angle equation has derivative D/T > 0 in q and diverges with opposite signs at the two ends. Its inverse stays interior and continuous for each such y, and V² = (1−y²)/G is positive. At the poles use the continuous angular limits in the regular weights. The signed amplitude A vanishes there. These coordinate identifications are hand steps.

In contrast to the axial momentum, A is even under q ↦ −q. A change of sign of the drift does not reverse this polarization. The sky weights may differ on the four pulses. Each remains positive and each pulse has k > 0 in its interior. With qᵢ and zᵢ evaluated at the same fixed y, the sum is

    Δσ_total = Σᵢ₌₀³ rⁱ ∫₀¹ A(k(τ),1−qᵢ(τ)²) zᵢ(τ) dτ > 0.

Coasts have zero news. Theorems `shearWeight`, `reflect`, `sign`, `memory`, `pole` and `persists` check the sign and integral under the stated continuity and interior hypotheses using [Balance](../formal/Balance.lean). The time scaling uses `dilation`. This is a fixed-frame shear difference under the assumed asymptotic law. No detector response, conformal completion, interior stress solution or Earth-return trajectory follows.

Chris Klokkers / Sevensa with OpenAI Codex assistance. External replication remains open.
