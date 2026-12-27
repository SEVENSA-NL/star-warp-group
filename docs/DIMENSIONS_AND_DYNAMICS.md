# Can we infer dimension and coupling from the equations?

27 December 2026 · [BS-01](https://github.com/SEVENSA-NL/star-warp-group/issues/29) · [Lean](../formal/Dynamics.lean) · [Finding SWG-F-0033](../findings/SWG-F-0033.json) · [Dimension and action plan](https://github.com/SEVENSA-NL/star-warp-group/issues/29#issuecomment-8118220138) · [Dust control](https://github.com/SEVENSA-NL/star-warp-group/issues/29#issuecomment-8118250066)

**Three separate questions.** The metric-bundle count admits a split 20-dimensional candidate. The stationary equation in a restricted sector can admit coefficients excluded by the stronger conservation test. A dynamical coupling is possible in a separate dust model. Each result depends on different inputs. No physical link between these three models is assumed.

## What the draft specifies

[Weinstein, working draft v1.0, pp. 19 and 22](https://geometricunity.nyc3.digitaloceanspaces.com/Geometric_Unity-Draft-April-1st-2021.pdf#page=19) gives the signature count in (3.9). Section 3.5 treats the base signature, trace sign and relative sign as choices. The working example uses a four-dimensional Lorentz base and split signature upstairs. We retain the space of metrics and vary those choices. Additional independent coordinates below are an explicit departure.

[Pages 43–45](https://geometricunity.nyc3.digitaloceanspaces.com/Geometric_Unity-Draft-April-1st-2021.pdf#page=43) couple shifted torsion to curvature, a derivative term, a quadratic bracket and a torsion penalty. Equation (9.6) relates two Euler–Lagrange expressions through a differential operator. It gives a redundancy when the first equation holds. It does not identify that operator with the metric divergence of the isolated Ricci term on every curvature derivative. Equations (9.7–10) include the torsion contribution. The [earlier selection test](OPERATOR_SELECTION.md) requires a stronger universal condition.

## 1. Count before choosing a dimension

Let $p$ count time directions, $q$ space directions, $n=p+q$, $1\le p\le q$. The fibre contains $F=n(n+1)/2$ symmetric components. Assign $u=pq+t$ to the first side, with $t=0$ or $1$ the trace choice. The second side has $F-u$ components. Add this ordered pair or its reversal to $(p,q)$.

With $d=q-p$, the condition of equal final counts becomes

$$
n+(d\pm1)^2=1+4t.
$$

Use the minus sign for a reversed fibre. Theorem `squareRule` checks the equivalence. The nonnegative square bounds $n$ by five. Theorem `allSplits` exhausts the remaining integers. No arbitrary search cutoff enters.

| Base | Trace choice | Fibre order | Total signature | Total dimension |
|---|---|---|---|---|
| (1,3) | 1 | Reversed | (7,7) | 14 |
| (2,2) | 1 | Either | (7,7) | 14 |
| (2,3) | 1 | Reversed | (10,10) | 20 |

The **one-time** condition singles out the first row. The count alone cannot distinguish the two bases that give (7,7). A second time direction raises a separate question about evolution from initial data. No causal or particle interpretation follows from counting.

For a one-time base, keep the reversed fibre and trace choice one but allow $k$ new directions on the second side. `extraDirections` gives $2k=(n-1)(n-4)$. A (1,4) base first gives (11,9). Adding two positive spatial coordinates to the second group gives (11,11). The new coordinates would need their own field content and action. This algebraic construction has no status as a prediction.

## 2. Test the action before imposing a conservation identity

Hold the metric, gauge dressing, reference connection and the contraction operator fixed. In the first-order action take shifted torsion $T=t\alpha$ on a line through zero. The term pairing $T$ with background curvature is linear. Pairings with the derivative of $T$ and the penalty are quadratic. Pairing with the bracket is cubic. Absorb the integrals and constants into $a,b,c$. The restricted action is $at+bt^2+ct^3$.

`variation` and `rayStationary` prove that stationarity along every such line at zero is exactly the vanishing of every linear coefficient. `zeroValue` shows why setting torsion to zero in the action before variation can erase a constraint. For example, $a=1$ gives zero value and derivative one. This is a polynomial check. The identification of the linear functional with the full gauge equation, the test space and the nondegeneracy of its pairing are separate obligations.

**A discriminating example.** Suppose in a pure sector the zero-source equation is $\mathrm{Ric}-x Sg/2=0$ with scalar curvature $S$. The signed trace is $(1-Nx/2)S$ in dimension $N$. With nonzero $S$, the only possible $x$ is $2/N$. For pure trace Ricci this also suffices. See `signedTrace`, `traceException` and `pureTraceBranch`. In 14 dimensions this gives $1/7$, in 20 dimensions $1/10$. Ricci-flat inputs give zero for every weight. Neither test establishes a GU solution. This explains why testing a solution and requiring conservation on every derivative can yield different selections.

## 3. What can change without changing the response?

Release the constant-weight assumption and allow a metric contribution $L g$. The entire deviation from the Einstein tensor is the coefficient

$$
B=L+(1-x)S/2.
$$

Theorem `degeneracy` proves an exact ambiguity. Replace $x$ by any $y$ and $L$ by $L+(y-x)S/2$. Every component of the response stays unchanged. Even exact curvature data cannot separate these functions using this equation alone.

`contracted` proves the signed differential contraction for any finite index set from three tensor identities. With a fixed unit Ricci weight, `pathLaw` and `exchange` give the directional balance for source divergence $Q$,

$$
2(Q-L')=(1-x)S'-Sx'.
$$

There is no division by curvature. For a normalized parameter $t$, taking $x=S=t$ and $L=(t^2-t)/2$ keeps $B=0$ even through $S=0$. Conversely, for $L=0$ and zero derivative of $B$ everywhere along a real path containing a zero of $S$, `rigidAtZero` forces $x=1$ everywhere on that path where $S\ne0$. At an isolated zero the equation alone supplies no point value of $x$.

## 4. A variable coupling with separately conserved matter

We now change models. Use the flat four-dimensional dust background in normalized units with $H$ the expansion rate, $K$ the matter coupling and $L$ the cosmological term. $K$ is distinct from the torsion coefficient of the draft. The assumed equations are

$$
3H^2=K\rho+L,\qquad -2H'=K\rho,\qquad \rho'+3H\rho=0.
$$

At nonzero density the first two equations uniquely reconstruct $K=-2H'/\rho$ and $L=3H^2+2H'$. In vacuum, $H'=0$ and $L=3H^2$ leave $K$ free. Differentiating the first equation and using the other two requires $L'+\rho K'=0$. See `reconstruct`, `vacuumFreedom` and `exchangeRequired`.

For $t>0$, set the time and density scales to one. Theorems `derivatives` and `evolvingDust` check the derivatives and all three balances exactly for

$$
H=1/t,\qquad \rho=t^{-3},\qquad K=2t,\qquad L=t^{-2}.
$$

The matter coupling increases and the cosmological term decreases. Normalization sets the time, density, coupling and curvature units. The exercise reconstructs coefficients for a prescribed expansion. It gives no measurement of a varying Newton constant. For related work see [Grande et al., section 2, case iv](https://arxiv.org/abs/1001.0259) and [Carneiro and Lima on coasting solutions](https://arxiv.org/abs/gr-qc/0405141). Their assumptions and numerical predictions need separate comparison. We claim no novelty for varying couplings.

## Next falsification test

Derive the dynamics of the dressing and shifted torsion before eliminating them. Check whether they determine a second observable that distinguishes two pairs $(x,L)$ with the same $B$. For the 20-dimensional candidate, test the spin representation and an initial-value problem before interpreting any extra time coordinate. For the dust example, require a separate field equation for $K$ and compare its perturbation growth against the prescribed background. A background fit alone cannot supply that equation.

## Reproduction

Use the [offline build instructions](../formal/README.md#check-all-proofs) and the existing dependency pins. No scientific campaign was rerun.

```sh
python3 scripts/check_lean.py --build
python3 tools/validate_finding.py findings/SWG-F-0033.json --artifact-root .
python3 scripts/check_english.py
python3 scripts/validate_program.py
python3 -m unittest discover -s tests
```

[Build](../results/bs-01-dynamics-20261227/build.json) · [Axiom lists](../results/bs-01-dynamics-20261227/axioms.txt). Development checks caught a sign in a linear-combination proof and function-power simplifications. Both final checks share one installation. Chris Klokkers / Sevensa with OpenAI Codex assistance. External replication remains open.
