# A reciprocal force test for the saturated gravity law

**P1-4 · BS-08 · SWG-EG-03 · SWG-F-0053 · 31 December 2026**
[Fluid registration](https://github.com/SEVENSA-NL/star-warp-group/issues/36#issuecomment-8251917759) · [Force registration](https://github.com/SEVENSA-NL/star-warp-group/issues/5#issuecomment-8251918300) · [Earlier scalar test](EGTest.md)

**Decision.** Neither of the two density-dependent models reproduces both uniform cores. The quadratic choice restores the exterior probe force but develops a growing short-wave mode in cold matter. A separate mixed-work test rules out an exact potential for the stipulated force on an open set of spherical mass profiles containing the example below. Restricting the force law to selected equilibria changes that question.

The target comes from differentiating the **saturated** equality in [Verlinde, equations 7.40–7.42 and qualifications after 7.43](https://arxiv.org/pdf/1611.02269v2#page=39). In natural units c = 1, use k = 4πG, a = a₀/6 > 0 and g_B = GM(r)/r². The target extra inward acceleration is

    h_target = √[a(g_B + krρ)].

At equal enclosed mass and radius, this gives g = √(a g_B) in vacuum and 2g in a uniform core. The usual baryonic pull g_B can be added to both. The calculations isolate the additional force. They extend the estimator beyond its stated equilibrium conditions. The two field models, their dynamics and this extension are our hypotheses.

## Coupling and conservation

Use physical coordinate time in a fixed flat frame, measured in length units. A nonrelativistic fluid has mass density ρ, velocity u, current j = ρu, internal energy per volume e(ρ) and pressure p = ρe′−e. The same ρ supplies scalar charge and inertial mass per volume. Let φ be dimensionless, v = ∂ₜφ, b = ∇φ and q = |b|. Take constant χ > 0, density scale ρ* > 0 and

    y = ρ/ρ*,     f = 1+y  or  1+4y²/3,     μ = f⁻²,
    W = μ q³/(3ak),     P = ∂W/∂b = μ q b/(ak),     J = ∂W/∂ρ,
    L = ρ|u|²/2 − e − ρφ + χv²/(2k) − W.

The gradient energy W has units of energy density and introduces no spatial origin. Use variations conserving fluid mass. The density derivative J belongs to the potential U = φ+J felt per unit mass. Primes on e or μ denote density derivatives. The equations are

    ∂ₜρ + div j = 0,
    ρ(∂ₜu + u·∇u) = −∇p − ρ∇U,
    χ∂ₜv/k = div P − ρ.

Use smooth data for ρ, u, φ and v in a finite ball. For the static tests set u = v = 0, require regular central flux and fix φ at the outer boundary. External support is needed for a prescribed uniform core. We compute the local force without asserting hydrostatic equilibrium. For perturbations take compact initial data inside the smooth material and retain the boundary fluxes. No global evolution is solved.

Put E_m = ρ|u|²/2+e and K = χv²/(2k). With no applied forcing the energy and momentum densities and fluxes are

    E = E_m + K + W + ρφ,         F = (E_m+p)u + jU − vP,
    L_i = j_i − χ v b_i/k,        Π_ij = j_i u_j + b_i P_j + (p + K + ρJ − W) δ_ij.

Indeed ∂ₜ(K+W)−div(vP) = −ρv + J∂ₜρ. The fluid contributes −j·∇U to its energy equation. The product rules for ρφ and jU give ∂ₜE+div F = 0. For momentum, differentiating −χvb_i/k and adding ∂ⱼ(b_iP_j + Kδ_ij) gives ∂ᵢW−J∂ᵢρ+ρ∂ᵢφ. The fluid force and ∂ᵢ(ρJ−W) cancel this, giving ∂ₜL_i+∂ⱼΠ_ij = 0. The wall of a finite domain can exchange momentum. Any applied support adds force and work terms. This is a fixed-frame system with no dynamical spacetime or guarantee of positive total binding energy.

## Static comparison

Integrate the field equation on a sphere. On the outward gradient branch,

    μq² = a g_B,     q = f g,     h = ∂ᵣU = q + ∂ᵣ[μ′ q³/(3ak)].

For smooth positive profiles with finite density gradients these expressions are continuous away from r = 0. In a uniform neighbourhood krρ = 3g_B and q scales as √r. Thus

    h/g = f − ρ(∂f/∂ρ)/3.

Each row below compares a core with the exterior at the same enclosed mass and radius. With ρ* fixed the two different core densities correspond to different pairs. The exterior entry is the acceleration on an infinitesimal amount of the same fluid in the dilute limit, with ambient density and its gradient zero. There q = g varies as 1/r, hence h = g − μ′(0)g³/(akr).

| Force ratio h/g | Exterior probe | Core y = 1 | Core y = 3/2 |
| --- | ---: | ---: | ---: |
| Saturated target | 1 | 2 | 2 |
| Affine f | 1 + 2g²/(ρ*akr) | 5/3 | 2 |
| Quadratic f | 1 | 13/9 | 2 |

Matching only the scalar gradient in vacuum would miss the first discrepancy. A smooth transition to vacuum also needs control of the density derivative in ∂ᵣJ. The comparisons apply locally, with no abrupt density interface. Both choices approach the ratio 1 as the uniform density tends to zero, while the saturated core ratio stays 2.

## The coupled characteristic test

Freeze a smooth fluid at rest with ρ > 0 and q > 0. Let ξ be the longitudinal fluid displacement, δρ = −ρ div ξ at principal order, and ψ the scalar perturbation. For a plane wave with unit normal n let l = n·b/q and z = l². Restrict ξ to n. Normalize ψ and ξ by multiplying by √(χ/k) and √ρ, respectively. Their kinetic matrix is the identity. The Hessian of W + e on the two derivative amplitudes gives the squared normal speed matrix

$$
H(z)=\begin{pmatrix} A(1+z)/2 & -lB \\ -lB & D \end{pmatrix}.
$$

    A = 2μq/(aχ),     B = √(kρ/χ) μ′ q²/(ak),     s = ρ e″,
    D = s + ρ μ″ q³/(3ak) = s + T − K_c,
    T = B²/A = 2ρ(∂f/∂ρ)²q³/(ak f⁴),     K_c = 2ρ(∂²f/∂ρ²)q³/(3ak f³).

Here K_c is a stiffness correction, separate from the field kinetic energy K. The direct ρφ coupling has only one derivative in the displacement action. It is lower order. Transverse fluid displacements have no compressive principal stiffness. For spatial wave vector κ the two longitudinal eigenvalues equal ω²/|κ|². The matrix is real symmetric. A negative eigenvalue gives exponential growth at a rate proportional to |κ| in the frozen continuum. An eigenvalue above one exceeds the background light speed in that normal direction.

Requiring H and I−H positive semidefinite in every direction reduces to checking the diagonals at z = 1 and two radial margins. The determinants are affine in z. At z = 0 the diagonal entries already pass when the radial diagonals do. With 0 < A ≤ 1 and 0 ≤ D ≤ 1 the remaining conditions are

    det H(1) = A(s−K_c) ≥ 0,
    det(I−H(1)) = (1−A)(1−s+K_c) − T ≥ 0.

For affine f, K_c = 0, so cold matter (s = 0) is marginal at principal order. For quadratic f, K_c > 0, giving a negative radial squared speed for cold matter. At y = 3/2 the correction K_c equals 2T/9. As a separate diagnostic set A = 1/2 and s = 1/4 in the affine symbol. For T = 1/4, 3/8 and 1/2 the light margin is +1/8, 0 and −1/8, respectively. Even in the last case the diagonal entries are only 1/2 and 3/4. These are local coefficient controls, without a claim that the prescribed static cores realize them. This tests normal characteristics in a rest frame, without establishing nonlinear well-posedness, global causal propagation, or stability at finite wavelength.

## Can any reduced static potential give exactly the target?

Use a dimensionless enclosed mass label m = M/M₀ and radius R(m) = r/r₀ with R′ > 0. Now primes mean differentiation in m. The dimensionless force magnitude from the target is

    H = r₀ h_target = √[aGM₀(m/R² + 1/(R R′))].

The second term uses 4πρr² dr = dM. Assume a twice continuously differentiable reduced potential V on a neighbourhood of a radial profile, with first variation ∫ H δR dm up to a constant normalization. This assumes ordinary inertial work per mass and a force defined for all nearby profiles at the same fixed boundaries. It applies also to smooth elimination of stationary auxiliary fields if the resulting static potential has that first variation. Merely giving a force on selected equilibrium profiles does not imply this assumption.

On the annulus 1 ≤ m ≤ 2 choose R = m^(3/4) and write aGM₀ = 7ε²/3 with ε > 0. Let the variations be P₀ = (m−1)³(2−m)³ and P₁ = (m−1)P₀, extended by zero. Both are C², with vanishing boundary data through second derivative. Small amplitudes preserve the ordering of shells. For δH[P] = H_R P + H_{R′} P′ one has

    H_{R′} = −aGM₀/(2H R R′²) = −8ε/9,
    ∫ (P₀ δH[P₁] − P₁ δH[P₀]) dm = (−8ε/9) ∫ P₀² dm
                                     = (−8ε/9)/12012 = −2ε/27027.

The difference must vanish for commuting mixed derivatives of V. The ordinary baryonic term depends only on m and R and gives zero in this comparison. With the stipulated class of variations, exact saturation therefore fails this reciprocity test independently of the two trial actions. A rule with history, a restricted set of source states or a modified relation between force and work would require a separate test. The next question is which force remains after imposing a conservative response on admissible equilibrium profiles.

## Verification boundary

[Lean](../formal/Physics.lean), namespace StarWarp.EGFluid, checks the expanded local cancellations, force ratios, dilute criterion, density stiffness, reduction of determinant bounds, radial signs, control values and the mixed-work algebra under the stated inputs. The continuum variational derivation, background identification, principal symbol, spectral interpretation, potential regularity and integration remain outside Lean. [Five symbolic checks](../tests/test_eg_fluid.py) include a missing energy flux, both force laws, the directional Hessian, eigenvalues and the exact work integral. No new data fit or transport inference.

Chris Klokkers / Sevensa requested this continuation in Dutch. OpenAI Codex provided the English rendering and analysis from [3b67b88d](https://github.com/SEVENSA-NL/star-warp-group/tree/3b67b88d341e9831394addbc7546222577f2501a). Internal checks only.
