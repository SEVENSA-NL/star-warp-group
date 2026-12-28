# Angular integration and recoil from the exterior source

28 December 2026 · [SWG-F-0037](../findings/SWG-F-0037.json) · [Lean](../formal/FluxTrip.lean) · [Earlier calculation](AFFINE_RECOIL.md)

**Scope.** We start at the exterior null-dust component in [Bolívar, Abellán and Vasilev, arXiv:2612.29547v1, section 2.1, equations (2)–(3)](https://arxiv.org/html/2612.29547v1#S2.SS1). The radiation rate is measured in the instantaneous rest frame of the exterior momentum. Units are G = c = 1. A dot denotes differentiation with respect to the exterior coordinate u. Neither the wall clock nor the interior passenger clock is used.

## From density to the two moments

For radius r > 0 and direction cosine q = cos θ, take

$$
T_{uu}=\frac{-\dot m-3ma q}{4\pi r^2}.
$$

With axial symmetry, integrating the azimuth gives a factor of $2\pi$. Reversing the polar limits accounts for the sign of $dq=-\sin\theta\,d\theta$. In this frame an outgoing light ray carries axial momentum per unit energy q. Use the profile $f(q)=2\pi r^2 T_{uu}$ on $[-1,1]$. Lean checks the radius cancellation in `reduce`. The inputs are the density, angular measure, energy weighting and momentum weighting.

The more general profile $f(q)=(A+Bq+Cq^2)/2$ allows an explicit control outside the affine family. The theorem `cubic` differentiates a quartic primitive and applies the fundamental theorem of calculus to a real interval integral. Applying it to both f and qf gives `moments`:

$$
E=\int_{-1}^{1}f(q)\,dq=A+C/3,\qquad
P=\int_{-1}^{1}q f(q)\,dq=B/3.
$$

In the affine case C = 0, nonnegative emission at both ends implies $-A\le B\le A$. For A > 0 this gives $|P|/E\le1/3$ by `affine`. In `excluded`, the nonnegative profile $(1+q)^2/2$ gives $E=4/3$, $P=2/3$, hence $|P|/E=1/2$. This uses the same normalization as the source. The raw polynomial integrals in the initial calculation omit the common factor 1/2.

## Mass and momentum balance

Substitute $A=-\dot m$, $B=-3ma$ and C = 0. The theorem `balance` recovers the source rates $E=-\dot m$ and $P=-ma$ directly from its matter component. For $m\ge0$, requiring nonnegative density in every direction gives $3m|a|\le-\dot m$ via `sourceLoss`, including zero emission. With the paper's choice $\dot m=-3m|a|$ and positive emission, `saturated` gives efficiency exactly 1/3. Direction reversal reverses the axial momentum sign. The ratio is undefined physically at zero emission, which is why the efficiency statements require positive energy.

The separate coordinate calculation below checks the exterior density. Still open are the junction equations, exterior existence for a quadratic profile and the stability of any material shell. A positive angular function by itself does not supply a spacetime solution. An extension beyond the affine ceiling must produce the new exterior field and check the full stress tensor and matching conditions.

Original analysis by Star Warp Group with OpenAI Codex assistance. No empirical measurement or external replication.

## Deriving the source in the exterior chart

[Coordinate identities](../formal/Exterior.lean) · [Proofs for the integrated motion](../formal/FluxTrip.lean)

Use equation (1) of the cited preprint. The coordinates are ordered u, r, q, φ, indexed 0 through 3. Work away from the polar coordinate singularity with r > 0 and w = 1−q² > 0. The independent nonzero metric entries are

    g00 = −1 + 2m/r − 2arq + a²r²w
    g01 = −1       g02 = ar²       g22 = r²/w       g33 = r²w

The inverse has entries g^01 = −1, g^11 = 1−2m/r+2arq, g^12 = aw, g^22 = w/r², g^33 = 1/(r²w). In particular g^00 vanishes. Use primes for u derivatives. To reproduce the sparse computation, form the symmetric connection and its trace

    2Γⁱ_jk = Σ_l g^il (∂k g_lj + ∂j g_lk − ∂l g_jk)
    Z_j = Σ_i Γⁱ_ji = (0, 2/r, 0, 0)_j
    R_jk = Σ_i ∂i Γⁱ_jk − ∂k Z_j + 2Γ¹_jk/r − Σ_il Γⁱ_jl Γˡ_ki.

The u derivative on functions of m,a is m′∂m+a′∂a. In the divergence only the upper-zero connection is differentiated in u. It depends on m and a but not their derivatives. No second time derivatives survive. The φ derivative vanishes. The trace is an exact gradient, so R is symmetric. Each component with a single φ index vanishes by reflection. The seven remaining contractions give

    R_00 = −2(m′ + 3maq)/r²
    R_01 = R_02 = R_11 = R_12 = R_22 = R_33 = 0.

The scalar curvature vanishes since g^00 = 0. With zero cosmological term the Einstein equation now gives the density above. Angular integrals use its continuous extension to q = ±1. Setting a and m′ to zero gives vacuum.

SymPy 1.14.0 supplied the sparse coordinate expressions. Lean checks the explicit algebra of the inverse products, connection components, trace, Ricci contractions and division by 8π. The theorem indices give the row, column or upper and lower connection indices. For example, connection100 checks twice Γ¹_00. Suppressed zero summands, generation of the coordinate derivatives, index assembly, the Einstein equation and the chart interpretation remain outside the formal proof. This is not a manifold-level verification.

## From four-momentum to a journey bound

Let χ be exterior rapidity in a fixed asymptotic frame. Under an axial Lorentz boost, energy plus axial momentum transforms by exp χ (`boosted`). Assume the only outgoing four-momentum is the flux being integrated. For the positive null component conservation gives

    (m exp χ)′ = −(E + P) exp χ.

Substitute the two actual integrals. The product rule cancels the mass derivative and gives χ′=a for m>0. Thus the usual identification of a with the exterior rapidity rate follows from this balance. It is not a statement about passenger acceleration. The source density and conservation are connected by `fromDensity` and `acceleration`.

Take differentiable mass and rapidity, continuous mass derivative and a on the closed interval, and positive mass throughout. The fundamental theorem of calculus applied to log m gives

    ∫ 3|a| du ≤ log m_initial − log m_final.

The proof `accumulated` makes this a real integral. On each interval the same inequality bounds the loss by either signed rapidity increment times three. Apply `leg` with opposite signs before and after a time p with χ(p)=Ξ. For rest at both endpoints, `trip` yields m_final/m_initial ≤ exp(−6Ξ), even with intermediate reversals. No assumption of reaching the bound is needed. The identity tanh Ξ=9/10 gives exp(2Ξ)=19 by `speed`. Hence `benchmark` gives 1/6859. This is an upper bound on the exterior mass fraction under the stated assumptions. Neither mission feasibility nor a stable material wall follows.
