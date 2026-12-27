# Can geometry select the three products?

27 December 2026 · [BS-01](https://github.com/SEVENSA-NL/star-warp-group/issues/29) · [Lean source](../formal/Selection.lean) · [Finding SWG-F-0032](../findings/SWG-F-0032.json) · [Earlier four-dimensional result](EINSTEIN_COEFFICIENT.md)

**A selection principle with an extra premise.** In a fixed fourteen-dimensional pure Clifford model, require a nonzero Ricci coefficient and zero divergence for every allowed first curvature derivative. Of the eight choices, exactly **CAA at $x=1$** passes. Lean proves both directions without assuming that the answer must equal the Einstein tensor.

The signature and the algebraic symmetry tests alone leave choices open. Whether the full Geometric Unity field equations supply this exact conservation requirement remains unresolved. This is our reconstruction. We have no access to the author's original calculation.

## Why test conservation?

[Weinstein, working draft v1.0, pp. 41–44 and 66](https://geometricunity.nyc3.digitaloceanspaces.com/Geometric_Unity-Draft-April-1st-2021.pdf#page=41) presents a family of operations in 8.1 and invariant spaces in definition 8.1. Section 8.2 and footnote 10 on p. 43 mention a missing selection argument involving Bianchi identities. Gauge perpendicularity and a curvature differential equation are possibilities there. The text does not specify the equivalence of either to the divergence test below. Equation 9.3 prints three square brackets. The [B02 study](https://github.com/xCatG/geometric-unity-steelman/blob/main/experiments/B02/README.md) was known to us. We make no priority claim.

We registered the [contraction test](https://github.com/SEVENSA-NL/star-warp-group/issues/29#issuecomment-8117798981), [operator extension](https://github.com/SEVENSA-NL/star-warp-group/issues/29#issuecomment-8117850002) and [assumption checks](https://github.com/SEVENSA-NL/star-warp-group/issues/29#issuecomment-8117903825) in sequence.

## The selection argument

Fix an orthonormal frame with seven positive and seven negative signs $s_a$. Work at one point with all curvature indices down, generators $\Gamma^a$ carrying upper labels and one fixed gauge. In this frame raising an index multiplies by its sign. The generators satisfy the Clifford relation with diagonal metric. Put $C(X,Y)=XY-YX$ and $A(X,Y)=J(XY+YX)$, with central $J^2=-1$.

1. **Check the available choices.** Both products commute with algebra automorphisms fixing $J$ (`covariance`). Both preserve skew-adjointness when $J$ is skew-adjoint (`closure`). A nonzero invariant and its negative are distinct and have the same even normalization (`signFreedom`). This leaves at least a sign ambiguity if invariance and an even norm are the only tests. It does not imply arbitrary scales preserve a chosen norm.
2. **Evaluate the operator.** Take the pure vector and bivector maps and the [ordered conventions of #38](EINSTEIN_COEFFICIENT.md) with the indices placed as above. The three slots are first, inner, outer. Remove the common sign by applying minus the Hodge star to the output. The code adapts the ordered-product proof in `Einstein.lean` to fourteen indices. The published four-dimensional proof stays unchanged.
3. **Differentiate and contract.** In a metric-compatible normal frame, hold the generators, phase and coefficients parallel at the point. Model the first derivative by $D_{iabcd}=\nabla_i R_{abcd}$ with the algebraic curvature symmetries in each slice and the differential Bianchi identity. Lean takes these arrays as inputs. The divergence has the same units as a curvature derivative.
4. **Separate the coefficients.** A single allowed derivative with nonzero scalar gradient tests necessity. The contracted identity gives sufficiency on all allowed derivatives.

### From products to divergence

For the first slot sum $R_{abcd}B_1(\Gamma^a,\Gamma^c\Gamma^d)/4$ over $a,c,d$. For the inner slot sum $-xR_{abcd}B_2(\Gamma^a\Gamma^b,\Gamma^c\Gamma^d)/8$ over all four indices to obtain $Q$. Add $B_3(s_b\Gamma^b,Q)/2$ for the free index $b$. Each $B$ is C or A. The real number $x$ is the constant relative weight of the bivector map in this normalization.

`wordsAdd`, `wordsSub`, `revValue` and `quadValue` evaluate the sums. The first C gives the Ricci contribution and the first A vanishes. Only an inner A supplies a scalar proportional to $J$. Only an outer A retains that central term, bringing in the second $J$ and hence a minus sign. By `outputValue` the resulting coefficients are

$$
O_{bk}=r\,\mathrm{Ric}_{bk}-\frac{y}{2} S g_{bk},
\qquad
r=\begin{cases}1 & B_1=C\\0 & B_1=A\end{cases},
\quad y=\begin{cases}x & B_2=B_3=A\\0 & \text{otherwise.}\end{cases}
$$

Write $V_k=\sum_{a,b}s_as_bD_{a\,b a b k}$ and $W_k=\sum_{a,b}s_as_bD_{k\,a b a b}$, with the first index always the derivative. These are the Ricci divergence and scalar gradient. Contract

$$
D_{k\,a b a b}+D_{a\,b k a b}+D_{b\,k a a b}=0
$$

with the two signs. Pair exchange and skew symmetry turn the second and third sums into $-V_k$ each after relabeling. Thus `contracted` gives $W_k=2V_k$. The result `divergenceValue` starts at the three products on each derivative slice and proves that the coefficient of $\Gamma^k$ is

$$
rV_k-\frac y2 W_k=(r-y)V_k.
$$

`faithful` recovers individual coefficients. For the witness, set $B=e^0\wedge e^1$ on two positive axes and $D_{iabcd}=\delta_{i0}B_{ab}B_{cd}$. Lean verifies both Bianchi identities, $V_0=1$ and $W_0=2$. Hence conservation for all allowed arrays forces $r=y$. Conversely this equality suffices. Requiring $r\ne0$ now selects the first C and $y=1$, which requires the other two A and $x=1$. See `operatorSelection` and its concrete instance `instantiated`. The number fourteen enters the model. The trace coefficient follows from contraction and conservation, without a dimension-specific fit.

## Assumptions under test

| Premise | Checked evidence | Boundary or failure test |
| --- | --- | --- |
| The algebraic model exists | `dimension`, `gammaRelations` and `imaginaryLaws` use complex functions on seven bits. The generators flip one bit and multiply by a sign from earlier bits, including the flipped bit for a negative axis. | The fibre has 128 components. This does not construct a global bundle. |
| Compatibility with an indefinite form | `hermitian`, `nondegenerate` and `skewGamma` check conjugate symmetry, separation and all fourteen skew-adjoint relations for an explicit pairing. | Complementary strings form 64 pairs. Each pair has off-diagonal entries of equal sign and zero diagonal, giving one positive and one negative direction by hand. A full Spin-equivariance and invariant-space classification remains open. |
| Hodge conventions | `hodgeSigns` evaluates the signed basis parity formula for degrees 0, 1, 2 as $-1,+1,-1$. `orderedFactors` checks the three scalar prefactors. | We assume the standard star parity formula, orientation, unordered-pair normalization and the translation of the wedge products to the three finite sums. The proof does not implement the exterior calculus of the draft. |
| Nonzero Ricci coefficient | `zeroBranch` checks ACC has zero divergence for every allowed array and every $x$. | Conservation alone admits a zero operator. A nonzero Ricci response is an extra physical selection criterion. |
| Differential Bianchi | `brokenControl` moves the derivative direction of the same plane from 0 to 2. Every slice retains the algebraic curvature symmetries. | Differential Bianchi fails and the CAA residual at $x=1$ is $-1$. This deliberately invalid derivative is a negative control. |
| Constant relative weight and parallel frame | `variableScale` checks that the algebraic size $S\,dx/2$ of the extra product-rule term is nonzero when both factors are nonzero. | The product rule and identification of the derivative with the model are inputs. Variable gauge dressing, torsion, or nonparallel generators can add terms. |
| All permitted jets must pass | The positive-plane example is a formal first derivative satisfying the listed linear identities. | Restricting to constant scalar curvature makes this test insensitive to $x$. Realization of the witness by an admissible full GU field has not been established. |

## Outstanding obligations

The result concerns the fixed eight pure choices. Other invariant maps, mixtures, relative gauge rotations and changes of normalization are outside the classification. Derive the actual derivative constraint from the proposed action and compare it to $V_k-yW_k/2=0$. A valid connection with additional terms or an admissible alternate invariant map could defeat the identification. A separate derivation must explain how the $(7,7)$ geometry induces four-dimensional spacetime, sources and coupling constants. Neither the physical existence of that reduction nor a transport prediction follows here.

## Reproduction

Follow the [isolated build instructions](../formal/README.md#check-all-proofs) and use the pinned toolchain and packages. Run from the repository root.

```sh
python3 scripts/check_lean.py --build
python3 tools/validate_finding.py findings/SWG-F-0032.json --artifact-root .
python3 scripts/check_english.py
python3 scripts/validate_program.py
python3 -m unittest discover -s tests
```

[Build receipt](../results/bs-01-selection-20261227/build.json) · [Axiom lists](../results/bs-01-selection-20261227/axioms.txt). Development checks caught simplification order and finite-index normalization issues. The bit mask and sign identities use kernel reduction. Both checks shared one installation. No scientific campaign was rerun. Chris Klokkers / Sevensa with OpenAI Codex assistance. External review remains open.
