# Which normalization can two curvature probes identify?

2 January 2027 · [BS-01 registration](https://github.com/SEVENSA-NL/star-warp-group/issues/29#issuecomment-8275150412) · [Baseline](https://github.com/SEVENSA-NL/star-warp-group/blob/93a51866f451636fe63a88c29bd653f5ed721a52/docs/OPERATOR_SELECTION.md) · [Proofs in StarWarp.Dual](../formal/Selection.lean)

**Result.** In the fixed CAA reconstruction the two probes read $1$ and $-2x$. They detect a changed ordinary bivector weight $x$. Every dual weight $y$ gives the same responses at fixed $x$. Requiring a particular bilinear trace in addition forces $(x,y)=(1,0)$. The source leaves the choice of normalization open.

## What the draft specifies

[Weinstein, working draft v1.0, 1 April 2021](https://geometricunity.nyc3.digitaloceanspaces.com/Geometric_Unity-Draft-April-1st-2021.pdf#page=41), pp. 41–44, 66, is the primary source. This is a separate test of a mathematical interpretation.

| Location | Constraint and remaining freedom |
| --- | --- |
| 8.1 and 12.26–12.27 | The two operations are $C(X,Y)=XY-YX$ and $A(X,Y)=J(XY+YX)$, with $J=iI$. The text describes a normalized invariant form but gives no unit equation for the two-form here. |
| 8.5–8.7 and Definition 8.1 | Grade two is in the real skew sector. Grade twelve needs an imaginary phase. Both can occur as images of two-forms upon fixing orientation. A space of invariants leaves a choice of basis. |
| 8.2, 9.3 and footnote 10 | The displayed relative factor is $-1/2$. Three square brackets are printed. Reading the slots as CAA is the conditional choice in [the earlier study](OPERATOR_SELECTION.md), not a uniquely specified source convention. With three ordinary commutators the inner contraction vanishes by pair exchange, so the second probe reads zero. |
| 9.4 | A matrix trace occurs in the action. That expression does not prescribe the unit length of each invariant map. The trace used below is an additional test. |

## Phase and operator

Use algebraic units, one oriented $(7,7)$ frame, the earlier ordered factors, fixed vector map and fixed Levi-Civita spin curvature. Indexing starts at zero. On the full 128-component complex fibre let $W$ multiply each bit string by its parity sign. It squares to the identity, anticommutes with each generator and is skew for the indefinite form because complementing seven bits reverses parity. See `volSquare`, `volOdd` and `volSkew`.

To identify the orientation by hand, interleave the ordered generators into pairs $(a,a+7)$ for $0\le a<7$. There are 21 swaps. Each pair acts by $-(-1)^{z_a}$ on the bit string $z$, so the ordered product is $W$. Two anticommutations show that $W$ commutes with every even word, hence with Spin elements. Their conjugations fix $W$ and $J$. This establishes the relevant equivariance by multiplication, with `evenWord` and `dualCovariance` checking the algebraic steps. Orientation reversal can flip the dual sign.

For a real bivector $B$, the product $WB$ is self-adjoint. Thus $D=JW$ yields skew $DB$ with $D^2=-1$. Replace only the contracting two-form by $xB+yDB$ with real coefficients. The even curvature input commutes with $D$, so the inner A product factors (`dualInner`). Its reduced value is
$$
Q=\tfrac12 S(xJ-yW).
$$
The outer A product with $U=s_b\Gamma^b$ annihilates the second summand since $UW+WU=0$. The entire output equals the former CAA output at $x$ for every algebraic curvature tensor (`invisible`). A commuting substitute with nonzero product breaks the cancellation (`wrongParity`). Omitting the imaginary phase breaks skewness even if cancellation survives.

## Two linearly independent tests

Write $K_{0k}=(e^0\wedge e^k)\otimes(e^0\wedge e^k)$. Use positive axes $0,1,2,3$. Both inputs satisfy the algebraic curvature symmetries including cyclic Bianchi. Each individual plane gives unit Ricci entries on its two axes and scalar two. The probes have distinct scalar traces and the first has nonzero Ricci.

| Input | Readout | Ricci entry | Scalar | CAA response | Unit target |
| --- | --- | ---: | ---: | ---: | ---: |
| $K_{01}-K_{02}$ | 11 | 1 | 0 | 1 | 1 |
| $K_{01}+K_{02}$ | 33 | 0 | 4 | $-2x$ | $-2$ |

The second input has nonzero Ricci elsewhere. The chosen entry isolates the scalar term. Allowing a separate Ricci coefficient $r$ gives readings $(r,-2x)$, with determinant $-2$ in $(r,x)$ and zero sensitivity to $y$. See `sampleLaws`, `sampleValues` and `twoOutputs`. With fixed first slot, `pairClassifies` compares the actual mixed operator outputs on the seven-bit representation to the pure unit reference. No extra scalar-curvature probe in this same class can recover $y$.

## Additional criteria and a counterexample

Take $t=\operatorname{Re}\operatorname{Tr}/128$ on the full fibre and $B=\Gamma^0\Gamma^1$, so $B^2=-1$. Cyclicity and conjugation by the positive generator $\Gamma^0$ give $t(D)=0$. Then
$$
-t((xB+yDB)^2)=x^2-y^2.
$$
This signed pairing is indefinite. The proof uses a normalized real-linear functional with the stated properties (`traceOdd`, `traceScale`). It is a relative test on a positive coordinate plane. The full action and a normalization on arbitrary invariant forms remain separate questions.

- At $(5/4,3/4)$ the signed trace is one, while a positive sum of squares is $17/8$. The scalar reading is $-5/2$, missing the target by $-1/2$. Thus the trace alone can admit a wrong response.
- At $(1,3/4)$ both readings agree with the reference but the signed trace is $7/16$. Imposing both conditions selects $(1,0)$ by `traceAndResponse`.
- If a Lie homomorphism were additionally required, then for a nonzero bracket with independent original and dual directions the multiplier must satisfy $(x+yD)^2=x+yD$. The two real equations leave only the zero and identity maps (`idempotentCondition`). Equivariance alone does not impose bracket preservation.

**Next falsifiable step.** Specify the invariant pairing and choice of basis from a source or a separately justified variational constraint. Independently derive which products the action requires. A different weight or bracket that survives that derivation would change the reference comparison. These local algebraic tests decide neither the full field equations nor physical transport.

Chris Klokkers / Sevensa requested this continuation in Dutch. OpenAI Codex assisted with the English account, derivations and proofs. This work reuses the earlier model and is not an external replication.
