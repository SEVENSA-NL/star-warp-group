# 100 experiments — Star Warp Group

As of 12 December 2026, **21 model studies have been run, 79 experiments remain proposals and 0 laboratory experiments have been conducted.**

The catalogue covers calculations with a defined scope, proposed protocols and future measurement studies. A check can pass by reproducing a counterexample. Model studies do not establish physical faster-than-light (FTL) transport. The source data are in [experiments.json](../data/experiments.json).

Each entry specifies a question, method, control, acceptance criterion and stopping rule. Execution status applies only to the stated test case. Running a standard quantum control leaves any unresolved theoretical dependencies open. Listing equipment or paid computing resources does not authorise purchases or execution.

## Overview

| Range | Research track | Model studies run |
| --- | --- | ---: |
| E001–E010 | Trace mathematics and reproducibility | 10/10 |
| E011–E020 | Operational time and controllability | 2/10 |
| E021–E030 | Connections to quantum theory | 5/10 |
| E031–E040 | Positive geometry and scattering amplitudes | 0/10 |
| E041–E050 | Alternatives to a classical spacetime description | 0/10 |
| E051–E060 | Warp geometry and energy conditions | 1/10 |
| E061–E070 | Physical sources and quantum energy bounds | 0/10 |
| E071–E080 | Dynamics, stability and control | 0/10 |
| E081–E090 | Metrology, calibration and falsification | 0/10 |
| E091–E100 | Mission design, two clocks and the vehicle | 3/10 |

## Research track 1 — Trace mathematics and reproducibility

### E001 — Exact recalculation of the colour example

**Status:** EXECUTED — model only. **Priority:** P0. **Resource class:** laptop.

**Question:** Does the given three-state matrix yield the printed two-state matrix?

**Method:** Apply the first-return formula to equation 8 using rational arithmetic. Compare the result with equation 9.

**Control:** Sum each geometric series for the hidden paths separately.

**Acceptance criterion:** The two calculations agree exactly. Report any discrepancy with the printed matrix.

**Stopping rule:** Stop if the version or conventions are unclear. Draw no conclusions about the theory as a whole.

**Dependencies:** No prior experiment required.

**Output:** [results/trace_results.json](../results/trace_results.json), record `H01`.

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf) · [source 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E002 — Replication of the new working paper’s example

**Status:** EXECUTED — model only. **Priority:** P0. **Resource class:** laptop.

**Question:** Is the separate colour example in the working paper internally consistent?

**Method:** Use exact arithmetic to reproduce Example 2.1 and compute the visible transition matrix for red and green.

**Control:** The outgoing probabilities from each state still sum to one.

**Acceptance criterion:** Obtain exactly [[7/12,5/12],[1/4,3/4]].

**Stopping rule:** A different matrix constitutes a replication failure. Explain it before proceeding.

**Dependencies:** No prior experiment required.

**Output:** [results/trace_results.json](../results/trace_results.json), record `H02`.

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf) · [source 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E003 — Comparison of nested traces

**Status:** EXECUTED — model only. **Priority:** P1. **Resource class:** laptop.

**Question:** Does reducing the chain to three visible states and then to two give the same result as reducing it directly to two?

**Method:** Apply both reductions to the same fixed four-state kernel.

**Control:** Solve the first-return problem directly from the original model.

**Acceptance criterion:** The results agree exactly for the preselected test case.

**Stopping rule:** If they differ, make no claim about composition. Allow one correction that addresses the cause.

**Dependencies:** E002

**Output:** [results/trace_results.json](../results/trace_results.json), record `H03`.

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf) · [source 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E004 — Stationary probabilities and return times

**Status:** EXECUTED — model only. **Priority:** P0. **Resource class:** laptop.

**Question:** Are the stationary probabilities and mean waiting times consistent?

**Method:** Solve the linear equations for stationarity and the hitting-time equations separately.

**Control:** Restrict the original stationary distribution to the visible states and normalise it.

**Acceptance criterion:** The stationary distribution of the trace equals the normalised restriction exactly. The mean return time is 1/pi(A).

**Stopping rule:** For non-ergodic models, state the conditions under which Kac’s formula applies before using it.

**Dependencies:** E002

**Output:** [results/trace_results.json](../results/trace_results.json), record `H04`.

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf) · [source 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E005 — A known counterexample to entropy monotonicity

**Status:** EXECUTED — model only. **Priority:** P0. **Resource class:** laptop.

**Question:** Does the working paper’s example reproduce its correction to the entropy monotonicity claim?

**Method:** Recalculate Example 6.7 using stationary distributions and separate time units.

**Control:** Also report bits per original step.

**Acceptance criterion:** Obtain 2/5 bits per original step for the original chain and 2/3 bits per trace step for the trace, with error <1e-12.

**Stopping rule:** Do not interpret a difference in time units as the creation of information.

**Dependencies:** E004

**Output:** [results/trace_results.json](../results/trace_results.json), record `H05`.

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf) · [source 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E006 — Entropy control with an aperiodic chain

**Status:** EXECUTED — model only. **Priority:** P1. **Resource class:** laptop.

**Question:** Does the distinction between the two clocks persist for an aperiodic chain?

**Method:** Set the hidden self-loop probability to 0.9 and each of the two return probabilities to 0.05. Calculate entropy and waiting time.

**Control:** The stationary distribution is exactly (1/22,1/22,10/11).

**Acceptance criterion:** Obtain 1 bit per trace step and an average of 11 original steps per return. Report both rates.

**Stopping rule:** Present this as an additional example of a known correction. Make no claim to a new theorem.

**Dependencies:** E005

**Output:** [results/trace_results.json](../results/trace_results.json), record `H06`.

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf) · [source 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E007 — Adding hidden delays

**Status:** EXECUTED — model only. **Priority:** P0. **Resource class:** laptop.

**Question:** Can identical traces have different underlying traversal times?

**Method:** Insert deterministic chains of hidden states so that the total path lengths are 1, 2, 4 and 8 steps.

**Control:** Keep the two-state transition probabilities unchanged.

**Acceptance criterion:** Exact calculations give identical traces and distinct mean traversal times.

**Stopping rule:** Conclude only that the trace does not identify the clock. Draw no conclusion about physical impossibility.

**Dependencies:** E004

**Output:** [results/trace_results.json](../results/trace_results.json), record `H07`.

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf) · [source 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E008 — Detection of non-returning states

**Status:** EXECUTED — model only. **Priority:** P0. **Resource class:** laptop.

**Question:** Does normalisation inadvertently conceal lost probability mass?

**Method:** Give the restricted solver a model containing a hidden absorbing trap.

**Control:** Use a kernel in which return is certain.

**Acceptance criterion:** The solver explicitly rejects the unsupported case.

**Stopping rule:** Conditioning on successful returns alone cannot establish that the original return kernel is stochastic.

**Dependencies:** No prior experiment required.

**Output:** [results/trace_results.json](../results/trace_results.json), record `H09`.

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf) · [source 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E009 — Test of the commute-time formula

**Status:** EXECUTED — model only. **Priority:** P0. **Resource class:** laptop.

**Question:** Does the printed equation 54 hold for a simple two-state chain?

**Method:** For x=1/5 and y=7/10, compare geometric waiting times with an independent solution of the linear hitting-time equations.

**Control:** Calculate 1/x+1/y directly.

**Acceptance criterion:** Both direct methods give 45/7. Report any discrepancy with the printed equation.

**Stopping rule:** If the definition of travel time differs, first document the authors’ interpretation.

**Dependencies:** No prior experiment required.

**Output:** [results/trace_results.json](../results/trace_results.json), record `H11`.

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf) · [source 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E010 — States and causal events

**Status:** EXECUTED — model only. **Priority:** P0. **Resource class:** laptop.

**Question:** Does reachability in a cyclic chain already define a causal partial order?

**Method:** Compare transitive reachability on a cycle of three states with reachability among ten time-labelled events.

**Control:** Check antisymmetry on the event diagram unfolded in time.

**Acceptance criterion:** Identify where antisymmetry fails and specify the extra temporal structure required.

**Stopping rule:** A return to the same state does not establish time travel.

**Dependencies:** No prior experiment required.

**Output:** [results/trace_results.json](../results/trace_results.json), record `H12`.

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf) · [source 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)


## Research track 2 — Operational time and controllability

### E011 — Counting every step on a hidden local path

**Status:** EXECUTED — model only. **Priority:** P0. **Resource class:** laptop.

**Question:** Does the apparent speedup disappear when every intermediate local step counts?

**Method:** Follow a directed ring of eight nodes with visible nodes 0 and 4.

**Control:** Traverse one edge per original step.

**Acceptance criterion:** Each visible jump across four edges takes four steps.

**Stopping rule:** Do not equate graph edges with metres without a calibration model.

**Dependencies:** E007

**Output:** [results/trace_results.json](../results/trace_results.json), record `H08`.

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf) · [source 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E012 — Adding a clock to the trace

**Status:** EXECUTED — model only. **Priority:** P0. **Resource class:** laptop.

**Question:** Can a generating matrix preserve return times?

**Method:** Compute K(z)=z\*A+z²\*B\*(I-z\*C)^-1\*D and K-prime(1) exactly.

**Control:** Calculate hitting times independently and evaluate the ring at z=1/2.

**Acceptance criterion:** K(1)=trace. The row sums of K-prime(1) give the mean step counts. The ring value is 1/16.

**Stopping rule:** Limit the interpretation to probability theory. A physical law of time remains to be established.

**Dependencies:** E004, E011

**Output:** [results/trace_results.json](../results/trace_results.json), record `H10`.

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf) · [source 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E013 — Continuous waiting times

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** laptop.

**Question:** Does the conclusion still hold when exponential waiting times replace discrete waiting times?

**Method:** Construct a small continuous-time Markov chain with two different hidden transition rates.

**Control:** Use the same embedded trace with analytically known waiting-time distributions.

**Acceptance criterion:** The Laplace transforms of the return-time distributions agree with the simulation within prespecified Monte Carlo intervals.

**Stopping rule:** Report no time gain if only the observation frequency changes.

**Dependencies:** E012

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf) · [source 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E014 — Distinguishing hidden models through interventions

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** laptop.

**Question:** Can permitted interventions distinguish two observationally equivalent models?

**Method:** Construct identical traces, vary one explicit local input parameter and predict outputs and durations for unseen inputs.

**Control:** Include a no-intervention control and conceal the model identities.

**Acceptance criterion:** Prespecified predictions distinguish models whose traces are identical without intervention.

**Stopping rule:** Do not present a hidden intervention as feasible without a physical actuator.

**Dependencies:** E007, E012

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf) · [source 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E015 — Mapping measurements to seconds and metres

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** laptop.

**Question:** Is the hypothesis sufficiently specified to predict clock readings or detector counts?

**Method:** Define one explicit mapping from agent states to clock records, detector counts and interventions.

**Control:** Apply a standard Markov detector model to the same dataset.

**Acceptance criterion:** Assign units to all quantities and predict unseen measurements without additional free parameters.

**Stopping rule:** Without a mapping, the research remains purely formal. Do not use it as the basis for hardware design.

**Dependencies:** E012, E014

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf) · [source 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E016 — Local control and global updates

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** laptop.

**Question:** Does a hidden global programming operation account for the apparent nonlocality?

**Method:** Restrict the input to one subblock and compare updates to the entire kernel with local updates.

**Control:** Log every matrix element that changes at each time step.

**Acceptance criterion:** No effect appears outside the chosen region until a permitted influence can reach it.

**Stopping rule:** Identify any global rewrite as a simulation assumption.

**Dependencies:** E014, E015

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf) · [source 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E017 — Conditioning on successful outcomes

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** laptop.

**Question:** Can postselection create an apparent faster-than-light signal?

**Method:** Compare complete records with traces selected on the basis of future detector hits.

**Control:** Use a fixed sequence of independent transmitted bits and retain all failed trials.

**Acceptance criterion:** Report the difference between conditional and unconditional predictive information.

**Stopping rule:** An effect that appears only after postselection does not count as communication.

**Dependencies:** E015

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf) · [source 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E018 — Memory under partial observation

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** laptop.

**Question:** When does the visible process lose the Markov property?

**Method:** Compare first-return observation with fixed-interval sampling and with aggregation of multiple hidden states.

**Control:** Use a provably lumpable kernel.

**Acceptance criterion:** Compare conditional probabilities given one and two previous observations on a fixed holdout set.

**Stopping rule:** If memory is evident, choose an appropriate hidden-state, higher-order or semi-Markov model. Some processes with memory fall outside the semi-Markov class.

**Dependencies:** E013

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf) · [source 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E019 — Sensitivity of hidden durations to model parameters

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** laptop.

**Question:** Do predicted times become unstable near almost-absorbing states?

**Method:** Vary the return probability on a prespecified logarithmic grid and compare exact arithmetic with double precision.

**Control:** Invert small kernels using rational arithmetic.

**Acceptance criterion:** Report relative error, condition number and divergence together.

**Stopping rule:** Stop when the numerical results become unreliable. Do not infer extreme speeds from nearly singular matrix inversions.

**Dependencies:** E012, E013

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf) · [source 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)

### E020 — New predictions beyond standard probability theory

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** laptop.

**Question:** Does the trace hypothesis add testable information to an ordinary hidden-state model?

**Method:** Specify both models and their complexity penalties in advance. Generate predictions for a fixed independent dataset.

**Control:** Use a hidden Markov or semi-Markov baseline with the same number of parameters.

**Acceptance criterion:** Apply the prespecified likelihood or prediction-error criterion and report all negative outcomes.

**Stopping rule:** If the predictions agree, claim only that the representations are equivalent. Make no claim to a new law of nature.

**Dependencies:** E015, E018

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf) · [source 2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf)


## Research track 3 — Connections to quantum theory

### E021 — Explicit reconstruction of Born probabilities

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** laptop.

**Question:** Does the model derive quantum measurement probabilities or assume them as inputs?

**Method:** Write out every step from the axioms to a measurement probability in two dimensions. Flag each external quantum assumption.

**Control:** Use a classical probability vector and a standard qubit.

**Acceptance criterion:** Produce one quantitative prediction without implicitly invoking the rule under investigation.

**Stopping rule:** Classify an imported Born rule as a model assumption.

**Dependencies:** E015

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf)

### E022 — Double-slit phase dependence as a model test

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** laptop.

**Question:** Can the model produce interference beyond classical mixing?

**Method:** Predict phase-dependent two-path probabilities with one fixed set of parameters.

**Control:** Use a fully dephased control dataset.

**Acceptance criterion:** Predict the phase shift and fringe visibility at unseen phases within the specified error margin.

**Stopping rule:** Do not infer evidence of consciousness or faster-than-light transport from ordinary interference.

**Dependencies:** E021

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf)

### E023 — Comparison of CHSH bounds

**Status:** EXECUTED — model only. **Priority:** P0. **Resource class:** laptop.

**Question:** Which locality and independence assumptions does the model use?

**Method:** Enumerate local deterministic strategies and compare them with an explicit quantum channel.

**Control:** Use the local CHSH bound of 2 and the quantum reference value 2\*sqrt(2).

**Acceptance criterion:** Trace deviations to explicit model assumptions and rule out hidden leakage of measurement settings.

**Stopping rule:** A programmed PR box does not constitute a physical detector.

**Dependencies:** E021

**Scope limitation:** Executed only as a standard quantum-model control; E021 and the Hoffman-to-physics map remain OPEN.

**Output:** [results/quantum_baselines.json](../results/quantum_baselines.json), record `E023`.

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf)

### E024 — No-signalling test for local operations

**Status:** EXECUTED — model only. **Priority:** P0. **Resource class:** laptop.

**Question:** Can a local quantum operation change unconditional statistics elsewhere?

**Method:** Apply local unitary, measurement and loss channels to an entangled two-qubit state.

**Control:** Take the partial trace before the operation and retain all outcomes.

**Acceptance criterion:** Changing the local settings alters the remote marginal distribution by at most 1e-12.

**Stopping rule:** If the bound fails, first check complete positivity and trace preservation (CPTP), normalisation and conditioning.

**Dependencies:** E021

**Scope limitation:** Executed only as a standard quantum-model control; E021 and the Hoffman-to-physics map remain OPEN.

**Output:** [results/quantum_baselines.json](../results/quantum_baselines.json), record `E024`.

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf)

### E025 — Validity of quantum instruments

**Status:** EXECUTED — model only. **Priority:** P0. **Resource class:** laptop.

**Question:** Are the measurement maps completely positive and is their sum trace-preserving?

**Method:** For a small proposed interface, calculate the Choi eigenvalues. Multiply each Kraus operator on the left by its adjoint and sum the products.

**Control:** Use a valid depolarising channel and a deliberately invalid transpose map.

**Acceptance criterion:** Distinguish valid from invalid maps correctly within the specified tolerances.

**Stopping rule:** Do not base predictions on an unphysical map.

**Dependencies:** E021

**Scope limitation:** Executed only as a standard quantum-model control; E021 and the Hoffman-to-physics map remain OPEN.

**Output:** [results/quantum_baselines.json](../results/quantum_baselines.json), record `E025`.

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf)

### E026 — Energy conservation in self-measurement

**Status:** EXECUTED — model only. **Priority:** P0. **Resource class:** laptop.

**Question:** When does a quantum instrument preserve mean energy?

**Method:** Test dual-channel(H)=H for a given Hamiltonian. Include a noncommuting counterexample.

**Control:** Use an energy-preserving dephasing channel in the energy basis.

**Acceptance criterion:** Test Phi\*(H)=H for dephasing. Show that damping with gamma=0.37 gives Phi\*(H)=0.63H and subsystem energy 0.63E0. The total energy balance including the environment has not been evaluated and remains OPEN.

**Stopping rule:** Unitarity alone does not guarantee energy conservation.

**Dependencies:** E025

**Scope limitation:** This standard quantum control tested subsystem energy only. The total energy balance including the environment and a derivation from Hoffman’s theory remain unestablished.

**Output:** [results/quantum_baselines.json](../results/quantum_baselines.json), record `E026`.

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf)

### E027 — Unitary evolution of the full system and an open subsystem

**Status:** EXECUTED — model only. **Priority:** P1. **Resource class:** laptop.

**Question:** Can the interface be realised through unitary evolution of a system and its environment?

**Method:** Construct a small Stinespring dilation and trace out the environment.

**Control:** Apply the Kraus operators directly.

**Acceptance criterion:** The two states agree within 1e-12 and the resources supplied by the environment are explicit.

**Stopping rule:** Do not assume that a hidden environment comes at zero cost.

**Dependencies:** E025, E026

**Scope limitation:** Executed only as a standard quantum-model control; E021 and the Hoffman-to-physics map remain OPEN.

**Output:** [results/quantum_baselines.json](../results/quantum_baselines.json), record `E027`.

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf)

### E028 — Composition of quantum interfaces

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** laptop.

**Question:** Does composition preserve validity and the no-signalling property?

**Method:** Combine three valid instruments with memory registers and compare different orderings.

**Control:** Use the identity channel and individually validated components.

**Acceptance criterion:** The composite maps remain completely positive and trace-preserving (CPTP), and the unconditional marginals remain correct.

**Stopping rule:** On failure, reject only the composition rule involved.

**Dependencies:** E024, E025, E027

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf)

### E029 — Thermodynamic accounting for the controller

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** laptop.

**Question:** Does the apparent gain require memory resets, work or a non-equilibrium reservoir?

**Method:** Include a controller, memory and a heat bath in a small intervention on a trace model.

**Control:** Use a closed cycle and a control with the actuator switched off.

**Acceptance criterion:** Account for the entire cycle, with all auxiliary resources in the same initial and final states.

**Stopping rule:** Count any residual energy in the controller as a cost. Do not treat it as free propulsion.

**Dependencies:** E016, E026

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf)

### E030 — Testing a quantum interface prediction on held-out data

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** laptop.

**Question:** Does the proposed interface make predictions distinct from standard open quantum system dynamics?

**Method:** Choose one distinguishing prediction in advance. Evaluate it on simulated null data and on independent measurements if available.

**Control:** Use a standard quantum instrument model of equal complexity.

**Acceptance criterion:** Preregister the effect size and uncertainty. Exclude subgroups chosen after the analysis.

**Stopping rule:** Without a distinguishing prediction, the proposal remains an interpretive framework.

**Dependencies:** E024, E026, E028

**Primary sources:** [source 1](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf)


## Research track 4 — Positive geometry and scattering amplitudes

### E031 — Mapping Markov cells to decorated permutations

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Is the proposed combinatorial mapping reproducible and complete?

**Method:** Enumerate the vertices of small Markov polytopes and publish the exact mapping rule.

**Control:** Check the 2-state and 3-state cases by hand.

**Acceptance criterion:** Each input yields a reproducible output. Document any missing or many-to-one mappings explicitly.

**Stopping rule:** A correspondence between diagrams alone does not predict an amplitude.

**Dependencies:** E003

**Primary sources:** [source 1](https://www.mdpi.com/1099-4300/25/1/129) · [source 2](https://arxiv.org/abs/1312.2007)

### E032 — Positive geometry and its boundaries

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** workstation.

**Question:** Does the mapping respect the correct boundaries of the positive Grassmannian?

**Method:** Compute minors and transitions between boundary strata in low dimensions.

**Control:** Use known positive matrices and a deliberately negative minor.

**Acceptance criterion:** Positivity, rank and boundary codimension are consistent.

**Stopping rule:** Do not use fitting to conceal negative or missing minors.

**Dependencies:** E031

**Primary sources:** [source 1](https://www.mdpi.com/1099-4300/25/1/129) · [source 2](https://arxiv.org/abs/1312.2007)

### E033 — Calculation of a four-point amplitude

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Does the agent mapping yield a complete amplitude, including its weights?

**Method:** Calculate one selected four-point process, including the kinematics and canonical form.

**Control:** Use an existing independent amplitude from the same theoretical sector.

**Acceptance criterion:** Obtain exact symbolic agreement or agreement within a prespecified numerical tolerance.

**Stopping rule:** Make no physical claim if normalisation, spin or momentum is missing.

**Dependencies:** E031, E032

**Primary sources:** [source 1](https://www.mdpi.com/1099-4300/25/1/129) · [source 2](https://arxiv.org/abs/1312.2007)

### E034 — Five-point prediction without refitting

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** workstation.

**Question:** Does the four-point construction generalise?

**Method:** Fix the parameters from E033 and calculate a five-point case.

**Control:** Perform an independent standard calculation.

**Acceptance criterion:** Obtain agreement at unseen kinematic points without additional fit parameters.

**Stopping rule:** If the model needs extra degrees of freedom, report its complexity first.

**Dependencies:** E033

**Primary sources:** [source 1](https://www.mdpi.com/1099-4300/25/1/129) · [source 2](https://arxiv.org/abs/1312.2007)

### E035 — Factorisation and unitarity

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Does the candidate amplitude have the correct residues at physical poles?

**Method:** Take factorisation limits in low dimensions and compare the residues with products of lower-point amplitudes.

**Control:** Use a known pole and an incorrect amplitude with a controlled deformation.

**Acceptance criterion:** All preselected residues agree and no unphysical poles appear.

**Stopping rule:** Reject a geometry that yields incorrect poles regardless of its mathematical appeal.

**Dependencies:** E033, E034

**Primary sources:** [source 1](https://www.mdpi.com/1099-4300/25/1/129) · [source 2](https://arxiv.org/abs/1312.2007)

### E036 — Lorentz symmetry of the projection

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Are the predictions independent of the choice of inertial frame?

**Method:** Transform the same kinematic configurations and compare invariants.

**Control:** Use a known Lorentz-invariant amplitude.

**Acceptance criterion:** Differences remain below the prespecified precision threshold across a fixed grid of boosts.

**Stopping rule:** Identify any preferred frame as an additional testable assumption.

**Dependencies:** E033

**Primary sources:** [source 1](https://www.mdpi.com/1099-4300/25/1/129) · [source 2](https://arxiv.org/abs/1312.2007)

### E037 — Locality of commutators of observables

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Does the new description recover standard microcausality where it has been tested?

**Method:** Construct observables from the projection and compute their commutators at spacelike separation in a restricted sector.

**Control:** Use a local free field as the reference.

**Acceptance criterion:** The commutators vanish where required and the domain of validity is explicit.

**Stopping rule:** Do not infer general causality from agreement in scattering probabilities alone.

**Dependencies:** E035, E036

**Primary sources:** [source 1](https://www.mdpi.com/1099-4300/25/1/129) · [source 2](https://arxiv.org/abs/1312.2007)

### E038 — Reconstructing distances from relationships

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** workstation.

**Question:** Does the model yield robust, measurable distances independent of an arbitrary layout?

**Method:** Reconstruct low-dimensional distance matrices from predefined correlations or commute times.

**Control:** Use a known lattice, label permutations and noise-based null models.

**Acceptance criterion:** Quantify geometric errors on held-out data and invariance under relabelling.

**Stopping rule:** Express graph distances in metres only after calibration under E015.

**Dependencies:** E009, E015, E031

**Primary sources:** [source 1](https://www.mdpi.com/1099-4300/25/1/129) · [source 2](https://arxiv.org/abs/1312.2007)

### E039 — Control of a hidden connection

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Can one permitted local intervention create a new effective connection?

**Method:** Specify the energy cost and a controller that can be implemented. Compare the original and modified graphs.

**Control:** Exclude global rewrites and count every step of the underlying clock.

**Acceptance criterion:** Describe the dynamics that create the connection, quantify the resource costs and predict the output.

**Stopping rule:** Without an actuator or a local formation process, the change remains a graph operation.

**Dependencies:** E016, E029, E037, E038

**Primary sources:** [source 1](https://www.mdpi.com/1099-4300/25/1/129) · [source 2](https://arxiv.org/abs/1312.2007)

### E040 — Identifiability and new physics

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Can experiments distinguish between different ontologies?

**Method:** Search for parameter degeneracies and apply likelihood profiling to a fixed scattering dataset.

**Control:** Use the standard theory and a permuted dataset.

**Acceptance criterion:** One predefined distinguishing effect survives adjustment for complexity and uncertainty.

**Stopping rule:** Identical observable predictions provide no new route to propulsion.

**Dependencies:** E034, E036, E037

**Primary sources:** [source 1](https://www.mdpi.com/1099-4300/25/1/129) · [source 2](https://arxiv.org/abs/1312.2007)


## Research track 5 — Alternatives to a classical spacetime description

### E041 — Local control of tensor network geometry

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** workstation.

**Question:** Does a controllable boundary interaction change the reconstructed bulk distance?

**Method:** Use a small tensor network with an explicit Hamiltonian and clock. Vary only local couplings.

**Control:** Use the unchanged network and ordinary local propagation of excitations.

**Acceptance criterion:** Measure the distance effect separately from the work and channel costs.

**Stopping rule:** A reconstructed bulk distance has no established interpretation as a distance for space travel.

**Dependencies:** E015, E024, E029

**Primary sources:** [source 1](https://arxiv.org/abs/1005.3035)

### E042 — Causal sets and propagation

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** workstation.

**Question:** Does an emergent lattice preserve locality under refinement?

**Method:** Simulate a small causal set, calculate the retarded propagator and estimate the dimension.

**Control:** Use a known sprinkling in Minkowski spacetime and an explicitly acausal edge.

**Acceptance criterion:** The light-cone structure and scaling behaviour fall within prespecified bounds.

**Stopping rule:** Do not interpret discretisation errors as faster-than-light signals.

**Dependencies:** E010, E015

**Primary sources:** [source 1](https://doi.org/10.1103/PhysRevLett.59.521)

### E043 — Emergent geometry and dispersion

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** workstation.

**Question:** Does the chosen discrete model predict an observable dependence of speed on energy?

**Method:** Fix one dynamical model, derive the dispersion relation and compare it with the continuum limit.

**Control:** Check lattice artefacts at three resolutions.

**Acceptance criterion:** State the units and limiting behaviour of the deviation and compare it with existing observational bounds.

**Stopping rule:** Avoid universal conclusions from a single discretisation.

**Dependencies:** E015, E042

**Primary sources:** [source 1](https://arxiv.org/abs/hep-th/0105267)

### E044 — Analogue horizons and the light front

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Does an apparently superluminal group velocity in an analogue system transmit new information?

**Method:** Simulate a causally filtered pulse with a finite rise time and new information randomised in advance. Do not assume both a strict bandwidth limit and a sharp new wavefront.

**Control:** Use a peak shift carrying no new information and a causal response kernel.

**Acceptance criterion:** Record wavefront arrival, peak time and detector latency separately.

**Stopping rule:** An earlier pulse peak does not establish faster-than-light transmission.

**Dependencies:** E017, E024

**Primary sources:** [source 1](https://www.nature.com/articles/nature02016)

### E045 — The GJW channel including its boundary interaction

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Does traversability depend on an explicit coupling that itself counts as a resource?

**Method:** Reproduce a minimal double-trace model. Compare the coupling switched on and off, accounting for all communication resources.

**Control:** Use uncoupled boundaries and explicitly account for the latency of the coupling.

**Acceptance criterion:** Report the transfer and all causal infrastructure required.

**Stopping rule:** Do not claim that entanglement alone opens a faster-than-light channel.

**Dependencies:** E024, E029

**Primary sources:** [source 1](https://arxiv.org/abs/1608.05687)

### E046 — Wormhole backreaction from the signal

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** workstation.

**Question:** How much information can an idealised traversable wormhole carry before the signal’s own gravitational effect closes it?

**Method:** Vary the signal energy in a specified semiclassical model and calculate the backreaction.

**Control:** Use the test-particle limit.

**Acceptance criterion:** Report the capacity and stability threshold with uncertainties and the domain of validity.

**Stopping rule:** Stop at the limits of the semiclassical approximation. Do not extrapolate to macroscopic scales.

**Dependencies:** E045

**Primary sources:** [source 1](https://arxiv.org/abs/1608.05687)

### E047 — Time offset between wormhole mouths

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** workstation.

**Question:** Can a route keep the clocks in agreement without forming a closed causal loop?

**Method:** Integrate proper time along both mouth trajectories and search for return loops.

**Control:** Use synchronised, stationary mouths.

**Acceptance criterion:** The clocks differ only slightly and the predefined causal loop is absent from the model.

**Stopping rule:** Any requirement to position a mouth in advance remains a mission constraint.

**Dependencies:** E045

**Primary sources:** [source 1](https://doi.org/10.1103/PhysRevLett.61.1446)

### E048 — From an AdS model to our universe

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Which assumptions fail when the known boundary construction changes?

**Method:** List the boundary conditions, external coupling and matter content. Test one specific asymptotically flat variant.

**Control:** Reproduce the original AdS case.

**Acceptance criterion:** Provide either an explicit new solution or a documented obstruction.

**Stopping rule:** Do not extrapolate an AdS duality to a buildable spacecraft.

**Dependencies:** E045, E046

**Primary sources:** [source 1](https://arxiv.org/abs/1608.05687)

### E049 — An extra dimension as a shorter route

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** workstation.

**Question:** Does a precisely defined bulk geometry yield an observable causal shortcut?

**Method:** For one model, compute the bulk and brane geodesics, determine the source conditions and compare the clocks.

**Control:** Use the same geometry without the extra-dimensional deformation.

**Acceptance criterion:** Report arrival time including entry and exit, specify material requirements and account for existing constraints.

**Stopping rule:** A bulk that cannot be detected or controlled remains a theoretical scenario.

**Dependencies:** E015, E036

**Primary sources:** [source 1](https://arxiv.org/abs/hep-ph/9910235)

### E050 — Modified gravity and hidden instabilities

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Does the model merely shift negative energy into a pathological extra field?

**Method:** Choose one explicit action. Determine the signs of the kinetic terms, the characteristics and the linear perturbations.

**Control:** Use a well-behaved general relativity limit and a variant with a known ghost.

**Acceptance criterion:** Rule out ghost and gradient instabilities below the cutoff and satisfy the constraints and observational bounds.

**Stopping rule:** Reject an effective negative source if its dynamics are pathological.

**Dependencies:** E036

**Primary sources:** [source 1](https://arxiv.org/abs/2105.03079)


## Research track 6 — Warp geometry and energy conditions

### E051 — The Alcubierre metric and flat spacetime

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** laptop.

**Question:** Does an independent calculation reproduce the curvature and stress of the selected bubble?

**Method:** Calculate the Einstein tensor and the flat limit for the same normalised shape function.

**Control:** Zero velocity and a spatially constant shift must each yield flat spacetime.

**Acceptance criterion:** The analytical components, dimensions and numerical limits agree within the prespecified error margin.

**Stopping rule:** Stop if there is an error in a sign, a unit or the flat limit. Correct it before scanning energy values.

**Dependencies:** No prior experiment required.

**Primary sources:** [source 1](https://arxiv.org/abs/gr-qc/0009013) · [source 2](https://arxiv.org/html/2105.03079v2)

### E052 — Natário geometry without volume expansion

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** laptop.

**Question:** Does the proposed transport persist when the expansion scalar vanishes?

**Method:** Reproduce a divergence-free shift and compare the curvature, null curves and stress with those of the Alcubierre geometry.

**Control:** Use a shift that gives flat spacetime and an identical outer boundary. Match the physical trajectory conditions.

**Acceptance criterion:** Verify zero expansion and the other geometric diagnostics separately. Report the energy deficit explicitly.

**Stopping rule:** Stop if coordinate speed alone or an incorrect expansion formula explains the difference.

**Dependencies:** E051

**Primary sources:** [source 1](https://arxiv.org/abs/gr-qc/0110086) · [source 2](https://arxiv.org/html/2105.03079v2)

### E053 — Independent recalculation of the W1 integral

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Can an independently constructed quadrature reproduce the existing W1 result?

**Method:** First fix the source parameters, integrand and units. Compare adaptive quadrature with a second method.

**Control:** Use a simple analytical limit and progressively enlarge the integration domain.

**Acceptance criterion:** Obtain the same integral with a convergence bound and verifiable provenance for every parameter.

**Stopping rule:** Keep this study on HOLD until the exact source parameters, protocol and previous W1 result are established.

**Dependencies:** E051

**Primary sources:** [source 1](https://arxiv.org/abs/gr-qc/0009013) · [source 2](https://arxiv.org/html/2602.18023v6)

### E054 — Positive energy for a single observer

**Status:** EXECUTED — model only. **Priority:** P0. **Resource class:** laptop.

**Question:** Does a positive T00 suffice to establish the weak energy condition?

**Method:** Evaluate T(u,u) for diag(1,-2,0,0), a boost of 0.8c and a null vector.

**Control:** The observer at rest measures positive energy. Use the same tensor for every comparison.

**Acceptance criterion:** The model gives a rest-frame energy of 1, a boosted energy of -0.7777778 and a null contraction of -1. Make no claim about a fabricated material.

**Stopping rule:** Reject any physical energy claim based solely on a single favourable observer.

**Dependencies:** No prior experiment required.

**Output:** [results/physics_baseline_results.json](../results/physics_baseline_results.json), record `/energy_condition_counterexample`.

**Primary sources:** [source 1](https://arxiv.org/html/2105.03079v2) · [source 2](https://arxiv.org/html/2602.18023v6)

### E055 — Scaling of energy requirements with speed

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** laptop.

**Question:** How does negative energy change when only the speed of a fixed profile varies?

**Method:** Vary the speed while keeping the shape, wall thickness, units and integration boundary fixed.

**Control:** Use zero speed and two independently calculated pairs of speeds.

**Acceptance criterion:** Confirm the expected scaling law or report a reproducible deviation and its cause.

**Stopping rule:** Stop the comparison if the profile, volume or clock changes without being accounted for.

**Dependencies:** E051, E053

**Primary sources:** [source 1](https://arxiv.org/html/2602.18023v6)

### E056 — The disputed Fuchs shell and the TOV equation

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Does the published shell construction satisfy all the stated Einstein and matter equations?

**Method:** Independently implement the Fuchs construction and the critique by Barzegar, Buchert and Vigneron. Compare tensor residuals.

**Control:** Use a known spherical solution with the same conventions and boundary conditions.

**Acceptance criterion:** Use residuals and numerical refinement to determine which parts can be reproduced. A preprint critique alone does not establish a refutation.

**Stopping rule:** Suspend claims of positive energy or practical feasibility if residuals remain unexplained or assumptions differ.

**Dependencies:** E051, E054

**Primary sources:** [source 1](https://arxiv.org/html/2405.02709v1) · [source 2](https://arxiv.org/html/2602.16495v1)

### E057 — Separating coordinate effects from physical acceleration

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** laptop.

**Question:** Does a proposed spacetime shortcut disappear in a coordinate-independent comparison?

**Method:** Transform the same geometry and calculate curvature invariants and elapsed proper time between the same endpoint events.

**Control:** Represent flat spacetime in nonstandard coordinates.

**Acceptance criterion:** All invariants remain unchanged. A shortcut claim requires a measurable improvement in arrival time.

**Stopping rule:** Stop if the claim rests solely on a coordinate speed.

**Dependencies:** E051

**Primary sources:** [source 1](https://arxiv.org/abs/gr-qc/9805003) · [source 2](https://arxiv.org/html/2602.16495v1)

### E058 — Causal feasibility of bubble formation

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** laptop.

**Question:** Can the required initial and boundary data be set without influence from the future?

**Method:** Construct the causal diagram and test whether the preparation region can reach the entire required source region.

**Control:** Distinguish a pre-existing bubble from one formed in initially flat spacetime.

**Acceptance criterion:** Every necessary intervention has a permissible causal history.

**Stopping rule:** Drop the claim of onboard formation if part of the solution must already be in place beyond the vehicle’s reach.

**Dependencies:** E057

**Primary sources:** [source 1](https://arxiv.org/abs/gr-qc/9702049) · [source 2](https://arxiv.org/html/2602.16495v1)

### E059 — Reachability of the front wall

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** laptop.

**Question:** Can the passenger compartment retain control of the bubble wall?

**Method:** Integrate the paths of light signals from the centre during the transition from subluminal to superluminal motion.

**Control:** Use a subluminal profile with the same wall shape.

**Acceptance criterion:** Provide a reachability map showing the horizon location and specify all external infrastructure.

**Stopping rule:** Withdraw the claim of fully autonomous control if any actuator region is unreachable.

**Dependencies:** E051, E058

**Primary sources:** [source 1](https://arxiv.org/abs/gr-qc/9702049) · [source 2](https://arxiv.org/abs/0904.0141)

### E060 — Additional stress during acceleration

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** workstation.

**Question:** What additional stress arises when a constant-velocity solution undergoes acceleration?

**Method:** Calculate all time derivatives for a smooth acceleration trajectory and compare the source with the constant-velocity source.

**Control:** Recover the identical solution at zero acceleration.

**Acceptance criterion:** Show the complete tensor and energy flux. Retain all extra terms through coordinate changes.

**Stopping rule:** Stop if constant-velocity results are reused without a fresh source analysis.

**Dependencies:** E051, E056

**Primary sources:** [source 1](https://arxiv.org/html/2405.02709v1) · [source 2](https://arxiv.org/html/2602.16495v1)


## Research track 7 — Physical sources and quantum energy bounds

### E061 — Casimir apparatus including the support structure

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** expert_lab.

**Question:** What is the total gravitational source of a Casimir apparatus?

**Method:** Model the plates, support stresses, electromagnetic field and preparation work together.

**Control:** Use the same empty mechanical assembly and vary the plate separation.

**Acceptance criterion:** Provide a complete stress-energy balance and a predicted observable with uncertainty. Identify the local negative contribution separately.

**Stopping rule:** Do not extrapolate to warp geometries if the plates, supports or required work are missing.

**Dependencies:** E054, E065

**Primary sources:** [source 1](https://arxiv.org/abs/gr-qc/9702026) · [source 2](https://arxiv.org/abs/1807.04726)

### E062 — A squeezed quantum state with pump controls

**Status:** PROPOSED — not yet run. **Priority:** P2. **Resource class:** expert_lab.

**Question:** Can a prepared state reproducibly yield the predicted local contribution of negative energy?

**Method:** Design a phase-sensitive measurement with otherwise identical pump-off and classical-field controls.

**Control:** Switch off the pump, randomise the phase and match the mean classical power in the respective controls.

**Acceptance criterion:** Reproduce the field statistics and total pump work. Draw no gravitational or faster-than-light conclusions from optical squeezing alone.

**Stopping rule:** Stop if postselection or a detector artefact accounts for the effect.

**Dependencies:** E065

**Primary sources:** [source 1](https://arxiv.org/abs/gr-qc/9702026) · [source 2](https://arxiv.org/abs/gr-qc/0209036)

### E063 — A Maxwell source for the Natário tensor

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** laptop.

**Question:** Can classical electromagnetic fields alone generate the required tensor structure?

**Method:** Compare the tensor trace, eigenvalues and Maxwell constraints with the target geometry. Include plasma only as an explicit model component.

**Control:** Use a known electromagnetic stress tensor in flat spacetime.

**Acceptance criterion:** Match all components and satisfy the matter equations. Apply the tracelessness of the Maxwell tensor correctly.

**Stopping rule:** Withdraw the purely electromagnetic claim if the trace is incompatible or matter dynamics are missing.

**Dependencies:** E051, E054

**Primary sources:** [source 1](https://arxiv.org/abs/2006.07125) · [source 2](https://arxiv.org/html/2105.03079v2)

### E064 — Quantum stress fluctuations and mean stress

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** workstation.

**Question:** Is a metric based only on mean stress a valid approximation?

**Method:** Calculate the variance and correlation functions for the candidate field state using the specified sampling procedure.

**Control:** Use a vacuum reference and the same smearing function.

**Acceptance criterion:** Quantify the range in which fluctuations remain manageable. Leave the outcome unresolved outside that range.

**Stopping rule:** Do not claim semiclassical certainty if unaccounted fluctuation terms are of comparable magnitude.

**Dependencies:** E065

**Primary sources:** [source 1](https://arxiv.org/abs/0904.0141) · [source 2](https://arxiv.org/abs/gr-qc/0209036)

### E065 — Domain of validity of quantum energy bounds

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** laptop.

**Question:** Does the chosen quantum inequality apply to the field, trajectory and sampling procedure?

**Method:** Specify the dimension, mass, coupling, state, boundary conditions and local curvature scale for each candidate.

**Control:** Use published flat-spacetime examples with known bounds.

**Acceptance criterion:** Check that each bound’s assumptions hold. Explicitly label cases outside those assumptions as unproved.

**Stopping rule:** Do not use an inequality outside its domain to rule out or exempt a case.

**Dependencies:** No prior experiment required.

**Primary sources:** [source 1](https://arxiv.org/abs/gr-qc/9702026) · [source 2](https://arxiv.org/abs/gr-qc/0209036)

### E066 — Compensation for negative energy pulses

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** laptop.

**Question:** How much positive energy must compensate for the selected negative pulse?

**Method:** Reproduce the quantum interest model while varying pulse separation and amplitude.

**Control:** Use a positive pulse and an energy-neutral reference with identical sampling.

**Acceptance criterion:** Include compensation and preparation costs in the accounting for the full pulse sequence.

**Stopping rule:** Withdraw claims of free energy or an isolated pulse if the calculation omits compensation.

**Dependencies:** E065

**Primary sources:** [source 1](https://arxiv.org/abs/gr-qc/9901074)

### E067 — Lorentz transformations of a matter source

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** laptop.

**Question:** Does the candidate source describe the same physical matter in other local rest frames?

**Method:** Transform the full field and matter tensors, current and equation of state together.

**Control:** Use a known perfect fluid and an electromagnetic field.

**Acceptance criterion:** Conservation laws and statements about observer measurements remain valid under a consistent transformation.

**Stopping rule:** Stop if the calculation mixes covariant, contravariant or orthonormal components.

**Dependencies:** E054, E063

**Primary sources:** [source 1](https://arxiv.org/html/2105.03079v2) · [source 2](https://arxiv.org/html/2602.16495v1)

### E068 — Null and timelike sampling

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** laptop.

**Question:** Is a bound being applied to the wrong observer trajectory?

**Method:** In the specified scalar field, evaluate the same stress using null and timelike smearing procedures.

**Control:** Use the explicitly contrasting examples in the published work.

**Acceptance criterion:** Account for the difference through the correct trajectory and sampling. Limit the conclusion to this field model.

**Stopping rule:** Do not claim a universal bound on negativity if the proof covers only one sampling case.

**Dependencies:** E065

**Primary sources:** [source 1](https://arxiv.org/abs/gr-qc/0209036)

### E069 — Retarded response to the source

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Does the predicted geometry respond only once the physical source can change?

**Method:** Model the source, field and detector with causal, retarded boundary conditions.

**Control:** Switch off the source and introduce a delay in the source modulation in separate controls.

**Acceptance criterion:** In the absence of an explicit new theory, the model predicts no measurable response before the causal front from the source arrives.

**Stopping rule:** Stop if the calculation implicitly uses advanced boundary conditions or future source data.

**Dependencies:** E063, E067

**Primary sources:** [source 1](https://arxiv.org/html/2602.16495v1) · [source 2](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.70.1895)

### E070 — Inverse search for physically realisable matter

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Can one explicit matter state supply all required stress components simultaneously?

**Method:** Solve the source equations under physical constitutive constraints while jointly evaluating the Einstein equation residuals.

**Control:** Use a known feasible matter solution and an arbitrary infeasible target tensor.

**Acceptance criterion:** Provide a complete source solution or a reproducible certificate of infeasibility. A freely assigned tensor is insufficient.

**Stopping rule:** Stop optimisation if matter equations are missing or source parameters are unbounded.

**Dependencies:** E063, E065, E067

**Primary sources:** [source 1](https://arxiv.org/abs/2006.07125) · [source 2](https://arxiv.org/html/2602.16495v1)


## Research track 8 — Dynamics, stability and control

### E071 — Constraint preservation during evolution

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Do the Einstein constraints remain satisfied as the candidate moves?

**Method:** Evolve data that satisfy the constraints and track Hamiltonian and momentum constraint residuals as the grid is refined.

**Control:** Run a known stable general relativity test case on the same solver.

**Acceptance criterion:** The residuals converge as expected and stay within the prespecified error bound.

**Stopping rule:** Suspend physical interpretation as soon as constraint errors approach the magnitude of the signal.

**Dependencies:** E051, E070

**Primary sources:** [source 1](https://arxiv.org/html/2602.16495v1) · [source 2](https://arxiv.org/abs/2406.02466)

### E072 — Formation from specified initial fields

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Does the candidate actually form from the stated initial fields under finite control inputs?

**Method:** Solve the coupled matter and curvature equations forward in time from the registered initial state.

**Control:** Use the same initial state with no control input and with the control input reversed.

**Acceptance criterion:** The target geometry emerges from the evolution, and the source and field balances converge.

**Stopping rule:** Stop if the target metric is prescribed at every future time instead of being predicted by the model.

**Dependencies:** E058, E069, E070, E071

**Primary sources:** [source 1](https://arxiv.org/html/2602.16495v1) · [source 2](https://arxiv.org/abs/2406.02466)

### E073 — Response to a physical actuator

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** expert_lab.

**Question:** Does a feasible intervention change the intended measurable geometric quantity?

**Method:** Calculate the response of a local clock, gravitational lensing or geodesic deviation to a change in source setting.

**Control:** Use a sham intervention with matched dissipation and randomise intervention times.

**Acceptance criterion:** The prespecified response can be distinguished from electromagnetic and thermal disturbances.

**Stopping rule:** Stop if only an abstract parameter changes and no feasible control action exists.

**Dependencies:** E069, E070, E072

**Primary sources:** [source 1](https://arxiv.org/html/2602.16495v1)

### E074 — Steering and momentum balance

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** workstation.

**Question:** Can a complete candidate system change direction without a hidden momentum source?

**Method:** Calculate trajectories, stress and outgoing flux during a finite steering manoeuvre.

**Control:** Use a straight trajectory with the same energy and symmetric emission.

**Acceptance criterion:** Account for every change in momentum through matter and radiation fluxes or an explicitly demonstrated new mechanism.

**Stopping rule:** Withdraw any claim of reactionless steering if the momentum accounting is incomplete.

**Dependencies:** E060, E071

**Primary sources:** [source 1](https://arxiv.org/abs/2606.22531v4) · [source 2](https://arxiv.org/abs/2102.06824)

### E075 — Classical stability of the source and wall

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Does a small permitted disturbance grow throughout the trajectory?

**Method:** Calculate the modes, then simulate nonlinear evolution for several perturbations and wall models.

**Control:** Use an unperturbed reference and known stable and unstable test cases.

**Acceptance criterion:** Explicitly bound the stability region and specify the timescale, norm and material model.

**Stopping rule:** Do not claim stability from a single unchanging plot or a single radial mode.

**Dependencies:** E070, E071

**Primary sources:** [source 1](https://arxiv.org/abs/2606.22531v4) · [source 2](https://arxiv.org/abs/2406.02466)

### E076 — Backreaction of the crew and source

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** workstation.

**Question:** Does the geometry persist when the payload and finite source response are included?

**Method:** Include payload stress and material response self-consistently. Compare the result with the test-particle approximation.

**Control:** Use a zero-mass payload and a controlled small-payload limit.

**Acceptance criterion:** Report the range of validity of the approximation and any deviations from the ideal passenger cavity.

**Stopping rule:** Stop scaling up if backreaction is at least as large as the permitted design error.

**Dependencies:** E070, E071, E075

**Primary sources:** [source 1](https://arxiv.org/html/2405.02709v1) · [source 2](https://arxiv.org/html/2602.16495v1)

### E077 — Quantum instability at the horizon

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Does the dynamic bubble reproduce the predicted growth in quantum stress?

**Method:** Repeat the published simplified calculation of the renormalised stress-energy tensor (RSET) using the same state and formation history.

**Control:** Use a subluminal geometry and a static or horizon-free reference.

**Acceptance criterion:** Reproduce the known growth. Any proposed way to avoid it must specify the changed assumptions and provide a new calculation.

**Stopping rule:** Do not extrapolate beyond the range of validity of the semiclassical approximation.

**Dependencies:** E059, E064, E071

**Primary sources:** [source 1](https://arxiv.org/abs/0904.0141)

### E078 — Controlled shutdown of the geometry

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Can the candidate shut down without a singular spike in the source or radiation?

**Method:** Evolve several smooth shutdown profiles with identical initial and final states.

**Control:** Use abrupt shutdown as an undesirable reference and include a no-intervention control.

**Acceptance criterion:** Curvature, stress and energy flux remain bounded under prespecified conditions.

**Stopping rule:** Stop if the calculation ends before the system has discharged its energy or accumulated radiation.

**Dependencies:** E071, E075, E077

**Primary sources:** [source 1](https://arxiv.org/abs/2406.02466) · [source 2](https://arxiv.org/abs/0904.0141)

### E079 — Complete radiation energy budget

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Does the energy budget balance when all incoming and outgoing radiation is included?

**Method:** Integrate matter, field and radiation fluxes across the entire boundary over one cycle.

**Control:** Use a known conservative reference and two independently chosen enclosing boundaries.

**Acceptance criterion:** The balance closes within numerical uncertainty. Treat the integral over a spatial slice separately from ADM and Bondi energies.

**Stopping rule:** Withhold efficiency figures if boundary terms are missing or energy is counted twice.

**Dependencies:** E071, E074, E078

**Primary sources:** [source 1](https://arxiv.org/html/2602.16495v1) · [source 2](https://arxiv.org/abs/2606.22531v4)

### E080 — Photon propulsion as a causal baseline

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** laptop.

**Question:** What fuel requirements and clock readings follow from the explicit subluminal recoil shell model?

**Method:** Reproduce the current v4 mass ratio and a bounded steering manoeuvre.

**Control:** Use zero acceleration and matching initial and final velocities.

**Acceptance criterion:** Report the fuel law and the unresolved stability limitation accurately. Retain the subluminal classification.

**Stopping rule:** Stop if claims from older manuscripts are mixed with the revised v4.

**Dependencies:** E074, E079

**Primary sources:** [source 1](https://arxiv.org/abs/2606.22531v4)


## Research track 9 — Metrology, calibration and falsification

### E081 — Calibration of independent clocks

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** expert_lab.

**Question:** Can the measurement protocol distinguish actual travel time from synchronisation errors and drift?

**Method:** Design a closed round-trip measurement with independent clocks and injected timing errors.

**Control:** Use known delays, channel reversal and clock drift introduced under blinded conditions.

**Acceptance criterion:** The prespecified error bound accounts for every traceable contribution to timing and delay.

**Stopping rule:** Rule out any faster-than-light interpretation if a time reference is missing or a device delay has not been estimated.

**Dependencies:** No prior experiment required.

**Primary sources:** [source 1](https://arxiv.org/abs/gr-qc/9805003) · [source 2](https://arxiv.org/abs/gr-qc/0009013)

### E082 — Unpredictable bits and no-signalling

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** expert_lab.

**Question:** Can the receiver recover a newly chosen remote bit before a classical signal arrives?

**Method:** Design a blinded bit test without postselection. Fix the decoder and analysis protocol in advance.

**Control:** Use a disconnected source, a delayed classical message and swapped settings.

**Acceptance criterion:** Report a null result or an independently replicated anomaly with leakage channels closed. An anomaly alone does not establish vehicle feasibility.

**Stopping rule:** Stop if the analysis selects outcomes received later, shares a random seed across sites or relies on hidden communication.

**Dependencies:** E069, E081

**Primary sources:** [source 1](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.70.1895)

### E083 — Interferometer with a thermal sham source

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** expert_lab.

**Question:** Can a phase shift be distinguished from heat, vibration and electromagnetic coupling?

**Method:** Design a source modulation scheme and a thermally and electrically matched sham source. Blind the order of presentation.

**Control:** Rotate the source, match power, vary vacuum or pressure conditions and swap interferometer arms.

**Acceptance criterion:** The predicted gravitational signature survives the prespecified nuisance models and an independent measurement.

**Stopping rule:** Abandon the geometric interpretation if conventional disturbances explain the entire response.

**Dependencies:** E073, E081

**Primary sources:** [source 1](https://arxiv.org/html/2602.16495v1)

### E084 — Detectability of the predicted gravitational signature

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** expert_lab.

**Question:** Does the candidate effect exceed a realistic estimate of total measurement uncertainty?

**Method:** Translate the source solution into a measurable change in clock readings, force or phase and prepare an uncertainty budget.

**Control:** Use a known gravitational calibration source and a null source.

**Acceptance criterion:** Specify the required sensitivity and how to distinguish alternative explanations before selecting hardware.

**Stopping rule:** Stop construction if the expected effect is unspecified or smaller than the total uncertainty.

**Dependencies:** E070, E073, E081

**Primary sources:** [source 1](https://arxiv.org/html/2602.16495v1) · [source 2](https://arxiv.org/abs/gr-qc/0009013)

### E085 — Blinded veto test for environmental effects

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** laptop.

**Question:** Can environmental conditions and the measurement chain produce the apparent effect?

**Method:** Inject controlled variations in temperature, vibration, pressure and timing into a simulated measurement chain.

**Control:** Conceal the injection labels and use an independent analysis team.

**Acceptance criterion:** Detect the prespecified artefacts without systematically removing genuine calibration signals.

**Stopping rule:** Do not interpret data without recorded environmental monitoring channels.

**Dependencies:** E081, E084

**Primary sources:** [source 1](https://arxiv.org/html/2602.16495v1)

### E086 — Correlation and controllable transmission

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** laptop.

**Question:** Can a statistical correlation actually carry a freely chosen message?

**Method:** Compare joint correlations with the receiver’s marginal distributions and blinded message decoding.

**Control:** Use a common cause without direct coupling and a genuine classical link.

**Acceptance criterion:** Report channel capacity separately from correlation strength. Entanglement alone does not establish message transmission.

**Stopping rule:** Withdraw any faster-than-light claim that depends on merging datasets after the event.

**Dependencies:** E082

**Primary sources:** [source 1](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.70.1895)

### E087 — Pulse fronts and shifted peaks

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** laptop.

**Question:** Does only the pulse peak shift, or does new information also arrive earlier?

**Method:** Simulate a causal dispersive channel with unexpected modulation of the wavefront and detection of the peak.

**Control:** Use a vacuum reference, matched bandwidths and identical threshold rules.

**Acceptance criterion:** Report wavefront arrival, peak time and decoder performance separately. Make the causality of the response kernel explicit.

**Stopping rule:** Do not infer faster-than-light transmission from group or peak velocity alone.

**Dependencies:** E081, E086

**Primary sources:** [source 1](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.70.1895) · [source 2](https://arxiv.org/abs/gr-qc/9805003)

### E088 — Independent tensor calculations by two methods

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Are the observed effects independent of implementation and convention errors?

**Method:** Compare an analytical calculation in Cartesian coordinates with an independent automatic differentiation calculation at fixed test points.

**Control:** Use Minkowski spacetime, Schwarzschild spacetime and a known solution with nonzero stress.

**Acceptance criterion:** Tensor transformations and residuals agree within explicit numerical error bounds.

**Stopping rule:** Withhold physical conclusions if both methods share the same untested helper routine or source error.

**Dependencies:** E051, E054

**Primary sources:** [source 1](https://arxiv.org/html/2602.18023v6) · [source 2](https://arxiv.org/html/2602.16495v1)

### E089 — Certified bounds between grid points

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Does the conclusion remain valid between the selected grid points and near zero?

**Method:** Use interval arithmetic and documented convergence analysis on a bounded candidate domain.

**Control:** Use an analytically known sign change and a near-zero example.

**Acceptance criterion:** Provide a proven bound or report an unresolved outcome. A positive sample minimum alone cannot establish a universal result.

**Stopping rule:** Stop if the tolerance or truncation error exceeds the claimed safety margin.

**Dependencies:** E088

**Primary sources:** [source 1](https://arxiv.org/html/2602.18023v6)

### E090 — Reanalysis after a manuscript revision

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** laptop.

**Question:** Which scientific conclusions change in a new manuscript version?

**Method:** Fix the current and earlier formulas and parameters. Recalculate only the changed claims.

**Control:** Use unchanged reference claims and data tied to specific versions.

**Acceptance criterion:** Link the level of each claim, its figures and its limitations to the exact version. Make the differences reproducible.

**Stopping rule:** Do not publish claims from an outdated abstract without checking the current version.

**Dependencies:** E088

**Primary sources:** [source 1](https://arxiv.org/html/2602.18023v6) · [source 2](https://arxiv.org/abs/2606.22531v4) · [source 3](https://arxiv.org/html/2602.16495v1)


## Research track 10 — Mission design, two clocks and the vehicle

### E091 — Two clocks on an ordinary relativistic journey

**Status:** EXECUTED — model only. **Priority:** P0. **Resource class:** laptop.

**Question:** How large is the age difference on an ordinary high-speed round trip?

**Method:** Calculate a trip of 4 light-years each way at 0.1c, 0.5c and 0.99c. Treat instantaneous turnaround as an explicit idealisation.

**Control:** Use the low-speed limit and the formula for gamma.

**Acceptance criterion:** At 0.99c, 8.080808 years elapse on Earth and 1.139938 years for the crew. The calculation excludes warp geometry and acceleration phases.

**Stopping rule:** Stop the comparison with a warp model if the special relativity formula is applied to a different metric.

**Dependencies:** No prior experiment required.

**Output:** [results/physics_baseline_results.json](../results/physics_baseline_results.json), record `/special_relativity_baselines`.

**Primary sources:** [source 1](https://arxiv.org/abs/gr-qc/0009013)

### E092 — Clocks in a prescribed warp bubble

**Status:** EXECUTED — model only. **Priority:** P0. **Resource class:** laptop.

**Question:** Can passenger and distant clocks record equal elapsed times in the ideal metric model?

**Method:** Substitute f=1 and dx=v_s dt into the Alcubierre line element at 0.5c, c, 2c and 10c.

**Control:** Use a distant clock in flat spacetime and the general formula that depends on f.

**Acceptance criterion:** At the ideal centre, dτ/dt=1 for all test values. The source, formation and final transition remain open questions.

**Stopping rule:** This metric identity cannot establish that an engine works.

**Dependencies:** E091

**Output:** [results/physics_baseline_results.json](../results/physics_baseline_results.json), record `/prescribed_warp_clock_identity`.

**Primary sources:** [source 1](https://arxiv.org/abs/gr-qc/0009013)

### E093 — Conditional faster-than-light feedback loop

**Status:** EXECUTED — model only. **Priority:** P0. **Resource class:** laptop.

**Question:** Under Lorentz-symmetric channel assumptions, can a two-way faster-than-light exchange deliver a reply before the original transmission?

**Method:** Calculate the exchange in the two senders’ frames with u=2c, a relative speed of 0.9c and an initial separation of 1 light-year.

**Control:** Use the threshold speed beta=0.8 and a return leg directed towards the future in its sender’s own frame.

**Acceptance criterion:** The reply arrives at t=-0.413223 years. State the explicit channel assumptions alongside the conclusion.

**Stopping rule:** Do not generalise this conclusion to every conceivable theory with different causal constraints.

**Dependencies:** No prior experiment required.

**Output:** [results/physics_baseline_results.json](../results/physics_baseline_results.json), record `/conditional_anti_telephone`.

**Primary sources:** [source 1](https://arxiv.org/abs/gr-qc/9702049)

### E094 — Tidal loads on a vehicle of finite size

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** workstation.

**Question:** What differential forces act on different parts of the vehicle?

**Method:** Compute geodesic deviation in a comoving orthonormal frame over the full length of the vehicle.

**Control:** Use the point-particle limit and a reference with uniform weak curvature.

**Acceptance criterion:** Compare the peak load, duration and directions with explicit limits for materials and passengers.

**Stopping rule:** Reject scaling claims based on the exact central worldline alone.

**Dependencies:** E076, E092

**Primary sources:** [source 1](https://arxiv.org/abs/gr-qc/0009013)

### E095 — Radiation exposure of the spacecraft and destination

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** workstation.

**Question:** What radiation reaches the crew, wall and destination over the full mission?

**Method:** Calculate the transport of background radiation and source emissions, including startup and shutdown.

**Control:** Repeat the mission without the geometric intervention and with a shielded source.

**Acceptance criterion:** Provide a complete exposure budget with uncertainties and include any final pulse.

**Stopping rule:** Suspend mission claims if the blueshift is unbounded or the dissipation path is incomplete.

**Dependencies:** E077, E078, E079

**Primary sources:** [source 1](https://arxiv.org/abs/0904.0141) · [source 2](https://arxiv.org/abs/2406.02466)

### E096 — Mass and energy of the complete vehicle

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** laptop.

**Question:** Does the full system fit within explicit mass and energy budgets?

**Method:** Add up the source, wall, power supply, heat rejection system, supports, payload and mission fuel using consistent units.

**Control:** Compare with causal photon propulsion and use the zero-payload limit.

**Acceptance criterion:** Provide a traceable budget. Do not let cancellation between positive and negative terms conceal construction costs.

**Stopping rule:** Withhold efficiency and scaling claims if a required subsystem is missing.

**Dependencies:** E061, E079, E080, E094

**Primary sources:** [source 1](https://arxiv.org/abs/2102.06824) · [source 2](https://arxiv.org/html/2602.16495v1) · [source 3](https://arxiv.org/abs/2606.22531v4)

### E097 — Navigation and communication in the selected geometry

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** workstation.

**Question:** Can the vehicle determine its position and receive essential messages in time?

**Method:** Trace navigation and communication signals throughout the mission, allowing for finite sensor capabilities and processing delays.

**Control:** Use identical external beacons in the unchanged background.

**Acceptance criterion:** Observability and latency meet explicit control requirements, or the required external infrastructure is specified.

**Stopping rule:** Withdraw the autonomous mission claim if essential information lies beyond causal reach.

**Dependencies:** E059, E081, E093

**Primary sources:** [source 1](https://arxiv.org/abs/gr-qc/9702049)

### E098 — Mission abort after source or control failure

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** workstation.

**Question:** Is there a physically reachable recovery option for the main failure modes?

**Method:** Inject simulated sensor, source and power supply failures at each mission stage.

**Control:** Use the nominal mission and a safe subluminal reference.

**Acceptance criterion:** For each failure, provide a bounded trajectory to an end state or identify an unresolved obstacle.

**Stopping rule:** Stop vehicle development if the only abort option requires action at an unreachable part of the wall.

**Dependencies:** E073, E078, E095, E097

**Primary sources:** [source 1](https://arxiv.org/abs/gr-qc/9702049) · [source 2](https://arxiv.org/abs/2406.02466)

### E099 — Scaling a source sample to vehicle size

**Status:** PROPOSED — not yet run. **Priority:** P1. **Resource class:** workstation.

**Question:** Which scaling laws change as the candidate source grows?

**Method:** Scale geometry, material properties, correlation length, wall thickness and energy both separately and together.

**Control:** Use the known small-source limit and keep the dimensionless geometry fixed.

**Acceptance criterion:** Specify the complete scaling law and its range of validity. A small analogue experiment alone cannot establish vehicle feasibility.

**Stopping rule:** Stop scaling up beyond material limits, the domain of the quantum energy inequality (QEI) or the tested stability regime.

**Dependencies:** E055, E064, E065, E075, E096

**Primary sources:** [source 1](https://arxiv.org/abs/gr-qc/9702026) · [source 2](https://arxiv.org/html/2602.16495v1)

### E100 — Complete transport protocol and decision criteria

**Status:** PROPOSED — not yet run. **Priority:** P0. **Resource class:** workstation.

**Question:** Can one candidate achieve a genuine arrival-time advantage, limited clock divergence and physical feasibility simultaneously?

**Method:** Combine the best source, dynamics and vehicle models using a common departure event and a common return event.

**Control:** Use a reference light path and an ordinary subluminal mission with the same endpoints.

**Acceptance criterion:** Meet all preregistered criteria for the source, causal formation, independent reproduction, stability, clocks, budget and mission completion.

**Stopping rule:** Make no claim of a breakthrough or working warp drive while any criterion remains unknown, fails or is satisfied only by assumption.

**Dependencies:** E056, E070, E072, E077, E089, E092, E093, E094, E095, E096, E097, E098, E099

**Primary sources:** [source 1](https://arxiv.org/abs/gr-qc/0009013) · [source 2](https://arxiv.org/abs/gr-qc/9805003) · [source 3](https://arxiv.org/html/2602.16495v1)

