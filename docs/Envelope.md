# A sharp two-parameter bound for a switched exterior

28 December 2026 · [P0-D4](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-8146946579) · [Lean](../formal/Envelope.lean) · [Earlier pulse](Gain.md) · [Momentum](Bondi.md)

**At equal final rapidity the largest relative excess in final invariant mass within this family is exp(8/315) − 1, about 2.57%.** This compares a nonround exterior to the sharp round affine law. The older member gave about 0.030% at its own rapidity. The comparison includes gravitational radiation under the stated asymptotic balance assumptions. It leaves out the unresolved [material source](Junction.md).

## Family and admissibility

Use unit incoming mass and the zero cosmological constant [Bonnor exterior](https://arxiv.org/pdf/0806.2966#page=3), equations (18)–(21). Fix the [loss history](Switch.md) and take 0 ≤ u ≤ 1 and −1 ≤ q ≤ 1. Here a is a positive amplitude, c ≥ 0 is a drift coefficient and χ denotes rapidity.

    p = 4u(1−u) = 1−s²,    s = 1−2u,   L = p³,    m_u = −L
    m(0) = 1,    m(1) = r = 19/35,    k = a p⁴,    v = k_u = 16a s L
    B = −L/(3m) − v − c k,    b = B − vq,    χ_u = B
    T = 1−q²,    D = 1−kT,    G = T/D.

This includes (a,c) = (1/4096,1) from SWG-F-0047. The compatibility relation G_u = −G² b_q follows from k_u = v. As in that calculation, continue m constantly and k, v, b by zero at either end. The factors p³ and p⁴ and the positive lower bound on m give C² joins. The field equation supplies the matter coefficient

    N = 4πn² = −(G G_qqq)_q/8 + 3m(bG)_q/2 − m_u.

Admissibility here means D > 0 and N ≥ 0 on the whole closed rectangle in time and angle. For positive a and nonnegative c, the Lean theorem `rectangle` gives the exact equivalence

    admissible   ⇔   a ≤ 1/96 and c ≤ 2.

At a = 0 the geometry is round and c drops out. Negative amplitudes, time-dependent coefficients, other loss histories and other angular functions lie outside this optimization.

## Why the bounds are necessary

After clearing the denominator, `cleared` gives D⁶ N = L F, where

    C₀ = 6q²D − 12kq⁴ − 3TD² + 36kTq²D − 48k²Tq⁴
    F = a p C₀ + D⁴ [D²+q + 3mc a p q + 24ma s(1+q)(2q−(1−q)D)].

The radiation vanishes at switch-on, so substituting u = 0 directly into N loses information. Divide first by L inside the pulse, then extend the polynomial F continuously to u = 0. We need

    F(0,q) = (1+q)[1+24a(3q−1)] ≥ 0.

Divide by 1+q for interior angles and take q down to −1. This gives 1−96a ≥ 0. On the pole itself we independently have F(u,−1) = 3ap(2−4k−mc). Divide by 3ap inside and take u down to zero. This gives 2−c ≥ 0. The sequence of limits matters. With a positive denominator, violating either bound forces negative matter density somewhere.

## Why the bounds suffice

The polynomial mass history gives 1−m ≥ p⁴/16 ≥ 2k. Also k ≤ a ≤ 1/96, hence D ≥ 95/96 and D⁴ ≥ 1/2. In `bendBound` the curvature factor satisfies C₀ ≥ 6(1−2k)−10T. Its first term compensates 3mcqD⁴ ≥ −6(1−2k). For the rest put x = 1+q and use T ≤ 2x and |2q−(1−q)D| ≤ 4. We have

    D²+q + 24ma s x(2q−(1−q)D) ≥ (1−4k−96a|s|)x ≥ 44ap x.

The last step uses k ≤ ap and p ≤ 2(1−|s|). Multiplication by D⁴ leaves at least 22ap x, while the angular error costs at most 20ap x. Thus F ≥ 2ap x throughout, including the corner of the admissible parameter region. See `room`, `surplus`, `directed` and `sufficesA`.

## Objective and interpretation

Start at rest. By `signedDrift`, B ≤ −L/6. The round saturated history with the same χ therefore exists as in [Gain](Gain.md). The round mass ceiling is exp(3χ_f). For this nonround exterior the endpoint shape is round again, so the two light-cone components are r exp(±χ_f). The invariant mass is r. The integral of p⁴ is 128/315 and the integrated v vanishes. Theorems `accumulated`, `ratio`, `optimum` and `winner` give

    χ_f = log(r)/3 − 128ac/315
    r / exp(3χ_f) = exp(128ac/105) ≤ exp(8/315).

Equality requires exactly a = 1/96 and c = 2. The maximum is over ratios, each with its own matched round comparator. The outgoing mass r is fixed throughout the family. The field equation, angular map, regular null infinity, Bondi translation charges and interpretation of the round comparator are inherited physical inputs. Lean checks the inequalities, limits and integrals given those inputs. The result gives no global optimum, vehicle efficiency or operational speed.

Chris Klokkers / Sevensa with OpenAI Codex assistance. External replication remains open.
