# T1 — Adding a physical clock to a visible trace

**13 December 2026.** Work packages VP01 and VP04, with a contribution to VP05. **Status at the time of writing.** The model and protocol are fixed. No calculation has run in this workstream. The central campaign runs the frozen protocol and stores the outcome separately.

## Question and scope

A chain can connect only neighbouring states and still exhibit an artificial early signal tail. This happens when jumps take no travel time and an abstract process clock is read as physical seconds without calibration. We ask whether this tail persists when every spatial link has its own minimum flight time and the visible destination stays the same.

This is a conventional test of causality. It introduces no new FTL anomaly, material model or vehicle. The existing discrete trace and hidden padding campaigns remain closed.

### What the literature establishes

The trace working paper distinguishes its formal programme from physical and empirical conclusions. Theorem 6.6 gives hidden extensions with the same visible trace and different internal steps. A trace alone therefore cannot establish physical duration. The clock and actuator mapping must be supplied separately. [TRACE, §1.2 and §6.5]

The continuous-time Markov chain (CTMC) definition used here has exponential holding times and an embedded jump chain. [CTMC, pp. 5–7] We derive the specific distributions below ourselves. We make no attribution of this derivation to Hoffman and infer no ability to control a physical system from it.

## Model, intervention and units

Consider the straight directed chain `0 → 1 → 2 → 3 → 4`. Only the start and end are visible. Each link has length \(d=1\,\mathrm m\), giving \(D=4d\). In the ideal model, the reference signal travels through vacuum in a stationary laboratory at \(c=299\,792\,458\,\mathrm{m/s}\).

The receiver is absorbing. The waiting times \(X_i\) are independent and exponentially distributed with a preset rate \(\lambda\) in \(\mathrm{s}^{-1}\). We compare three fixed settings, \(0.5\cdot10^9\), \(10^9\) and \(2\cdot10^9\). These model values have no calibration as material properties.

The only message intervention is local. The sender chooses to hold or release one carrier at event \(t_0\). All node settings are prepared before that choice. The global matrix must remain fixed when the message is chosen. An additional control shifts only the local release by 10 ns.

A release command in a real machine can introduce its own delay. Here \(t_0\) denotes the measured release event. Using an ideal command time could hide that delay. A full mission must account for preparation and command time separately.

### 1. Jump model without flight time

For positions \(i<4\), we have \(Q_{i,i+1}=\lambda\) and \(Q_{i,i}=-\lambda\). State 4 is absorbing. All spatial displacement occurs at the instant of the jump. The arrival time after release and its distribution are

\[
T_0=\sum_{i=1}^{n}X_i,\qquad
F_0(t)=1-e^{-\lambda t}\sum_{k=0}^{n-1}\frac{(\lambda t)^k}{k!}\quad(t>0).
\]

The density is \(\lambda^n t^{n-1}e^{-\lambda t}/(n-1)!\), strictly positive for \(t>0\). The model therefore assigns a positive probability to arrival by any positive time, however small. Graph adjacency alone imposes no relativistic speed limit. A CTMC can be a useful approximation on coarser timescales. That approximation does not justify interpreting the early tail as a physical signal.

### 2. A minimum physical duration for each link

Now set \(Y_i=d/c+X_i\) for each link. Then

\[
T_c=\frac{D}{c}+\sum_iX_i,\qquad
F_c(t)=\begin{cases}
0,&t\leq D/c,\\
F_0(t-D/c),&t>D/c.
\end{cases}
\]

The position process is now semi-Markov. Each jump has a holding-time distribution consisting of a fixed duration plus a random wait. Additional flight states can track motion in progress explicitly. The zero before the front is built into the law for each link. No computed receiver outcome is clipped after the calculation.

For every realisation, \(T_c\geq D/c\) because all \(X_i\geq0\). The exponential law has no point mass at zero, so \(P(T_c\leq D/c)=0\). The cumulative distribution function (CDF) is positive for every \(t>D/c\). The infimum of the support is therefore exactly \(D/c\), regardless of \(\lambda\).

Both constructions follow the same finite embedded chain. At positive finite rates, all four waiting times are almost surely finite. Starting at 0, the next visible destination reached is 4 with probability one in both cases. Agreement on the destination says nothing about arrival time. This is a specific first-passage example. It makes no claim that arbitrary physical trace processes are identical.

### Means and Laplace check

\[
E[T_0]=\frac n\lambda,\qquad E[T_c]=\frac Dc+\frac n\lambda.
\]

With \(s\) in \(\mathrm{s}^{-1}\), the Laplace transforms are

\[
L_0(s)=\left(\frac\lambda{\lambda+s}\right)^n,\qquad
L_c(s)=e^{-sD/c}L_0(s).
\]

The numerical check compares the product of four separate link transforms with the overall shift. We report the ratio of light travel time to mean arrival time only as an example of how to detect an error. A mean cannot establish when a newly selected message first becomes distinguishable.

## What does the central campaign run?

`TRACE_PROTOCOL.json` fixes three rates, ten time points, precision, comparison tolerance and 14 checks. `run_trace_candidate.py` requires only the Python standard library. It uses no random sampling, parameter search or network connection.

The times and \(D/c\) are exact fractions. The primary CDF calculation uses 80-digit `Decimal` arithmetic. A second calculation uses a positive Poisson tail series in ordinary floating-point arithmetic. The prespecified absolute tolerance for their difference is \(5\cdot10^{-14}\). This checks numerical consistency without providing general interval certification. The analytical argument above establishes the exact support.

| Check | Meaning |
|---|---|
| C01–C02 | Valid probabilities and agreement between two calculation methods |
| C03 | The jump model has an early tail |
| C04–C06 | Zero before and at the physical front, positive response afterwards |
| C07–C08 | Monotone CDF and identical embedded destination |
| C09–C10 | Exact shift in mean arrival time and a front independent of the rate |
| C11–C12 | No message-dependent output without input and only a local time shift |
| C13–C14 | Independent Laplace check and demonstration that a mean cannot establish the front |

The zero with the sender off applies to the ideal signal component. A real detector can register dark counts, noise and background events. The causal criterion concerns dependence on a newly chosen input. The total event count at the receiver cannot establish that dependence on its own.

**Completion criteria for this calculation.** Fix the protocol and code before execution. The central run must retain all 30 rate/time records and 14 checks, keep failures visible and avoid overwriting result files. All physical evidence fields remain empty even if 14/14 checks pass.

## Physical clock mapping and how to distinguish alternatives

The mapping must go beyond `abstract step → second` to specify

\[
(\text{local actuator},\text{prepared state},\text{environment})
\longrightarrow P(\text{receiver data}\mid u,t_0),
\]

with measured position, time, energy and uncertainty. This example provides an explicit conventional null hypothesis. A physical implementation of the mapping remains open.

A follow-up proposal must address five points before a discrepancy can be investigated as an anomaly.

1. **Intervention.** Identify the physical component, the release event and the location where the message is chosen. The receiver must have no advance knowledge of that choice.
2. **Time and distance.** Record the reference clock, synchronisation convention, distance, cable delays and detector delays. Measure drift before and after the test. A claimed early arrival must exceed the total uncertainty bound.
3. **Input and controls.** Keep the analysis assignment blinded. Include hold/release conditions, disconnected test paths and a normal response after the expected front. Model background events separately.
4. **Prediction.** Choose one receiver statistic, window and detection threshold in advance, with a detailed error budget and a fixed analysis method. Do not select windows after seeing the results.
5. **All resources.** Record preparation, all connections installed in advance, actuator energy, heat and reset. Add a vehicle or payload only after relevant independent physical confirmation.

There is no apparatus, clock calibration or error budget yet. This leaves the proposed physical discovery test incomplete. Without those data, we report neither statistical significance nor experimental evidence for the absence of FTL.

## Decisions A and B and their scope

**A.** Useful conventional comparison test. No new anomaly admitted. **Preliminary B.** The limited mathematical calculation is permitted. **Full B/vehicle.** Admission is withheld because the physical mapping, sources, energy, control and payload are missing.

Under the assumed local minimum link times, an early message is impossible. This conditional result identifies the specific model choice responsible for the early tail in this calculation. It leaves open whether a conceivable new law of physics could allow FTL. Any alternative law must supply its own controllable, measurable prediction.

## Sources

- **TRACE** — [Trace Logic and Computation, working paper](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf), §1.2 and §6.5. Inspected on 13 December 2026. The URL has not been identified as an immutable version.
- **CTMC** — [MIT 6.436J Fall 2018, Lecture 24](https://ocw.mit.edu/courses/6-436j-fundamentals-of-probability-fall-2018/087af3cedbc9def5b156c5e1665ac79c_MIT6_436JF18_lec24.pdf), pp. 5–7, covering the definition, holding time and embedded chain. Inspected on 13 December 2026.

The derivation, candidate decision and measurement requirements above represent our own limited model analysis and engineering assessment.
