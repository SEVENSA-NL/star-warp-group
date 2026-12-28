# Recoil on Robinson–Trautman cuts

28 December 2026 · [P0-D2](https://github.com/SEVENSA-NL/star-warp-group/issues/4) · [Bondi components](../formal/Bondi.lean) · [Flux identity](../formal/Balance.lean) · [Earlier exterior](Bonnor.md) · [Finite pulse](Switch.md)

**A finite cut can beat the round affine mass benchmark. The first complete switched pulse falls short.** The first comparison ends while the geometry is deformed and radiating. The second runs between round, unpowered cuts. They answer different questions. A [second drift choice](Gain.md) passes the comparison even with round, unpowered endpoints. Both use the asymptotic four-momentum of the exterior and give no payload mass or passenger speed.

## Choose a frame and a cut

Use geometrized units, initial mass one, zero cosmological constant, positive m, smooth angular data, an axisymmetric exterior smooth on each branch and at least twice continuously differentiable across joins, and regular null infinity. Use the field equation and coordinates of [Podolský, (15)–(21)](https://arxiv.org/pdf/0806.2966#page=3). For a real function k of retarded time u, put

    T = 1−q²,    D = 1−kT,    G = T/D,    b = B−k_u q.
    a_u = B,     a(0) = 0,    y = tanh(atanh q + a − kq).

Take 0 ≤ k ≤ 1/10. The direction cosine y runs from −1 to 1. In the interior y_q = (1−y²)/G and y_u = b(1−y²). Consequently dy = V²(dq + bG du), with V² = (1−y²)/G > 0. Completing the square in the old metric changes its angular part to

    r²/V² [dy²/(1−y²) + (1−y²)dφ²].

The remaining du² coefficient is G_qq/2 + 2m/r + r(bG)_q. The Gaussian curvature of the angular section at unit radius is −G_qq/2. At fixed y we have 2∂ᵤ log V = (bG)_q because ∂ᵤq = −bG there and G_u = −G²b_q at fixed q. This is the Robinson–Trautman form. A single initial frame is used throughout. The u cuts need not have constant inertial Bondi time across directions.

Use the Bondi momentum and flux of [Dain, Moreschi and Gleiser, (7)–(9)](https://arxiv.org/pdf/gr-qc/0203064#page=4), with positive outgoing matter coefficient N = 4πn² = −Φ₂₂⁰ in their Robinson–Trautman normalization. Their constant-mass gauge can be reached locally for m>0 by dũ/du = λ = (m/m₀)^(1/3), r̃ = r/λ, Ṽ = V/λ. Then m̃ = m/λ³ and Ñ = N/λ⁴. The ratio m/V³ is invariant, and the flux per unit ũ gains 1/λ as required. We assume the asymptotic regularity and conventions of these formulas.

For the distinction between cuts see [von der Gönna and Kramer, (49)–(54)](https://arxiv.org/pdf/gr-qc/9711001#page=6). At a chosen cut the angular origin of Bondi time may be shifted so the cut has constant time there. This removes the angular derivatives of the cut function in (49) at that cut. The translation axes stay fixed. In general m/V³ need not equal the pointwise mass aspect on all constant Bondi time cuts in a single chart. Equation (54) gives an independent check of the news normalization below.

## Four-momentum in the initial inertial frame

Azimuthal symmetry removes transverse momentum. For s = ±1 write P_s = E + s P_z. The sky measure dy = V² dq gives

    P_s = (m/2) ∫ (1+sy)/V³ dy = (m/2) ∫ W_s dq
    W_s = (1+sy)/V = (1+s q) exp[s(a−kq)] / √D.

All angular integrals run from −1 to 1. The last expression stays regular at the poles. The product W₊W₋ equals G. Both weights are nonnegative on the closed interval. They never vanish together, so z below stays positive even at the poles. With z = 1/V, the sum is 2z and the difference is 2yz. The theorems `weights`, `coordinates` and `signs` check this factorization. Theorems `spatial` and `temporal` differentiate the explicit weights. By reflection in q,

    A(k) = (1/2) ∫ (1+q) exp(−kq)/√D dq
    P_s = m A(k) exp(sa),     M = √(E²−P_z²) = m A(k).

Thus a is the signed rapidity of the asymptotic momentum and M its invariant mass. For round data A(0)=1. Theorems `components` and `norm` check both light-cone components and their product. To bound A, use exp x ≥ 1+x and log D ≤ D−1. The lower comparison integrand (1+q)[1−kq+kT/2] integrates to 2. Since D ≥ 9/10, the exponent −kq−log(D)/2 is at most 1/5. Its exponential is at most 5/4. The resulting bound is 1 ≤ A(k) ≤ 5/4 (`scaleBounds`).

## Include gravitational radiation

Use the axisymmetric spin-raising normalization ð²V = (1−y²)V_yy/2, up to dyad phase. Since V_y = −z_q and V_yy = −z² z_qq, we have ð²V = −G z_qq/2. Write H,J,K,L for the first four q derivatives of G and c = b_q. Then

    C = 2GJ−H²+4,    C_q = 2GK
    G(W_s)_q = W_s(H/2+s),    4G²(W_s)_qq = C W_s
    (W_s)_u = W_s(sb−Gc/2)                 at fixed q.

Adding the two second-derivative relations gives 4G² z_qq = C z. Put R = |V ð²V|² = (C/(8G))². This R includes the weight V⁴ multiplying the squared Bondi news. In particular R must accompany the matter term inside the q integral. The pole-safe amplitude is

    −C/(8G) = k T (3−6k+4k²T−k³T²)/(2D³).

It extends by zero at the poles and is positive in the interior for k>0. Theorems `angularSignal` and `signalInside` check the cleared identity and sign. The result excludes a matter-only calculation for these deformed cuts.

The same flux law follows directly by differentiating the momentum. With N = −(HK+GL)/8 + 3m(cG+bH)/2 − m_u, the local identity is

    ∂ᵤ(mW_s) + W_s(N+R) = ∂q F_s
    F_s = [(W_s)_q C − 2W_s G K]/16 + m W_s b G.

The derivative of C removes the cross terms, and the second derivative of W_s produces R. Both endpoints have G=0 and H²=4, so F_s vanishes at both. On these regular cuts integration gives

    dP_s/du = −(1/2) ∫ W_s (N+R) dq.

This gives both energy and signed momentum loss by the half-sum and half-difference. In Balance.lean, `divergence` checks the reduced identity, `edgeJet` differentiates its boundary term, `pole` evaluates it and `integrated` proves the integral cancellation given the derivative and continuity hypotheses.

## Two comparisons

The [round affine benchmark](Flux.md) requires final mass ≤ exp(−3|a|) from unit mass and initial rest. This uses the bound on affine positive radiation in the instantaneous rest frame. Use the same rapidity for the comparison.

| Exterior | Final cut | Signed rapidity | Invariant mass | Comparison |
| --- | --- | --- | --- | --- |
| [Initial quadratic law](Bonnor.md) | u = 1/10, k = 1/15 | −1/5 | 3A(1/15)/5 | Greater than exp(−3/5), at most 3/4 |
| [Switched pulse](Switch.md) | u = 1, k = 0 | log(19/35)/4 | 19/35 | Less than exp(3a) |

Theorem `finiteCut` proves the first strict comparison using exp(3/5) ≥ (1+3/10)². This initial surface is already emitting, and the final cut is still radiating. For the second example `Switch.integral` gives a from the drift and `pulse` proves M = exp(4a) < exp(3a) for 0<M<1 with a = log M/4. This complete exterior pulse obtains |a| divided by log(1/M) equal to 1/4. The round upper bound for that ratio is 1/3. Neither example establishes an advantage between two unpowered ends.

## Boundary of the proof

The physical identification of the sky, the use of null infinity, the change of gauge, spin normalization, interpretation of the integrated four-momentum and differentiation under the integral are hand steps. The Lean files check the indicated weight functions, jets, algebra, integral comparisons and conditional balance. They do not construct the conformal completion or verify the source of a material body. The [follow-up](Gain.md) checks a second pulse, including the return of the deformation to zero. Its comparison inherits the same assumptions.

Chris Klokkers / Sevensa with OpenAI Codex assistance. Internal model analysis only.
