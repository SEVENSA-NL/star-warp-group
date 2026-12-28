# The frozen kinetic operator couples opposite grades

[SWG-F-0036](KINETIC_PARITY.md) · [BS-01A](https://github.com/SEVENSA-NL/star-warp-group/issues/41) · [Proofs](../formal/Grade.lean)

**Result.** In a frozen positive two-plane of the pure Clifford model, the first-order action has a nonzero mixed kinetic coefficient even though both equal-grade pairings vanish. The reversed insertion also couples to longitudinal amplitudes. Dropping those amplitudes without deriving the dressing constraint can remove an equation.

## What is varied

Use the kinetic part of the first pairing in [Weinstein, working draft v1.0, pp. 43–45, (9.3–15)](https://geometricunity.nyc3.digitaloceanspaces.com/Geometric_Unity-Draft-April-1st-2021.pdf#page=43). There is an apparent form-degree mismatch in the printed expansion. In (9.2) the Shiab output has degree 13. After one Hodge star it has degree 1. A literal wedge of T with that one-form in the expanded line of (9.4) has degree 2. The usual metric pairing of one-forms adds another Hodge star. With signature (7,7), the square of the Hodge star on degree 13 has sign (−1)^(13·1+7)=+1. This gives a degree-14 density T ∧ Shiab(F). We explicitly assume that reading for the kinetic part. We do not infer an author correction or a convention for the mass term. Lean checks the degree and sign arithmetic in `degreeCheck` under the standard degree rule.

Keep the metric, dressing and reference connection fixed. Vary shifted torsion independently. Only the term with one covariant derivative contributes to the first-order principal symbol in this variation. The background part of that derivative, curvature, mass and algebraic torsion interactions are lower order here. This does not discard them from the equations of motion.

Adopt the [ordered conventions](OPERATOR_SELECTION.md) at unit relative weight. Use an orthonormal frame and restrict derivative, input and output labels to positive axes. This avoids inferring the time signature from purely spatial data. Use a cyclic real trace, for instance the normalized real part of the full complex matrix trace. Take periodic waves in the derivative coordinate, or compact support when using integration by parts. The Fourier test uses one period, with dimensionless angle and derivative frequency one. A general wave number multiplies the principal coefficient by that wave number.

Write K for the Clifford generator along the derivative axis k, U for the input axis u and V for the test axis v. Let C(a,x)=ax−xa and P(a,x)=ax+xa. Define

    N(a,b,x) = −C(a,C(b,x))   for CCC
             =  P(a,P(b,x))   for CAA.

The second sign includes the two factors of i. CCC reads the printed brackets as commutators. CAA is the conditional reconstruction, not a unique instruction from the draft.

## From exterior derivative to the trace transpose

For input X on axis u, the symbol of the exterior derivative gives F_ab=(δ_ak δ_bu−δ_au δ_bk)X after removing the derivative factor. The direct contraction at v selects g=δ_uv K−δ_vk U. In the bivector contraction the two antisymmetric orders give A=(KU−UK)/2, equal to KU for distinct perpendicular labels and zero when u=k. Define B=(KV−VK)/2 by exchanging u and v. In the reverse direct term use g′=δ_uv K−δ_uk V.

More explicitly, on the positive axes the ordered input to the second bracket is −Σ_ab D(G_a G_b,F_ab)/2. Substitution gives −D(A,X). The outer bracket brings the factor 1/2. Up to the common sign of the output Hodge convention, twice the reduced Shiab derivative coefficient is therefore

    L_vu X = 2 C(g,X) + N(V,A,X).

The first-order kinetic density is one quarter of the trace of the field paired with L acting on its derivative. Under the bilinear trace pairing, moving C gives a minus sign and moving P gives a plus sign. The nested composition reverses order. Thus the transpose of the opposite block is

    L_uvᵀ X = −2 C(g′,X) + N(B,U,X).

A derivative changes sign under integration by parts. Consequently the Euler derivative has coefficient (L_vu−L_uvᵀ)/4. Denote the numerator by H_vu. For a test t X cos θ on v and field Y sin θ on u, the mixed part of the period-averaged action is

    t [tr(X L_vu Y) − tr(Y L_uv X)] / 8.

The factor 1/2 relative to the Euler coefficient is the mean square of the sinusoid. Differentiating at zero gives tr(X H_vu Y)/8. This retains both insertions even when L is not skew under the trace.

The relative sign here is specific to the (7,7) convention. In the first term the ordered product T ∧ G ∧ *F contracts F_va = −F_av. In the second term the inner top form has *vol = −1. Removing the common direct minus leaves the relative −1/2 before the CAA phase. Recheck that sign for any change of signature.

## Transverse blocks and a longitudinal test

For transverse u and v, g=g′. The Lean definition `symbol` uses that common g. For grade involution s with odd K,U,V and even A,B, every term changes internal parity. Invariance of the trace kills pairings of two inputs of equal grade, including even with even. In even/odd order the principal block matrix has zero diagonal and only the two opposite-grade blocks can survive.

Set u=v perpendicular to k, K²=U²=1 and UK=−KU. Then C(U,KU)=−2K. The difference of the two nested terms is the commutator with C(U,KU) for CAA and its negative for CCC. Adding the direct terms gives the following normalized coefficients.

| Test | CCC | CAA |
|---|---:|---:|
| H_uu Y | 6 C(K,Y) | 2 C(K,Y) |
| tr(KU H_uu U), with tr(1)=1 | −12 | −4 |
| Derivative of the mixed period average for X=KU, Y=U | −3/2 | −1/2 |
| L_ku K for transverse input axis u | 8 KU | 4 KU |
| L_uk X for longitudinal input axis k | 0 | 0 |

For example, C(K,U)=2KU and (KU)²=−1 give the second row. On longitudinal input the exterior symbol is zero. On longitudinal output use g=−U and V=K. Since the opposite raw block vanishes, H_ku=L_ku. The nonzero row also gives a nonzero transposed coupling under the normalized trace by testing against KU. This calculation concerns an independently varied shifted torsion. A gauge transformation of the full theory also changes dressing. The row alone cannot decide which modes survive the gauge quotient.

## Testing the frame dependence

For an invertible internal frame z write R(X)=z⁻¹Xz. Let j be its derivative at the point. In a common frame change a connection transforms as B′=R(B)+z⁻¹j. If both connections transform this way, the inhomogeneous terms cancel in their difference T. Differentiating z⁻¹z=1 gives dR(X)=R(dX)+[R(X),z⁻¹j]. Adding [B′,R(X)] cancels the derivative of the frame. The trace of the raw block pairing is unchanged when all generators and fields rotate together. The same holds for the reverse insertion by applying the result with exchanged inputs. Thus simultaneous changes of this kind cannot turn the nonzero mixed pairing into zero.

Lean checks this pointwise algebra in `shifted`, `rotateMul`, `traceFrame`, `derivativeFrame`, `blockFrame` and `invariantBlock`. The transformation formulas and differentiated product rule are inputs. Transport the grading with the frame. This tests covariance, not the full gauge constraint on solutions.

## Formal scope and remaining physical test

`moveC`, `moveP`, `reverseNest` and `transposeBlock` derive the algebraic adjoint. `vary` differentiates the reduced mixed action. `flip` and `sameGrade` prove the parity statements for blocks with common direct generator. `commDiff`, `diagonal`, `mixed` and `longitudinal` check the reduced block identities. The reduction of exterior forms, integration by parts, sinusoidal averages, interpretation of the Clifford representation and overall normalization are hand derivations. The Lean calculation starts at the displayed raw blocks and assumes the trace laws and Clifford relations used in each theorem.

The draft's second-order equation (9.12) includes a further adjoint. Its principal part involves composing symbols and cannot be identified with the first-order Hessian computed here. Nor does a nonzero transverse matrix element prove invertibility, a dispersion law, observable instability or a preferred time. To test the [cubic channel](CROSS_CHANNEL.md), derive the coupled torsion and dressing equations, include the signed axes, identify the constraint subspace and test the projected source against the resulting propagator. Failure of the input or output to survive this projection would invalidate a physical growth inference.

28 December 2026 · Chris Klokkers / Sevensa with OpenAI Codex assistance. Internal analysis, no external replication.
