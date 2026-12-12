# Conditional vehicle requirements

This is a requirements framework for evaluating a future transport mechanism. It is not a construction drawing, bill of materials, demonstrated engine, or assertion that a buildable source exists.

## Operational mission

Use common departure and reunion events wherever possible. Record Earth elapsed proper time, traveller elapsed proper time, endpoint motion, acceleration segments and the reference light route. For a one-way test, disclose the synchronization convention and all endpoint clock histories. Do not compare a coordinate velocity with a measured signal speed without this specification.

Two distinct comparison metrics are proposed:

- Transport gain: reference light-route arrival time divided by measured transport arrival time, under the same stated endpoint and operational conditions. Report preparation and pre-positioning time separately, including whether another object or endpoint had to travel conventionally first.
- Relative clock mismatch at reunion: absolute Earth/traveller elapsed-time difference divided by Earth elapsed time. A first comparison target of at most 1% is a proposed engineering requirement, not an observed capability or a user-approved numeric specification.

Transport gain above one and a small clock mismatch must both hold in the complete mission, with an uncertainty margin. A rapid traveller clock alone does not establish rapid Earth-frame arrival. Negative or zero arrival intervals are causal consistency problems to analyze, not performance wins.

## Mechanism contract before mechanical design

Every proposed mechanism must provide a mathematical state, physical control inputs, equations of motion, conserved quantities or an explicit replacement conservation law, a measurement map, and an initial-boundary-value prescription. For a general-relativistic source this includes the complete energy-momentum tensor and its coupling to the geometry. For a non-spacetime theory it includes how clocks, detectors and payload records are recovered.

The source must explain how it is created, changed and switched off. Replacing a matrix or metric everywhere at once in a program is not a physical actuator. Importing an assumed superluminal channel cannot count as deriving one.

## Vehicle subsystems and acceptance

| Subsystem | Required evidence before a credible design | Experiment references |
| --- | --- | --- |
| Physical source / transport interaction | Full source equation, retained losses, measurable control response and causal formation | E063, E069–E073 |
| Power and heat | Complete system/environment energy and momentum accounts; continuous and transient loads | E026, E029, E061, E079, E096 |
| Payload volume and structure | Finite-size worldlines, stresses and tidal loads under an actual source model | E076, E094 |
| Crew environment | Radiation spectrum, integrated exposure, thermal and mechanical budgets | E094–E095 |
| Navigation and clocks | Operational endpoint definition, calibration, feedback observability and two elapsed times | E081, E091–E093, E097 |
| Control and shutdown | Reachable control surfaces, actuator latency, failure modes, bounded shutdown and recovery | E059, E073–E078, E098 |
| Scaling | Verified scaling from a source sample through a test mass to useful payload; no extrapolation across an untested regime | E084, E089, E099 |
| Mission admission | Independent anomaly replication, coherent causality and full departure/arrival/return protocol | E082, E086–E090, E100 |

## Development sequence

1. Establish a controllable and reproducible physical effect with calibrated detectors.
2. Verify a chosen information transfer protocol with timing and conventional-channel controls. Some transport mechanisms may require different first observables; document why.
3. If justified, test coupling to a small nonliving payload with a complete dynamics model.
4. Demonstrate formation, steering, shutdown and repeatability before scaling payload or distance.
5. Evaluate uncrewed mission and return protocols with independent review.
6. Consider crew requirements only when the previous evidence makes them physically meaningful.

No step above has been physically achieved by this repository. Hardware procurement, laboratory operations and crewed testing require concrete protocols that the present theoretical work does not yet supply.
