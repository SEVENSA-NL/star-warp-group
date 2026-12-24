# Can an elastic wall carry the gravity we assumed?

[Code](../experiments/elastic/static.py) · [Computed values](../results/elastic-20261224/static.json) · [Rapport in het Nederlands](ELASTIC_REPORT_NL.md)

**24 December 2026 · exploratory calculation, not preregistered · no external review.** Yes, in a spherical model with an extremely stiff material. Relativistic elastic walls 5% to 30% thick reach GM/(Rc²)=0.375 at their mean radius, stay causal and are radially stable there. With the outer radius instead, seven of the twelve walls reach 0.375. We assumed a material with relaxed sound speed c, shortened by 17% to 28% along the wall. Angular stability has not been tested.

[The thin fluid wall](ANGULAR_STABILITY.md) does not stay round in weak gravity, so this study replaces it. [Le](https://arxiv.org/abs/2605.25417) already derives relativistic elastic shells, their existence and radial stability for sufficiently weak gravity, and the radial pulsation equations. Our calculation uses one explicit material at the compactness of our earlier studies and makes no novelty claim.

## Model

Units are G=c=1 with relaxed density 1. The relaxed body is a flat shell A≤X≤B around an empty cavity. In equilibrium layer X sits at areal radius r(X). The logarithmic strains are

$$
e_t=\ln\frac rX,\qquad e_r=\ln\frac{r'}{\sqrt{1-2m/r}},\qquad s=e_r+2e_t .
$$

The energy per particle is $W=1+\tfrac12Ks^2+\mu\,|\mathrm{dev}\,e|^2$ and the particle density is $n=e^{-s}$. Then $\rho=nW$ and each principal pressure is $p_i=-n\,\partial W/\partial e_i$. We solve

$$
m'=4\pi r^2\rho\,r',\qquad p_r'=r'\left[-\frac{(\rho+p_r)(m+4\pi r^3p_r)}{r(r-2m)}+\frac{2(p_t-p_r)}{r}\right]
$$

with no mass in the cavity and zero radial pressure at both faces. Tangential stress carries the wall.

The material constants are fixed by the Poisson ratio ν and by $K+4\mu/3=1$, so relaxed longitudinal sound travels at c. Along each principal axis the longitudinal speed is $c_i^2=(p_i+n)/(\rho+p_i)$. It never exceeds 1 because $\rho=nW\ge n$. We also checked all directions and polarizations numerically through each wall. The largest squared speed is 0.98 and the smallest is positive. This is the largest relaxed longitudinal speed that causality allows, not a known substance.

## Radial stability

For a fixed relaxed body, equilibria are roots F=0 of the outer radial pressure as a function of the inner strain. When two roots merge, a static radial mode appears and radial stability ends. We follow each family from weak gravity to that fold.

A second method, tested on the family ν=0.3 with A/B=0.9, does not use the pressure equation. It writes the total mass M as a function of 25 layer radii and looks for stationary points. With 25 layers the two shapes agree within 0.6% of the radius near the fold and much better away from it, and the smallest eigenvalue of the second variation of M changes sign at the same fold.

## Results

Compactness is GM/(Rc²). R is the mean of the two face radii unless stated otherwise. Thickness is the areal thickness divided by that mean. All rows meet the dominant energy condition.

| ν | A/B | Fold, mean radius | Fold, outer radius | Thickness at 0.375 | Hoop strain at 0.375, inner to outer | Largest wave speed² |
| --- | --- | ---: | ---: | ---: | --- | ---: |
| 0 | 0.95 | 0.386 | 0.376 | 0.050 | −0.255 to −0.256 | 0.96 |
| 0 | 0.90 | 0.394 | 0.374 | 0.102 | −0.242 to −0.245 | 0.96 |
| 0 | 0.80 | 0.410 | 0.370 | 0.214 | −0.217 to −0.225 | 0.97 |
| 0.15 | 0.95 | 0.394 | 0.384 | 0.053 | −0.227 to −0.226 | 0.96 |
| 0.15 | 0.90 | 0.403 | 0.382 | 0.107 | −0.216 to −0.214 | 0.97 |
| 0.15 | 0.80 | 0.423 | 0.378 | 0.223 | −0.195 to −0.195 | 0.97 |
| 0.3 | 0.95 | 0.394 | 0.382 | 0.060 | −0.239 to −0.231 | 0.97 |
| 0.3 | 0.90 | 0.405 | 0.381 | 0.120 | −0.228 to −0.214 | 0.97 |
| 0.3 | 0.80 | 0.430 | 0.379 | 0.245 | −0.210 to −0.186 | 0.98 |
| 0.4 | 0.95 | 0.378 | 0.363 | 0.081 | −0.331 to −0.301 | 0.96 |
| 0.4 | 0.90 | 0.395 | 0.364 | 0.156 | −0.315 to −0.265 | 0.97 |
| 0.4 | 0.80 | 0.431 | 0.366 | 0.301 | −0.293 to −0.213 | 0.98 |

At a mean-radius compactness of 0.375 every wall lies on the radially stable branch. The margin to the fold runs from 0.7% to 15%. The closest is ν=0.4 with A/B=0.95.

The exterior field depends on the outer radius, so that choice is stricter. All three walls with ν=0.4 and two with ν=0 then stop short of 0.375. As a check without a radius convention, a clock in the cavity runs at 0.506 to 0.533 of the distant rate at the target. For the earlier thin shell it is 0.500.

For very thin walls the fold agrees with the published radial threshold of [Idrissov](https://arxiv.org/abs/2610.17629) when the stiffness of a wall with free faces is used. For ν=0.3 that limit is 0.383. The review found 0.362 for ν=0.4, so a very thin wall of that material would not reach 0.375.

Sound speed c is not strictly needed. With a relaxed speed of 0.89c, ten of the twelve walls still have their fold above 0.375 at the mean radius.

## What this means

- In this spherical model, strong gravity does not by itself rule out an elastic wall.
- The price is an extreme material. Shortening of 17% to 28% is far beyond ordinary elastic solids, and no known solid carries sound near speed c.
- The weak-field buckling estimate asked for a thickness of about 0.12 to 0.2. Walls with A/B=0.9 and 0.8 lie on either side of or inside that range, so they are the right cases for an angular test.

## Limits and next falsification

The shell is spherical, static, nonrotating and starts from a stress-free flat shape. Its material law is assumed. A different law or built-in stress can change the numbers. Radial stability is linear and says nothing about large pulses, bending or shear modes.

A separate AI agent reviewed this work. It confirmed the equilibria and folds for six families with its own pulsation equation and found a wrong shear-speed formula, which has been corrected. That calculation is not archived here, and the corrections were not reviewed again. A shared-session review is not external replication. No propulsion, FTL or material realization is shown.

**Next test:** find whether an even-parity mode with ℓ≥2 reaches zero frequency on the path from weak gravity to 0.375. A crossing would reject that wall.
