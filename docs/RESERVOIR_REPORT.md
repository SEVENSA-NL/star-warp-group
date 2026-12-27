# A damped shell settles, usually at a smaller radius

**24 December 2026 · MAT-02 · model study · awaiting external replication**

We damped the oscillating spherical shell and kept all dissipated energy as heat in the shell. Of 40 computed trajectories, 32 settled and eight left the 5% band. An ordinary heat reservoir failed to return the shell to its starting radius.

[Derivation and all results](RESERVOIR_DYNAMICS.md) · [Preregistration](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-8047694135) · [Raw results](../results/reservoir-20261224/reservoir.json)

## Why the shell ends up smaller

Oscillation pressure initially helped support the shell. Heat supplies less pressure for the same energy. The shell therefore contracts towards a new equilibrium. For ordinary reservoirs in the settled cases, the radius was 0.016% to 0.325% below its starting value. Only a reservoir with sound travelling at light speed fully replaces the pressure. That is a theoretical limit.

The algebra already predicted this shift. The numerical trajectories that stayed inside the band also reached the predicted equilibrium.

## What damping changes

Without damping, three of eight configurations left the band. One of them, with the stiffer fluid, now settles for every reservoir tested. The two configurations with softer fluid and high field energy still escape for an ordinary reservoir.

In some of these cases an equilibrium exists but the shell fails to reach it. Existence alone is insufficient.

## Strength of evidence

One preregistered run computed each trajectory on three time grids. All outcomes were resolved. Five controls passed, including rejection of a model in which heat disappears.

The simplified spherical model has a fixed centre and one damping strength. No propulsion has been demonstrated. The growth of shape distortions remains open in this study.
