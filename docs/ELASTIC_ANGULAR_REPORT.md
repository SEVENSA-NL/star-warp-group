# Elastic walls 10% to 25% thick lose their spherical shape

**24 December 2026 · MAT-04 · one preregistered run · awaiting external review**

We previously found elastic walls that can support the target gravity and resist radial contraction and expansion. We now tested how they respond to dents. All four reached a deformation threshold before reaching the target.

[All values](ELASTIC_ANGULAR.md) · [Method](ELASTIC_ANGULAR_METHOD.md) · [Raw results](../results/elastic-angular-20261224/angular.json)

## Results

The target is GM/(Rc²) = 0.375. Thickness is a fraction of the radius measured at that target.

| Thickness | Poisson ratio ν | Threshold | Fraction of target |
| --- | --- | ---: | ---: |
| 10% | 0 | 0.212 | 56% |
| 12% | 0.3 | 0.185 | 49% |
| 21% | 0 | 0.341 | 91% |
| 25% | 0.3 | 0.320 | 85% |

- The thinner walls failed as predicted.
- We predicted the thicker walls would remain round. The calculation refuted that prediction.

## Implications

Greater thickness clearly helps, but 21% to 25% is insufficient. Our model already assumes an extremely stiff material with sound speed equal to light speed at rest. No such material is known.

One even thicker wall reached the target in an exploratory calculation. This case was outside the preregistered test and remains exploratory.

## Uncertainty

Three grids gave the same thresholds and all controls passed. In weak gravity, a separate energy calculation reproduced the thresholds. A separate AI agent checked the equations before the run and found no errors. The corrections, results and report have yet to undergo another review.

The test identifies where stability can be lost. Growth rates, rotation, twisting, fracture and alternative materials remain untested. No propulsion has been demonstrated.

## Next question

Preregister a test of still thicker walls. An outside researcher could reproduce one threshold in the table with independent code.
