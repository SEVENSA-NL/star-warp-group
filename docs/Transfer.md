# An independent static calculation for the elastic wall

P0-1 and P0-3, 31 December 2026. Chris Klokkers / Sevensa requested this follow-up in Dutch. OpenAI Codex translated the research scope and provided the derivation, implementation and text. This is a separate implementation in the same research session, with the old numerical answer known. No external replication or laboratory data are claimed.

## Scope of the comparison

At [9e9379c2](https://github.com/SEVENSA-NL/star-warp-group/tree/9e9379c214cb70c672d89eaa2bab5aef9f9a1225), the [equilibria](ELASTIC_WALL.md), [angular equations](ELASTIC_ANGULAR_METHOD.md), [MAT-04 protocol](../experiments/elastic_angular/protocol.json) and [results](ELASTIC_ANGULAR.md) specify the benchmark. This calculation independently constructs the static first-order system from those published equations, including the lapse and conservation equations below. It does not import, execute or adapt the old solver. Both methods share the published model and face conditions. A common error in those inputs could survive this test.

Use G = c = relaxed density = 1. Let C = 2M/(r_in + r_out). P0-1 checks the *first sign-changing static mode* for relaxed ratio A/B = 0.80, Poisson ratio zero and relaxed longitudinal speed 1. The accepted comparison is angular order 3 and C = 0.34076739 within 0.0001. P0-3 requires P0-1 agreement before testing A/B = 0.60, 0.65 and 0.75 at Poisson ratio 0.20 and speed 1, plus A/B = 0.65 at speed 0.89. The older exploratory A/B = 0.70 case was known, as was a weak-gravity check of A/B = 0.75. Neither is counted as a new independent discovery.

## Equilibrium by collocation

Use h = log(X/B) in [log(A/B), 0] as independent variable. Set u = m/r, t = log(r/X), g = radial logarithmic strain, b = 4π B². Let α be the squared relaxed longitudinal speed, β = α ν/(1−ν), μ = (α−β)/2. Rescale density and pressures by 4π r², writing the scaled quantities as U, P, Q for mass energy, radial and tangential stress. Then

    f = 1−2u,  D = d log r/dh = exp(g−t) sqrt(f),  N = b exp(2h−g),
    U = N [1 + α(g²/2+t²) + β(2gt+t²)],
    P = −N(αg+2βt),  Q = −N[βg+(α+β)t],
    A₀ = (u+P)/f,  E = (U−u)/f.

Dots denote derivatives with respect to log r, so d/dh = D times the dot derivative. Write A₀ for the logarithmic lapse derivative, distinct from the inner relaxed radius A. The radial balance equation and mass equation give

    u̇ = U−u,   ṫ = 1−1/D,   ḃ = 0,
    ġ = [(U+P)A₀−2(Q−P)−2(P+Nβ)ṫ]/(P+Nα).

The fourth variable b is free until the outer compactness is fixed. Impose u = 0 at the cavity and αg+2βt = 0 at both faces. Solve simultaneously for all four fields using SciPy boundary-value collocation. Continue in C over 51 equidistant points from 0.01 to 0.375. Check increasing b, boundary residuals and collocation residuals. Increasing b on this grid is a branch diagnostic. It cannot certify absence of radial instabilities or folds between nodes.

## Static perturbations

Take L = ℓ(ℓ+1), ℓ = 2 through 12. The six integration variables are W = w/r, v, R = 4πr² δp_r, Y = 4πr S, H = H₀ and J = Ḣ. The symbol Y here denotes shear, not a spherical harmonic. With τ = −2μNv, the published algebraic constraints give

    H₂ = −H−4τ,   Z = A₀(H₂−H)+H+H₂−4Y/f,   K̇ = Z−J,
    (L−2)K = 2f[A₀K̇+Z−(2A₀+1)H₂]−LH−4R.

The strain changes follow from the inverse radial map X'(r) = exp(−g)/sqrt(f). In particular r X''/X' = E−ġ. Use

    T = K + 2W/D − Lv,    δg = −[R+(P+Nβ)T]/(P+Nα),
    δQ = −(Q+Nβ)δg−[Q+N(α+β)/2]T,    δU = −(U+P)δg−(U+Q)T,
    Ẇ = δg−H₂/2−W(1+E−ġ),
    v̇ = −W/D²−Y[1−exp(−2d)]/(2μNfd),   d = g−t.

For d = 0 use the limit [1−exp(−2d)]/d = 2. In radial conservation the derivative of the factor r² in R cancels the 2R part of the spherical divergence. In angular conservation the traceless angular Hessian contributes (1−L/2)τ. This yields

    Ṙ = −A₀(δU+R)+2δQ+LY/f−J(U+P)/2−K̇(P−Q),
    Ẏ = −(1+A₀+E)Y−δQ−τ(1−L/2)−H(U+Q)/2−H₂(Q−P)/2.

For lapse n_l the static field equation is Δ₃ n_l/n_l = 4π(ρ+p_r+2p_t). Vary log n_l by H/2 times the harmonic. The variation of the radial divergence uses the derivative of K−H₂/2, while the perturbation of the radial inverse metric contributes −H₂ times the background source. The angular Laplacian gives −L. Therefore

    Ḣ₂ = −J+8μN[v̇+(2−ġ−2ṫ)v],
    J̇ = −(1+2A₀−E)J + [LH+2(δU+R+2δQ+H₂(U+P+2Q))]/f
         −2A₀K̇ + A₀Ḣ₂.

## Boundary transfer and controls

Free faces require R = W[(U+P)A₀−2(Q−P)] and Y = QW. In the cavity J = ℓH. In the exterior J/H is the log-r derivative of the decaying static metric solution in the angular method, evaluated analytically using the shifted hypergeometric function. At each face the material value satisfies J−J_vac = A₀(H₂+H)−2W(U+2Q)/f. These relations determine three columns at the start and three constraints at the end.

For 16, 32 and 64 radial cells propagate the columns by a two-stage fourth-order Gauss-Legendre transfer. QR factorization with positive triangular diagonals changes the column volume by a positive factor. Positive row normalizations at the outer boundary also preserve signs. Evaluate the signed determinant and refine each detected sign change with Brent's method. Record the determinant a millionth in C to each side of the recovered root, clipped to its original sampling interval. The smallest singular value of the row-scaled outer constraints acting on the propagated orthonormal basis measures the minimum joint traction and metric mismatch for a unit boundary state.

As a consistency check compare the algebraic change in K per cell with the integrated differential constraint for K on all six local basis vectors. Normalize the absolute difference by one plus the absolute magnitudes of both endpoint values and the integrated change. This differential check shares the algebraic and background equations. It does not independently verify the material law. Record the worst local defect, differences of matching roots on the two finest grids, and sign-change counts by order. Flag sampled same-sign minima smaller in magnitude than 2% of both neighbors. An isolated tangency or two nearby roots can still evade a finite grid.

The Lean statements in [Shell.lean](../formal/Shell.lean) check free-face cancellation, the continuous sign-change argument, its numerical threshold implication if an exact bracket is established, and the insufficiency of same-sign samples. No Lean certificate covers collocation, propagation, interval signs, absence of other roots, or the physical equations. The screen does not compute initial energy, causal speeds throughout strained matter, odd parity, time evolution, growth rates, rotation, or manufacturability. A candidate without a sampled crossing remains unresolved for dynamics. A detected static mode fails the stated screening criterion. Neither outcome proves transport.

## Numerical comparison and scope

[Prior registration](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-8250124643) · [Frozen choices](../experiments/transfer/protocol.json) · [Calculation](../experiments/transfer/wall_check.py) · [P0-1 data](../results/transfer-20261231/reproduce.json) · [P0-3 data](../results/transfer-20261231/thick.json) · [Readback tests](../tests/test_transfer.py)

**P0-1 met the comparison criterion.** Each grid found one sign change for each of ℓ = 3, 4 and 5, in that order of compactness. No other sampled order had a sign change.

| Cells | First C, ℓ=3 | Next C, ℓ=4 | Last C, ℓ=5 | Largest sampled K defect |
| ---: | ---: | ---: | ---: | ---: |
| 16 | 0.3407676792 | 0.3410188474 | 0.3639547890 | 1.63e-7 |
| 32 | 0.3407675896 | 0.3410186440 | 0.3639544199 | 4.79e-9 |
| 64 | 0.3407675840 | 0.3410186312 | 0.3639543967 | 1.44e-10 |

The first fine-grid result differs from the original 0.34076739 by 1.94e-7, within 0.0001. At C ≈ 0.3407665840 and 0.3407685840 the computed determinants were about +1.853e-7 and −1.853e-7. All nine crossings were bracketed with normalized joint boundary residuals below 3.25e-16, against a 1e-6 limit. The largest displacement between matching roots on the finest two grids was below 2.32e-8, within 0.0001. The difference from the original result exceeds that drift. These grids share a collocated background. The drift is not an error enclosure for the continuous determinant.

**P0-3 recorded no sign changes** in any of four walls with ν = 0.20, at all three resolutions for ℓ = 2 through 12 and 51 compactness points from 0.01 to 0.375. With no roots to compare, the stored zero drift is a placeholder.

| Relaxed A/B | Relaxed speed / c | Largest sampled K defect, 16 cells | Same, 64 cells |
| ---: | ---: | ---: | ---: |
| 0.60 | 1 | 8.39e-7 | 5.43e-10 |
| 0.65 | 1 | 5.31e-7 | 3.59e-10 |
| 0.75 | 1 | 2.07e-7 | 1.56e-10 |
| 0.65 | 0.89 | 4.11e-7 | 2.40e-10 |

All five paths had increasing sampled scale, matching crossing counts by order, falling K defects and no close-minimum flags. Maximum sampled equilibrium face residuals were below 1.26e-13 (limit 1e-9), with RMS defects below 1e-8 (limit 1.1e-8). The [first stage](../results/transfer-20261231/reproduce-ledger.json) and [second stage](../results/transfer-20261231/thick-ledger.json) each ran once. Both are closed. Inspect the records without replaying them.

**Physical admissibility remains open.** The negative baseline result rules out the tested path under the registered static criterion. The four thicker cases have no resolved sign change. Tangencies and closely spaced crossings may be missed. Relaxed sound speed does not establish causal propagation in strained material. Before any claim of stability, check characteristic speeds, energy, the full perturbation spectrum and time evolution independently. A useful next comparison is A/B = 0.65 at the two registered sound speeds with independent background refinement.

## Provenance

A [smoke test](../results/transfer-20261231/smoke.json) at A/B = 0.83, ν = 0.12 used three compactness values outside the registered comparison paths. The subsequent runs used the existing reproduce module's lock, ledger, STOP and subprocess functions with a [two-stage entry point](../experiments/transfer/registered.py). The archived commands were `python3 -B -m experiments.transfer.registered reproduce` and, after checking the first receipt and freezing the second inputs, `python3 -B -m experiments.transfer.registered thick`. The [P0-1 registration](../results/transfer-20261231/reproduce-registration.json) binds the source and protocol. The [P0-3 registration](../results/transfer-20261231/thick-registration.json) also binds the first output. These local digest records and the public issue establish the intended sequence, without an external timestamp on each input hash. Use `python3 -m unittest discover -s tests -p test_transfer.py -v` for the archived checks.
