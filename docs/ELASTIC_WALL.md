# Can an elastic wall carry the gravity we assumed?

[Code](../experiments/elastic/static.py) · [Computed values](../results/elastic-20261224/static.json) · [Rapport in het Nederlands](ELASTIC_REPORT_NL.md)

**24 December 2026 · exploratory calculation, not preregistered · no separate or external review.** Yes, in a spherical model with an extremely stiff material. Relativistic elastic walls 5% to 30% thick reach GM/(Rc²)=0.375, stay causal and are radially stable there. Angular stability has not been tested. The material must carry sound at the speed of light and be compressed by about 20% along the wall.

[The thin fluid wall](ANGULAR_STABILITY.md) does not stay round in weak gravity, so this study replaces it. [Le](https://arxiv.org/abs/2605.25417) already derives relativistic elastic shells and their radial conditions. Our calculation uses one explicit material at the compactness of our earlier studies and makes no novelty claim.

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

The material constants are fixed by the Poisson ratio ν and by $K+4\mu/3=1$, so relaxed longitudinal sound travels at c. Along each principal axis the longitudinal speed is $c_i^2=(p_i+n)/(\rho+p_i)$. It never exceeds 1 because $\rho=nW\ge n$. This is the stiffest causal choice within this material family, not a known substance.

## Radial stability

For a fixed relaxed body, equilibria are roots F=0 of the outer radial pressure as a function of the inner strain. When two roots merge, a static radial mode appears and radial stability ends. We follow each family from weak gravity to that fold.

A second method does not use the pressure equation. It writes the total mass M as a function of 25 layer radii and looks for stationary points. With 25 layers the two shapes agree within 0.6% of the radius near the fold and much better away from it, and the smallest eigenvalue of the second variation of M changes sign at the same fold.

## Results

Compactness uses the mean of the two face radii. Thickness is the areal thickness divided by that mean. All rows meet the dominant energy condition.

| ν | A/B | Fold at GM/(Rc²) | Thickness at 0.375 | Hoop strain at 0.375, inner to outer | Largest shear speed² |
| --- | --- | ---: | ---: | --- | ---: |
| 0 | 0.95 | 0.386 | 0.050 | −0.255 to −0.256 | 0.60 |
| 0 | 0.90 | 0.393 | 0.102 | −0.242 to −0.245 | 0.60 |
| 0 | 0.80 | 0.410 | 0.214 | −0.217 to −0.225 | 0.59 |
| 0.15 | 0.95 | 0.394 | 0.053 | −0.227 to −0.226 | 0.52 |
| 0.15 | 0.90 | 0.403 | 0.107 | −0.216 to −0.214 | 0.52 |
| 0.15 | 0.80 | 0.422 | 0.223 | −0.195 to −0.195 | 0.51 |
| 0.3 | 0.95 | 0.394 | 0.060 | −0.239 to −0.231 | 0.41 |
| 0.3 | 0.90 | 0.405 | 0.120 | −0.228 to −0.214 | 0.40 |
| 0.3 | 0.80 | 0.430 | 0.245 | −0.209 to −0.186 | 0.39 |
| 0.4 | 0.95 | 0.378 | 0.081 | −0.331 to −0.301 | 0.30 |
| 0.4 | 0.90 | 0.394 | 0.156 | −0.315 to −0.265 | 0.30 |
| 0.4 | 0.80 | 0.431 | 0.301 | −0.293 to −0.213 | 0.29 |

At 0.375 every wall lies on the radially stable branch, but the margin is small. The closest, ν=0.4 with A/B=0.95, reaches its fold at 0.378.

## What this means

- Strong gravity does not rule out an elastic wall by itself. That was open for our parameters.
- The price is an extreme material. Logarithmic hoop strains near −0.2 are far beyond ordinary elastic solids, and no known material has sound speed c.
- The weak-field buckling estimate asked for a thickness of about 0.12 to 0.2. Walls with A/B=0.9 and 0.8 lie on either side of or inside that range, so they are the right cases for an angular test.

## Limits and next falsification

The shell is spherical, static, nonrotating and starts from a stress-free flat shape. Its material law is assumed. A different law or built-in stress can change the numbers. Radial stability says nothing about bending or shear modes. No propulsion, FTL or material realization is shown.

**Next test:** find whether an even-parity mode with ℓ≥2 reaches zero frequency on the path from weak gravity to 0.375. A crossing would reject that wall.
