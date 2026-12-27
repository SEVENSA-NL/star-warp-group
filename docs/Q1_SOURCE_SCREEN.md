# Q1 — A squeezed electromagnetic mode as a source control

**Work package** VP01. **Candidate** Q1-SQUEEZED-EM-CONTROL. **Protocol** VP01-Q1-2026-12-13.

**Decision.** This candidate is useful for checking established quantum physics and correct energy accounting. It does not qualify as a new anomaly under A or for advancement towards transport under B. It has yet to provide a complete causal model of the material and source.

This document gives the derivation, frozen study design and limitations. The runner **had not been executed** at the time of handoff to the central campaign. Consult the central execution record and results file to determine whether the calculation ran and all checks passed. There were no new physical measurements or external replications.

## 1. What the literature supports

Hsiang and Ford describe a squeezed electromagnetic plane-wave mode and subtract the vacuum contribution. Appendix A20–A22 gives a phase-dependent local energy density and non-negative energy after integration over the entire periodic normalisation volume. The choice of squeezing phase determines the sign in front of the cosine. We use the minus sign convention below. [HF2008](https://arxiv.org/abs/0806.1512)

An optical preparation method exists. Mehmet and colleagues describe squeezed light at 1550 nm using an optical parametric amplifier with a PPKTP crystal and balanced homodyne detection. This supports the preparation and quadrature measurement method. It provides no evidence of negative total apparatus energy, direct local gravitational measurement or propulsion. [M2009](https://arxiv.org/abs/0902.0670)

Quantum energy inequalities bound suitable averages of the electromagnetic energy density under specified assumptions. The measurement trajectory, averaging function, state and spacetime all matter. The simple finite-mode bound in this study does not apply universally to all quantum states. [P2001](https://arxiv.org/abs/gr-qc/0107075) [FP2003](https://arxiv.org/abs/gr-qc/0303106)

Ford and Roman also study accelerated observers. Their result leaves the restrictions on inertial observers in place. This study uses only a fixed inertial measurement point in the flat spacetime model. [FR2013](https://arxiv.org/abs/1302.2859)

## 2. Scope of the model

The model contains one excited travelling electromagnetic mode. All other field modes remain in their vacuum states. We use periodic normalisation with volume \(V\) and longitudinal length \(L_z=1000\lambda\). The transverse area is \(V/L_z\). This geometry defines the full spatial integral unambiguously. It describes no crystal, mirror wall, pump or physically sealed box.

With

\[
U_0=\frac{hc}{\lambda V},\qquad
n=\sinh^2r,\qquad m=\sinh r\cosh r,\qquad
\phi=kz-\omega t
\]

the expectation value of the vacuum-subtracted energy density is

\[
u(\phi)=U_0[n-m\cos(2\phi)].
\]

We fix \(r\in\{0,0.5,1,2\}\), \(\lambda=1550\,\mathrm{nm}\) and \(V=10^{-9}\,\mathrm{m^3}\). Each input \(r\) is an ideal state parameter. Its use makes no claim that a physical device can reach that value at the required loss levels and bandwidth.

Direct algebra verifies the following identities.

\[
u_{\min}=\frac{U_0}{2}(e^{-2r}-1),\qquad
u_{\max}=\frac{U_0}{2}(e^{2r}-1),
\]

\[
\overline u_{\mathrm{phase}}=\overline u_{\mathrm{space}}=U_0\sinh^2r,
\qquad E_{\mathrm{mode}}=\frac{hc}{\lambda}\sinh^2r\geq0.
\]

A negative local expectation value does not turn the entire mode into a negative energy reserve. Substituting \(E=u_{\min}V\) is incorrect because the phase varies with position. The runner explicitly retains this incorrect calculation as a negative accounting control alongside the correct spatial integral.

For this one fixed mode, \(u_{\min}>-U_0/2\) for finite \(r\). The negative minimum approaches a fixed bound as \(r\) grows, while the positive mode energy keeps increasing. This model-specific property neither establishes a universal gravitational bound nor rules out all other quantum states.

For \(r>0\), the fraction of the phase cycle with strictly negative energy density is

\[
f_- = \frac{\arccos(\tanh r)}{\pi}.
\]

There are two negative intervals per optical period. Each lasts \(\arccos(\tanh r)/\omega\). At \(r=0\) the energy density is exactly zero everywhere, so the strictly negative fraction is zero.

## 3. What a detector measures

A quadrature is a field amplitude at a chosen phase. The ideal variance ratios relative to the vacuum are \(e^{-2r}\) and \(e^{2r}\). Balanced homodyne detection can determine these mode-specific noise ratios. Calibration must account for the local oscillator, mode overlap, detection losses, measurement bandwidth and electronic noise.

Converting these variances into a local \(T_{00}\) value requires an explicit model of the field and the detector, including both electric and magnetic contributions. A reported homodyne bandwidth on an electrical sideband does not establish that the detector directly measures local energy density over fractions of the optical period.

As a simple check, we average the model energy over a rectangular time window of full width \(T\), centred at an instant with phase \(\phi\).

\[
\overline u(T,\phi)=U_0\left[n-m\cos(2\phi)\frac{\sin(\omega T)}{\omega T}\right].
\]

At \(T=0\) we take the sinc factor to be one. Minimising over the central phase gives

\[
\overline u_{\min}(T)=U_0[n-m|\operatorname{sinc}(\omega T)|].
\]

The fixed windows are instantaneous, 0.1 optical period, half an optical period, one optical period and 1 ns. Half or a full optical period removes the interference term exactly. For those two cases, the code uses the exact zero and stores the small floating-point residual separately as a diagnostic. A separate Simpson integration also evaluates the short windows. A coarse numerical grid over 1 ns could undersample the optical oscillation, so only the analytical integral is used for that window.

This window checks the effect of measurement averaging. The rectangular window alone does not establish compliance with all smoothness and other requirements of a general quantum energy inequality.

## 4. Causality and a key limitation of the single-mode model

We can write the truncated electric field as

\[
\hat E_1(x)=iC\left(\hat a e^{i\phi_x}-\hat a^\dagger e^{-i\phi_x}\right),
\qquad C^2=\frac{\hbar\omega}{2\epsilon_0 V}.
\]

The relation \([\hat a,\hat a^\dagger]=1\) gives directly

\[
[\hat E_1(x),\hat E_1(y)]=2iC^2\sin(\phi_x-\phi_y).
\]

At equal times and a separation of \(\lambda/4\), this expression is nonzero. This exposes a limitation of the truncated field algebra and provides no physical FTL result. The full local electromagnetic field also includes the other modes. Their normally ordered vacuum expectation values can vanish even though their operator contributions remain essential to local commutators.

The runner checks this nonzero value specifically to prevent an invalid inference. A global state parameter \(r\) cannot be treated as a local actuator that acts instantly throughout space. A complete source requires spatially resolved, finite preparation dynamics with actual propagation, boundaries and reservoir terms.

## 5. Full accounting and outstanding items

| Component | What the model includes | What is missing |
|---|---|---|
| Selected field mode | Vacuum-subtracted energy, phase, volume and time averaging | Physical mode shape, bandwidth and multimode correlations |
| Pump and preparation | A finite ideal \(r\) as a state parameter | Pump energy, efficiency, depletion, preparation time and switching profiles |
| Nonlinear crystal | An established optical preparation method for reference | Material response, dispersion, thermal state, mass and stresses |
| Mirrors, walls and supports | No material wall in the periodic normalisation | Full energy, momentum, support stresses and outgoing fields |
| Local oscillator and detection | Ideal normalised quadrature variances | Optical reference energy, electrical supply and calibrated transfer function |
| Loss and heat | No calculation | Reservoir balance, heat flow, stray light, dissipation and backreaction |
| Control | No local actuator equation | Delay, bandwidth, saturation, stability and causal reachability |
| Gravity and vehicle | No metric or payload calculation | Full stress–energy tensor, fluctuations, backreaction and a concrete transport mechanism |

All missing quantities remain unknown and must never be treated as zero. The study therefore provides a complete **list of outstanding accounting items**. A complete quantitative apparatus budget is still missing. An energy difference relative to the vacuum need not equal the total gravitating energy of the apparatus, including its material and environment.

## 6. Proposed measurements and controls

A future physical control experiment could use local optical parametric preparation and calibrated balanced homodyne detection. The primary observable would be the variance ratio of an explicitly chosen optical mode. This would test established physics. This campaign operated no apparatus.

| Control | Procedure or model variant | Expected outcome specified in advance |
|---|---|---|
| Vacuum null | No squeezing, \(r=0\). Switch the pump off in a later experiment | Normalised variance of one and zero vacuum-subtracted mode energy |
| Phase control | Shift the relative phase by a quarter cycle | Interchange of minimum and maximum model energy or quadrature |
| Phase average | Randomise the phase uniformly | Interference vanishes and mean energy is non-negative |
| Full space | Integrate over the entire normalisation box | Non-negative \(E_{\mathrm{mode}}\) |
| Positive instrument control | Measure vacuum noise and a known coherent reference in a later experiment | Correct scale, detector linearity and reference noise |
| Time response | Average over prespecified windows | Specified sinc suppression without unexplained carrier resolution |
| Blinding | Have a separate controller hold the sham, pump and phase labels in a later experiment | Finalise the analysis before releasing the labels |

A genuine anomaly test still needs the apparatus, a quantified systematic error budget and, above all, a prediction that departs from standard quantum theory. A discrepancy with an oversimplified classical noise reference would be insufficient because conventional quantum theory already explains squeezing.

## 7. Execution, acceptance and decisions

The scientific run uses the centrally registered invocation of `run_quantum_candidate.py` with `--output`. The protocol is stored alongside it. The central campaign first records the protocol and code hashes and applies a 30-second limit. There is one initial attempt. Only a failure with a nonzero exit code permits one documented source correction and one retry under the same campaign identity. Retain the original error output and hashes, and register changed code again before execution. Never adjust the fixed scientific inputs and acceptance criteria to obtain a pass. Changing the run identity does not reset this limit. The runner uses no network, external packages or parameter search loop. It never overwrites an existing result.

**Completion criteria for this limited calculation.** Report all prespecified checks, apply an absolute tolerance of \(10^{-10}\) to checks of normalised numbers and preserve any failing result. Do not apply a broad absolute zero tolerance to the SI energy quantities themselves. Their small scale could hide an error.

We check the algebra using different expressions and methods, including hyperbolic and exponential forms, a full phase grid and separate numerical integrals over space and short time intervals. These checks assess internal consistency. Independent physical certification is still outstanding. No second external research group took part in this run.

**A.** This is a control for established physics. The calculation can finish and pass its technical checks without admitting or demonstrating a new anomaly.

**B.** The candidate does not qualify for advancement towards transport. The apparatus source, local actuator dynamics and a predictive link to a vehicle are missing. Other physical approaches remain open.

**Next step that could change the decision.** First formulate a concrete, operational prediction of a new effect. Only then develop and independently check a finite multimode wave-packet source with local preparation, loss, material response and a complete energy and momentum balance. Merely increasing squeezing or choosing a smaller arbitrary normalisation volume does not constitute vehicle research.

## 8. Primary sources and extent of review

| ID | Source and version | Material used |
|---|---|---|
| HF2008 | Hsiang & Ford, *Recoherence by Squeezed States in Electron Interferometry*, [arXiv:0806.1512v1](https://arxiv.org/abs/0806.1512v1) | Field normalisation and Appendix A20–A22 for the basic formula and total mode energy |
| M2009 | Mehmet et al., *Observation of continuous-wave squeezed light at 1550 nm*, [arXiv:0902.0670v1](https://arxiv.org/abs/0902.0670v1) | Abstract and experimental setup for a realistic preparation and measurement method |
| P2001 | Pfenning, *Quantum Inequalities for the Electromagnetic Field*, [arXiv:gr-qc/0107075v1](https://arxiv.org/abs/gr-qc/0107075v1) | Abstract and introduction for the conditions and meaning of energy averaging |
| FP2003 | Fewster & Pfenning, *A Quantum Weak Energy Inequality for Spin-One Fields in Curved Spacetime*, [arXiv:gr-qc/0303106v1](https://arxiv.org/abs/gr-qc/0303106v1) | Abstract for explicit geometric, trajectory and state conditions |
| FR2013 | Ford & Roman, *Negative Energy Seen By Accelerated Observers*, [arXiv:1302.2859v1](https://arxiv.org/abs/1302.2859v1) | Abstract for the limited implications of results for accelerated observers |

The source list states what we read. It supplies neither a complete independent derivation of each cited paper nor a certification of all quantum energy inequalities across the literature.
