# Keeping the heat · does a damped shell come back to rest?

[Registration](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-8047694135) · [Frozen protocol](../experiments/reservoir/protocol.json) · [Raw output](../results/reservoir-20261224/reservoir.json) · [Receipt](../results/reservoir-20261224/run_receipt.json) · [Rapport in het Nederlands](RESERVOIR_REPORT_NL.md)

**24 December 2026 · MAT-02 · one registered attempt · no external replication.** With damping and all heat kept in the shell, 32 of 40 trajectories come to rest and eight leave the 5% band. An ordinary reservoir leaves the shell at a smaller radius. Only the limiting reservoir with sound speed c returns it to the starting radius.

## Model

The geometry, affine fluid, scalar and units are those of [the material study](MATERIAL_DYNAMICS.md). Three terms are new: scalar friction Γ, wall viscosity ζ and one reservoir with density H and pressure χH.

$$
\dot u=-\theta u-\omega^2\phi-\Gamma u,\qquad \theta=2v/R,\qquad P=P_f+(u^2-\omega^2\phi^2)/2+\chi H-\zeta\theta
$$

$$
H=XR^{-2(1+\chi)},\qquad \dot X=R^{2(1+\chi)}\left(\Gamma u^2+\zeta\theta^2\right)\ge0,\qquad X(0)=0
$$

These satisfy $d(R^2S)/d\tau=-2RvP$ exactly, so no energy leaves the shell and the exterior mass stays constant. Reservoir entropy is proportional to $X^{1/(1+\chi)}$ and cannot decrease. The scalar is treated as one coherent mode without entropy of its own.

## What algebra fixes in advance

When all field energy e has become heat, the force balance at the starting radius is

$$
2P+S-\tfrac34=-2e(1-\chi).
$$

It vanishes only for χ=1. Otherwise the rest radius R* lies further inward. Exterior mass and force balance determine R* without reference to Γ or ζ. Hypothesis H2 is therefore a consequence of the model once a shell settles, and H1 mainly tests whether damping completes in time. This was stated before the run.

## Results

Damping is Γ=0.1 and ζ=0.05, end time 200. "Half" is half the zero-field radial frequency. The χ=1/2 rows cover initial wall velocities 0 and ±0.00001, which always agreed. Peaks are for zero velocity on the finest grid.

| η | e | χ | R*−1 | Peak change, ω=1 | Peak change, half | Outcome |
| --- | --- | --- | ---: | ---: | ---: | --- |
| 0.6 | 0.0001 | 0 | −0.166% | 0.235% | 0.311% | At rest at R* |
| 0.6 | 0.0001 | 1/2 | −0.081% | 0.191% | 0.249% | At rest at R* |
| 0.6 | 0.0001 | 1 | 0 | 0.153% | 0.188% | Returned |
| 0.6 | 0.001 | 0 | no root found | exit at 12.45 | exit at 11.98 | Left the band |
| 0.6 | 0.001 | 1/2 | −1.035% | exit at 18.94 | exit at 14.94 | Left the band |
| 0.6 | 0.001 | 1 | 0 | 1.934% | 2.547% | Returned |
| 0.8 | 0.0001 | 0 | −0.032% | 0.059% | 0.080% | At rest at R* |
| 0.8 | 0.0001 | 1/2 | −0.016% | 0.055% | 0.072% | At rest at R* |
| 0.8 | 0.0001 | 1 | 0 | 0.051% | 0.065% | Returned |
| 0.8 | 0.001 | 0 | −0.325% | 0.593% | 0.812% | At rest at R* |
| 0.8 | 0.001 | 1/2 | −0.161% | 0.554% | 0.732% | At rest at R* |
| 0.8 | 0.001 | 1 | 0 | 0.516% | 0.652% | Returned |

**Registered verdicts.** H1 and H2 are supported. All 40 trajectories were valid, 32 settled, eight of those returned, and eight left the band.

**The open question.** Three parameter sets left the band without damping.

- η=0.8, e=0.001 at half frequency now settles for every tested reservoir. It previously left at time 54.32.
- η=0.6, e=0.001 still leaves at both frequencies for χ=0 and χ=1/2. It stays only for χ=1.

For η=0.6, e=0.001, χ=1/2 a rest radius exists at −1.035%, yet the shell misses it. A second, linearly unstable static root lies near −3.0%. The exits are consistent with the shell overshooting that root, but this study did not isolate the cause. The existence of an equilibrium is therefore not enough: the shell must also be able to reach it.

## Checks

- Five controls passed: a static shell; discarded heat, which was rejected; scalar friction alone, which did not bring the wall to rest; a known damped case outside the main grid; and an offset mass, which was rejected.
- On the finest grid the largest mass, work, junction or heat-ledger error was 1.2×10⁻¹² against a limit of 10⁻⁷. Successive grids differed by at most 3.3×10⁻⁹ in R and v against 10⁻⁶.
- Before registration a separate AI agent reviewed the code and evolved only unregistered parameters, listed in the protocol. It shares the implementation, so it is not a replication.

## Limits and next falsification

This is a dimensionless spherical model with a fixed centre. It shows no propulsion and no FTL. One pair of damping constants was tested. Constant first-order viscosity can be acausal or unstable outside pure radial motion. χ=1 is a limiting case, not an ordinary material, so the returns are not a design. Heat cannot radiate away; that would change the exterior mass and needs another model. The prepared initial field remains unexplained.

1. **MAT-01** remains open: integrate the undamped pair independently. A separate implementation of this damped model would also be useful.
2. **MAT-03** remains open: test whether angular disturbances grow. Radial rest does not establish stability of the shell.
3. A reservoir that radiates would test whether losing heat, rather than keeping it, changes the rest radius.

Do not restart the closed campaign.
