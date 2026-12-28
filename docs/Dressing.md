# A moving dressing and the two derivative insertions

[BS-01A](https://github.com/SEVENSA-NL/star-warp-group/issues/41) · [Lean](../formal/Dressing.lean) · [Frozen blocks](Grade.md) · [Multilinear variation](THREE_PROBES.md)

**Two different questions.** In a covariant first-order model the dressing equation follows from the connection equation. Redundancy alone does not turn the variational derivative into the curvature expression of (9.7). A transverse calculation isolates a discrepancy for both bracket choices.

## Source and conventions

Use [Weinstein, working draft v1.0, pp. 32–34 and 43–45](https://geometricunity.nyc3.digitaloceanspaces.com/Geometric_Unity-Draft-April-1st-2021.pdf#page=43), especially (5.6–7) and (9.2–10). Fix the underlying metric and reference geometry throughout. On a local bundle chart let W be the connection and B the reference connection in the initially dressed frame. In a fixed local trivialization write W as the original reference connection plus the independently varied one-form in (9.4). B is that reference connection acted on by the initial dressing. Thus U = W − B is the shifted torsion. Vary W and the dressing independently. All statements concern the ordinary right gauge action and the first-order bosonic sector.

Adopt the [degree-consistent pairing](Grade.md) of T with K applied to a two-form, where K = star composed with Shiab. The metric pairing on one-forms accounts for a second Hodge star. For signature (7,7), the resulting kinetic density has degree 14. We use the conventional quadratic term κ⟨U,U⟩/2 and a symmetric real trace pairing. Changing that coefficient changes a lower order term. We keep the factor 1/3 on the bracket exactly as in the draft and use the graded commutator on matrix-valued one-forms, so [u,v] = [v,u] and [u,u] = 2 u∧u. No conclusion below depends on a cubic convention for the linearized derivative test.

## Pulling the action back to one frame

Let the relative dressing be g, h = g⁻¹ and j = dg in a chosen spacetime direction. The moved connection and pulled torsion are

    B_g = h B g + h j
    U_g = g (W − B_g) h = (g W − j) h − B.

Both generators entering Shiab transform by conjugation. Curvature and the covariant exterior derivative transform in the same frame. With the metric fixed, Hodge operations commute with the internal rotation. Trace invariance then moves all terms to the initial frame. This is the essential covariance assumption. The [earlier frame calculation](Grade.md) checks its raw algebra. The reduction presumes the same gauge action on both generators, the covariant derivative and the curvature. It would fail for a background held fixed in only one of these places.

Use a scalar variation parameter t distinct from the spacetime coordinate. At t = 0 choose g = h = 1, j = 0 with derivatives ξ, −ξ and J = dξ. With W′ = α, the variation in the initial frame is

    δU_g = α + ξ W − W ξ − J = α − D_W ξ.

The spatial derivative of ξ and the commutator with W both matter. The pointwise Lean identities `finitePull`, `inverseJet` and `pullJet` establish the pullback and the derivative, given differentiable paths and the spatial derivative jet. The identification J = dξ uses smooth interchange of the two derivatives. The proof does not identify independent matrix jets with a globally admissible field.

## First-order equations

Let D = d_B and define integrated multilinear coefficients

    l(v)     = ⟨v, K F_B⟩
    b(v,w)   = ⟨v, K D w⟩ + κ⟨v,w⟩
    c(v,w,z) = ⟨v, K [w,z]⟩.

For I(U) = l(U) + b(U,U)/2 + c(U,U,U)/3, define

    E_U(v) = l(v) + (b(v,U)+b(U,v))/2
             + (c(v,U,U)+c(U,v,U)+c(U,U,v))/3.

The joint first variation is E_U(α) − E_U(D_W ξ). The weak connection equation is E_U(v) = 0 for every admissible test v. The dressing equation is −E_U(D_W ξ) = 0 for every ξ. Thus the first equation implies the second whenever D_W maps allowed gauge tests to allowed connection tests. The simultaneous variation (D_W ξ, ξ) is a null direction even off shell. Two pairs define the same reduced variation precisely when they differ by such a simultaneous variation. Removing the dressing in this linear quotient leaves the variable α − D_W ξ. It gives no license to discard an arbitrary longitudinal component of that variable.

Theorems `variation` and `moving` differentiate continuous multilinear functionals along differentiable paths and compose them with the matrix jet. `joint`, `noether`, `stationary` and `vertical` describe the weak equations and their linear quotient. These abstract steps require continuity in suitable spaces. A finite truncation has this property. We do not construct Sobolev spaces or a global gauge slice.

With compact support or vanishing boundary terms and a nondegenerate pairing, let M_U(v) = [U,v]. A dagger denotes the formal adjoint under those hypotheses. The corresponding strong expression obtained by hand is

    E = K F_B + κ U + (K D + D† K†) U / 2
        + (K [U,U] + 2 M_U† K† U) / 3.
    E = 0,    −D_W† E = 0.

The second relation reconstructs a candidate for the operator in (9.6). No positive metric is needed for the formal transpose. The construction of adjoints with actual domains and boundary data lies outside Lean.

## Testing the direct curvature response

For F_W = F_B + D U + [U,U]/2, the expression K F_W + κ U has principal derivative K D. At zero shifted torsion compare its first derivative to the principal part of E. This is an off-shell test of a proposed expression for the variation, independent of whether the background solves E = 0.

Use the positive transverse convention in [Grade](Grade.md). The derivative generator k and the form-axis generator u satisfy k² = u² = 1 and uk = −ku. The twice-reduced derivative block L is

    L X = 2 [k,X] − [u,[ku,X]]                for CCC,
    L X = 2 [k,X] + {u,{ku,X}}                for CAA.

Square brackets here are ordinary matrix commutators and braces are unphased anticommutators. The two central imaginary factors have already been included. Test a field u sin θ against ku cos θ at unit derivative frequency. The signed derivative of the cosine creates the second insertion. Averaging one period contributes 1/2. With normalized trace the Euler coefficient is (tr(ku L u) − tr(u L(ku)))/8. The direct substitution gives tr(ku L u)/4.

| Rule | L u | L(ku) | Euler | Direct | Euler − direct |
|---|---|---|---:|---:|---:|
| CCC | 8 ku | 4 u | −3/2 | −2 | 1/2 |
| CAA | 4 ku | 0 | −1/2 | −1 | 1/2 |

`directInput`, `reverseInput` and `mismatch` check the matrix identities and the reduced difference. Reversing the overall Hodge convention flips both response signs, preserving a nonzero difference. The map from the draft to these coefficients, periodic averages and identification of the physical test space are hand inputs. Test next whether the admissible fields or a different Shiab realization remove this discrepancy. This check alone neither rules out the full proposal nor identifies physical propagating modes.

28 December 2026 · Chris Klokkers / Sevensa with OpenAI Codex assistance. Internal analysis. External replication remains open.
