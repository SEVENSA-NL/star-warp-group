# BS-01A: internal parity of the frozen kinetic term

28 December 2026. Parent issue #29; work in #41. Source: [GU working draft v1.0, pp. 44–45, (9.4), (9.11–15)](https://geometricunity.nyc3.digitaloceanspaces.com/Geometric_Unity-Draft-April-1st-2021.pdf#page=44). Baseline [Cross channel](https://github.com/SEVENSA-NL/star-warp-group/blob/4ca5214f0ffeb9f4a7cbbbb8e1c5c1b1540f7c8b/docs/CROSS_CHANNEL.md). [Plan](https://github.com/SEVENSA-NL/star-warp-group/issues/41#issuecomment-8142507793).

The draft uses a dressed one-form and two-form in the Shiab map. At a frozen background, assume the former has odd internal Clifford grade, the latter even, both Hodge operations preserve internal grade, the covariant derivative preserves grade, and the trace is invariant under the grade involution. Form-degree signs and commutator versus anticommutator choices do not change the internal parity of a product. Scalar coefficients, including the central imaginary unit if used, have even grade.

For a vector-valued (odd) torsion perturbation, its covariant derivative stays odd. The Ricci-like term pairs the odd dressed generator with the odd input, hence is even. The scalar-like term first pairs the even dressed generator with the odd input (odd), then pairs that result with the odd dressed generator (even). The Hodge map preserves these internal grades. The full reduced Shiab output is therefore even. In the first-order action the vector-only derivative pairing has odd internal grade; its invariant trace is zero.

This is conditional on the trace and derivative assumptions. For any graded ring with grade map s and additive real trace tr satisfying tr(s(a))=tr(a), if s(a)=-a then tr(a)=0. Thus the product of odd and even components has zero trace. This is not a claim that the full action has no kinetic operator. Even/odd mixing, background connection components, dressing variation and gauge constraints can change the conclusion. Nor does it decide the second-order equation (9.12), which contains a further adjoint.

Exact matrix controls use integer arithmetic: odd matrix [[0,1],[1,0]], even matrix [[2,0],[0,3]], second odd matrix [[0,2],[3,0]]. Traces of their products are respectively 0 (odd-even), 5 (odd-odd), 13 (even-even). The second control shows that an odd torsion paired with an odd output can survive. No time evolution or physical units are inferred.

The Lean module covers the abstract product and trace identities and finite controls. The standalone module compiled with warnings fatal. Formal coverage remains partial. See the [verification record](DAILY_20261228.md). Next: derive the full linearized block matrix from the source with the actual adjoint, trace and gauge quotient, then check whether the mixed block projects to a physical mode.

Original analysis by OpenAI ChatGPT with Star Warp Group, programme lead Chris Klokkers / Sevensa. No external replication. No third-party full text or translation included.
