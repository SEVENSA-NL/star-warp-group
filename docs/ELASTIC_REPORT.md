# An elastic wall can support the target gravity in a spherical model

**24 December 2026 · exploratory calculation · awaiting external review**

A thin fluid shell lost its shape in weak gravity. We therefore modelled a thicker elastic wall in general relativity. It can reach equilibrium at our target gravity and resist radial contraction and expansion. This study did not test whether it stays round.

[Model and all values](ELASTIC_WALL.md) · [Raw results](../results/elastic-20261224/static.json)

## Requirements

- All twelve walls, ranging from 5% to 30% of the radius in thickness, reach the gravity target when evaluated at the mean radius. Seven of twelve reach it using the stricter outer-radius criterion.
- We assumed a material with sound speed equal to light speed. At 89% of light speed, ten of twelve walls still reach the target. No such material is known.
- The material shortens by 17% to 28% along the wall, far beyond what ordinary elastic materials tolerate.
- The margin ranges from 0.7% to 15%, depending on the wall.

## Uncertainty

Two computational methods give the same stability threshold for one wall type. A separate AI agent confirmed the threshold for six wall types using a different method. The agent also found an error in the shear-wave formula. Correcting it left the conclusion unchanged. This is a static spherical model with an assumed material law. No propulsion has been demonstrated.

## Next question

Can the wall resist dents? The earlier estimate placed the threshold around this range, so we selected walls approximately 10% and 21% to 25% thick for testing.
