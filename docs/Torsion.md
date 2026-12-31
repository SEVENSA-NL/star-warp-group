# Axial modes of four candidate walls

P1-2 · SWG-F-0055 · [Registration](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-8251917257) · [Local screen](Acoustic.md) · [Output](../results/acoustic-20261231/torsion.json)

All four paths qualified for an axial perturbation calculation at C = 0.375. In this fixed metric the 16 tested wall and angular-order pairs have a positive lowest squared frequency on every grid. This is a consistency check on a restricted elastic sector. Positive local shear stiffness already implies a positive energy in this sector. The polar sector that produced the earlier static crossing remains untested in time.

## Torsional equation and clock

Apply [Samuelsson and Andersson, v2, equations 2–5](https://arxiv.org/pdf/astro-ph/0609265#page=2) with the two traction-free boundaries of the present shell. Their source concerns a neutron-star crust. Using its equation on these four elastic profiles is a new modelling assumption. There is no magnetic field or perturbed gravitational field. Let N be the lapse normalized at infinity, F = √(1−2m/r), H = ρ+p_t, and use the squared shear speeds vᵣ² and vₜ² for azimuthal polarization in the local rest frame. The angular amplitude y(r,t) obeys

    W y_tt = (P y_r)_r − W Q y,     P y_r = 0 at either face,
    W = r⁴ H/(N F),   P = r⁴ N F H vᵣ²,   Q = (ℓ−1)(ℓ+2) vₜ² N²/r².

Time t is Schwarzschild coordinate time normalized at infinity. Local static proper time is N dt. The angular displacement does not change the radius to first order. This equation does not test moving radial boundaries. Multiplying by y_t and integrating gives the conserved energy ∫[W y_t² + P y_r² + W Q y²] dr/2 with boundary flux P y_r y_t. At ℓ=1 a uniform displacement is a neutral rigid rotation. At ℓ≥2 the potential is positive when the supplied speeds and weights are positive.

## Method and results

On each of the 65, 129 and 257 node grids use actual areal spacings, trapezoidal mass weights wᵢ, and edge spring sᵢ = (Pᵢ+Pᵢ₊₁)/(2Δrᵢ). There are no springs beyond the two faces. Divide the tridiagonal matrix on both sides by the square roots of the weights. For a nonzero eigenvector x in the original coordinates,

    ω² Σ wᵢ xᵢ² = Σ sᵢ (xᵢ₊₁−xᵢ)² + Σ Qᵢ wᵢ xᵢ².

Thus ω² ≥ min Qᵢ. A negative test matrix with diagonal zero and off-diagonal −1 has one negative eigenvalue and detects the opposite sign. The rigid test requires |ω₀²| below 1e-7 times the next eigenvalue and unit overlap with the constant displacement to 1e-8.

The entries below are **ω₀ r_out**, in units c=1, on the 257-node grid. They are angular frequencies at infinity multiplied by each wall's own outer radius. The stored key redshift_scaled_frequency denotes precisely this product. There is no conversion to hertz without a physical scale.

| A/B | Relaxed speed / c | ℓ=2 | ℓ=3 | ℓ=12 | ℓ=24 |
|---:|---:|---:|---:|---:|---:|
| 0.60 | 1 | 0.776715 | 1.224893 | 4.658564 | 8.991588 |
| 0.65 | 1 | 0.745219 | 1.176587 | 4.516513 | 8.727553 |
| 0.75 | 1 | 0.682413 | 1.078651 | 4.204979 | 8.186227 |
| 0.65 | 0.89 | 0.669501 | 1.056949 | 4.054612 | 7.837184 |

The largest relative change between the two finest grids was 4.45e-6 to three significant digits, below 0.002. All four rigid controls passed. For each ℓ≥2 the first three mass-normalized radial modes start at rest with amplitudes 1/ωⱼ and equal energies. Evolve each analytically as cos(ωⱼ t)/ωⱼ for twenty periods of the lowest frequency. These are exact time functions of the discrete equations up to arithmetic error. We reconstructed the nodal kinetic, radial and angular energies at 1,601 equally spaced instants. The maximum relative error with respect to 3/2 was below 7.37e-11 against 1e-7. The archive retains every twentieth sample. The energy diagnostic checks normalization and discretization consistency. It cannot reveal instabilities omitted from the operator.

## Rotation and thermal relaxation, separate reduced test

To distinguish gyroscopic splitting, heat exchange and artificial gain, use a dimensionless two-component displacement X, velocity V and internal relaxation amplitude Θ with J(x,y) = (−y,x). Scale frequency to one. In dimensionless time τ set

    X′ = V,   V′ = −X−2ΩJV−gΘ,   Θ′ = gV−kΘ,
    d[(|X|²+|V|²+|Θ|²)/2]/dτ = −k|Θ|².

The model tests a passive thermal reservoir variable. It supplies neither a temperature field nor a rigidly rotating relativistic solution. The constants are diagnostic choices. Start at X=(1,0) and V=Θ=0. Sample the matrix exponential at 321 points from 0 to 40π. At g=0 the oscillation frequencies are √(1+Ω²) ± Ω. Pure rotation conserves energy. At g=0.2 and k=0.3 the final fractions of initial quadratic energy were 0.25465 at Ω=0 and 0.25307 at Ω=0.1. With Ω=0.1 and k=−0.03 the fraction was 55.19. This deliberately active control grows. None of these fractions is a prediction for the four walls.

[Lean](../formal/Shell.lean) checks edge work, positivity of the angular factor, the discrete lower bound from the supplied energy identity and the reduced energy balance and sign. It does not derive the axial PDE or eigenvalue identity, certify computed numbers or establish physical stability. [Readback tests](../tests/test_torsion.py) verify the records without rerunning the study. [Entry point](../experiments/acoustic/registered.py) · [Source](../experiments/acoustic/torsion.py) · [Receipt](../results/acoustic-20261231/torsion-ledger.json). Next, formulate the polar perturbation problem with metric dynamics and moving traction-free faces. Determine rotation, heat transport and dissipation coefficients independently before coupling those effects.

English rendering of the request from Chris Klokkers / Sevensa and analysis by OpenAI Codex based on [3b67b88d](https://github.com/SEVENSA-NL/star-warp-group/tree/3b67b88d341e9831394addbc7546222577f2501a). No external replication.
