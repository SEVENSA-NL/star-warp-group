# What changes if gravity emerges from entropy?

**SWG-EG-01-20261231 · SWG-F-0053 · 31 December 2026**

We adopt Erik Verlinde’s ideas as a candidate foundation for the gravity branch. Newtonian gravity in the weak field and general relativity (GR) remain the references. For the same enclosed mass and radius, the proposed extra acceleration in a uniform core is twice the exterior point-source value. A wall gives a sharper test. Its ordinary enclosed mass rises, yet the inferred extra enclosed mass falls between the midpoint and the outer edge. Both predictions require an extra equality assumption.

Chris Klokkers / Sevensa requested this direction in Dutch. OpenAI Codex translated it into English and developed the following tests with AI assistance. [Starting revision](https://github.com/SEVENSA-NL/star-warp-group/tree/9490bd544e0dc76c59c745ab64dd3961117c4a14) · [Plan](https://github.com/SEVENSA-NL/star-warp-group/issues/7#issuecomment-8248474210) · [Gravity comparison](https://github.com/SEVENSA-NL/star-warp-group/issues/5#issuecomment-8248477161) · [BS-08](https://github.com/SEVENSA-NL/star-warp-group/issues/36#issuecomment-8248479567) · [Wall test](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-8248481845).

## Two distinct hypotheses

### The 2011 entropy screen

In [On the Origin of Gravity and the Laws of Newton](https://arxiv.org/abs/1001.0785v1), §§3.1–3.2, a displacement towards a screen changes entropy. Write $k=2\pi k_B c/\hbar$ and $\theta=kT$, with temperature $T$ in kelvin and $\theta$ in acceleration units. Introduce positive dimensionless factors $\alpha,\beta$ to test normalization. With test mass $m$, source mass $M$ and radius $r>0$, the proposed entropy gradient and entropic force magnitude give

$$
\frac{\Delta S}{\Delta x}=\alpha km,\qquad F=T\frac{\Delta S}{\Delta x}=\alpha m\theta .
$$

The Unruh temperature identifies $\theta$ with acceleration. Separately, a spherical screen with $N=\beta 4\pi r^2c^3/(G\hbar)$ bits and equipartition $Mc^2=Nk_BT/2$ gives $\beta\theta r^2=GM$. Combining the inputs yields

$$
F=\frac{\alpha}{\beta}\frac{GMm}{r^2}.
$$

Setting both factors to one recovers Newton’s normalization. Any common rescaling gives the same force. The calculation uses $G$ as input and cannot identify the microscopic bit density by itself. We do not derive the later response from this argument or prove the relativistic construction in §5.

### The 2017 response in de Sitter space

In [Emergent Gravity and the Dark Universe](https://arxiv.org/abs/1611.02269v2), §§7.1–7.2, baryons perturb an assumed volume contribution to entropy. An elastic response represents additional inward acceleration. We adopt the static spherical estimator in the weak field for an isolated, centrally concentrated equilibrium source. Let $a_0=cH_0$ and $a_M=a_0/6$ in metres per second squared. Radii are lengths and $M_B,M_D$ are enclosed baryonic and apparent excess masses. $M_D$ parametrizes a force.

The strain estimate in (7.29) gives a bound. Equation (7.40) uses saturation to posit

$$
\int_0^r \frac{G M_D(s)^2}{s^2}\,ds = a_M r M_B(r).
$$

**Why the equality matters.** On $0\le x\le1$, the dimensionless cumulative functions $Q(x)=x^2$ and $B(x)=x$ start at zero and $Q\le B$. At $x=3/4$, $Q'=3/2>1=B'$. This control refutes the step from cumulative ordering alone to local slope ordering. The paper explicitly qualifies saturation after (7.43). Exterior mass can also affect the potential. Applying (7.40) to extended or hollow profiles is an additional model choice.

For differentiable $M_B$ and a continuous integrand at $r>0$, differentiate the **equality**. With $g_i=GM_i/r^2$ for either component and $M'_B=4\pi r^2\rho_B$,

$$
\frac{G M_D^2}{r^2}=a_M(M_B+rM'_B),\qquad
g_D^2=a_M(g_B+4\pi G r\rho_B),\qquad g_{\rm total}=g_B+g_D .
$$

Use the nonnegative root for the extra inward acceleration. The reference gives $g_B$ alone for the same baryons. Adding a separately fitted halo would count another explanation of the excess.

| Case at equal radius and enclosed mass $M>0$ | $rM'_B/M$ | $g_D^2/(a_M g_B)$ |
| --- | ---: | ---: |
| Exterior of a point mass | 0 | 1 |
| Interior of a uniform sphere | 3 | 4 |

For a circular orbit outside the source, $v^2=r(g_B+g_D)$. In the regime where the extra term dominates this gives $v^4\simeq G a_M M$. Comparing the two rows tests radial structure at fixed mass. Neither row supplies a time evolution.

## A finite wall with positive baryonic density

Let $R,M>0$, $0<w\le1$ and $t=(r/R-1)/w$ in the wall. A core inside $R$ encloses $M$ and the wall adds another $M$. Set $M_B=M(1+f(t))$ where $f(t)=3t^2-2t^3$ for $0\le t\le1$, extended constantly by 0 and 1 on the two sides of the ramp. The core itself may have structure below the inner constant region. The derivative $6t(1-t)$ is nonnegative and vanishes at both ends. This is a smooth join of enclosed masses with one continuous derivative. We impose no equilibrium stress law. The wall tests an extrapolation of the saturated rule.

Measure $M_D^2$ in units of $a_M M R^2/G$. The dimensionless response is

$$
D(t)=(1+wt)^2\left[1+f(t)+\frac{1+wt}{w}6t(1-t)\right].
$$

At the midpoint $D(1/2)=(1+w/2)^2(9/4+3/(2w))$. The edge gives $D(1)=2(1+w)^2$. Subtraction gives an exact sign certificate,

$$
16w[D(1/2)-D(1)]=7+(1-w)(23w^2+45w+17)>0.
$$

Even at $w=1$ the pair is $135/16$ and $8$. The constant enclosed mass control $2M$ gives $2(1+wt)^2$, which increases. An ordinary everywhere nonnegative density would require nonnegative, nondecreasing enclosed mass and therefore nondecreasing squared mass. The inferred component fails this requirement throughout the stated width range. This rejects the ordinary density interpretation under these inputs. It does not show that the material has negative energy or that the weak integral bound fails.

## What observations test

[Brouwer et al.](https://arxiv.org/abs/1612.03034v2), §§4–6, compare stacked weak lensing around 33,613 isolated central galaxies. They report reduced chi-square 1.121 for the point-mass prediction and 0.933 for a halo fit with a fitted mass per bin. Both describe the data under their assumptions about light deflection, distances, $H_0$ and baryon estimates. Such agreement cannot select a microscopic mechanism. The cluster test below stresses the radial dependence. We report the authors’ observations separately from our calculations.

## An inverse test with a Navarro–Frenk–White profile

**The inferred baryonic density is positive at three scale radii and negative at seven.** This rules out a nonnegative spherical baryon source for the stipulated equality and the exact apparent mass profile continued through those radii.

[ZuHone and Sims, arXiv:1905.03832v2](https://arxiv.org/abs/1905.03832v2) already report this type of failure. In Section 4.1 and Figure 4 their lensing-inferred excess masses in four relaxed clusters exceed their forward predictions by about a factor of two to four near 100 kpc. The agreement improves near the radius enclosing 500 times the critical density. Section 4.2 and Figure 9 show negative outer densities in three inverse reconstructions, with A2390 an exception over the available range. The dashed black comparison curve in Figure 9 uses an idealized Navarro–Frenk–White (NFW) excess profile. We test that analytic family separately. We have no new measurements or independent reconstruction of the cluster profiles.

Use the equality in [Verlinde, Section 7.2, Eq. (7.40)](https://arxiv.org/pdf/1611.02269v2#page=39), equivalently ZuHone and Sims Eq. (4). Assume a static, isolated, spherical source and saturation of the strain estimate. Set $a_0=cH_0>0$ and take $G$, the scale radius $r_s$ and the scale mass $M_s$ positive. For $x=r/r_s>0$, prescribe the **apparent excess** mass $M_D(r)=M_s f(x)$, distinct from total mass. Write $L=\ln(1+x)$. The NFW mass function and dimensionless reconstructed baryonic mass are

$$
f(x)=L-\frac{x}{1+x},\qquad
B(x)=\frac{a_0 r_s^2}{6G M_s^2} M_B(r_s x)=\frac{I(x)}{x},\qquad
I(x)=\int_0^x \frac{f(u)^2}{u^2}\,du.
$$

Differentiation gives the integrand for the primitive

$$
I(x)=\frac{x}{1+x}-\frac{L^2}{x}.
$$

Indeed $I'(x)=1/(1+x)^2-2L/[x(1+x)]+L^2/x^2=f(x)^2/x^2$. The bound $0\le L\le x$ implies $-x\le I(x)\le x$. Integrating from any positive lower endpoint and taking its limit to zero therefore fixes the integration constant. A control with $f(x)=x$ would give $I(x)=x$ and constant $B(x)=1$, as expected outside a point source.

The sign of the physical density agrees with the sign of

$$
S(x,L)=x^2 B'(x)=\frac{2L^2}{x}-\frac{2L}{1+x}-\left(\frac{x}{1+x}\right)^2.
$$

This follows from $dM_B/dr=4\pi r^2\rho_B$ and the positive scales. For $u=\ln 2$, the two checks are

| $x$ | $L$ | Exact bound on $S$ | Approximate $S$ |
|---|---|---|---|
| 3 | $2u$ | $S>171/10000$ | $+0.025561$ |
| 7 | $3u$ | $S<-49/1600$ | $-0.050035$ |

Both quadratics in $u$ increase throughout $(69/100,7/10)$. Evaluate the first at the lower endpoint and the second at the upper endpoint. For a hand check, integrate $2/(1-t^2)$ from zero to $1/3$. The first two terms $2(1+t^2)$ contribute $56/81$. The remainder $2t^4/(1-t^2)$ contributes at most $1/540$, so $69/100<56/81<\ln 2\le1123/1620<7/10$.

In Lean, `nfwPrimitiveJet` and `nfwPrimitiveBounds` cover the derivative and endpoint bounds. `nfwSlope`, `nfwMargins` and `nfwDerivativeSigns` give the slope and exact signs using the exact comparisons $(139/138)^{96}<2<(144/143)^{100}$ and $\log y\le y-1$ for positive $y$. Applying that inequality to $138/139$ and $144/143$ gives $96/139<\ln 2<100/143$. `nfwDensityAtSeven` assumes the dimensionless spherical density relation. The identification with the improper integral, dimensional rescaling, NFW input and observational interpretation remain external.

For Figure 9's concentration $r_{200}/r_s=4$, the two test radii are $0.75r_{200}$ and $1.75r_{200}$. The latter is an extrapolation. Changing the outer profile or abandoning saturation changes the test. The sign argument does not differentiate the weaker integral inequality or exclude a general theory of emergent gravity.

## What remains before applying this to transport

The [A4 comparison](Projection.md) requires a connection and field equations. The D7 junction analysis requires a metric and boundary stress. A static radial force specifies none of these. We retain the GR junction and matter equations. We cannot infer wall stability, a clock rate, a signal cone, an energy source or faster travel from these formulas. Physical proper time, a simulation step and an observed trace step remain distinct. The W1 and LOCAL-PUMP limits and attempt counts are unchanged.

**Next falsifiable test.** Before computing new trajectories, specify a dynamical completion with a conserved stress tensor, its boundary conditions and a characteristic equation. Recover the static force for the same source, check conservation and test radial perturbations against GR with the same initial conditions. Reject a proposed causal, stable completion if its declared physical modes grow or its characteristics leave its declared causal cone. Missing equations leave this open.

[Lean statements](../formal/Physics.lean) · [Proof scope](../formal/validation.json) · [Symbolic tests](../tests/test_verlinde.py) · [Raw test output](../results/verlinde-20261231/checks.txt) · [Finding](../findings/SWG-F-0053.json).

The formal results cover the reduced force identity, the cumulative control, the product derivative given the derivative of the integral side, the two ratios, ramp slope and gap, the mass-order obstruction and the inverse tests above. The entropy postulates, strain mapping, integral calculus connecting the physical quantities, equilibrium and applicability still need separate justification. The register keeps this finding partial. Compiler and CI receipts belong to the exact reviewed revision. No outside replication is claimed.
