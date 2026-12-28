# Which vector polarizations pass the first-order symbol?

28 December 2026 · [P0-B](https://github.com/SEVENSA-NL/star-warp-group/issues/43) · [Lean](../formal/Modes.lean) · [Kinetic blocks](Grade.md) · [Earlier cubic test](CROSS_CHANNEL.md)

**A negative result for the earlier example.** The individual vector polarizations in the exchanged row of the cubic test fail the first-order principal equation for either product rule at any nonzero momentum transverse to their axes. This includes null momentum. A correlated skew combination does pass the CAA symbol. Consequently the nonzero local cubic coupling alone does not demonstrate excitation of freely propagating waves.

## Exact scope

Take the degree-consistent interpretation of [Weinstein, working draft v1.0, pp. 43–45, (9.2–15)](https://geometricunity.nyc3.digitaloceanspaces.com/Geometric_Unity-Draft-April-1st-2021.pdf#page=43) in the (7,7) Clifford model of the kinetic note. Use the background frame for the shifted torsion, so the common connection shift cancels. Restrict its perturbation to internal Clifford vectors and keep **all** one-form rows, including longitudinal tests. A simultaneous change of internal frame rotates both the generators and the perturbation. Deleting a longitudinal shifted-torsion component by fiat would give a different kernel.

We test the highest derivative part of the linearized first-order equation at one point in a fixed metric. The coefficient is homogeneous in momentum, with the common Fourier factor and overall normalization stripped off. We do not set a physical time unit or identify this operator with the principal part of the second-order action. No metric perturbation, mixing with higher internal grades or lower-order term is included. This is a necessary leading-order condition for a pure vector wave in the stated model, not a sufficient physical mode criterion.

## Deriving the signed equations

Use the metric to identify vectors and covectors. Let K denote momentum, V a form test, U an input form and X its internal vector. Write juxtaposition inside a dot product as g(A,B), and ∧ for the Clifford exterior product. A general input is a sum of X ⊗ U. Set

    L(V) = Σ X g(U,V)          L*(V) = Σ U g(X,V)
    D = Σ g(U,X)               R = Σ U ∧ X
    P = L(K)                   Z = L*(K) − L(K).

Here L* is the metric transpose. In the direct part of the symbol use g(U,V)K−g(K,V)U and interchange U,V in the transposed block. In the nested part use K ∧ U and K ∧ V. The commutator of two vectors is twice their wedge. The commutator of K ∧ U with X is 2(g(U,X)K−g(K,X)U). For CAA the first plain anticommutator with X gives 2 K ∧ U ∧ X, and the next gives twice its contraction against V. The two imaginary factors are already included in the kinetic note's sign convention.

Substituting these identities into the direct, nested and reversed terms of H from that note and summing inputs gives the following bivector rows, with H divided by four.

    CCC(V) = K ∧ (3 L(V) − L*(V) + D V) − g(K,V)R + 2 V ∧ Z
    CAA(V) = K ∧ (L(V) + L*(V) − D V) − V ∧ P.

Use an orthogonal basis with squared lengths sᵢ = ±1. Put kᵢ = g(eᵢ,K), Mᵢⱼ = g(eᵢ,L(eⱼ)) and Gᵢⱼ = g(eᵢ,eⱼ). Then D = Σ sᵢ Mᵢᵢ, Pᵢ = Σ Mᵢⱼ sⱼ kⱼ and Rᵢⱼ = Mⱼᵢ−Mᵢⱼ. The predicates `CCC` and `CAA` in Lean start at these coordinate rows. The Clifford reduction and the identification with the action are hand derivations.

## Complete kernel test in the vector sector

Choose a nonzero component kᵣ. For each i assume a spare axis p distinct from i,r with kₚ=0. One can use an adapted orthogonal frame with the momentum on one axis for non-null K, or two axes of opposite sign for null K. Lean assumes the frame condition directly. No division by the squared norm of K occurs.

| Rule | Necessary and sufficient conditions, with free parameters c, b and vector z as applicable |
|---|---|
| CCC | Z = c k and 2M + (D−2c)G = k ⊗ z |
| CAA | P = c k and M + Mᵀ − (D−c)G = b k ⊗ k |

All arrays in this table have lowered indices. The equations defining D, Z and P must still hold. These are simultaneous linear constraints on M and the parameters, not unrestricted choices of parameters.

The spare-axis rows with indices (p,i,p) and (p,r,p) force Z or P to be parallel to k. In CCC the three-row combination in `skewCancel` eliminates R. In CAA symmetry fixes the remaining rank-one term. Theorems `kernelC` and `kernelA` prove both implications, including every longitudinal row.

## Testing the proposed inputs

With a positive form axis u and positive internal axis x and kᵤ=kₓ=0, take just Mₓᵤ=1. The row (r,x,u) is nonzero for both rules whether u=x or u≠x. The theorem `rejectSingle` does not need the spare-axis assumption. It rejects the individual inputs G1 on form 1 and G3 on form 2 of the earlier exchanged example in this fourteen-dimensional model. It does not impose these equations on the separate twenty-dimensional wave model.

In contrast, a skew matrix with P=0 has D=0 and passes CAA by `skewSector`. For example take M₃₂=1 and M₂₃=−1 at a common momentum with k₂=k₃=0. This adds an amplitude to a given wave. It does not combine unrelated momenta to evade a linear constraint. Whether cubic interactions of admissible waves survive the remaining equations is a separate calculation.

## Cubic test on the surviving skew family

**The CAA cubic vertex vanishes when all three slots are skew vector amplitudes.** Work in the same fixed frame. Take inputs A and B and test C, all skew with both indices lowered. This calculation is pointwise. It does not require the three momenta to agree. Each amplitude can separately meet its own P=0 condition.

For the direct term write Aᵢ=A(eᵢ), Bᵢ=B(eᵢ), and Gⁱ for the reciprocal frame. Polarizing the torsion bracket gives a common multiple of [Aᵢ,Bⱼ]−[Aⱼ,Bᵢ]. The Clifford identity

    [u,[x,y]] = {{u,x},y} − {{u,y},x} = 4(g(u,x)y − g(u,y)x)

uses ordinary commutators and braces for plain anticommutators. Applying it with u=Gⁱ and summing i gives, up to the common factor four,

    J(A,B) = tr(A) B + tr(B) A − AB − BA.

Here tr is the metric trace on vector indices, and products raise the contracted index with the metric. Both traces vanish. The remaining matrix is symmetric with both indices lowered. Its complete signed contraction with the skew test C vanishes. The normalized real-linear cyclic spin trace on Clifford vectors agrees with g because twice the trace of XY equals the trace of the anticommutator.

The nested term is even simpler. Write Q for the full inner output including all internal blade grades. The outer CAA operation is proportional to an anticommutator. Cyclicity makes each tested term proportional to

    Tr(Cᵢ {Gⁱ,Q}) = Tr({Cᵢ,Gⁱ} Q) = 0

with no sum required, since the diagonal of the lowered skew matrix vanishes. This proof includes the higher internal grades of Q. Permuting A,B,C repeats the same two cancellations, so no insertion of the variation restores this trilinear pairing. An untested symmetric output or a higher-grade output may still be sourced.

Lean checks the ring and trace identities in `commVector`, `traceVector` and `nestedZero` and the signed matrix cancellation in `noTrace`, `reverseProduct` and `directZero`. Assigning vectors to Clifford generators, collecting the direct term and tracing the cubic action use the conventions above. The result does not cover every CAA kernel amplitude, the CCC nested product or additional interactions of the full action.

A next check is to restore the missing internal grades, solve the full constrained symbol and project the cubic source against the allowed outgoing modes. A kernel vector could be a nondynamical constraint rather than a propagating degree of freedom.

Chris Klokkers / Sevensa with OpenAI Codex assistance. Internal derivation only.
