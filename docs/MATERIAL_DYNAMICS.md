# Matter first · can an internally excited shell start and settle?

[Registration](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-7996292530) · [Frozen protocol](../experiments/material/protocol.json) · [Raw output](../results/material-20261223/material.json) · [Receipt](../results/material-20261223/run_receipt.json) · [Rapport in het Nederlands](MATERIAL_REPORT_NL.md)

## Priority and scope

As of 23 December 2026 the first research question is which matter dynamics could produce, sustain and stop a motion. New geometry comparisons should identify the source, internal state, energy budget and failure test they inform. This is a partial E075 investigation. The original catalogue, earlier negative results and holds remain unchanged.

[The previous startup argument](SIX_METHODS.md) assumed a passive single-valued pressure law. At exact equilibrium its unique solution stays at rest. Here a second state variable carries stored energy. The radius follows from evolution. The entire system is **not** initially stationary. The model describes spherical breathing with a fixed center. No translation or acceleration of the center is available by symmetry.

## Source and equations

Use a flat interior and a Schwarzschild exterior of constant mass M, with zero incident flux. Set G=c=R₀=1. Time is wall proper time in R₀/c. Write S and P for density and pressure scaled by the constant 4πR₀ in geometrized units. This normalization differs from that used in F0020. Put v=Ṙ, A=√(1+v²), x=2M/R, B=√(1+v²−x), d=A−B.

The junction equation and local energy conservation are

$$
d=RS,\qquad \dot v=\frac{AB}{Rd}\left(2RP+d-\frac{x}{2B}\right),\qquad
\frac{d(R^2 S)}{d\tau}=-2RvP.
$$

They follow from [the archived junction equations](SIX_METHODS.md#4-static-radial-stability-and-passive-startup) or from the positive-root shell relation $M=m(A-m/(2R))$, $m=R^2 S$, and the first law by differentiation, with the acceleration equation continued to a turning point on the regular branch. The original source is [Bolívar et al., Eq. 27](https://arxiv.org/html/2612.29547v1). The arXiv pages for that paper and the earlier radial threshold did not resolve during this round. The derivation and the archived inputs are explicit here.

Choose an affine surface fluid and an independent canonical scalar confined to the wall. The homogeneous scalar law is the usual massive scalar on the induced spherical metric, as in [Sharif and Abbas, arXiv:1208.5479v1, Eq. 22 and following](https://arxiv.org/pdf/1208.5479). The fluid plus field combination and parameter choices are our model assumptions.

$$
S_f=S_{f0}+\frac{S_{f0}+P_{f0}}{1+\eta}\left(R^{-2(1+\eta)}-1\right),
\quad P_f=P_{f0}+\eta(S_f-S_{f0}).
$$

$$
\dot\phi=u,\quad \dot u=-2vu/R-\omega^2\phi,\quad
S=S_f+(u^2+\omega^2\phi^2)/2,\quad P=P_f+(u^2-\omega^2\phi^2)/2.
$$

The field normalization absorbs the common surface factor. The fluid and scalar separately obey the surface first law. Take $R=1$, $S_{f0}=1/2-e$, $P_{f0}=1/8-e$, $\phi=0$, $u=\sqrt{2e}$. At zero radial velocity this gives total S=0.5, P=0.125 and M=0.375 for every case. The field receives a share of the initial shell energy. No energy is added after initialization. Changing e also changes the fluid pressure intercept. Only frequency and kick comparisons **at fixed e and η** keep the same fluid law.

**Local analytical check.** At zero kick, v and its derivative vanish initially. To leading order the field trades kinetic for potential energy at constant total density, so $P-P(0)=-2e\omega^2\tau^2+O(\tau^4)$. Feeding this into the junction equation gives $R=1-e\omega^2\tau^4/3+O(\tau^6)$. This explains the inward start and its sign. A scalar already evolving at the initial instant supplies a clock. Preparation, triggering after a static past and resetting this state remain open.

## Finite-time tests

Classical fourth-order Runge–Kutta integrated (R,v,φ,u,W) without constraint projection. The work variable obeys $\dot W=2RvP$. The initial velocity was 0 or ±0.00001. For each kick the exterior mass was calculated from the initial state, including its extra kinetic energy. We compared 32, 64 and 128 steps per unit time up to 100. The field frequency was 1 or half the zero-field radial frequency $\sqrt{2.5(\eta-0.55)}$. The latter probes frequency sensitivity because the scalar pressure oscillates at twice the field frequency. Two sampled frequencies cannot establish a resonance curve.

| η | e | Field frequency | Peak absolute radial change, zero kick | Outcome across three seeds |
| --- | --- | --- | ---: | --- |
| 0.6 | 0.0001 | 1 | 0.3469% | In band |
| 0.6 | 0.0001 | half | 2.2369% | In band |
| 0.6 | 0.001 | 1 | 5.0032% | Exit at 8.516 |
| 0.6 | 0.001 | half | 5.0008% | Exit at 9.914 |
| 0.8 | 0.0001 | 1 | 0.0760% | In band |
| 0.8 | 0.0001 | half | 1.0793% | In band |
| 0.8 | 0.001 | 1 | 0.7703% | In band |
| 0.8 | 0.001 | half | 5.0012% | Exit at 54.320 |

Times and peaks refer to zero kick on the finest grid. An exit marks the first sampled crossing, after which integration stopped. Peaks on stopped trajectories are truncated. Every seed agreed on its case's disposition on all grids. All eight zero-kick runs began contracting by time 1. Five triples finished, three crossed the 5% radius threshold. None of the five completed references met both final tolerances of 0.00001 on radius error and speed. There is no damping term. This is a snapshot test, not a proof of never returning.

The five controls include a static field-free reference, a pair of small kicks with η=0.6 that stay in band, and another pair at η=0.25 that exit. An injected mass offset was rejected. Across all fine grids, maximum absolute mass, pressure-work and junction errors were below 2.14×10⁻¹⁴, 6.13×10⁻¹⁴ and 4.36×10⁻¹⁴ respectively. The maximum difference between the two finest grids at common saved times for R and v was below 9.0×10⁻¹¹. The sampled dominant and strong margins stayed positive. Node checks do not certify every intermediate time. Energy and constraint residuals share the same model assumptions.

## Limits and next falsification

These are dimensionless model results from one checkout. They do not demonstrate a material realization, radial stability for arbitrarily long times, the full initial-value problem, or a functioning propulsion mechanism. The fluid slopes lie between zero and one and the scalar is canonical. These local ingredients alone do not prove causal propagation and stability of the coupled nonspherical shell. [Pitre et al.](https://arxiv.org/abs/2604.05980) report growing nonspherical modes for the perfect-fluid cases they sampled. Their finding motivates an angular check in this different matter model.

1. **MAT-01** Independently evolve the 0.8, 0.001 frequency pair with another integrator. Reconstruct both mass and work. Report the first divergent value, event bracket and error controls.
2. **MAT-02** Introduce a heat reservoir with a specified constitutive law and nonnegative entropy production. Require that damping lost by the oscillator appears in the reservoir, then check whether the equilibrium moves. Keep total energy and all failed returns. A friction term with an untracked sink fails.
3. **MAT-03** Derive coupled perturbations beginning at angular order two. Check characteristic speeds, completeness of modes and growth before interpreting any radial result as stability. The separate BDNK notebook proposal in #4 remains unexecuted.

Coordinate in [#4](https://github.com/SEVENSA-NL/star-warp-group/issues/4) or [#7](https://github.com/SEVENSA-NL/star-warp-group/issues/7). Use a separate implementation and state shared dependencies. Do not restart the closed campaign.
