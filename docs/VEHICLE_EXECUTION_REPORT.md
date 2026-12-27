# Execution of vehicle work packages V2 — 13 December 2026

## Outcome and scope

We completed the calculations and assessments that were feasible in this round. Four preregistered calculations passed on the first attempt. We obtained demonstrably tighter high-frequency bounds on the integrals. We modelled and assessed two concrete candidates, a squeezed electromagnetic mode and a trace-related travel time model. Neither qualified as a physical mechanism for faster transport. We demonstrated no engine, vehicle, physical anomaly or complete integral certificate.

That distinction determines the next steps. This round produced new proof bounds and checks that rule out specific possibilities. The local source, measurable new interaction and vehicle coupling remain missing. The candidate cards and requirements matrix record them as unknowns.

The public preregistration is at [commit 3095dd5](https://github.com/SEVENSA-NL/star-warp-group/tree/3095dd5a254dfd4053855a18a63a243d767e1211). The corresponding [GitHub registration](https://github.com/SEVENSA-NL/star-warp-group/issues/1#issuecomment-7676968058) predates the start of the local run. We [shared the first outcomes immediately](https://github.com/SEVENSA-NL/star-warp-group/issues/1#issuecomment-7676980835). The full version history preserves both the design fixed in advance and the actual results.

## Work performed

| Component | Actual execution | Outcome |
|---|---|---|
| Mission contract | 15 fixed synthetic cases with exact rational comparisons of time intervals | 15/15 intended decisions, with 2 valid specifications and 13 rejections |
| Q1, quantum source | Four squeezing settings covering energy, phase, spatial integral, detector windows and field truncation | 77/77 model and scope checks. No promotion to transport. |
| T1, trace and travel time | Three preset rates, ten time points and a local hold/release intervention | 14/14 checks and 30 fixed records. The causal model shows no early response to the message. |
| VP03, integral tail | Exact 32-term series, 16-term check, two remainder bounds and three cutoff scenarios | 12/12 checks and 432 channel/cutoff witnesses. Tighter bounds at the current cutoff. |
| Software safeguards | 47 unit and contract tests using mock child processes to check execution limits | 47 passed. Earlier successful attempts remain closed to further runs. |
| Cross-review | Other agents checked the code, derivation, integration and actual output bytes | No remaining blocking error within the stated scope |

These counts refer to checks. They count neither laboratory experiments nor independent discoveries. One Q1 check is an explicit statement of scope. The 100-experiment catalogue retains its earlier status. These four additional studies do not add a hundred new experiments or count as completed physical experiments there.

All four suites used only the Python standard library. The campaign allowed one initial attempt and at most one documented source correction after a nonzero failure. The first attempt passed, closing the new campaign. No scientific run used a paid API, experimental hardware or an external service. We did not rerun earlier research programs.

## 1. VP03 — Tighter bounds and a decisive limitation of this method

### The new derivation

The previous analysis bounded the high-frequency contribution of the retained Schwarzschild scattering channels using an upper bound on reflection. The new calculation integrates the same pointwise upper bound more accurately. It solves no new scattering equation and does not reintegrate the previous grid of transmission values.

Under the stated model conditions,

\[
0\le E_{\ell,p}(b)\le J(q,b,p),\qquad
J=\int_b^\infty\frac{q^2x^{-p}}{(2x^2-q)^2}\,dx,
\]

where \(q=\ell(\ell+1)/27\), \(b^2>q\) and \(p>1\). The physical scattering bound comes from Boonserm and Visser, equations 15, 23 and 24, under the conditions of a real, passive Schwarzschild potential. [Primary source](https://arxiv.org/abs/0806.2209v2)

Our additional integration step uses

\[
A=\frac{q^2}{4}b^{-p-3},\qquad z=\frac{q}{2b^2}<\frac12,
\qquad
J=A\sum_{n=0}^{\infty}\frac{(n+1)z^n}{p+3+2n}.
\]

We retain 32 positive terms and bound the remainder in two separate ways. One uses the sum of geometric weights and the other a decreasing ratio between successive terms. The smaller of two valid upper bounds remains a valid upper bound. We use exact fractions for all decisive calculations and outward bounds for both accumulation and the constant pi. The source includes the written derivation and a second internal algebra review.

The lower partial sum bounds the integral of a **mathematical upper bound**. The only lower bound obtained here for the true physical reflection is zero. We claim no stronger physical lower bound than we can prove.

### Improvement measured in the calculation

| Moment | Previous tail interval width | New width | Relative reduction | Preallocated share of the error budget |
|---|---:|---:|---:|---:|
| N1 | 0.670409% | 0.548364% | 18.2045% | 0.1% |
| N2 | 1.339253% | 1.122105% | 16.2141% | 0.1% |
| N3 | 1.757262% | 1.500813% | 14.5937% | 0.1% |

These percentages are relative to the **diagnostic moment estimates** fixed in advance. They do not certify the relative errors of the complete true moments. The current high-frequency bounds for all three moments still exceed their allocations.

The new series also yields a useful negative result. At the original cutoff, even the proven lower bound on this particular integrated upper bound exceeds the allocation. Adding more terms or decimal places to the same method cannot solve the problem. The result limits what this bounding method can achieve at that cutoff. It leaves open how large the actual reflection is.

### Effect of a higher cutoff

| Moment | Calculated width for the tail beyond twice the cutoff | Within allocation? | Status |
|---|---:|---|---|
| N1 | 0.00262528% | Yes | Forecast. The additional frequency band has yet to be integrated. |
| N2 | 0.00126869% | Yes | Forecast. The additional frequency band has yet to be integrated. |
| N3 | 0.000406983% | Yes | Forecast. The additional frequency band has yet to be integrated. |

The calculation supports doubling the cutoff as a next step for the **tail budget**. To use it, we must compute the intervening band with adequate error bounds. Incorporating the forecast into the old total moment now would incorrectly assume that the extra band had already been computed.

Five previously identified sources of error still prevent full certification. These concern the numerical scattering equation, the horizon and far boundary conditions, the difference between the true response and the interpolation model, the low-frequency remainder and the infinite angular mode sum. The previous diagnostic R2 value remains an estimate without a proven R2 lower bound from this round. Even a certified response inequality would leave a vehicle source or propulsion mechanism to be established.

See the [derivation](TAIL_SERIES_PROOF.md), [results](../results/vehicle-v2-execution-20261213/tail_refinement.json) and [finding F0009](../findings/SWG-F-0009.json).

## 2. Q1 — Calculating local negative energy correctly

A squeezed quantum state in this model can have a negative local vacuum-subtracted energy density. Hsiang and Ford give the formula and positive total mode energy in appendix A20–A22. This round checks their application at fixed parameters and explicitly investigates the limits of energy accounting, detection and causality. [Primary source](https://arxiv.org/abs/0806.1512v1)

For \(\lambda=1550\,\mathrm{nm}\), \(V=10^{-9}\,\mathrm{m^3}\) and a periodic normalisation volume,

\[
u(\phi)=\frac{hc}{\lambda V}
\left[\sinh^2r-\sinh r\cosh r\cos(2\phi)\right],
\qquad E=\frac{hc}{\lambda}\sinh^2r.
\]

| Setting | Minimum local expectation value | Total mode energy | Duration of one negative interval |
|---|---:|---:|---:|
| r=0.5 | −4.05056 × 10⁻¹¹ J/m³ | +3.48000 × 10⁻²⁰ J | 0.897270 fs |
| r=1 | −5.54068 × 10⁻¹¹ J/m³ | +1.76998 × 10⁻¹⁹ J | 0.580145 fs |
| r=2 | −6.29053 × 10⁻¹¹ J/m³ | +1.68580 × 10⁻¹⁸ J | 0.221382 fs |

A femtosecond is \(10^{-15}\) seconds. These short time windows follow from the chosen ideal model. No instrument has demonstrated such a readout speed in this study.

Increasing the squeezing of this single mode cannot make the local negative lower bound arbitrarily deep. It approaches \(-hc/(2\lambda V)\) while the positive total mode energy continues to grow. Multiplying the local minimum by the entire volume would replace all the different spatial phases with the same favourable phase, giving an incorrect energy budget.

The calculation also treats the detector explicitly. Averaging over half an optical period removes the interference term. At r=1 the resulting mean energy density is approximately +1.76998 × 10⁻¹⁰ J/m³. A homodyne measurement of a mode quadrature requires an additional detector model before it can be interpreted as a direct measurement of the local stress-energy tensor. The time window study also provides no universal proof about quantum energy inequalities.

A single-mode truncation omits part of the local field theory. The truncated field commutator can be nonzero at distinct positions at equal time. The remaining field modes are still needed for the full local field algebra, even if their vacuum-subtracted mean energy is zero. This cautions against treating a global state parameter as an actuator that acts instantly throughout space.

**Decision.** Q1 completes a check of known physics. The candidate does not advance to a new anomaly or transport model. The pump, crystal, support stresses, remaining fields, losses, heat, finite preparation and shutdown have yet to form one closed total source. There is no payload coupling.

See the [source analysis](Q1_SOURCE_SCREEN.md), [candidate card](../data/candidates/Q1.json), [results](../results/vehicle-v2-execution-20261213/quantum_candidate.json) and [finding F0007](../findings/SWG-F-0007.json).

## 3. T1 — Hiding steps in a trace does not automatically remove physical travel time

The trace working paper distinguishes formal computational results from open physical and empirical questions. A visible transition law does not automatically preserve a calibrated physical duration. [Primary source, §1.2 and §6.5](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

The new calculation uses four directed links of one metre and compares two explicit timing laws. In the first model a spatial jump costs no flight time. Only the exponential waiting time counts. In the second model each link takes a minimum duration d/c plus the same waiting time. The only message choice is to hold or release locally. All rates are preset.

The central setting of 10⁹ jumps per second yields the following results.

| Quantity | Jump model without flight time | Model with d/c per link |
|---|---:|---:|
| Total distance | 4 m | 4 m |
| Mean arrival time | 4 ns | 17.3425638 ns |
| Lower bound on the arrival front | 0 in the abstract jump model | 13.3425638 ns |
| Probability of arrival by 5 ns | 73.4974% | 0% |
| Next visible destination | State 4 | State 4 |

The same visible destination can therefore correspond to different physical travel times. The apparent gain by a factor of 3.33564 when comparing light travel time with the naive mean arises from neglecting flight time. The two independent numerical CDF calculations differed by at most 8.88178 × 10⁻¹⁶, within the tolerance chosen in advance.

The result is conditional. The second model **assumes** the ordinary local minimum flight time. It neither derives that law from Hoffman nor proves that every conceivable new theory must be local. It identifies exactly what extra physical statement a transport claim based on an abstract trace needs. A testable mapping between actuator, clock and detector must predict a result different from the conventional causal comparison.

**Decision.** We completed the known comparison calculation. A physical bridge from trace to measurement, a new prediction and promotion to vehicle work remain open. Removing more hidden steps or speeding up the process clock supplies no new physical intervention.

See the [derivation](TRACE_LATENCY_MODEL.md), [candidate card](../data/candidates/T1.json), [results](../results/vehicle-v2-execution-20261213/trace_candidate.json) and [finding F0008](../findings/SWG-F-0008.json).

## 4. Mission, measurement rules and preparation outside the vehicle

The mission contract prevents reporting a short onboard duration as a short travel time on Earth. The comparison treats the Earth duration, vehicle proper time, operationally equivalent vacuum reference and maximum absolute Earth duration separately. Timing uncertainties enter as intervals.

The conservative lower bound on gain is the smallest reference time divided by the largest mission duration. It must strictly exceed one. The clock mismatch also receives a conservative bound from all interval endpoints. Further requirements are a valid information or payload criterion, matching events, complete resource accounting and explicit causality conditions. A pulse peak, unknown selection code or hidden endpoint cannot replace this test.

Of fifteen synthetic cases, only the two specifications intended in advance pass. Thirteen fail, including short onboard time with long Earth duration, equal but impractically long times, overlapping uncertainty intervals, a slow-medium reference, postselection, a hidden pump and an unknown architecture. The separate infrastructure variant may pass as a specification when it discloses its prepared endpoints. Physical evidence remains outstanding.

The illustrative 1% clock mismatch limit remains provisional. The times are synthetic. We chose no actual mission distance or operational vehicle.

The GJW literature audit examines an alternative involving two prepared boundary systems and an explicit coupling. The original paper does not conclude that this construction violates causality. Our engineering audit therefore requires the physical endpoints, coupling, coupling delay and preparation budget to be specified before this approach can be presented as a self-contained vehicle. [Gao–Jafferis–Wall](https://arxiv.org/html/1608.05687v3)

See the [mission results](../results/vehicle-v2-execution-20261213/mission_contract.json), [finding F0010](../findings/SWG-F-0010.json) and [GJW audit](GJW_RESOURCE_AUDIT.md).

## 5. Status of all thirteen work packages

| Work package | Completed in this round | What remains open against the original objective |
|---|---|---|
| VP00 — Mission contract | Applied arithmetic acceptance criteria to 15 fixed cases | Actual candidate, mission parameters, physical calibration and final limits |
| VP01 — Candidates | Completed two assessment cards, calculations and A/B decisions | No candidate admitted with a demonstrated new transport prediction |
| VP02 — Metrology | Discrimination rules, negative controls and candidate-specific measurement requirements | Instruments, actual error budget, detector response and measurements |
| VP03 — Integrals | New derivation, exact remainder bounds and 432 witnesses | Complete error budget, extra bands and decisive complete moment intervals |
| VP04 — From trace to measurement | New continuous travel time comparison and support analysis | Physical actuator and clock mapping and a distinguishing measurement prediction |
| VP05 — Alternative and infrastructure | Completed a concrete GJW resource audit | Physical endpoints, source and implementable coupling |
| VP06 — Bounded control | Reassessed the need against both candidates | Provisionally parked because no admitted candidate now requires a new control reference |
| VP07 — Closed transport model | Explicit record of source gaps and grounds for rejection | No total local source, controllable interaction or payload coupling |
| VP08 — Physical effect and replication | Specified the evidence required | Discriminating test, apparatus, measurements and external physical replication |
| VP09 — Nonliving payload | Retained dependencies and acceptance criteria | Relevant physical coupling, scaling law and intact mass transport |
| VP10 — Vehicle integration | Mapped eleven interfaces to tests and evidence | All eleven physically OPEN. Mass, power, heat, material and limits remain unknown. |
| VP11 — Repeatable mission | Mission and reunion criteria available | An accepted vehicle, navigation, return, shutdown and reset |
| VP12 — Open exchange | Public preregistration, immediate reporting of outcomes, four new findings and source publication | Separate evidence of the regular source merge and independent external review |

The [execution register](../data/workpackages/vehicle-v2-execution-20261213.json) gives exact statuses, evidence references and next actions. The [vehicle requirements matrix](../data/workpackages/vehicle-acceptance-matrix.json) lists the test and missing data for each interface. The administrative mapping is complete. No physical interface has been accepted.

## 6. Remaining work and concrete acceptance criteria

### R1 — A distinguishable physical candidate

Provide a card with a genuinely local intervention, a measurable detector outcome, a fixed parameter mapping and a prediction that goes beyond repeating the known Q1 or T1 control. State the conventional null hypothesis and fix a rejection rule in advance. The task is complete when the candidate is falsifiable and suitable for one bounded discriminating test. A new name, more squeezing, fewer visible steps or faster model time is insufficient.

### R2 — A closed source and finite controls

For the admitted candidate, combine the pump, material, support, fields, heat, momentum and environment in one verifiable dynamical model. The controls must achieve formation, modification and shutdown with finite delay and saturation. Completion requires the source to predict an observable response with an error budget and demonstrate complete accounting within the stated domain. A globally prescribed metric or state does not count as a controllable device.

### R3 — Validated finite-frequency calculation

First establish provable ODE and boundary error bounds for the relevant scattering problem. Then calculate the required band up to twice the current cutoff under a substantively new protocol. Completion requires an enclosure of the finite band and its errors that joins the higher-cutoff tail proved here. A more densely sampled curve without error bounds leaves this task open.

### R4 — Other integral remainders and a full decision on R2

Prove bounds on the low-frequency remainder and infinite angular mode tail. Bound the difference between an interpolant and the true response. Only then combine the complete positive moment intervals. Completion requires either a rigorously justified R2 decision within the original error budget or an honest interval that leaves the decision open. This addresses a question about response and matter modelling. It supplies no proof of an engine.

### R5 — Physical discrimination and independent repetition

Connect an admitted card for a new effect to real equipment and calibrations measured in advance. Record all attempts, sham and positive controls, timing, conventional leakage paths and uncertainties. Completion requires a distinguishing physical outcome with known explanations excluded and a relevant repetition by an independent team. Internal agents, the same software or a repeated simulation cannot stand in for that external measurement.

### R6 — Payload and the eleven vehicle interfaces

Only after acceptance of a mechanism and relevant physical evidence should work proceed to a small nonliving payload, with integrity preserved, braking and full energy and momentum accounting. Use the eleven-interface matrix for scaling, control, navigation, environment, clocks and reuse. Completion requires testable values and error bounds that satisfy every interface and the uncrewed outbound, return and reset mission. Missing data currently prevent a choice of engine shape or power source.

### R7 — Regular source acceptance and external review

The results are public through the source branch and findings. Integration into main requires the existing source review and applicable internal CI. Completion requires evidence tied to the actual commit proposed for merge and the regular merge itself. Publication, passing local checks and internal AI review cannot replace source acceptance. An external reviewer can now assess the algebra and source evidence directly from the published files.

## 7. Validation, provenance and resumption

The combined scientific source/input digest is

`9ba6c3eba437eee8996cae7ddd1837375c835c9219307839c1904ea15f522f55`

The first campaign attempt started on 13 December 2026 at 17:34:13 UTC and finished at 17:34:14 UTC. GitHub recorded both created_at and updated_at for the preregistration comment at 17:34:06 UTC. The source commit was published earlier. The local receipt and public protocols share the same ten source/input hashes. We retain the exact historical wrapper bytes in a separate archive so that earlier receipts still identify the version originally executed.

The programme validator checks the old and new receipts, the four new output files, protocols, nonphysical claim fields and findings. The additional provenance review also checks rejection of deliberately modified evidence bytes. These checks assess the integrity and scope of the record. They cannot certify physical truth or independent laboratory replication.

To check the evidence without restarting a scientific campaign, run

```bash
python -B scripts/validate_program.py
```

Resume from existing issues #1, #2, #4, #5, #6 and #7 and the execution register. The successful campaign remains closed. New execution requires a genuinely new proof obligation and a preregistered method. Preserve earlier attempt counts and outcomes. If a rollback is needed, revert source changes through the normal process and preserve historical protocols, results and corrections.

Original text and derivations by Star Warp Group with AI assistance. Primary publications retain their own copyright. No external paper has been republished in full.
