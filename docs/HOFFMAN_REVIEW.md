# Donald Hoffman, trace theory and a testable route toward spacetime engineering

**Audit date: 12 December 2026. Status: literature review and computational replication. No physical FTL or propulsion result.**

## Decision

Hoffman's program is worth testing as a proposed mathematical account of observation and emerging physical structure. It currently does not supply an experimentally established way to send a signal, transport a payload or engineer a warp metric. The most useful immediate project is a **clock-aware, intervention-aware benchmark**: retain the hidden return times, specify what a laboratory controller can actually change, and test quantitative predictions against existing physics.

The audit reads the core trace papers, their updated working paper, the physics roadmap and relevant earlier papers. This is not a claim that every proof in the entire consciousness literature has been independently verified. Reading depth, publication status and stable URLs are recorded in [sources.json](../data/sources.json).

## 1. What the literature actually develops

| Source | Contribution relevant to this project | What it does not establish |
|---|---|---|
| [Objects of Consciousness (2014)](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2014.00577/full) | Defines interacting conscious agents and identifies harmonic functions with the form of a free-particle wavefunction. | An independently measured particle-physics model or a propulsion mechanism. |
| [Interface Theory (2015)](https://traceinstitute.org/papers/foundational/2015-hoffman-et-al-interface-theory-of-perception.pdf), [Fact, Fiction, and Fitness (2020)](https://www.mdpi.com/1099-4300/22/5/514), [Fitness Beats Truth (2021)](https://pubmed.ncbi.nlm.nih.gov/33231784/) | Formal reasons that adaptive perception need not preserve all underlying structures. | Permission to disregard calibrated measurement, conservation laws or successful relativity tests. These conclusions require an additional physical argument. |
| [Conscious Agent Networks (2018)](https://traceinstitute.org/papers/foundational/2018-fields-et-al-conscious-agent-networks.pdf) | Models memory, attention and computation using agent networks; suitable constructions are computationally universal. | That a software simulation is conscious, or that its computation is superluminal or more powerful than the relevant Turing model. |
| [Fusions of Consciousness (2023)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9858210/) | Develops fusion, Markov polytopes and a proposed link to decorated permutations. | A complete map to measured scattering processes, spacetime geometry or a laboratory control input. |
| [Interfacing Consciousness (2024)](https://traceinstitute.org/papers/foundational/2024-prentner-hoffman-interfacing.pdf) | States the philosophical and cognitive interpretation and the role of perception. | Experimental evidence for a physical channel beyond spacetime. |
| [Traces of Consciousness (2025)](https://traceinstitute.org/papers/foundational/2025-hoffman-et-al-traces-of-consciousness.pdf) | First-return kernels, trace order, stationary measures and proposed mappings to physical quantities. | A validated mapping from available engineering controls to energy, geometry or FTL. The hosted version is still identified as a preprint/submission. |
| [Trace Logic and Theory of Computation (undated working paper)](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf) | Separates observed steps from hidden computational work and corrects a prior entropy conjecture. | A proof that concealed steps consume no time or resources. |
| [Quantum Interface Theory (2026)](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf) | Introduces quantum instruments into the agent framework. | A derivation of every quantum postulate from classical Markov kernels. |

Conscious realism is the interpretation that consciousness is fundamental. A stochastic model can be studied without accepting that interpretation. Conversely, success of a stochastic identity does not uniquely confirm that interpretation. This distinction prevents a mathematical result from being promoted into an unsupported ontological or engineering result.

## 2. What a trace means

A trace here is a **first-return process on selected visible states**. It is not the sum of a matrix diagonal, a quantum partial trace, a physical tunnel or a trajectory through another dimension. Let the original row-stochastic matrix be divided into visible states A and hidden states H. For finite chains whose hidden states return to A,

\[
T_A=P_{AA}+P_{AH}(I-P_{HH})^{-1}P_{HA}.
\]

The inverse sums all possible hidden excursions. The visible chain records where an excursion ends, but its ordinary step index no longer records how many original steps that excursion required. The two clocks must therefore be retained explicitly. This construction has established connections with finite Markov-chain reduction and stochastic complementation; its application to conscious agents is a separate hypothesis. See the [trace working paper, §2](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf) and [Meyer (1989)](https://epubs.siam.org/doi/abs/10.1137/1031050).

### A constructive benchmark extension

The audit additionally computes the first-return generating matrix

\[
K_A(z)=zP_{AA}+z^2P_{AH}(I-zP_{HH})^{-1}P_{HA}.
\]

Its entries retain the joint distribution of return destination and number of underlying steps. For the tested finite fixtures, \(K_A(1)=T_A\), and row sums of \(K'_A(1)\) equal expected return times. This follows by weighting each length-n path with \(z^n\), then differentiating the generating series. It is a standard probability-generating construction used here as a useful research control, not a claim to have discovered a new law of nature. Identifying either clock with physical seconds would require additional evidence.

## 3. Twelve computations actually executed

The implementation uses only Python's standard library. All matrix arithmetic is exact rational arithmetic; entropy uses ordinary floating-point logarithms. Input values and cited equation locations are fixed in `frozen_inputs.json`; output includes hashes of the input and implementation files. Every record contains a protocol, expected result, actual result, deterministic-seed declaration and provenance.

| ID | Result | Interpretation |
|---|---|---|
| H01 | The Eq. (8) input gives trace rows (19/45,26/45), (61/90,29/90). The second row differs from printed Eq. (9). | A reproducible displayed arithmetic discrepancy in the September 2025 draft. |
| H02 | The separate working-paper example gives exactly (7/12,5/12), (1/4,3/4). | Successful independent replication of that example. |
| H03 | Nested and direct traces agree for a four-state rational fixture. | A bounded check of trace composition. |
| H04 | The stationary trace law is the normalized restriction; mean return equals the reciprocal of visible stationary mass. | The original clock remains relevant. |
| H05 | The working-paper counterexample gives 2/5 bits per original step versus 2/3 bits per visible step. | Replicates a known correction; no new-discovery claim. |
| H06 | An additional aperiodic example gives about0.5172687214 bits/original step,1 bit/visible step,11 original steps/visible step. | Native rates use different clocks. Its visible destination information is1/11 bit/original step. |
| H07 | Padding every visible transition to1,2,4,8 underlying steps leaves its trace unchanged. | Trace equivalence cannot identify hidden time. |
| H08 | An eight-node local ring appears to jump four edges in one visible step, but requires four underlying steps. | Apparent coarse-grained speedup is not propagation speedup. |
| H09 | A hidden absorbing trap is rejected. | Lost return probability is not silently normalized into a valid process. |
| H10 | \(K(1)\) matches the trace; \(K'(1)\) recovers mean return times; ring \(K(1/2)\) has off-diagonal entries1/16. | Clock-aware return law passes independent identities. |
| H11 | For x=1/5,y=7/10, the correct commute is45/7; the printed Eq. (54) gives3240/259. | A second displayed-formula discrepancy, cross-checked with independent hitting equations. |
| H12 | Reachability between cyclic states fails antisymmetry; event-time unwrapping passes it. | A causal partial order needs an explicit event construction. This is not an audit of every proposed convergence theorem. |

**All12 records passed their stated checks.** A passing discrepancy test means the discrepancy was reproduced, not that the source formula is correct. None is a laboratory experiment. A second AI reviewer independently reran the suite in the same working environment and found12/12 passes; this is internal review, not external scientific replication.

The original paper's first-return formula remains valid on its stated returning-chain domain despite an illustrative numerical error. Similarly, a displayed commute-time error does not by itself refute the entire consciousness program. These results should be shared as precise, respectful replication notes.

## 4. The decisive update in the latest working paper

Section6.6 of the official working paper already rejects the earlier claim that entropy rate must decrease under trace order. Section6.5 shows that hidden steps can be inserted without changing visible behavior. Those are the source's own results. Our experiments independently reproduce their lesson: a trace can compress the description while the underlying process still performs the hidden work. Treating the visible counter as elapsed laboratory time would be an unsupported identification. [Source: §§6.1–6.7](https://traceinstitute.org/papers/working/trace-logic-and-computation.pdf).

The exact aperiodic audit example is

\[
P=\begin{pmatrix}0&0&1\\0&0&1\\1/20&1/20&9/10\end{pmatrix},\quad A=\{0,1\}.
\]

Its trace is a fair two-state coin process. Its stationary law is (1/22,1/22,10/11), so one visible step takes11 original steps on average. This strengthens the demonstration by avoiding a periodicity objection, but it does not establish priority or new physical effects.

## 5. The physics bridge remains a research program

The current [Trace whitepaper, §5.1/Table1](https://traceinstitute.org/papers/Trace-Whitepaper.pdf) organizes **eight conjectures**: special relativity, general relativity, cosmology, Planck-scale breakdown, wavefunctions/Born rule, elementary particles, scattering amplitudes and entanglement. It explicitly places recovery of known results before new experimental predictions. Its technology outlook is aspirational. Use this written list rather than silently treating a podcast's differently numbered list as completed results.

The [amplituhedron paper](https://arxiv.org/abs/1312.2007) concerns planar N=4 supersymmetric Yang–Mills amplitudes. Recasting calculations without spacetime coordinates can expose useful mathematical structure, but it does not show that an object can travel through that mathematical representation. [Positive Grassmannian methods](https://arxiv.org/abs/1212.5605) also require measures, continuous parameters and kinematics; a shared permutation label does not determine every measured interaction.

The 2026 [Quantum Interface Theory, §3.2](https://traceinstitute.org/papers/foundational/2026-prentner-quantum-interface.pdf) adopts completely positive instruments and normalized outcome probabilities. This is a more explicit quantum modeling language. It does not independently establish a nonlocal signalling channel. Its energy argument includes conditions on the Hamiltonian and instrument, which must be checked in a specific implementation.

### Required milestones

1. **Mathematical validity:** precise domains, return assumptions, units and reproducible computations. Resolve displayed discrepancies and formalize the causal event construction.
2. **Identifiable physical projection:** specify a fixed mapping \(\Phi\) from the mathematical model to measured quantities with units. Distinguish equivalent traces with different hidden implementations; avoid refitting the map for every experiment.
3. **Known-physics recovery:** obtain quantitatively correct observable distributions, energy–momentum relations, symmetry transformations and causal constraints on held-out benchmarks.
4. **A controlled new prediction:** declare an intervention u, a physically realizable map u↦P(u), a detector response and an effect size before measurement. Mere selection of observed states is not an actuator.
5. **Communication before propulsion:** show a chosen message changes remote receiver statistics with complete clock and channel accounting. Correlation, postselection or a delayed decoding key does not satisfy this milestone.
6. **Independent empirical replication:** use blinded settings, adversarial controls and uncertainty budgets. A genuine anomaly must survive conventional explanations before hardware scale-up.
7. **Vehicle engineering:** only after a controllable physical effect exists, derive payload dynamics, energy supply, start/stop control, passenger clocks, stability and return-to-origin behavior.

These gates are proposed engineering acceptance criteria. They are not claims that the literature has already met them.

## 6. Integrated experiment programme

The definitive 100 entries are in [the programme](EXPERIMENTS_100.md), with machine-readable hypotheses, controls, dependencies and result links in [experiments.json](../data/experiments.json). Small fixture checks are not completion of general theorem families.

## Run and inspect

```bash
python3 scripts/reproduce.py --output-dir run-output/independent-001
```

Set SWG_STOP=1 or create STOP_RESEARCH / STOP_SWG at repository root to stop the supported wrapper. It performs fixed offline suites with output isolation, a per-checkout attempt budget and child timeouts. Source runners are trusted computational primitives, not an autonomous execution interface. Published reference results are in results/ and must not be overwritten. Internal AI review is recorded in REVIEW_RECEIPT.md; it is not external scientific replication.

**Done for this package:** fixed inputs and source locations; 12 reproducible records; explicit time units; arithmetic discrepancies scoped; known results credited; no physical-breakthrough claim; outstanding physical mapping and empirical work clearly identified.
