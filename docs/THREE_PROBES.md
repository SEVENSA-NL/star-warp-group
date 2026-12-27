# Can interactions select one effective clock?

27 December 2026 · [Lean source](../formal/Probes.lean) · [SWG-F-0034](../findings/SWG-F-0034.json) · [Prerequisites](DIMENSIONS_AND_DYNAMICS.md)

**Hypothesis.** When waves interact, an observable set of modes may have to remain stable under repeated mixing. This could restrict the number of independent time directions visible in that set. We test three pieces separately. The action must actually couple the modes. A second measurement must distinguish the proposed coefficients. A proposed stable set must survive addition of wave vectors.

The last test has a sharp limitation. In the flat split model, an exactly isotropic response across all ten spatial directions rules out any nonzero linear hidden-time map in the full graph family. But even a nine-dimensional slice can hide a coupling. This does not pick a preferred clock. We choose a candidate clock first and ask whether its description is consistent.

## 1. Which interactions does the action produce?

[Plan #41](https://github.com/SEVENSA-NL/star-warp-group/issues/41) · [Geometric Unity, working draft v1.0, pp. 43–45](https://geometricunity.nyc3.digitaloceanspaces.com/Geometric_Unity-Draft-April-1st-2021.pdf#page=44)

We extend the zero-torsion line test to nonzero shifted torsion $u$. In (9.4), freeze the dressing, background connection, Hodge operator, integration domain and metric. Absorb the integrated curvature pairing into a real linear functional $l$, the derivative and penalty into a bilinear form $b$, and the bracket pairing into a trilinear form $c$. Assume these pairings exist. Keep their argument order.

$$
I(u)=l(u)+\frac12 b(u,u)+\frac13 c(u,u,u).
$$

For an arbitrary variation $v$, `variation` proves the derivative along $u+tv$ at zero.

$$
I'(u)[v]=l(v)+\frac{b(v,u)+b(u,v)}2+
\frac{c(v,u,u)+c(u,v,u)+c(u,u,v)}3 .
$$

Replacing this expression by $l(v)+b(v,u)+c(v,u,u)$ is exact for a given pair precisely when

$$
3[b(u,v)-b(v,u)]+2[c(u,v,u)+c(u,u,v)-2c(v,u,u)]=0 .
$$

`shortcut_iff` permits cancellation between the two discrepancies. Symmetry of $b$ and cyclicity of $c$ suffice (`cyclicSufficient`). For a control take $c(a,b,c)=a_1 b_1 c_2$ along $(1,t)$. Only the last insertion contributes. `missedSlot` verifies the resulting scalar derivative $1/3$ where the shortcut gives zero. This deliberately asymmetric control has no claimed identification with a GU field.

`movingBackground` differentiates a scalar path with varying linear, quadratic and cubic coefficients. It retains the extra terms $a't+b't^2/2+c't^3/3$ for an amplitude $t$. It does not derive these rates from the dressing. `redundancy` uses the identity map as a logical counterexample. An equation implied when the first equation vanishes need not vanish for every input. Hence the redundancy in (9.6) alone cannot supply the universal conservation premise of [the Bianchi test](OPERATOR_SELECTION.md).

**Next test.** Calculate the adjoint of the integrated derivative term for compactly supported variations, including derivatives of the dressed operator. Compute the cyclic discrepancy for the actual bracket and trace pairing. Then vary the dressing and metric separately. In particular evaluate the mixing coefficient for the pair in section 3. A vanishing coefficient could protect a sector even if the wave vectors sum to an excluded mode.

## 2. What would distinguish changing coefficients?

[Plan #42](https://github.com/SEVENSA-NL/star-warp-group/issues/42) · [Earlier degeneracy](DIMENSIONS_AND_DYNAMICS.md)

At one point let the known scalar curvature be $S$ and the measured metric coefficient be $B=L+(1-x)S/2$. Suppose a second, independently calibrated response is $Z=ax+bL$. Use normalized real quantities, with both summands in each channel expressed in common units. `identifiable` proves uniqueness for all inputs exactly when $2a+bS\ne0$. Then `recover` gives

$$
x=\frac{2Z-b(2B-S)}{2a+bS},\qquad L=B-(1-x)S/2 .
$$

On the singular locus the pairs $(0,0)$ and $(1,S/2)$ agree in both channels. At $S=0$ a channel that measures only $L$ is blind to $x$ (`blindAtZero`). Near the singular locus small errors can be amplified. Neither the existence of this channel nor its experimental precision follows from the inversion.

A second option is to vary curvature from $S$ to $T$ at fixed $x,L$. For $S\ne T$, `paired` recovers $x=1-2(B_S-B_T)/(S-T)$. If $L$ drifts to $M$, `drifting` proves that the inferred weight is instead $x+2(M-L)/(S-T)$. A drift in $x$ would need another constraint. Before interpreting a fitted coefficient, derive a second response from the action or justify which quantities can be held fixed.

## 3. Which modes survive mixing?

[Plan #43](https://github.com/SEVENSA-NL/star-warp-group/issues/43) · [Craig and Weinstein, initial data in multiple time dimensions](https://arxiv.org/abs/0812.0210)

The earlier dimension count permits a split (10,10) candidate on a (2,3) base. Here we separately assume the flat ultrahyperbolic wave symbol. Choose one evolution variable. Let $k$ have ten spatial components and $h$ the nine remaining temporal frequencies. In common inverse-length units the squared frequency in the chosen clock is

$$
F(k,h)=\|k\|^2-\|h\|^2 .
$$

In this test stable means only $F\ge0$. At zero frequency a second-order mode may still grow linearly. No estimate for a nonlinear initial-value problem follows from the sign test.

### A failure at every nonzero scale

For unit coordinate axes $e,f$ in the two spaces, use modes $(2te,tf)$ and $(-2te,tf)$. Each has $F=3t^2$. Their sum has $F=-4t^2$ (`mixing`). A quadratic product can generate this sum if the interaction is present. The calculation does not prove that the GU coupling is nonzero for the pair.

### A restricted family that passes

- `uniquePartner` proves that any stable set closed under differences has at most one hidden partner per spatial momentum. Subtract two modes with equal spatial part. Any residual hidden part would give negative $F$.
- For a real linear stable subspace, projection to spatial momentum is injective (`noHidden`), hence the sector has dimension at most ten (`rankBound`). If all spatial momenta occur, `graphForm` proves that the sector is the graph of a linear contraction $h=Ak$.
- Conversely `closedSector` checks sums and differences for any such contraction. This is a restriction on Fourier support, without a proof that the full equations preserve the fields, constraints or amplitudes.

### A falsifiable directional prediction

Every linear map from ten spatial directions to nine hidden ones has a nonzero kernel. Thus one direction retains the unmodified normalized response $F/\|k\|^2=1$ (`untouched`). For nonzero $A$, another direction has a smaller ratio (`contrast`). If the ratio is identical in all directions, `isotropy` forces $A=0$.

The witness `hidden` uses $Ak=(k_0/2,0,\ldots,0)$. The squared frequency is at least three quarters of the spatial power (`strictControl`). All directions with $k_0=0$ give the unmodified response. The first coordinate axis gives $3/4$ (`restrictedBlind`). A spatial experiment confined to a three-dimensional subspace cannot exclude all such maps. Connecting the observable directions to the full graph is a separate task.

**Decision rule.** Seek an action-derived sector whose interactions respect its support. Then derive which directions are observed and whether two independent responses can be read out. An observed isotropy test only constrains a map on the directions actually sampled. A symmetry that sets the relevant coupling to zero, or a reduction that hides the contrasting direction, changes the prediction.

## Reproduce

Follow the [isolated build instructions](../formal/README.md#check-all-proofs) and keep the lock unchanged. Run from the project root.

```sh
python3 scripts/check_lean.py --build
python3 tools/validate_finding.py findings/SWG-F-0034.json --artifact-root .
python3 scripts/check_english.py
python3 scripts/validate_program.py
python3 -m unittest discover -s tests
```

[Build receipt](../results/bs-01-probes-20261227/build.json) · [Axiom lists](../results/bs-01-probes-20261227/axioms.txt). Development checks caught an unresolved coordinate split and unnecessary tactics. Both checks share one installation. No scientific campaign was rerun. Chris Klokkers / Sevensa with OpenAI Codex assistance. External replication remains open.
