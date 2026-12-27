# Does a cubic interaction feed the excluded sum?

[BS-01A](https://github.com/SEVENSA-NL/star-warp-group/issues/41#issuecomment-8118828567) × [BS-01C](https://github.com/SEVENSA-NL/star-warp-group/issues/43#issuecomment-8118828782) · [Lean](../formal/Cross.lean) · [Finding](../findings/SWG-F-0035.json)

**Yes in a frozen local model. The physical GU question remains open.** A single transverse choice feeds the same Fourier channel for both product rules. For one of them the direct term vanishes. Dropping the other variation slots would predict the wrong answer.

## From the draft to the test

Use the cubic part of [Weinstein, working draft v1.0, pp. 43–44, (9.3–4)](https://geometricunity.nyc3.digitaloceanspaces.com/Geometric_Unity-Draft-April-1st-2021.pdf#page=43). Freeze the metric, dressing and background connection and vary shifted torsion independently. Only the cubic term can give a quadratic source in this variation. The local density is proportional to the trace pairing of T with the dual Shiab image of [T,T], divided by three. We compare the square brackets read as commutators (CCC) with the conditional [CAA reconstruction](OPERATOR_SELECTION.md) at unit relative weight. Neither fixes the gauge constraints.

Choose four positive orthogonal Clifford generators G1 through G4, each squaring to +1. Take three distinct positive one-form axes 1,2,3 transverse to the spatial momentum along axis 0. Put input matrices A,B on 1,2 and test matrix C on 3. Use a normalized full spin trace. In this sector the trace of every nonempty blade vanishes by conjugation with a generator inside an even blade or outside an odd blade. The identity has trace one. These local algebra choices fit the positive directions of both signatures. The twenty-dimensional evolution is a separate hypothesis.

For cyclic (i,j,k) and (A,B,C), pair the bracket on axes i,j with the remaining test on k. The Ricci-like contraction has output only on i or j and cannot contribute here. In the scalar-like term the unordered pair contraction selects Gi Gj. The two orders in the graded torsion bracket add because both the matrix commutator and the wedge change sign. With the convention [T,T]ij = 2[Ti,Tj], that factor cancels the magnitude 1/2 in (9.3). Strip one common overall sign and any common coupling or trace scale. Our signed slot is

    scalarPart(C D(Gk, D(Gi Gj, AB - BA)))

D is the ordinary commutator for CCC and the plain anticommutator for CAA. Restore the two factors of i in CAA by negating the sum. Divide by three from (9.4). This counts all insertions of the variation in the mixed monomial. It does not assume cyclic invariance of Shiab. Changing the overall sign reverses both weights and leaves the zero tests unchanged.

## Exact controls

Each triple lists raw slots before the phase and division. An entry such as 14 denotes G1 G4 in this table.

| A, B, C | CCC | CAA | Interpretation |
|---|---|---|---|
| 1, 2, 3 | (0,0,0) | (−8,−8,−8) | Aligned axes distinguish the rules |
| 1, 3, 2 | (8,0,8) | (0,8,0) | Both couple, CAA only through a different insertion |
| 1, 2, 4 | (0,0,0) | (0,0,0) | Nonzero input commutator, zero tested projection |
| 14, 34, 2 | (−8,0,0) | — | Two bivector inputs suffice for CCC |
| 14, 24, 3 | — | (8,0,0) | Two bivector inputs suffice for CAA |

For instance in the exchanged CAA row, [G3,G2] = −2 G2 G3. The anticommutator with G2 G3 gives 4 times the identity. The next one gives 8 G1. Pairing with G1 gives 8. The direct slot alone would miss this contribution. The weights w in that row are 16/3 and −8/3, respectively. Their signs depend on convention. The result excludes a universal cancellation of this frozen vertex. A zero in one projection does not silence all outputs.

## A test with opposite clock frequencies

Use dimensionless coordinates x along the common spatial axis, h along a hidden time axis and clock τ. Use [the flat symbol in #44](THREE_PROBES.md) at unit scale. Each input has squared clock frequency 4−1=3. Choose opposite branches and set t=√3 τ in the following identity.

    w cos(2x+h−t) cos(−2x+h+t)
       = (w/2) cos(2h) + (w/2) cos(4x−2t)

The first term has no clock oscillation. Its spatial momentum is zero and its hidden momentum is two. Its squared free frequency is −4. The other term has squared free frequency 16. One can pair the first term with a cos(2h) test over spatial and hidden periods to isolate it. This is a forced channel, not an on-shell three-wave resonance.

**Additional dynamics.** Suppose that the projected equation is exactly y″−4y=w/2 with no feedback, at rest initially. Then

    y(τ) = (w/16)(exp(2τ) + exp(−2τ) − 2).

Lean checks both derivatives and zero initial data. This solution has a growing exponential for nonzero w. If the forcing is projected out, the zero solution passes the same check at w=0. This test assumes a unit transfer from the action variation to the wave equation. There is no inferred physical growth rate.

## What could overturn this interpretation?

The [Lean module](../formal/Cross.lean) checks explicit blade arithmetic by counting sign changes on four bits, the slots, one normalized pair of weights, the mixed monomial derivative, the Fourier identity and a conditional response. Bit masks 1,2,4,8 stand for G1,G2,G3,G4. The translation from differential forms, trace representation, Hodge signs, normalization and admissibility of the fields are hand arguments or inputs. No proof identifies the twenty-dimensional symbol with a propagator of the fourteen-dimensional draft.

The next discriminating calculation is to derive the linearized constrained operator on a specified background, remove pure gauge inputs and project the full source onto the physical output. Test the exchanged row first. If the input amplitudes vanish in the constrained space, the output lies entirely in gauge directions or the physical propagator lacks the growing branch, the exponential interpretation fails for this example. The local computation alone cannot decide between those cases.

A useful obstruction to check first is Clifford parity. For a connection preserving grading, a vector-valued one-form has odd internal degree and its covariant derivative stays odd. The reduced Shiab map changes parity for either rule. Does the resulting odd trace of the vector-only kinetic pairing leave propagation entirely dependent on even components? Check the off-diagonal kinetic blocks before eliminating them. The second-order equations (9.11–15) have an additional adjoint operator and require their own source calculation.

27 December 2026 · Chris Klokkers / Sevensa with OpenAI Codex assistance. Internal calculation, no independent replication.
