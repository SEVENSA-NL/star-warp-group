# Independent replication and clock bench protocol

[Coordinate in #7](https://github.com/SEVENSA-NL/star-warp-group/issues/7) · [Frozen research inputs](../experiments/six/protocol.json) · [Methods](SIX_METHODS.md) · [Report a finding](https://github.com/SEVENSA-NL/star-warp-group/issues/new?template=finding.md)

Pick one task. A separate derivation, a disagreement with a specific equation, or a quantified reason the proposed measurement is infeasible is useful. A contributor can publish a finding issue without a fork. Keep raw records in a public archive you have the right to share. Do not send private contacts, instrument credentials or patient or customer data.

## Computational tasks

| ID | Independent method to try | Evidence that would change the conclusion |
| --- | --- | --- |
| TIME-02 | Integrate the central clock from the equatorial metric, including both burns and all contractions. Keep endpoints and peak boost fixed. | A missed clock factor, pulse scale or admissible tenfold improvement under the stated constraints |
| VOLUME-02 | Differentiate the shift in Cartesian coordinates. Use another integrator and an error bound on each wall. | Nonzero divergence or any integral outside a certified enclosure of the stated coefficient |
| SOURCE-02 | Build an explicit conserved stress tensor including emitter, reservoir, losses and support. Check the same local normal. | A physically specified source matching the required sign and tensor, with backreaction |
| STABILITY-02 | Derive the radial spectrum via the effective potential, then examine nonradial modes and a controllable startup mechanism. | A wrong threshold, failure of the uniqueness assumptions, or an explicit viable extra degree of freedom |
| CENTER-TIME-02 | Independently enclose the bump integral and sum the two geometric progressions including the final fractional pulses. | A certified contraction duration outside the interval in §5 of the methods |
| CLOCK-LAB-02 | Recalculate the archival null and positive controls, or register a fresh bench experiment below. | A transcription error, inconsistent clock convention, failed blinded control or calibration bias |

Start with the [pre-execution snapshot](https://github.com/SEVENSA-NL/star-warp-group/tree/1d2a31bb8a45f0c10ee4d5a7ca0afc8285dd8a69). Use an independently written calculation. If seeking a blind comparison, freeze your own values before looking at our [answers](https://github.com/SEVENSA-NL/star-warp-group/blob/2ef1b2617ce04f073f2fdc0d443170ce01085668/results/six-20261223/six.json). Do not restart the original study. Report any prior access to expected values and common code or data.

```text
Task, public handle and responsible research group
Input version, assumptions and common dependencies
Independent derivation or apparatus and calibration
Control, units, uncertainties, decision threshold and exclusions
Agreement interval or first conflicting term
Evidence link, artifact hashes and license
Limits on independence and unresolved errors
```

A GitHub reply or email is an expression of interest. External confirmation requires a separately attributable analysis, an explicit independence statement and inspectable evidence. A new measurement needs its own raw data and calibration. Private replies are not public evidence.

## CLOCK-LAB-02 · proposed physical repetition

**Status** · No new apparatus was operated. The run to date analyzed the published measurements specified in [P6](../experiments/six/protocol.json). The following is a distinct prospective protocol for an equipped optical metrology lab. Its numerical tolerances are proposed acceptance limits. Each lab must preregister its own ability to meet them.

**Observable** · Compare two synchronous optical clocks A and B against a common reference. Use the corrected fractional frequency of B minus A. Set $h$ positive when B is below A, use signed local $g<0$, and predict $10^{19}gh/c^2$. A 1 cm downward separation near Earth's surface shifts the ratio by about −11 units of $10^{-19}$. A frequency comparison alone cannot establish a propagation speed.

1. Before data acquisition register apparatus, optical link, calibration certificates, independent height survey, local gravity, exclusion rules, timing and noise model. Fix the number of cycles and analysis code from a separate pilot. Target combined shift uncertainty below 3 units per configuration. Stop for lost phase lock, missing raw records, unknown height or rejected calibration. Retain every failed block.
2. Use a randomized balanced sequence of 12 blocks per configuration. Set B 10 mm below A, level with A or 10 mm above A. Record realized heights to within 0.1 mm of target and standard height uncertainty at most 0.1 mm. Use gravity uncertainty at most 0.01 m/s². Confirm that swapping channels or labels cannot itself produce the predicted change. If the geometry cannot be reversed, report a partial test.
3. Have a separate operator hold the randomized mapping and conceal frequency offsets until quality decisions and hashes of the analysis are frozen. Save original timestamps, clock ratios, reference comparisons, phase slips, exclusions, field gradients, laser, temperature, density and link corrections with their uncertainties. Preserve the full covariance and shared systematic terms. Do not treat pairs sharing a clock as independent.
4. Following unblinding, derive each corrected configuration mean and standard uncertainty from the registered covariance-aware analysis. Report all three and the reversal difference. Keep raw records and the mapping alongside a copy of the [summary template](../templates/clock-control.csv). The offline checker consumes only these summaries.
5. For each configuration use a conservative diagnostic radius of twice the sum of the shift uncertainty and propagated height and gravity scales, including their product. Require the predicted value within that radius. Require opposite signs for the two displaced means, each above three shift uncertainties in magnitude. Require the level mean within two shift uncertainties of zero. These screens provide no joint confidence level. A failure prompts a metrology investigation.

Use signed decimal numbers without exponent notation. Height and gravity columns use SI. Shift columns use multiples of $10^{-19}$. Include uncertainties as positive magnitudes. Run this from the reviewed checkout with your own completed file.

```bash
python3 -B tools/clock_control.py my-clock-summary.csv
```

Exit 0 means the supplied numbers meet the screens, 1 means a screen failed, and 2 means invalid input. The tool cannot authenticate provenance, assess blinding or replace a lab's calibration and covariance analysis. The blank template intentionally fails input checks.

## Separate prospective timing control

For a transport claim also require an operational arrival measurement. Before any such work, register a co-located source and detector with a common clock, surveyed path, ordinary optical return channel, blocked-path trials and randomized unknown messages. Define arrival by a preregistered successful decoding rule. Calibrate electronic delays and vacuum-path uncertainty. Interleave a known extra return path of 1 m total optical length, giving about 3.336 ns extra vacuum delay. Require recovery within two combined timing uncertainties, a null through equal paths and no above-chance blocked-path decoding. Analyze group delay and earliest recoverable information separately. An unexpected early signal requires leakage controls and another independently built setup. No arrival test has been performed here.
