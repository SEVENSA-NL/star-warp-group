# Which tests distinguish the two shells?

2 January 2027 · [SWG-F-0056](../findings/SWG-F-0056.json) · [SWG-F-0057](../findings/SWG-F-0057.json) · [Plan](https://github.com/SEVENSA-NL/star-warp-group/issues/7#issuecomment-8303671990) · [Material](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-8303674229) · [Curvature](https://github.com/SEVENSA-NL/star-warp-group/issues/29#issuecomment-8303673078)

The two walls need moving boundary conditions at both radii. Their stored samples pass a common negative trace floor with very different margins. The softer wall comes within 0.000179 of that diagnostic threshold. This comparison cannot decide stability. The separate [curvature tests](Dual.md) show exactly which operator weight remains invisible.

## A bound for the whole wall

[Andréasson and Riojas, v1, Definition 4.1 and Theorem 4.2](https://arxiv.org/pdf/2612.51001v1#page=6) require minimal essential support, bounded measurable density and tangential stress, nonnegative density, absolutely continuous radial pressure with free edges, no trapped surface and the static equilibrium equation. They also require T ≥ aρ almost everywhere for one fixed a > −1. Here T = −ρ+pᵣ+2pₜ. Keep a distinct from the material coefficient α. Their bound and our outer conversion are

    Γ = sup 2m(r)/r ≥ 2(1+a)/(3+2a)
    2M/rₒ = C(1+rᵢ/rₒ),    C = 2M/(rᵢ+rₒ).

The outer value is a lower estimate of the supremum. Falling short there would be inconclusive. The [archive](../results/acoustic-20261231/acoustic.json) stores u = m/r and positive density for each case. We read all 257 stored sites per selected profile as decimal rationals. The archived decimals carry numerical error. No background integration was repeated. Both sequences of 2u increase and both sampled trace minima occur at the outer edge. The independent computation from C and the two radii agrees with 2u there to within 10⁻¹².

| Relaxed speed | Maximum sampled 2u | Min T/ρ | Max T/ρ | Margin over −2/3 | Bound using sample minimum |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1.00 | 0.618097113 | −0.642060056 | −0.629208094 | 0.024606611 | 0.417208625 |
| 0.89 | 0.612789080 | −0.666488015 | −0.619579969 | 0.000178651 | 0.400128601 |

The common illustrative floor a = −2/3 gives 2/5. It was chosen for comparison after inspection, with no claim of a prospective threshold. The last column substitutes the sampled minimum, which might exceed the true infimum. All sampled ratios are negative. The traceless specialization a = 0 has no support here. A single endpoint value also cannot decide an almost-everywhere condition. A synthetic counterexample with an interior maximum and negative interior trace tests both shortcuts.

[The formal comparison](../formal/Shell.lean) checks the change of convention, positive-density trace test, monotonicity of the bound, common floor and derivative sign test. These identities do not prove Theorem 4.2 or any continuum property of the archived curves.

## Fourteen reconstructed obligations

The exact draft archives were unavailable in this session. The table maps the January records to new proof statements. The names and grouping are editorial. No byte-for-byte recovery is claimed. [Dual](Dual.md) and [Polar](Polar.md) give the model assumptions. The source of truth for compilation is the exact-revision build evidence on the pull request.

| Day | Question | Lean statement in StarWarp |
| --- | --- | --- |
| 1 | Anticommutation with a commuting factor | Dual.scaledOdd |
| 1 | Parity reversal on the full fibre | Dual.volOdd |
| 1 | Failure for the wrong parity | Dual.wrongParity |
| 1 | First radial derivative | Polar.cavityFirst |
| 1 | Second radial derivative | Polar.cavitySecond |
| 1 | Static quadrupole equation | Polar.cavityEquation |
| 1 | Singular residual | Polar.cavityResidual |
| 1 | Exact regular-branch test | Polar.cavityRegular |
| 2 | Vanishing cyclic cross term | Dual.traceOdd |
| 2 | Relative signed trace | Dual.traceScale |
| 2 | Unit response together with unit trace | Dual.traceAndResponse |
| 2 | Wrong sign and wrong weight | Dual.controlWeights |
| 2 | Outer compactness | Compact.outerBridge |
| 2 | Trace threshold | Compact.traceFloor |

## Follow-up and rejection rules

The first follow-up uses the archived states, the 128-column Clifford representation and deliberately incorrect controls. [Curvature](../tests/test_dual.py) evaluates ordered products before contraction. [Moving surfaces](../tests/test_polar.py) evaluates both faces, a radial gauge change, a singular cavity component and incoming radiation. [Trace and sources](../tests/test_january.py) checks the archived profiles and seven versioned preprints. The [source register](../data/sources.json) lists the evidence, limitation and proposed comparison for each paper. In particular:

- An energy audit should precede a polar growth measurement. The rotating-fluid study motivates separate controls for numerical damping and gauge dynamics. Projected and unprojected curvature responses should also be compared on the same background.
- A null shell with independent torsion, an operator reconstruction of plane waves, a near-critical holographic model and a quantum circuit address different questions. None supplies the missing elastic evolution equation or a transport demonstration.

The next material decision requires error bounds on (1+a)ρ ≤ pᵣ+2pₜ between sites, particularly near the softer outer surface. For continuous mass, test r m′−m before equating the outer value with Γ. Assemble wall and vacuum variables from one coupled solution before searching for frequencies. Reject singular, incoming, gauge or constraint artefacts. A growth claim must persist under refinement and outer-boundary changes, with neutral and growing controls. On the geometry side, require a source-derived invariant pairing or a variation of the action that discriminates between the surviving maps.

Planning split including tests and writing, seven units for wall dynamics and three for BS-01. Shared checks counted once. English rendering of the Dutch continuation request from Chris Klokkers / Sevensa, with OpenAI Codex. [Starting revision](https://github.com/SEVENSA-NL/star-warp-group/tree/93a51866f451636fe63a88c29bd653f5ed721a52). Prior exposure to the earlier results. No external replication or evidence of physical transport.
