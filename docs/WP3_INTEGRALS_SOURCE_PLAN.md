# WP3 — Certifying integrals and developing causal source models

**13 December 2026. Star Warp Group owns work package [#4](https://github.com/SEVENSA-NL/star-warp-group/issues/4). [Finding #9](https://github.com/SEVENSA-NL/star-warp-group/issues/9) prompted this work.**

## Objective, scope and decision

The assignment combines independent verification of the Schwarzschild response moments from [Mohsenvand, arXiv:2612.16383v1](https://arxiv.org/html/2612.16383v1) with the development of complete source models under causal control. The historical W1 study of Bianchi integrals is a separate effort. Its blockers and attempt limits remain in place. This campaign repeated no W1 or LOCAL-PUMP tests.

**Completed work** includes checking the original data, three numerical reconstructions, exact bounds for an interpolation model, analytical bounds on part of the actual frequency integrals, a closed reduced mechanical source model and an exact covariant field certificate. **Open work** includes the full error interval for all three Schwarzschild moments and a physical material device with complete sources and feasible control.

Completing a software test means that its checks ran. An intentionally partial integral certificate remains partial. The [run record](../results/response-source-20261213/run_receipt.json), [response audit](../results/response-source-20261213/response_audit.json), [source model](../results/response-source-20261213/source_model.json) and [independent checks](../results/response-source-20261213/independent_controls.json) report the actual outcomes.

## Assumptions and acceptance

For the response we use the real, passive Schwarzschild scattering problem, the published normalisation and separate frequency and angular momentum channels. The numbers are dimensionless moments $N_k/(Mc^2r_s^{2k})$. The original data use $x=GM\omega/c^3$. The alternative convention $2x=\omega r_s/c$ requires a different prefactor. We explicitly checked both conventions.

The main question is whether

$$
 R_2=\frac{N_2^2}{N_1N_3}>1
$$

still holds when **all** errors are bounded. For positive moment intervals, the decisive criterion is

$$
 R_{2,\min}=\frac{N_{2,\min}^2}{N_{1,\max}N_{3,\max}}>1.
$$

A positive measure requires $R_2\leq1$. A robust violation rules out that representation for the effective response moments in question. By itself it establishes neither that a material we can build violates ANEC nor that faster-than-light transport is possible. Even $R_2\leq1$ is insufficient to construct a material. Further moment conditions and dynamics are needed.

Proving an additional error budget of 1% per moment would suffice. The conditional lower bound would then be approximately **1.030568873**. This calculation gives a sufficient condition. The accuracy of the underlying integrals has yet to be established.

## Task register

**Complete** applies only within the stated scope. **Partial** means a partial proof exists. **Open** indicates substantive work without sufficient evidence. **Blocked** means the listed results must come first.

| ID | Task | Status | Dependencies | Acceptance |
|---|---|---|---|---|
| I01 | Pin source and data | Complete within scope | None | Verify the DOI archive, Git tag, original grid and licence byte for byte. |
| I02 | Normalisation and analytical checks | Complete within scope | I01 | Eight exact checks, including the homogeneous sphere with R2=6/7 and correct frequency units. |
| I03 | Independently integrate the stored response | Complete within scope | I02 | Three moment estimates with 49 modes and 10,061 points. Report the core and tails separately. |
| I04 | Integrate the interpolation model exactly | Complete within scope | I03 | Outward-rounded rational bounds for all segments of the specified interpolant. |
| I05 | Bound the high-frequency remainder | Partial | I02 | Analytical intervals are available. Widths of 0.6704%, 1.3393% and 1.7573% exceed the allocated budget of 0.1%. |
| I06 | Validated wave solution | Open | I01, I02 | Horizon and far-boundary series, ODE enclosures with rounding, matching and flux balance for every frequency cell. |
| I07 | Enclose the actual function and low frequencies | Open | I06 | Integral enclosure of the actual transmission, including the entire interval 0..xmin for all modes. |
| I08 | Bound the infinite mode sum | Open | I06 | Uniform upper and lower bounds for all modes above 50 and associated frequency ranges, with error <=0.003 per moment. |
| I09 | Decide the full R2 claim | Blocked | I05, I06, I07, I08 | Complete positive moment intervals and N2_lower^2/(N1_upper*N3_upper)>1, with proof for each error term. |
| M01 | Define a finite dynamic source | Complete within scope | None | Material mass, moving support and pump, two springs and two finite wave channels with fixed initial conditions. |
| M02 | Test conservation and causal response | Complete within scope | M01 | 18/18 checks within scope covering conservation, delayed signal, pump off, sign reversal, two channels and a negative control. |
| M03 | Test a covariant source class exactly | Complete within scope | None | 4/4 symbolic checks. The full tensor of four classical canonical fields closes and T(k,k)>=0. |
| M04 | Specify the material law | Open | None | Specify ranges and uncertainties for density, stored energy, constitutive law, pressure, shear, temperature and losses. |
| M05 | Finite actuator and shutdown | Open | M04 | Specify the spatial pump, power limits, latency, saturation, momentum disposal, measurability and final state. |
| M06 | Complete device source in 3+1 dimensions | Blocked | M04, M05 | A single action yields all components of the total tensor, covariant conservation and a well-posed causal evolution. |
| M07 | Gravitational coupling and source test | Blocked | M06 | Retarded coupling, elastic sphere modes and proved tails. Demonstrate applicability of the energy conditions. |
| X01 | Open publication and technical review | Complete within scope | I03, I04, I05, M02, M03 | Findings, schema and hash validation, and separate AI review. Retain raw output and negative results. |
| X02 | Source merge and external replication | Open | X01 | Required internal CI and independent source review on the exact commit. Document external replication separately. |

The [machine-readable task register](../data/workpackages/response-source-20261213.json) contains the same 18 tasks, their dependencies and a concrete next action for each.

## Results for the integrals

The audit used the data linked to the archive, with SHA-256 `cbe9e298e95742d0b2f847a6295c42c726cfe705c7896f5a070980bd87d94af8`. We solved **no new scattering ODEs**. Independent processing of existing values is useful, but a separately certified solution is still needed.

The three diagnostic reconstructions give the following results.

| Method | $R_2$ |
|---|---:|
| Simpson | 1.0726654255 |
| PCHIP | 1.0726649772 |
| Half-density grid | 1.0726640458 |

Their agreement checks sensitivity. A value just above 1.0726 has yet to be certified as a lower bound. In the stored response, 753 values slightly exceed the passivity limit of 1. The largest excess is approximately $1.245\times10^{-10}$. We retained the original values without clipping.

The exact certificate for linear interpolation applies to the chosen surrogate model. For the actual high-frequency tail of the retained channels, we also used an analytical transmission bound adapted from [Boonserm and Visser, arXiv:0806.2209](https://arxiv.org/pdf/0806.2209). We checked the conditions for applying it to each channel.

| Moment | Proved interval for the high-frequency tail alone | Width as a percentage of the diagnostic moment estimate |
|---|---:|---:|
| $N_1$ | [0.2599511408, 0.2790113815] | 0.6704% |
| $N_2$ | [1.6816481367, 1.9497872373] | 1.3393% |
| $N_3$ | [10.2140613857, 12.5238838764] | 1.7573% |

The displayed decimal intervals are rounded outwards. The JSON output contains the exact rational bounds. These widths exceed the **0.1% budget allocated to this component** in advance. Other error bounds are also missing, so the full certificate remains open. The next study should focus on a missing proof step. Another similar grid without new error analysis would leave this gap open.

## Results for the source and causality

The mechanical model contains a material mass, a moving support mass, a prepared pump mass and two separate elastic channels. The preparation supplies **0.015 J** and **0.3 kg·m/s**. The source receives no external energy during the 60 s model interval. Both channels are 360 m long. The first interaction with an endpoint occurs after this interval.

All **18 registered checks** passed. The largest relative energy residual was $1.018\times10^{-14}$ and the largest momentum residual was $5.052\times10^{-15}$ kg·m/s. The matrix exponential and independent DOP853 integration differed by at most $1.620\times10^{-12}$ per state component in the SI units used.

At a distance of 6 m and a propagation speed of 3 m/s, the response begins only after **2 s**. All earlier values are exactly zero in the retarded field solution. No numerical precursor was filtered out. At 2.5 s, the displacement is approximately 0.009280756 m.

After 60 s, approximately 0.005893489 J remains locally, 0.003642605 J is in the measurement channel and 0.005463907 J is in the reservoir. Omitting the reservoir produces an apparent energy deficit equal to its contribution. The energy remains accounted for.

Ideal local controllability and observability each have rank 6. A deliberate test with coincident internal frequencies reduces observability to rank 4, documenting a specific limitation. The neutral translation mode persists. Neither a return to the original position nor a feasible reset has been demonstrated. Longitudinal stress and a fully three-dimensional material body lie outside this model.

## Exact covariant field certificate and negative conclusion

A second, separate source model uses four real classical canonical scalar fields with a positive kinetic matrix and a non-negative local potential. We derived the full tensor **within this field class** explicitly. All four symbolic conservation identities vanish exactly on the equations of motion. The vacuum mass matrix is positive and the characteristics lie on the metric light cone.

For every real null vector, we have the exact identity

$$
 T_{\mu\nu}k^\mu k^\nu
 =\sum_a(k^\mu\partial_\mu\phi_a)^2\geq0.
$$

**Decision.** Under the same Einstein–matter assumptions, this classical, minimally coupled canonical source class cannot supply a target tensor that requires pointwise negative null energy. This useful exclusion leaves open quantum-renormalised stress, non-canonical kinetics, non-minimal coupling and modified gravity.

The field names “pump”, “support” and “reservoir” identify no existing materials. The certificate proves local mathematical closure. Global spacetime evolution, irreversible heat dissipation and a realisable engine remain unproved. See the recorded [covariant protocol](../experiments/source/COVARIANT_PROTOCOL.json).

## Next six proof tasks

1. **Validated scattering solution.** Derive horizon and far-boundary series with remainders. Build an interval ODE and matching method that encloses amplitude and flux. Supply a valid interval for each frequency. Requested solver tolerances alone are insufficient.
2. **Low-frequency tail.** Prove a uniform remainder bound on the entire missing interval. Include the positive, previously unintegrated contributions above channel 6. Keep unknown terms marked as unknown in the budget.
3. **Actual finite-frequency integrals.** Combine the validated response with outward-rounded adaptive integration. Certify the underlying function between samples as well as the stored interpolation model.
4. **Tighten the high-frequency bound.** Use the analytical remainder to calculate which cutoffs can meet the 0.1% sub-budget. Certify only the additional interval this requires and prove the remaining bound analytically. Register the revised method in advance.
5. **Infinite channel tail.** Use barrier suppression to construct a joint frequency and channel bound with a proved remainder. Neither a fit to channels 34–50 nor a uniform bound of 1 per channel gives a convergent final proof.
6. **Choose and close a physical source class.** Specify a concrete constitutive law and a valid material scale. Include the actuator, reservoir, longitudinal supports and interactions in one action. Test the tensor, conservation, causal speeds and bounded control. If a class provably rules out the required NEC violation, stop optimising it for that same target tensor.

## Execution, preservation and resumption

The frozen campaign is `response-source-20261213`. Its **one initial execution succeeded**. No corrective run was used. The hard limits are 120 s for the response audit, 60 s for the source suite and 30 s for the exact checks. The work used **no paid services**.

The registered reproduction command follows.

```bash
python scripts/reproduce.py \
  --campaign response-source-20261213 \
  --output-dir run-output/response-source-20261213-reproduction
```

This command is for an explicitly authorised independent reproduction. The existing successful attempt record precludes another run. A different output directory, branch or checkout must never reset that budget. A substantively new proof protocol requires a new registered assignment. Renaming a repeated run is insufficient. `SWG_STOP=1`, `STOP`, `STOP_RESEARCH` and `STOP_SWG` still apply.

Source code, complete outputs, version details and review remain together on GitHub. Publication on a research branch or issue leaves the merge pending. The usual required review and CI on the exact source revision govern the merge. Missing CI evidence leaves only that step open. The scientific conclusion remains unchanged. **Partial integral proofs and two explicit source models are available. A fully certified Schwarzschild result, a complete physical source device and FTL remain undemonstrated.**
