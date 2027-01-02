# Two moving faces of a thick elastic wall

[SWG-20270101-POLAR-INNER](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-8275150766) · [Plan](https://github.com/SEVENSA-NL/star-warp-group/issues/7#issuecomment-8275150025) · [Elastic law](Acoustic.md) · [Proofs](../formal/Shell.lean) · [Regression tests](../tests/test_polar.py)

Both wall models need a pressure correction at **each** displaced surface. The two corrections have opposite signs for equal positive radial displacements. Tangential stress also enters because the surface normal tilts. Setting the Eulerian radial pressure perturbation to zero changes this boundary problem.

## Boundary data and conventions

Use the [archived states](../results/acoustic-20261231/acoustic.json) at relaxed A/B = 0.65, C = 0.375, Poisson ratio 0.20 and relaxed longitudinal speeds 1 and 0.89. Set G, c and relaxed density to one. The background line element is −N²dt² + A²dr² + r²dΩ². Here A = 1/F, F = √(1−2m/r). The metric coefficient A is unrelated to the relaxed radius in A/B. Time t is normalized at infinity. Local static proper time is N dt.

Take a polar quadrupole with factor Y exp(iωt), where Y is a spherical harmonic of order 2. A prime means differentiation in areal radius, a dot differentiation in t. Use the displacement ξʳ = U Y and ξᴬ = −V DᴬY, with the time factor understood and U = r F W. On a given face U is the signed shift toward increasing radius, including on the inner face. Assume a material boundary, no surface layer, no heat flow, and vacuum on the other side. The two interfaces have independent displacement data coupled through the bulk equations.

The conventions follow [Le, Lau, Ajith and Yagi, v1, section IV and appendix B.2](https://arxiv.org/pdf/2612.06782v1#page=19). Their stellar material and regular central elastic basis are specific to their problem. Here only the cavity vacuum extends to the centre. We adapt the projected traction equations to a hollow wall and use the repository's logarithmic elastic energy.

## Traction and flux at either radius

Contract the mixed stress tensor with the gradient of r−R−U Y. In the background the radial pressure vanishes at R. At first order the mixed radial, angular and temporal flux coefficients must each vanish,

    N₁ = δpᵣ + U pᵣ′
    T₁* = δTʳ_A / D_A Y − pₜ U
    E₁ = δTʳ_t / Y + ρ U̇.

The quotients denote harmonic coefficients, never division at angular nodes. The first term δpᵣ also denotes a coefficient. The flux equation follows from comoving motion for the assumed nondissipative wall. The outward orientation from the material multiplies all three by −1 at the inner face and +1 at the outer face. Each face must vanish separately. A net balance can hide a failure at both faces.

In Le et al. notation δpᵣ = −r² X − T₁ and the angular stress coefficient is r F² T₂. Dividing by −r² and r F² respectively gives their (B59) and (B58),

    X + T₁/r² − (F/r) pᵣ′ W = 0,       T₂ − pₜ W/F = 0.

Under the passive radial shift z Y the displacement increases by z, while the three Eulerian coefficients change by −z pᵣ′, +z pₜ and −ρ ż. Each full residual is unchanged. For example, a nonzero displacement with δpᵣ = −U pᵣ′ satisfies the pressure condition even when a fixed-coordinate test rejects it.

The anisotropic equilibrium equation on the material side, evaluated at pᵣ = 0, gives r pᵣ′/ρ = 2 pₜ/ρ − (m/r)/(1−2m/r). The regression test reads the two endpoints of each stored profile and checks the following dimensionless coefficients against the unrounded calculation.

| Relaxed speed | Inner r pᵣ′/ρ | Outer r pᵣ′/ρ |
| ---: | ---: | ---: |
| 1.00 | +0.363446 | −0.451293 |
| 0.89 | +0.372939 | −0.457774 |

The archived pressure residuals are below 10⁻¹² in these units. The table evaluates the zero-pressure formula with those archived fields. The signs pertain to stored approximations. They do not bound background integration error or determine a mode frequency.

## Incremental logarithmic response

Let γ be the rest-space metric, k the advected reference metric, B = γ⁻¹k and E = −log(B)/2. Their background principal logarithmic strains are g,tₕ,tₕ. With number density n, squared relaxed speed α and β = αν/(1−ν), the mixed material stress is

    S = −n [β tr(E) I + (α−β) E].

The Lagrangian change obeys ΔB = −γ⁻¹ Δγ B. At zero radial pressure the density variation drops out of ΔSʳ_r. In a principal frame the divided difference of −log(B)/2 between eigenvalues exp(−2g) and exp(−2tₕ) gives the mixed coefficient below. For equal strains use the continuous shear limit.

    ΔSʳ_r = −n [α Δg + β Δ(t₁+t₂)]
    ΔSʳ_A = −n R F² Δγ_rA
    R = (α−β) d / [2(1−exp(−d))],     d = 2(g−tₕ),     R(0) = (α−β)/2.

In Regge–Wheeler gauge take h_rr = −r² A² H₂ Y and h_AB = −r⁴ K Ω_AB Y. The induced material perturbation is h + Lie_ξ γ on spatial components. The angular trace uses D²Y = −6Y. Removing the harmonics gives

    Δg = U′ + (A′/A) U − r² H₂/2 = F (W+r W′) − r² H₂/2
    Δ(t₁+t₂) = 2U/r + 6V − r² K
    F² Δγ_rA / D_A Y = U − F²r² V′.

For positive n, R, α, r and F, eliminating the two free tractions yields the same formulas at either face, evaluated with the respective material data,

    W′ = [α(r² H₂/2 − F W) − β(2 F W + 6 V − r² K)] / (α r F)
    V′ = W/(r F).

These are the Lagrangian form of the two traction conditions. Imposing them in addition to independent Eulerian tractions without connecting the variables would double count conditions. A fluid with zero shear needs separate treatment.

## Metric junction on each side

Use common surface coordinates yⁱ = (t,θ,φ) and the same increasing-radius normal on both sides. Write the background as A²dr² + qᵢⱼ dyⁱdyʲ, let u = U Y exp(iωt), and take D on the unperturbed timelike surface. For each component set Sᵢⱼ = Dᵢ h_rj + Dⱼ h_ri. Perturbing the induced metric and the extrinsic curvature q′/(2A) on the graph r = R+u gives

    δq_face = hᵢⱼ + u q′ᵢⱼ
    δK_face = (h′ᵢⱼ − Sᵢⱼ)/(2A) − h_rr q′ᵢⱼ/(4A³)
              + u [q″ᵢⱼ/(2A) − A′ q′ᵢⱼ/(2A²)] − A Dᵢ Dⱼ u.

Require zero jump in **both** tensors between cavity and material at the inner radius and between material and exterior at the outer radius. Use one-sided derivatives. A is continuous on the background here. Its derivative and the second derivatives of q can jump. In particular a blanket requirement that all Eulerian metric derivatives agree can give a wrong answer. Lean checks the component transformation under u → u+z with h → h−Lie_(z ∂r) g, using 4A³ times the second expression. This checks radial coordinate changes. Intrinsic coordinate identifications are fixed.

## Regular cavity and outgoing exterior

The cavity has m = 0 and constant lapse Nᵢ. The quadrupole vacuum master equation is Z″ + [(ω/Nᵢ)²−6/r²] Z = 0. At zero frequency Z = a r³ + b/r². Both terms solve the equation away from zero. The second diverges at the centre. At any positive inner radius,

    r Z′ − 3Z = −5b/r².

Thus one Robin condition selects exactly the regular branch in this family. For nonzero frequency put x = ωr/Nᵢ and v = x² Z. The equation becomes x v″ − 4 v′ + x v = 0, with derivatives now taken in x. A regular and singular pair for v is

    v₁ = (3−x²) sin x − 3x cos x,       v₂ = (3−x²) cos x + 3x sin x.

They start as x⁵/15 and 3. Their Wronskian is −x⁴, so impose v₁ v′ − v v₁′ = 0. This works at nodes and excludes the singular coefficient. Use the separate static formula at ω = 0. The regular condition acts on the vacuum master field. Match reconstructed geometry to the elastic side using the displaced junction above.

For the Schwarzschild exterior use [equations (B61)–(B73)](https://arxiv.org/pdf/2612.06782v1#page=19) with nℓ = 2, f = 1−2M/r and D = dZ/dr* = f Z′. In their vacuum amplitude convention K = gZ+D and −rH₁ = hZ+kD. For r > 2M, M ≥ 0,

    g = (6r²+6Mr+6M²)/[r²(2r+3M)]
    h = (−2r²+6Mr+3M²)/[(r−2M)(2r+3M)],     k = −r²/(r−2M)
    gk−h = −(2r+3M)/(r−2M)
    Z = (kK+rH₁)/(gk−h),      D = (−hK−grH₁)/(gk−h).

Use the vacuum amplitudes after matching and keep their radial scaling consistent. For exp(+iωt), the outgoing wave has asymptotic phase exp(−iωr*). Project against the exact outgoing basis using Zout D − Z Dout = 0 when outgoing and incoming solutions are independent. This is equivalent to zero incoming amplitude. An asymptotic plane wave at a finite radius is only a control. At ω = 0 require the static asymptotically decaying exterior for an isolated perturbation, with the external tidal component set to zero. A static H₁ cannot be inferred by dividing a metric perturbation by ω.

## What the proof checks

The Polar namespace proves the two static derivatives, vacuum residual, exact exclusion of b, algebraic dynamic identities for supplied trigonometric jets, the projection test, independent face residuals, radial gauge cancellation, the fixed-pressure counterexample, traction conversion, slope elimination, the quadrupole determinant numerator and inverse. Real linear component tests apply separately to real and imaginary parts. The wave projection and inverse hold over fields, including the complex numbers.

The metric variation, elastic differential, field equations, harmonic reconstruction and choice of vacuum bases enter as model inputs. No formal derivation of the Einstein equations, uniqueness of the basis, control of truncation error or coupled polar spectrum is claimed. Next assemble an independent radial transfer system with these two interfaces. Reject any mode with a nonzero junction or traction residual, singular interior component or incoming exterior component. Check constraints, gauge controls and convergence before attributing growth to either material. No historic integration was repeated.

English rendering and analysis by OpenAI Codex for Chris Klokkers / Sevensa, based on [93a51866](https://github.com/SEVENSA-NL/star-warp-group/tree/93a51866f451636fe63a88c29bd653f5ed721a52), with prior exposure to the archived study.

### Scope of the combined test

`surfaceElimination` keeps each of the nine pairs of metric and extrinsic curvature components. `bothInterfaces` requires ordered radii, both surfaces and both vacuum projections. Apply the surface conditions separately to the two real quadratures. The projection data are independent arguments. Obtaining the face jets and projections from one bulk solution, in the same normalization, remains an input. An overall conversion factor at a matching radius must multiply both Z and D and stay fixed during vacuum propagation.
