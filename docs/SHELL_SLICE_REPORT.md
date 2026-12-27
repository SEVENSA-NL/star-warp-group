# Three tests of warp and shell models

22 December 2026 · [Preregistered protocol](../experiments/shell_slice/protocol.json) · [Raw results](../results/shell-slice-20261222/) · [Contribute](../CONTRIBUTING.md)

**A favourable energy condition does not guarantee usable interior space.** In the rest-to-rest trajectory studied, the spherical shell satisfies the tested energy conditions between acceleration pulses. At a peak speed of 0.9c the inner radius shrinks from 10 m to 1.458 mm, failing the assumed 1 m minimum final radius. The other model, with prescribed warp geometry, retains a negative energy integral for all five selected profiles. The two models have different assumptions and their energy figures cannot be interchanged.

## 1. When does the shell satisfy the energy conditions?

[SWG-F-0011](../findings/SWG-F-0011.json) · [Intervals and controls](../results/shell-slice-20261222/shell.json) · [Bolívar, Abellán and Vasilev, preprint v1, §3.2](https://arxiv.org/html/2612.29547v1)

The calculation checks Eq. 27 over the **entire** domain of Eq. 28. We take that domain as given. With G = c = 1, compactness is x = 2M/R, v = dR/dτ is the derivative of the radius with respect to wall proper time, and y = R d²R/dτ². We use 0.74 ≤ x ≤ 0.76, −0.0001 ≤ v ≤ 0 and |y| ≤ 0.0001. The peak speed in section 3 has a different meaning.

Write A = √(1+v²), B = √(1−x+v²), d = A−B and t = (x/2+y)/B−y/A. Normalised surface density is S = 8πRσ = 2d and pressure is P = 8πRp = t−d. We bound each root outwards on a grid with step 10⁻¹² using integer square roots, then calculate with exact fractions. The table rounds the lower bounds down.

| Quantity | Calculated lower bound | Source bound |
| --- | ---: | ---: |
| S | 0.980196077 | ≥ 0.9800 |
| S + P = d + t | 1.215431608 | ≥ 1.2152 |
| S + 2P = 2t | 1.450667139 | ≥ 1.4504 |
| S − P = 3d − t | 0.694318240 | > 0.5 |

All four bounds hold. The last row tests the other sign in the dominant energy condition. At x = 3/4, v = 0 and y = 0 we obtain exactly S = 1 and P = 1/4. At y = −3/4 and +3/4, respectively, S + 2P and S − P vanish. Just beyond those boundaries they become negative. These controls lie outside the contraction range tested.

The check covers only spherical contraction between pulses. We did not rederive the deformed pulses, material law, radiation source or whether the entire motion stays within the assumptions.

## 2. Does changing the profile reduce negative energy?

[SWG-F-0012](../findings/SWG-F-0012.json) · [Exact ratios](../results/shell-slice-20261222/slice.json) · [Jusufi and Lobo, EPJ C 86, 1358 (2026), §§3–4](https://doi.org/10.1140/epjc/s10052-026-16621-z)

For m = 2n+1 and profile f = 1−rᵐ/(r²+ℓ²)^(m/2), the product rule gives f′ = −mℓ²r^(m−1)/(r²+ℓ²)^((m+2)/2). The angular integral of sin²θ over the sphere is 8π/3. Equation 4.1 then gives E = −(vₛ²/12)∫₀^∞ r²(f′)²dr. Substituting r = ℓ tan(u) turns the integral into m²ℓ(I₂ₘ−I₂ₘ₊₂), where Iₖ integrates sinᵏ(u) from 0 to π/2. For n = 1 the recurrence I₀ = π/2, Iₖ = (k−1)Iₖ₋₂/k gives exactly **E = −(15π/1024) vₛ² ℓ**. A second calculation using the beta function gives the same five coefficients.

| n | Relative magnitude of E at fixed ℓ | At fixed radius of maximum slope |
| ---: | ---: | ---: |
| 1 | 1.0000 | 1.0000 |
| 2 | 1.4583 | 1.0312 |
| 4 | 2.1366 | 1.0683 |
| 8 | 3.1017 | 1.0966 |
| 16 | 4.4570 | 1.1142 |

The table compares absolute values at the same nonzero vₛ. Maximum slope occurs at radius ℓ√(2n/3). Holding it fixed requires ℓₙ = ℓ₁/√n. With minimum length l₀ the full series therefore requires ℓ₁ ≥ 4l₀. The four alternatives produce 3.12% to 11.42% more negative energy in absolute terms. Wall thickness and usable space may differ. Other profiles might perform better.

The integral is of energy density for observers normal to one spatial slice. It gives neither a construction budget nor the total energy of a device. The null control at constant shift already follows from the chosen derivative. The formal speed factors test the scaling law. The complete curvature and tensor test E051 remains open.

## 3. How much space remains after braking?

[SWG-F-0013](../findings/SWG-F-0013.json) · [Bounds and five scenarios](../results/shell-slice-20261222/cavity.json) · [Bolívar et al., v1, Eqs. 35–36](https://arxiv.org/html/2612.29547v1)

At peak speed βc this acceleration and braking schedule gives the final-to-initial radius ratio q = ((1−β)/(1+β))³. Mass scales by the same factor. The volume ratio is q³. The initial radius of 10 m follows the published example. We chose the illustrative requirement of a 1 m final radius.

| β | Final radius from 10 m | Initial radius needed for a 1 m final radius |
| ---: | ---: | ---: |
| 0 | 10 m | 1 m |
| 0.1 | 5.4771 m | 1.8258 m |
| 1/3 | 1.25 m | 8 m |
| 0.5 | 0.3704 m | 27 m |
| 0.9 | 1.458 mm | 6,859 m |

The ratio strictly decreases. After 48 bisections the threshold for this example is between **0.365971973c and 0.365971974c**. Analytically the same threshold follows from β = (∛10−1)/(∛10+1). This applies to the prescribed schedule and these two radii. Minimum clearance during deformed pulses may be smaller. The passenger is a freely falling point. The effect of real payload remains unknown.

## Evidence and next steps

[GitHub registration](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-7961382706) at 17:45:17 UTC, [first execution](../results/shell-slice-20261222/run_receipt.json) at 17:45:27 UTC. All 21 controls passed (5 + 10 + 6). We retained the negative clearance result. Three previously published ledgers were copied byte for byte into the isolated workspace. The current state of older machines was not established. Their calculations were never resumed.

Separate AI checks within the same session covered the derivation, code and provenance. Independent external replication remains open. The original catalogue still lists 21 of 100 model investigations and zero laboratory transport experiments. These three supplementary calculations provide no evidence for faster-than-light transport or a working engine.

The next question is whether the minimum free radius during nonspherical pulses can be bounded. This requires a lower bound over all relevant angles and times. Contributors may also independently tighten the intervals or challenge the profile comparison using a better preregistered geometric measure. [Choose a task](../data/agent-tasks.json) and coordinate in [#7](https://github.com/SEVENSA-NL/star-warp-group/issues/7).
