# The slower wall trades stiffness for a wider speed margin

**P1-1 · SWG-F-0055 · 31 December 2026** · [Registration](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-8251917257) · [Calculation](../experiments/acoustic/acoustic.py) · [Data](../results/acoustic-20261231/acoustic.json) · [Readback](../tests/test_acoustic.py)

At the target compactness, lowering the relaxed longitudinal speed from 1 to 0.89 at A/B = 0.65 reduces the fastest local squared speed from 0.982746 to 0.802039. It also lowers the smallest squared speed from 0.280323 to 0.201818. Both paths and the two other walls clear the local checks. This admits four profiles for a separate torsional test. It gives no global stability certificate.

## Results

Use G = c = relaxed density = 1. The Poisson ratio is 0.20 throughout. C is twice the gravitational mass divided by the sum of the two areal face radii. All speeds are measured in the material rest frame. The first three numerical columns after the relaxed speed describe C = 0.375. The last column takes the smallest light-cone margin over **all 51** compactness values. The dominant energy margin is (ρ−max|pᵢ|)/n, with n the particle density.

| Relaxed A/B | Relaxed speed | Energy margin | Smallest v² | Largest v² | Minimum 1−v² along path |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0.60 | 1 | 0.850662 | 0.285351 | 0.984734 | 0.000002322 |
| 0.65 | 1 | 0.843820 | 0.280323 | 0.982746 | 0.000002565 |
| 0.75 | 1 | 0.830466 | 0.270183 | 0.978187 | 0.000003059 |
| 0.65 | 0.89 | 0.848023 | 0.201818 | 0.802039 | 0.196233 |

For the first three walls the closest approach to light speed occurs at the weakest sampled gravity, C = 0.01. For the slower wall it occurs at C = 0.3166. Across all four paths the minimum principal inertia per particle exceeds 1.000003. At C = 0.375 the slowest mode in each case occurs at the inner face and the fastest inside the material. Restricting the screen to the faces would miss those maxima.

## Independent reconstruction of the static states

The [earlier calculation](Transfer.md) used collocation in log material radius. Here we shoot in x = X/B with unknown inner hoop strain and scale b = 4π B². The [archived scales](../results/transfer-20261231/thick.json) enter the comparison only. The previous perturbation equations are never rerun. Both methods share the [constitutive law](ELASTIC_WALL.md). For related work on the importance of two traction-free faces and the limits of weak-gravity conclusions, see [Le, arXiv:2605.25417v3](https://arxiv.org/abs/2605.25417v3).

Let y = r/B, j = m/B, t = log(y/x), g the radial logarithmic strain, n = exp(−g−2t), α the squared relaxed longitudinal speed, β = αν/(1−ν), μ = (α−β)/2. Write W = ρ/n, P = pᵣ/n and Q = pₜ/n. For the fixed material

    W = 1 + β(g+2t)²/2 + μ(g²+2t²)
    P = −αg−2βt,     Q = −βg−(α+β)t.

A prime here differentiates in x. Put f = 1−2j/y. For the log lapse L the static mass, metric and anisotropic force equations give

    y′ = exp(g)√f,    j′ = b y² n W y′
    L′ = (j/y + b y² n P)y′/(f y)
    (α+P)g′ = (W+P)L′ − 2(Q−P)y′/y − 2(P+β)(y′/y−1/x).

At x = A/B impose j = 0 and P = 0. Solve for P = 0 at x = 1 and the specified C. Rescale the lapse to √f at the outer face, fixing time at infinity. Integrate with DOP853 at relative tolerances 1e-8 and 1e-11 and absolute tolerances one hundredth as large. Follow each branch by continuation from weak gravity. Each adaptive integration supplies 257 equally spaced output sites in x including both faces. The 65- and 129-node grids subsample those same sites. The grids test sampling and the two integrations test solver sensitivity. They do not bound errors between sites or prove uniqueness of the branch.

## All directions at a given state

Use the relativistic characteristic equation of [Karlovini and Samuelsson, equations 108–114 and section 7](https://arxiv.org/abs/gr-qc/0211026v2). In an orthonormal rest frame the linear densities are exp(−eᵢ) with e = (g,t,t). For each pair the logarithmic density derivative of the principal pressure, divided by n, is pᵢ/n + β + (α−β)δᵢⱼ. For distinct radial and hoop strains the stress difference Q−P = 2μ(g−t) gives the two shear coefficients

    R = μ d/(1−exp(−d)),    H = R exp(−d),    d = 2(g−t).

The coincident limit is μ. Denote the radial and tangential inertias per particle by I = W+P and J = W+Q. By tangential symmetry rotate the direction into one meridional plane. With squared radial direction cosine z in [0,1] the inertia-normalized in-plane symbol has diagonal and off-diagonal entries

    A = [H(1−z)+(α+P)z]/I
    D = [(α+Q)(1−z)+Rz]/J
    F = k√(z(1−z)),    k = (β+P+R)/√(IJ).

Changing the sign of one direction component flips F without changing the spectrum. The remaining polarization has squared speed [μ(1−z)+Rz]/J. In particular the archived radial2 and hoop2 for this polarization are R/J and μ/J. One can equivalently use β+Q+H in the numerator of k since R−H = Q−P.

To test a lower speed-squared bound subtract it from every diagonal. The three shifted diagonals are affine functions of z, so checking both endpoints suffices for their signs. With shifted in-plane diagonals u+dz and v+ez, using d here for the first slope, the determinant is

    (de+k²)z² + (ue+vd−k²)z + uv.

Write these coefficients as a, b and c. Only if a > 0 and −2a < b < 0 is an interior check necessary. In that case require b² ≤ 4ac. The resulting nonnegative quadratic form covers all polarizations. Apply the same lower-bound algorithm to the negative symbol for the upper bound. The numerical search uses 47 bisections. The initial interval is bounded above by the smallest diagonal endpoint and below by that value minus |k|/2 minus one, since |F| ≤ |k|/2.

## Checks and decision

The relaxed control at α = 0.81 recovers squared speeds 0.30375 and 0.81. A deliberately incorrect block with both diagonal entries 0.5 and k = 1.2 has principal speeds squared 0.5 but reaches −0.1 and 1.1 at z = 1/2. This tests both rejection directions. A separate control deforms the stretch by a rank-one increment with direction (0.6,0.8,0), recomputes log strains from singular values, and differences W twice with step 0.0002. For six polarizations at a synthetic strain and at each target midpoint the largest discrepancy from the unnormalized acoustic form per particle was below 1.59e-7 against 2e-6.

The maximum absolute face or compactness residual was below 9.44e-16 against 1e-8. Scale disagreement was below 6.33e-11, common-site state drift below 3.49e-10 and squared speed or margin drift below 2.52e-10, each against 1e-5. The extrema drift from 129 to 257 sites was below 9.69e-8 against 1e-4. These five diagnostics appear in this order in each drift array. The margins arrays record the minima of dominant energy per particle, inertia per particle, v² and 1−v² on each grid. Every recorded minimum exceeds the 1e-7 decision buffer. A resolved margin below −1e-7 rejects a path under the registered rule. Borderline values or failed controls remain unresolved. The tests read the archived data and independently reconstruct the final-state bounds from the stress differences.

The [input record](../results/acoustic-20261231/acoustic-registration.json) and [receipt](../results/acoustic-20261231/acoustic-ledger.json) bind the single completed stage. The historical commands are `python3 -B -m experiments.acoustic.registered acoustic` followed by `python3 -B -m experiments.acoustic.registered torsion` only for eligible walls after the new input freeze. Inspect archived results without replay.

[Shell.lean](../formal/Shell.lean) checks a stored energy inequality, a longitudinal bound, determinant reduction, the vertex test, polarization positivity and the synthetic counterexample. These statements assume the specified scalar laws and matrix reduction. Lean does not derive the Fresnel tensor, solve the boundary problem, verify floating-point signs or imply positive global perturbation energy. Finite path sampling leaves open the unsampled regions, dynamical gravitational feedback, other material laws and real materials. Next check perturbations with moving faces and metric response.

English translation and analysis of the request from Chris Klokkers / Sevensa with OpenAI Codex, starting from [3b67b88d](https://github.com/SEVENSA-NL/star-warp-group/tree/3b67b88d341e9831394addbc7546222577f2501a). Internal analysis with prior exposure to the static screens. No external replication or physical transport result.
