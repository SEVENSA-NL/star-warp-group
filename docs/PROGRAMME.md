# Star Warp Group — Research programme for Chris

As of 12 December 2026. We report the status of the literature, model calculations, physical measurements and working technology separately throughout.

## Results and ambitions

This package contains a hundred concrete research proposals and the outputs of 21 limited model studies. The public GitHub project gives people and AI agents a shared place to track sources, hypotheses, code, raw results, reviews, corrections and negative findings. No working warp engine or physical FTL signal has been demonstrated.

Our long-term goal is controllable transport that both arrives ahead of light travelling along a precisely defined reference path and keeps the difference between elapsed time on Earth and for the traveller small. We propose an initial design target of at most 1% relative clock difference for comparison. The user has set no such requirement, and the target makes no prediction about existing hardware. A mission must also account for departure, arrival, return, acceleration, radiation, tidal forces and stopping behaviour.

## What Hoffman provides and what remains open

The trace approach examines what remains visible when a Markov process is observed only at selected states. The literature includes formal results, interpretations concerning consciousness and proposals for connections to physics. The [literature review](HOFFMAN_REVIEW.md) describes the publication status and limitations of the main sources. The [source register](../data/sources.json) also records how thoroughly we read each source. The research programme has yet to provide an empirically validated account of particles, space, time and propulsion.

Even if a description without spacetime coordinates is possible, the practical challenge is to connect it consistently to what a device can change and measure. Each concrete candidate needs a complete chain.

    physical setting u → dynamics P(u) → fixed measurement map → detector outcome with units

Changing the selection of visible states does not demonstrate an actuator. Computing an amplitude faster does not move an object faster. An abstract structure outside a spacetime description does not establish a place a vehicle can travel through.

## Main constructive approach — a trace with a clock and a controllable intervention

An ordinary first-return trace preserves the probability of the next visible state. It can lose the duration of the hidden path. We therefore add the joint distribution of the final state and return time.

K(z) = z A + z² B (I − z C)⁻¹ D.

Here A,B,C,D are the visible and hidden blocks of the same transition matrix. For the test cases we ran, K(1) yields the ordinary trace. The row sums of K′(1) give the mean number of underlying steps. This construction uses probability generating functions. It introduces no new law of nature. An experiment still needs to establish the correspondence to seconds.

A study that advances this approach must answer three questions. Which physical parameter changes the model? What does a fixed measurement map predict on unseen data? What result would rule out the proposal? Without these answers, there is little basis for further vehicle engineering.

## Selection of research directions

We set the order below according to testability, links to the literature and the value of a negative result. It gives no probability estimate for a warp breakthrough.

| Direction | Decision | Next decisive test | Main missing step |
| --- | --- | --- | --- |
| Hoffman’s return times and interventions | Select for low-cost formal testing | E013–E020, especially a fixed measurement map and prediction on unseen data | Physical interpretation and adjustable coupling |
| Positive geometry and scattering amplitudes | Select to test the link to physics | E031–E037, covering the full amplitude, factorisation and symmetry | Continuous data, measurable kinematics and an actuator |
| Holography and traversable wormhole models | Select to study conditions and resource requirements | E041 and E045–E048 | Formation, external coupling, causality and applicability to our universe |
| Complete source and dynamics of warp geometries | Select for direct numerical falsification | E054/E056/E063/E069/E071 | A physically realisable conserved source, stable formation and control |
| Extra dimensions or modified gravity | Small conditional study | E049/E050 with one explicit theory | Independent experimental evidence and sound dynamics |

Entanglement without a communication channel, a faster pulse peak alone, a global rewrite of a simulation and cancellation of hidden time all fail the transport objective. They remain useful negative controls.

## Studies carried out

The 12 trace studies E001–E012 use exact rational linear algebra. The four relativity and energy studies are E054, E091, E092 and E093. The five quantum studies are E023–E027. The other 79 entries are proposals. Each completed entry links to its raw JSON output. Additional software safeguards do not count as scientific experiments.

One calculation illustrates the clock problem directly. The visible transition probabilities remain the same when one visible step costs 1, 2, 4 or 8 underlying steps. A local ring appears to skip four links at once, yet the full counter records four steps. This result rules out only the inference that compression of the visible description alone implies faster physical transport.

In the version of Traces of Consciousness we read, two worked examples disagree with direct calculations under the stated convention. E001 gives the second row (61/90,29/90), which differs from the printed decimals. For x=1/5,y=7/10, E009 gives a mean round-trip time of 45/7, while the displayed formula yields 3240/259. The exact test cases and two calculation methods are public. We have received no reply from the authors and make no claim to have refuted the theory as a whole.

The quantum controls compare explicit standard models. For the local quantum channels tested, the unconditional state at the remote location remains unchanged. Selecting by measurement outcome does change a conditional subset and requires the outcome label. These calculations do not derive quantum theory from Hoffman’s work.

For an ordinary idealised round trip of four light-years each way at 0.99c with an instantaneous turnaround, 8.080808 years elapse on Earth and 1.139938 years for the crew. At the prescribed Alcubierre centre, the line element gives dτ/dt=1. This rules out the inference that every conceivable warp model must, by definition, produce a large age difference. The source, formation dynamics and route control remain open. See [Alcubierre](https://arxiv.org/abs/gr-qc/0009013) and the [physics review](PHYSICS_REVIEW.md).

## Steps towards a possible physical breakthrough

1. Reproduce the mathematics and specify domains, clock units and errors.
2. Provide one fixed measurement map and one genuinely adjustable intervention.
3. Recover the relevant established physics, including energy, symmetry and no-signalling checks.
4. Specify in advance one measurable departure from established predictions, with an effect size and null expectations.
5. Test a controlled information channel with full accounting for clocks and the whole system. Have an independent group replicate the result.
6. Only after confirming a controllable effect, test matter transfer, full dynamics, payload, startup and shutdown, radiation and both mission times.

For each new anomaly, identify explicitly which assumption of the existing theory changes and which existing observations still hold. Describing an effect as FTL or outside spacetime does not resolve a causal inconsistency.

## Sharing policy and limits of automation

New original findings may be shared publicly as soon as checks for sensitive data and rights are complete. Mark them as unreviewed where appropriate. Retain negative and inconclusive results. Each claim needs source versions, parameters, raw output, hashes, limitations and corrections. The validator neither runs submitted commands nor grants scientific approval.

This first version installs no unattended agent pool. Contributions go through GitHub issues and pull requests. The existing research automation can use the same public exchange rules. Updating its instructions provides no evidence of successful publication by a future run.

## Acceptance and remaining work

The initial package is ready when all 100 entries exist, the 21 model records are reproducible and correctly linked, the exchange validator passes its targeted negative tests, a separate review is on record and the publication is accessible. Acceptance of a physical mission has much stricter criteria. [ROADMAP.md](ROADMAP.md) lists the remaining work packages.
