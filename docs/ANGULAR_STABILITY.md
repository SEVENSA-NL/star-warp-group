# Can the shell stay round? · MAT-03, Newtonian limit

[Code](../experiments/angular/newtonian.py) · [Computed values](../results/angular-20261224/newtonian.json) · [Rapport in het Nederlands](ANGULAR_REPORT_NL.md)

**24 December 2026 · exploratory algebra, not preregistered · no external review.** In the Newtonian limit a thin fluid shell does not stay round, and friction cannot prevent that. An elastic wall can in this linear model, if it is stiff enough for its thickness. Formally extrapolated to the gravity of our radial studies, the wall must be about 12% to 20% of the radius thick, made of a material whose sound speed equals c.

The fluid instability is known. [Bičák and Schmidt](https://arxiv.org/abs/gr-qc/9903021) found it in Newtonian gravity. [Pitre, Schneider and Poisson](https://arxiv.org/abs/2604.05980) found it in general relativity at every compactness, adiabatic index and angular order ℓ≥2 they sampled numerically. What follows applies it to our wall models and adds damping, shear and bending. We make no novelty claim.

## Fluid shell

Take a shell of radius R, surface rest-mass density S and pressure P. Gravity balances pressure when P/S=GM/(4R). Displace it radially by $WY$ and along the surface by $V\nabla Y$, with $L=\ell(\ell+1)$ and $\Gamma=d\ln P/d\ln S$. In units R=1 and GM/R²=1, write $c_2=\Gamma/4$. Solving the Poisson equation on both sides gives

$$
\ddot W=\tfrac14(L-2)W-2(c_2-\tfrac14)(2W-LV)+W-\frac{L(V+2W)}{2(2\ell+1)}
$$

$$
\ddot V=c_2(2W-LV)-\frac{(\ell+1)W-LV}{2\ell+1}
$$

With $v=\sqrt L\,V$ this is $\ddot x=-Kx$ with K symmetric. Its determinant is

$$
\det K=-\frac{(\ell-1)\ell(\ell+1)\left[(\ell+2)(2\ell-3)\Gamma-4(\ell-2)\right]}{16(2\ell+1)},
$$

which agrees with Eq. 221 of Pitre et al. in the HTML version, Eq. (10.62) in the PDF. For Γ≥3/2, the condition for radial stability, it is negative at every ℓ≥2. Exactly one mode then grows. The growth rate approaches ℓ/2 at large ℓ: pressure buckles a wall that has no stiffness against bending.

| Γ | ℓ=2 | ℓ=3 | ℓ=4 | ℓ=10 |
| --- | ---: | ---: | ---: | ---: |
| 2 | 0.51 | 1.09 | 1.63 | 4.70 |
| 3 | 0.44 | 1.01 | 1.57 | 4.67 |
| 4 | 0.41 | 0.98 | 1.53 | 4.65 |

Rates are in $\sqrt{GM/R^3}$. The fluid slopes η=0.6 and 0.8 of our radial studies correspond to Γ=η(S+P)/P=3 and 4 at the starting radius, where S in this formula is the energy density 0.5 and P=0.125. Those shells have GM/(Rc²)=0.375. Extrapolating the weak-field rate to that strong gravity gives an e-folding time of about 4R/c for ℓ=2 and 0.4R/c for ℓ=10 on a distant clock. The radial studies ran to wall times 100 and 200, which is twice as long on that distant clock. The numbers are indicative.

No source we found gives the growth rate at exactly our compactness and Γ. The modes plotted by Pitre et al. reach GM/(Rc²)≈0.30 at Γ=2. Their static tidal constants for Γ=3 and 4 stay finite and negative up to the radial stability limit, which lies beyond 0.375. That makes the instability very likely for our shells but does not prove it.

## Damping does not help

Add linear friction with a finite matrix D, without changing the static stiffness K, so $\ddot x+D\dot x+Kx=0$. The function $f(s)=\det(s^2+sD+K)$ is continuous, equals det K<0 at s=0 and is positive for large s. It therefore has a root s>0. Friction can slow the growth but cannot remove it. The argument does not cover feedback, or materials that also add a static restoring force, such as an elastic solid.

In the Newtonian limit this applies to the MAT-02 rest states. Their heating is second order in the velocities, so it adds no linear term, and the stored heat only changes P/S and Γ. This assumes that heat moves with the wall and is not conducted along it. We have not derived the result at GM/(Rc²)=0.375, where gravitational waves also carry energy. MAT-02 did not test nonspherical motion, so its rest states are established only under forced spherical symmetry.

## Elastic wall

An isotropic plate of thickness h, density ρ, Young modulus E and Poisson ratio ν adds shear and bending stiffness. With surface shear modulus μ₂ and bending stiffness D₂, both divided by S and in the same units,

$$
K_{vv}\to K_{vv}+\mu_2(L-2),\qquad K_{WW}\to K_{WW}+D_2(L-2)(L-1-\nu).
$$

E and ν are tangent moduli in the compressed wall. For ν=0.3 and all ℓ≥2 stability needs the following.

| h/R | Required (E/ρ)/(GM/R) | Classical buckling | Formal largest GM/(Rc²) with sound speed ≤ c |
| --- | ---: | ---: | ---: |
| 0.2 | 1.43 | 2.07 | none below 0.5 |
| 0.1 | 3.07 | 4.13 | 0.24 |
| 0.03 | 11.5 | 13.8 | 0.065 |
| 0.01 | 37.2 | 41.3 | 0.020 |
| 0.001 | 399 | 413 | 0.0019 |

The classical column is Zoelly's sphere-buckling formula. Our matrix reproduces it when the gravity perturbation is removed. Self-gravity resists ripples in a sheet, which lowers the required stiffness by 3% at h/R=0.001 and 31% at 0.2. Compactness limits above about 0.1 lie outside weak gravity and are formal.

The wall is compressed by (1−ν)/(4e), where e is the required value in the table. That is 6% at h/R=0.1 and 12% at 0.2, even in weak gravity, so linear plate theory is strained there. During review a separate AI agent solved the three-dimensional prestressed problem. It confirmed the thin-wall values and found that the required stiffness at h/R=0.1 and 0.2 can be up to 17% and 32% higher, depending on how the modulus is defined. That calculation is not archived here.

At GM/(Rc²)=0.375 the formula gives h/R≈0.15 for ν=0.3 and 0.12 for ν=0. The reviewer's stricter definition gives 0.19 for ν=0.3. Nearly incompressible materials need more. Treat this as a scale and not a design value. Real shells also buckle below the classical load because of imperfections.

Known materials are far away. With steel, E≈200 GPa and ρ≈7850 kg/m³, buckling alone limits a wall with h/R=0.1 to GM/(Rc²) of about 9×10⁻¹¹. Diamond reaches about 1×10⁻⁹. Strength can bind sooner. The wall stress is ρGM/(4R) at any thickness, so steel yielding at 0.4 GPa is limited to about 2×10⁻¹². Our radial studies assumed 0.375. These are rounded handbook values.

## Consequence for the programme

- An infinitely thin perfect-fluid wall is not viable without another stabilising mechanism. More radial studies of that wall would not change this.
- The next material model needs finite thickness and tangential elastic stress. [Le](https://arxiv.org/abs/2605.25417) derives such relativistic shells and shows that nonnegative isotropic pressure alone cannot support one with two free faces. That work leaves even-parity nonspherical and rotating stability open, and warns that thin-shell instabilities do not carry over to finite thickness without a separate derivation.
- The open part of MAT-03 is therefore relativistic: do elastic shells of finite thickness have a growing angular mode, and at which compactness?

## Related radial result

[Idrissov](https://arxiv.org/abs/2610.17629) gives an exact radial threshold for the same Minkowski-Schwarzschild wall: a causal wall can be radially stable only above R≈2.3703931 GM/c². Our [earlier static screen](SIX_METHODS.md) found 2GM/(Rc²)≈0.843741892629, which is the same radius. That paper appeared in October 2026 and deserves the credit.

## Checks and limits

Tests confirm the published determinant and trace for ℓ up to 40, the free translation at ℓ=1, the radial threshold Γ=3/2, the friction argument, the bending energy by direct integration and Zoelly's buckling load. A separate AI agent rederived the fluid and thin elastic results and found no error in them. Its comments on the claims have been applied. That is a shared-session review, not external replication. The model is linear, Newtonian and nonrotating. It assumes uniform isotropic compression in the wall. No propulsion, FTL or material realization is shown.

**What would refute this:** a growing mode in a thin elastic wall, h/R≪1, that clearly exceeds the required stiffness in weak gravity, or a stable perfect-fluid thin shell with Γ≥3/2.
