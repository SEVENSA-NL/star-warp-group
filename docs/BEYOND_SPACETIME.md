# Beyond Spacetime

27 December 2026 · [WP4](https://github.com/SEVENSA-NL/star-warp-group/issues/5) · [Task register](../data/beyond-spacetime.json) · [Coordinate work](https://github.com/SEVENSA-NL/star-warp-group/issues/7)

Can an interaction change the distance inferred from observations? If it can, would an observer actually receive a newly chosen message earlier? These questions need separate tests. A simulator can encode a geometry in its rules. A learner might then recover that geometry without any ability to change it.

## Choose a question

These eight tasks extend the [100-experiment catalogue](../data/experiments.json). The register gives the primary sources, related experiments, controls, rejection criteria and Lean targets. Each issue records live progress. The status in the register describes the programme at publication.

| Task | First check | What could defeat the claim? |
| --- | --- | --- |
| [BS-01 · Geometric Unity](https://github.com/SEVENSA-NL/star-warp-group/issues/29) | Derive the inner curvature contraction in equation 9.3 under a specific bracket convention. | An admissible nonzero term refutes cancellation. A different bracket changes the question. |
| [BS-02 · Time from matrices](https://github.com/SEVENSA-NL/star-warp-group/issues/30) | Check simple algebraic solutions of the IKKT matrix model for one time direction. | A singular form or a nonzero equation residual rules out that candidate. |
| [BS-03 · Learning a light cone](https://github.com/SEVENSA-NL/star-warp-group/issues/31) | Infer the boundary from quantum probe correlations at unseen separations. | Shuffling the inputs produces an equally accurate boundary. |
| [BS-04 · Hoffman traces](https://github.com/SEVENSA-NL/star-warp-group/issues/32) | Compare round trips in two hidden processes with the same visible transitions. | Different durations show that the visible trace alone cannot determine elapsed time. |
| [BS-05 · Local control of distance](https://github.com/SEVENSA-NL/star-warp-group/issues/33) | Change one allowed interaction and compare inferred distance with first signal arrival. | Only the inferred geometry changes, or sending the control signal absorbs the gain. |
| [BS-06 · Holographic channels](https://github.com/SEVENSA-NL/star-warp-group/issues/34) | Choose a fresh bit after preparation and compare common-clock decoding times. | Direct use of the boundary coupling delivers the bit at least as early. |
| [BS-07 · Physical clocks](https://github.com/SEVENSA-NL/star-warp-group/issues/35) | Predict a difference between two clock responses after calibration. | A common shift cancels or the residual is below the measurement uncertainty. |
| [BS-08 · Energy, stability and causality](https://github.com/SEVENSA-NL/star-warp-group/issues/36) | Check each candidate for its energy sources, growing perturbations and event order. | Any failed check excludes the proposed operating point. Missing inputs leave it unresolved. |

## BS-08 · Candidate gravity model

[SWG-EG-01](Verlinde.md) takes Verlinde’s entropy screen and proposed de Sitter response as separate inputs. A cumulative bound alone cannot determine the local force. The saturated relation gives testable static profiles, including a finite-wall obstruction. To assess stability and causality we still need dynamics, a stress tensor and a propagation law. [Test and scope](../findings/SWG-F-0053.json).

## Daily allocation

Reserve **30%** of each daily research plan for Beyond Spacetime and **70%** for the existing programme. Divide the available effort into ten comparable units before selecting work. Assign three to one bounded BS question and seven to the established priorities including matter dynamics. Include verification and documentation in each share. Count shared work once. These units describe planned effort. They do not measure processor time, spending or the number of completed findings.

If a task is blocked, select another eligible task in the same share. Record any unused allocation and its cause. Do not start a second campaign, exceed an attempt limit or change the denominator to fill a quota. Keep a dated record of planned and used units, tasks, results and evidence for each stream. Publish substantive results in the corresponding issues. The programme validator checks the allocation, eight issue mappings and task records offline. It cannot certify resource usage or inspect live issue state.

## Contribute an independent test

1. Read the [contribution rules](../CONTRIBUTING.md) and [isolation rules](../SECURITY.md). Pick an issue and check #7 for active work. A public fork, a pull request or an issue with reproducible evidence is welcome.
2. Before testing, specify a source revision, hypothesis, inputs, clock and units, comparison, failure criterion and relevant prior exposure. Declare any reuse of tools, hardware, evidence or assistance.
3. Derive a claim or counterexample. In a reviewed offline environment, add the Lean module to the default targets, register the finding and run the [full check](../formal/README.md#check-all-proofs). Report the exact scope, any failure and unresolved physical assumptions.
4. Distinguish an algebraic identity from the interpretation of a source, an independently repeated calculation and a measurement. Include conditioning, setup and control costs wherever elapsed time is claimed.

The first open follow-up is to compare the two bracket conventions in the [BS-01 proof](../formal/GeometricUnity.lean) with the source. Please identify a specific index, missing term or domain condition that would change the result.

Chris Klokkers directs Star Warp Group at Sevensa. OpenAI Codex assisted with task design, source checks, formalization and tests.
