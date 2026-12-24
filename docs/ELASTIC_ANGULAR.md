# Elastic walls 10% to 25% thick do not stay round at our gravity

[Method](ELASTIC_ANGULAR_METHOD.md) · [Protocol](../experiments/elastic_angular/protocol.json) · [Raw output](../results/elastic-angular-20261224/angular.json) · [Rapport in het Nederlands](ELASTIC_ANGULAR_REPORT_NL.md)

**24 December 2026 · MAT-04 · preregistered, one run · no external review.** All four registered walls reach a deformation of zero frequency before GM/(Rc²)=0.375. They are therefore rejected as walls that stay round at the gravity of our earlier studies. Thicker walls do better, but A/B=0.8 is not thick enough for this material.

## Outcome

R is the mean of the face radii. A/B is the ratio of the relaxed radii. The limit is the lowest compactness at which any ℓ from 2 to 12 has a zero mode.

| A/B | ν | Areal thickness at 0.375 | Limit GM/(Rc²) | First ℓ | Orders with a zero mode by 0.375 |
| --- | --- | ---: | ---: | ---: | --- |
| 0.9 | 0 | 0.102 | 0.212 | 5 | 2 to 12 |
| 0.9 | 0.3 | 0.120 | 0.185 | 5 | 2 to 12 |
| 0.8 | 0 | 0.214 | 0.341 | 3 | 3 to 5 |
| 0.8 | 0.3 | 0.245 | 0.320 | 4 | 3 to 6 |

- **H1 is supported:** both walls with A/B=0.9 have a zero mode.
- **H2 is refuted:** neither wall with A/B=0.8 should have had one, and both do.

H1 was strongly expected beforehand. The protocol lists two unregistered walls that were scanned during review. A/B=0.85 with ν=0.15 failed at 0.280 and A/B=0.7 with ν=0.2 had no zero mode up to 0.375.

## Numerical checks

All three grids give the same number of zeros for every ℓ. The zeros on the two finest grids differ by less than 1e-7 in relative terms. No near-double zero was flagged. All start energies and sampled squared wave speeds are positive. All five controls pass, but they cover weak gravity only.

The limit for ℓ=6 on the wall with A/B=0.8 and ν=0.3 is 0.3737, close to the end of the path. The verdict does not depend on it.

## What this means

- Radial stability was not enough. These walls pass the test against shrinking and growing and fail against dents.
- The failure happens for a material with relaxed sound speed c, the stiffest allowed here. A softer version of the same material is expected to fail earlier, but we did not test that.
- A thicker wall remains possible. The wall with A/B=0.7 had no zero mode, but that was an exploratory scan of one wall, not a registered result.

## Limits

A zero mode marks where stability can be lost. We assume the usual energy argument and did not compute growth rates. The analysis is linear, static and nonrotating and covers even-parity ℓ=2 to 12. Twisting, ℓ=1, friction, cracks, built-in stress and other material laws are not covered. The material is not known in nature.

A separate AI agent reviewed the derivation and code before the run, in a shared session. The corrections, this result and this text were not reviewed again. No external replication, propulsion or FTL is shown.

**Next falsification:** test registered walls with A/B between 0.6 and 0.75, and have someone else reproduce one limit in this table with their own code.
