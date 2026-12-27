# Which three products recover the Einstein tensor?

27 December 2026 · [BS-01 test plan](https://github.com/SEVENSA-NL/star-warp-group/issues/29#issuecomment-8117434967) · [Lean proof](../formal/Einstein.lean) · [SWG-F-0031](../findings/SWG-F-0031.json) · [Previous cancellation test](GEOMETRIC_UNITY.md)

**Only CAA works in the model below, with the relative bivector scale $x=1$.** Read the letters from the first term to the inner and then the outer bracket of the second term. For matrices $X,Y$, take

$$
C(X,Y)=XY-YX,\qquad A(X,Y)=i(XY+YX).
$$

The first product extracts Ricci curvature. The two factors of $i$ supply the minus sign in the scalar correction. After removing the common sign of the whole operator, the result is $G^{bd}=\mathrm{Ric}^{bd}-Sg^{bd}/2$. Here $S$ denotes scalar curvature.

This is an algebraic result at one point. Equation 9.3 of [Weinstein's 2021 working draft](https://geometricunity.nyc3.digitaloceanspaces.com/Geometric_Unity-Draft-April-1st-2021.pdf#page=43) prints three square brackets. Reading each as the ordinary commutator gives CCC and loses the scalar correction. We tested the alternatives suggested by section 8 and equations 12.25–27. The draft's choice of invariant fields, its gauge construction and its higher-dimensional geometry remain open in this comparison. The [earlier B02 analysis](https://github.com/xCatG/geometric-unity-steelman/blob/main/experiments/B02/README.md) already reported the CAA result. We knew that result and wrote a separate Lean derivation from the algebraic identities.

## Scope of the comparison

Take an orthonormal coframe with signs $\eta=(1,1,1,-1)$, a common frame for all inputs and no relative gauge rotation. The four generators obey $\Gamma_a\Gamma_c+\Gamma_c\Gamma_a=2g_{ac}1$. Multiplication by $i$ is represented by a central element $J$ with $J^2=-1$. We allow any nontrivial associative unital real algebra with these data. The theorem `realized` gives explicit four-by-four complex matrices and $J=iI$. Lean checks the integer products in its kernel before mapping them to complex matrices.

Use an algebraic curvature tensor with skew symmetry in both pairs, pair exchange and the first Bianchi identity. Lean takes all four indices raised. Set

$$
\mathrm{Ric}^{bd}=\sum_a\eta_a R^{abad},\qquad S=\sum_b\eta_b\mathrm{Ric}^{bb}.
$$

### From the draft to finite sums

This step sets the inputs for Lean. It is a hand derivation of one convention. With $e^{ab}=e^a\wedge e^b$, start with **lowered** curvature components in the forms

$$
\Phi_1=\sum_a e^a\Gamma_a,\qquad
\Phi_2=x\sum_{a<b}e^{ab}\Gamma_a\Gamma_b,\qquad
\xi=\frac12\sum_{a<b,\,c<d}R_{abcd}\eta_c\eta_d e^{ab}\Gamma_c\Gamma_d.
$$

Fix the complex-linear Hodge star by $\alpha\wedge *\beta=\langle\alpha,\beta\rangle\,\mathrm{vol}$. Then $*\mathrm{vol}=-1$ and $*^2=1$ on one-forms. In particular

$$
-*(e^a\wedge *e^{pq})=\eta_a(\delta_{ap}e^q-\delta_{aq}e^p).
$$

Apply $-*$ to the whole proposed output and raise its free index $b$. The first contraction selects both orders of the first curvature pair. Expanding the remaining unordered pair contributes a factor $1/2$ on top of the $1/2$ in $\xi$. The inner contraction pairs both two-forms and expands two unordered pairs, with a minus sign from the volume form. The outer star squares to one on a one-form. This gives the following **ordered** sums, with $b$ free in $P^b$ and $O^b$. All four indices are summed in $Q$.

$$
P^b=\frac14\sum_{a,c,d} R^{abcd} B_1(\Gamma_a,\Gamma_c\Gamma_d),
$$

$$
Q=-\frac{x}{8}\sum_{a,b,c,d}R^{abcd}B_2(\Gamma_a\Gamma_b,\Gamma_c\Gamma_d),
$$

$$
O^b=P^b+\frac12 B_3(\eta_b\Gamma_b,Q).
$$

Each $B_j$ is fixed to C or A for every input. These formulas are `firstTerm`, `inside` and `output`. The code sums the two orders of multiplication separately, then combines them by bilinearity. Changing the normalization of $\Phi_2$ changes the numerical value assigned to $x$.

## What Lean proves

Write $V^b=\sum_d\mathrm{Ric}^{bd}\Gamma_d$ and $U^b=\eta_b\Gamma_b$.

1. `wordsSub` moves a generator through a pair using the Clifford relation. The difference of the contracted triple products is $4V^b$. Their sum vanishes by cyclic symmetry and Bianchi in `wordsAdd`. Thus $P^b=V^b$ for C and zero for A.
2. `revValue` uses pair exchange to show the two inner orders agree. `quadValue` evaluates either ordered sum before the bracket as $-2S\,1$. It uses the preceding triple products, skew symmetry and the trace of the symmetric Ricci tensor. Hence $Q=0$ for C and $Q=xSJ/2$ for A.
3. A central scalar commutes with $U^b$. For the outer A product the second $J$ supplies $J^2=-1$. The contribution is $-xSU^b/2$ precisely when both of the last two products are A. `outputValue` proves the combined formula.
4. `recover` and `faithful` pair a vector with each generator to recover its coefficients. This rules out a hidden equality of different component arrays in the chosen algebra.
5. `slot_iff` proves necessity and sufficiency for **every** permitted curvature tensor and **one fixed nonzero** real scale $c$. The equality $O^b=c\sum_d G^{bd}\Gamma_d$ holds universally exactly for CAA with $x=c=1$. The scale refers to the normalized output $O$.

| First, inner, outer | Normalized output |
| --- | --- |
| CCC, CCA, CAC | $V^b$ |
| CAA | $V^b-xSU^b/2$ |
| ACC, ACA, AAC | $0$ |
| AAA | $-xSU^b/2$ |

### A counterexample to the other seven choices

Use unit sectional curvature only on the spatial $01$ plane, with $R^{0101}=1$ and its symmetry partners. `planeCurvature` and `planeValues` give $\mathrm{Ric}^{00}=1$, $\mathrm{Ric}^{22}=0$ and $S=2$. The target components are therefore $G^{00}=0$ and $G^{22}=-1$. CCC returns $1$ and $0$. Rescaling cannot repair both entries.

Let $\alpha$ be one if the first product is C and zero otherwise. Let $y=x$ if both other products are A and zero otherwise. Matching those same components requires $\alpha-y=0$ and $-y=-c$. Since $c\ne0$, one obtains $\alpha=y=c=1$. The converse follows by substitution. As a separate control, `traceFreeValues` checks that taking the difference of the $01$ and $02$ plane tensors gives $S=0$ with two Ricci entries $+1$ and $-1$. This input isolates the Ricci response.

## The equation with a supplied source

The [additional check](https://github.com/SEVENSA-NL/star-warp-group/issues/29#issuecomment-8117659224) fixes CAA at $x=1$. Supply a real array $T^{bd}$ and real constants $\kappa,\Lambda$ with $\kappa T$ and $\Lambda g$ in curvature units. For the normalized output, `source_iff` proves

$$
\forall b,\quad O^b=\sum_d(\kappa T^{bd}-\Lambda g^{bd})\Gamma_d
$$

if and only if

$$
\mathrm{Ric}^{bd}=\kappa\left(T^{bd}-\tfrac12\mathrm{tr}_g(T)g^{bd}\right)+\Lambda g^{bd}
\quad\text{for all } b,d.
$$

By `faithful` the first equality means $G^{bd}+\Lambda g^{bd}=\kappa T^{bd}$ component by component. To see the other direction, take the signed trace $\mathrm{tr}_g(T)=\sum_b\eta_b T^{bb}$. The trace of the inverse metric is four, including the timelike direction. Subtracting half the trace times the metric twice returns the original array (`reverseTwice`). This accounts for the positive sign of $\Lambda$ on the Ricci side. No division by $\kappa$ or $\Lambda$ is needed. Setting both to zero gives the Ricci-flat vacuum condition. The equivalence leaves the matter law, conservation law and existence of solutions open.

## What a further check must establish

The proof starts at the three finite sums. The next task is to derive or reject their identification with the invariant maps of definition 8.1 in a stated gauge, including the passage from the draft's signature $(7,7)$ to an effective four-dimensional geometry. Mixed generators and alternative normalizations are outside the eight choices. There is no derivation here of dynamics, a stress-energy source, a cosmological term, a coupling constant or a transport effect. In particular, recovering the Einstein tensor alone does not establish Einstein's field equations.

## Reproduction and review

Use the [isolated build procedure](../formal/README.md#check-all-proofs) with the locked Lean and Mathlib versions. Include `Mathlib.Tactic` when preparing the offline dependency cache. Run the following from the project root.

```sh
python3 scripts/check_lean.py --build
python3 tools/validate_finding.py findings/SWG-F-0031.json --artifact-root .
python3 scripts/check_english.py
python3 scripts/validate_program.py
python3 -m unittest discover -s tests
```

The [build](../results/bs-01-einstein-20261227/build.json) and [axiom report](../results/bs-01-einstein-20261227/axioms.txt) used the same installation. Development checks caught an ambiguous sum rewrite and a matrix cast simplification. The final matrix check transports an exact integer identity. No research campaign was replayed.

Chris Klokkers / Sevensa with OpenAI Codex assistance. Separate agents in the same session checked the hand reduction and the main equivalence. External review and independent replay remain open.
