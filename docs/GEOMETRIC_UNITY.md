# Geometric Unity · what cancels in equation 9.3?

27 December 2026 · [BS-01 plan](https://github.com/SEVENSA-NL/star-warp-group/issues/29) · [WP4](https://github.com/SEVENSA-NL/star-warp-group/issues/5#issuecomment-8116978484) · [Lean source](../formal/GeometricUnity.lean) · [Finding SWG-F-0030](../findings/SWG-F-0030.json)

**Partial check.** With a common generator map and both metric signs included, the inner commutator of the proposed scalar-like term cancels under curvature pair exchange. For different generator maps the same proof requires a compatibility condition. A one-channel example shows why that distinction matters. The question of which choices the full physical operator requires remains open.

## From the source to the test

We used [Eric Weinstein's working draft v1.0, 1 April 2021](https://geometricunity.nyc3.digitaloceanspaces.com/Geometric_Unity-Draft-April-1st-2021.pdf), pp. 41–44 and 66. Equation 8.1 allows two bracket choices. Equations 12.25–27 distinguish a Hodge contraction, the ordinary commutator and a symmetric product with an imaginary factor. We test the **inner** square bracket in the second term of 9.3 under the ordinary commutator reading. The exterior factors of the two-form and its dual contribute no exchange sign because one degree is two.

Work at a point in one frame. Use a pseudo-orthonormal bivector basis indexed by unordered pairs, with diagonal signs $s_i$. Strip off the common volume form. Assume the input is Levi-Civita curvature with both pair indices down, $R_{ij}=R_{ji}$. If the connection has extra torsion, vanishing of the torsion at a single point need not remove its derivatives. This reduction requires actual curvature pair symmetry. It does not extend automatically to arbitrary gauge curvature.

Let $T_i$ be the coefficient of the selected invariant two-form in that frame and $G_j$ the generator for curvature. Use the same frame throughout, with no relative gauge rotation. The reduced model in Lean is

$$
F_i=\sum_j s_j R_{ij}G_j,\qquad C=\sum_i s_i (T_i F_i-F_i T_i).
$$

The first sign comes from raising the curvature index, the other from the diagonal pairing of forms. The frame reduction and the identification with the draft are explicit inputs to be audited. Lean starts at these finite sums. It does not derive this dictionary from the bundle construction.

## Proof and falsification controls

1. `expand` expands both products in any associative real algebra. The weight $s_i s_j R_{ij}$ is unchanged under pair exchange.
2. `exchange` swaps one double sum and proves $2C=0$ whenever the commutator response is skew in the two labels. This also covers zero and indefinite weights.
3. `matched` derives skewness for $T_i=G_i$. The theorem `intertwined` covers $T_i=L(G_i)$ for a real linear map satisfying $[L(G_i),G_j]=L([G_i,G_j])$ on these generators. Identifying such a map for the physical fields is a separate obligation.
4. `unitTrace`, `unitRaised` and `unitContract` use the six bivector pairs of the four-dimensional $(+,+,+,-)$ model. With unit sectional curvature the diagonal entries are the pair signs. The signed double trace is 12, the raised map is unchanged and the inner commutator is zero.

All tests below are exact and use dimensionless normalized coefficients. A matrix entry means row 0, column 0. The entries distinguish the hypotheses rather than measuring gravity.

| Variation | Exact consequence | Lean declaration |
| --- | --- | --- |
| Symmetric off-diagonal curvature, signs + and − on both factors, two noncommuting matrix units | Full zero matrix | `mixedControl` |
| Remove one off-diagonal entry | Entry −1 | `brokenPair` |
| Keep the symmetric matrix, omit the minus sign when raising | Entry +2 | `brokenSign` |
| Use unrelated left and right matrix units with a symmetric single-channel input | Entry +1 | `unrelatedMaps` |
| Replace subtraction by addition and assume each generator squares to minus one quarter of its sign times the identity | −3 times the identity before the imaginary factor | `symmetricControl` |
| Exhibit six two-by-two matrices with exactly those squares | Entry −3 for that sum | `probeSquares`, `symmetricEntry` |

The last matrices witness only the stated square relations. No spin representation is claimed. The symmetric test omits the factor of $i$ in 12.27. Even a nonzero central inner value can be killed by an outer commutator. It cannot certify a repaired Einstein tensor.

## What remains open

The [earlier B02 audit](https://github.com/xCatG/geometric-unity-steelman/blob/main/experiments/B02/README.md) was known before this work. Our cancellation agrees within the common assumptions. We wrote this proof from the finite contraction, without importing, running or translating the external implementation. Its [coverage statement](https://github.com/xCatG/geometric-unity-steelman/blob/main/lean/COVERAGE.md) and its broader classification are outside this certificate. A separate agent in the same research session considered the source before seeing our implementation. Another checked signs and identified the need for a mixed-generator control. This is an independent implementation with known prior results. External review remains open.

**Next test.** Specify the two maps from the invariant subspace of definition 8.1 and the curvature of the actual connection. Derive their compatibility in one fixed gauge or exhibit an admissible counterexample. Compare the outer bracket and the Ricci-like term separately. In four dimensions use both a nonzero traceless Ricci example and a nonzero scalar example to fix the two coefficients independently. Compare with the coefficient −1/2 of the scalar times the metric after normalizing the Ricci coefficient.

No conclusion is drawn here about the full field equations, dynamics, physical existence, a faster route or the validity of Geometric Unity as a whole.

## Reproduction

Review the [security boundary](../SECURITY.md), pinned dependencies and [build instructions](../formal/README.md#check-all-proofs). In an isolated offline environment with the pinned packages prepared, run from the project root

```sh
python3 scripts/check_lean.py --build
python3 tools/validate_finding.py findings/SWG-F-0030.json --artifact-root .
python3 scripts/check_english.py
python3 scripts/validate_program.py
python3 -m unittest discover -s tests
```

Early development checks exposed an unavailable redundant import, a rewrite affecting both sides of an equality and an unused simplification hint. The final source removes the import and hint and swaps just one sum. Warnings remain fatal. No prior scientific campaign was rerun.

Chris Klokkers / Sevensa with OpenAI Codex assistance. Source interpretation and physical applicability require independent review.
