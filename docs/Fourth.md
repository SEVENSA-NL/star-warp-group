# The fourth term can cancel, but a pressure law fails

31 December 2026 · P1-3 · SWG-F-0049 · [Registration](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-8251917257) · [Cubic calculation](Angular.md) · [Junction laws](Junction.md)

**A regular quartic correction removes the next angular mismatch. Any actual flat filling in this class still needs a first-order pressure response with zero first-order density response.** This rules out a perfect thin shell with a differentiable equation of state depending only on surface density. It leaves open more general shells and the very existence of the matching.

## Fourth-order condition

Use the [switched family](Envelope.md) and [Podolský, v1, equations 18–21](https://arxiv.org/pdf/0806.2966#page=3), with initial mass, light speed and Newton's constant set to one. The variable u is exterior retarded time. Write q for the cosine of polar angle, w = 1−q², and r > 2 for the initial radius. Set α = 1−2/r and s = √α. Use a static round past and a C² join with smooth one-sided expansions, including angular derivatives at both poles. Assume enough differentiability to retain sixth-order terms before taking two time derivatives. With primes on f and g denoting angular derivatives,

    R = r + δ,    δ = u³ f + u⁴ g + O(u⁵),    d = f′,    e = f″
    k = h[4u(1−u)]⁴,    v = ∂ᵤk = 1024h u³ − 5120h u⁴ + O(u⁵)
    L = [4u(1−u)]³,    mᵤ = −L,    b = −L/(3m) − v(1+q) − c k.

Take 0 < h ≤ 1/96 and 0 ≤ c ≤ 2. Denote the flatness polynomial of D5 by P. At cubic order one already needs e = 3072 h r³. The **next** condition includes the nonlinear terms of the pullback. To see the cancellations, add the following terms to the linearized E, F and W of the cubic calculation, keeping the full time dependence of δ, b, k and v in those linear terms.

    E extra = 2(m−1)/r + (6q²−2)k − 9w f² u⁴ + O(u⁵)
    F extra = 3(q f²−w f d) u⁵ + O(u⁶)
    W extra = (f²+2q f d−w d²) u⁶ + O(u⁷).

For C = 4Fᵤq−2E_qq−2Wᵤᵤ, the linear terms in the higher δ derivatives cancel. The coefficient of u⁴ in C is

    4g″/r² + 61440 h r − 6144 h + N₄
    N₄ = −36 f² − 24q f d + 36w d² − 24w f e.

At the required orders, the cofactor vectors X/u, Y/u² and Z/u³ tend respectively to (−12 f, 12r q f), (−6d, 6r(f+qd)) and (−2e, 2r(2d+qe)). The determinant is −αr² + O(u²). Putting these into the [Gram identity](Junction.md#allow-interior-time-to-vary-with-angle) gives

    P = α(12288 h r³−4e) u³ + P₄ u⁴ + O(u⁵)
    P₄ = −4α[g″ + 1536 h r²(10r−1)] + 24r(3d²−2f e).

For f = e q²/2 + a q + b₀ with the required e, the general solution of P₄ = 0 is

    g = (r/α)[e²q⁴ + 4ea q³ + (9a²−6b₀e)q²]
        − 768 h r²(10r−1)q² + a₁q + b₁.

The four affine constants remain free at these orders. The profiles are polynomials in q and have zero polar-angle derivative at both axes. The regularized metric entries have finite limits there. As in the cubic calculation, strict timelikeness continues locally near u=0. At r=4, h=1/96 with zero affine constants, f=1024q² and g=33554432q⁴−4992q². Adding q² to g gives P₄=−4 everywhere. Large coefficients preclude inferring a useful operating interval from a truncation. No finite-order cancellation proves a flat filling.

## A necessary response of any such shell

Assume a regular, rotation-preserving flat filling actually exists. Align the initial interior Minkowski coordinates T, Z to the static past, with the cylindrical radius ρ = R√G fixed by the azimuthal norm. Then Tᵤ=s, Zᵤ=0, T_q=0, Z_q=r at the join. The first derivatives of the reduced metric E,F,W vanish there. Its nondegenerate Gram matrix therefore forces all second derivatives of T and Z to vanish there, by differentiating the inner products. In particular T_q = O(u³) and Z_q = r+O(u³) for smooth one-sided jets, since the initial second time derivatives vanish at every q. Using E=−α−6fu²+O(u³) and F=3rqfu²+O(u³) now gives

    Tᵤ = s + 3fu²/s + O(u³),    Zᵤ = 3qfu² + O(u³).

Use the normal pointing from interior to exterior on both sides, K equal to half the normal Lie derivative, and jumps exterior minus interior. On a fixed-angle line the lapse squared is α+O(u²). The exterior unit normal covector is (dr_ext−Rᵤdu−R_q dq)/√C_t, with C_t the timelike factor of D5 and C_t = α+O(u²). The metric perturbation starts at order three and the Christoffel correction at order two. Thus the exterior radial connection coefficient Γʳᵤᵤ = α/r² + O(u²). Projecting the acceleration onto the normal and using Rᵤᵤ=6fu+O(u²) gives the mixed time component. On the flat side use the spatial acceleration of (ρ,Z), parallel at leading order to (√w,q). The two results are

    K⁺ᵘᵤ = 1/(r²s) + 6fu/s³ + O(u²),    K⁻ᵘᵤ = 6fu/s² + O(u²).

The angular mixed components are s/r outside and 1/r inside up to O(u²). Indeed the displacement and angular derivatives start at order three, the tilt of the time tangent at order two, and the angular curvatures use no second time derivatives. Off-diagonal mixed components are O(u²), so they do not affect the first-order eigenvalues. In particular if the layer is perfect, its rest density and pressure have the same linear terms as in the initial frame. With the Israel law of D5, define Σ=8πrσ and Π=8πr times the physical surface pressure, using the fixed initial r. The static terms agree with [Martínez, v2, equations 2.4–2.6](https://arxiv.org/pdf/gr-qc/9601037#page=7).

    Σ = 2(1−s) + O(u²)
    Π = (1−s)²/(2s) + 6r(1−s) f u/s³ + O(u²).

For e>0 at least one of q=−1/2, 0, 1/2 has f≠0, since their second difference is e/4. There the right derivative of Π is nonzero. A differentiable relation Π=H(Σ) with finite slope gives derivative zero by composition. The density can be extended constantly to the inactive side. Its ordinary derivative exists at zero, so the resulting ordinary derivative of H(Σ) must also equal its right derivative. This is a constitutive obstruction at onset. It does not exclude independent internal state, anisotropic stresses or an externally driven response.

## Flux and a conservation check

The mixed curvature Kᵤq at order two comes from the projected spatial mixed derivative 3f′u². In the exterior the projection contributes a factor 1/s. The u derivative of the angular shift cancels from Γʳᵤq, and terms from ∂_q gᵤᵤ are O(u³). In the flat interior differentiating the radial unit vector adds an orthogonal term. Thus 8π Sᵘ_q = −3(1−s)f′ u²/s³ + O(u³). Its time derivative cancels the leading angular pressure gradient ∂_q(Π/r) in the angular divergence. The two angular components coincide through first order so the background sphere connection terms cancel. The radiation has zero projection on the angular tangent.

For the future unit tangent U at fixed angle and the outward normal n, define the outgoing flux as −T⁺(n,U). With [the Bonnor radiation coefficient](Bonnor.md) and D5 induced metric γ this equals N/(4πR²√C_t √(−γᵤᵤ)). The denominator tends to 4πr²α. Substitution at the two poles gives

    N₊ = 3k(2−4k+mc) + 2L + 6mv,    N₋ = 3k(2−4k−mc).

At the bright pole N₊/u³ tends to 128+6144h. At the dim pole the leading coefficient is 768h(2−c) at order four for c<2. At c=2 it is 6·256h(16−512h)>0 at order eight. These are local outgoing fluxes.

### First time-balance coefficient with radiation

One can also check the time component through the first generally nonzero radiation term. Let Δz = (w z′)′, Y = 1−3q², K = 256h, V = 4K and B₃ = −64/3−V. Here K denotes the fourth coefficient of k. Thus N₃ = 64−3q B₃−3YV/2 is the cubic coefficient of N. In the stated orientation, distributional stress conservation gives Dₐ Sᵃᵤ = −[T(n,∂ᵤ)] = N/(4πR²√C_t), where ∂ᵤ denotes the shell tangent. The minus sign cancels the exterior normal's negative u component.

The angular trace of the exterior curvature to fourth order is

    2√F/R + Rᵤ²/(r s³) + (bG)_q/s − Δδ/(s r²) + O(u⁵),
    F = −G_qq/2 − 2m/R − R(bG)_q.

Indeed the radial normal component is (F+Rᵤ)/√(F+2Rᵤ) to this order. The angular divergence of the normal supplies the last two explicit terms. Its lapse-gradient corrections start at order five. The shift in √F cancels (bG)_q/s. On the flat side integration of W fixes the fourth spatial coefficient in cylindrical coordinates to

    (√w [g + rK w/2], qg − rK(q+q³)/2 + constant).

Its radial projection is g+rKY/2 up to a translation proportional to q. Varying the trace of the round sphere under a normal displacement z gives −(Δ+2)z/r² by tracing the variation of its second form. Translation drops out. The spatial normal length adds Rᵤ²/(r s²) to the interior trace. Subtracting the two traces gives the order-four term of Σ, using Σ = −8πr Sᵘᵤ here.

    Σ₄ = −2g/(s r²) − 2(1−s)g/r + (1/s−1)Δg/r − 32/(sr)
           + 2Y K(1−1/s) + 9f²(1/s²−1/s³).

The cubic coefficients of the angular-time component K^q_u are

    exterior   −w[4g′ − r D′/2 + (1−rα)(B₃−Vq)]/(sr²)
    interior   −w[4g′ − 8rKq]/r²,    D = [w(B₃−Vq)]′.

The exterior projection includes Γʳᵤq at order three, equal there to −rD′/2−rα(B₃−Vq). Raising the angular index adds the static time-curvature term. The interior expression follows by projecting the mixed derivative of the spatial coefficient above. Hence for J = 8πr S^q_u,

    J₃ = w [4(1/s−1)g′ + 3B₃/s + (2r−(2r+3)/s)Vq]/r.

In the divergence, the lapse terms cancel, the changing area contributes 2Rᵤ/R and the mixed terms start at order four. With subscripts denoting coefficients and Π₁ the pressure rate above, direct substitution yields

    −4Σ₄ + J₃′ − 8g(Σ₀+Π₀)/r − 6fΠ₁/r = 2N₃/(sr).

The order-two equation has zero source and follows by replacing 4g by 3f in the linear geometric terms, with no pressure-rate product. This checks local conservation through cubic order only. It cannot certify the first nonzero outgoing flux balance at the dim pole, where the source starts later. The complete matching, stress model and higher-order conservation remain open. Next test an explicitly evolving surface stress with its energy source and angular current.

## Scope of verification

[Lean](../formal/Junction.lean) checks reduction of the supplied fourth coefficient, its zero condition, two numerical profiles, the pressure-rate difference, the three-point obstruction, the derivative of the candidate law the dim-pole coefficient sign and the first time-balance identity from the supplied jets. The [symbolic tests](../tests/test_fourth.py) independently expand the regularized pullback and check the reduced stress and flux expressions. The tensor pullback, Taylor bounds, identification and integration of the jets, interior immersion, curvature projection, constitutive assumptions and conservation interpretation remain external. No measured shell, dynamical stability or transport result follows.

English rendering of the request from Chris Klokkers / Sevensa with OpenAI Codex derivation and checks, based on [3b67b88d](https://github.com/SEVENSA-NL/star-warp-group/tree/3b67b88d341e9831394addbc7546222577f2501a). Internal analysis only.
