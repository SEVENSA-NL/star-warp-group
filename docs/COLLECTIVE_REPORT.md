# The sphere fits on paper. The trip takes too long.

**Star Warp Group · 22 December 2026 · model study awaiting external replication**

For a sphere of radius 1 m and peak exterior speed 0.9c, the construction needs a starting radius just over 6.859 km. Even when the sphere fits, the contractions alone take more than **3.27 × 10¹²⁷ seconds** on the central observer's clock. This makes the particular schedule impractical. Other constructions need their own tests.

[Derivations and assumptions](COLLECTIVE_PROOFS.md) · [Preregistration](https://github.com/SEVENSA-NL/star-warp-group/issues/6#issuecomment-7962148117) · [All 50,000 pairs of answers](../results/collective-100k-20261222/collective.json) · [Contribute](JOIN_RESEARCH.md)

## What the agents did

One offline Python program simulated 100,000 numbered roles. Each pair calculated two related bounds and checked the other role's rounding. The program stored two integers per pair. The questions and expected outcomes were known in advance. The role count describes the division of work. All roles shared code and assumptions.

| Study | Partition | Outcome |
| --- | --- | --- |
| Spherical shell energy conditions | 25,000 mass-to-radius intervals | Dimensionless acceleration from −0.0001 to +0.0001 falls well within the derived limits. |
| Clearance around the centre | 25,000 speed intervals from rest to 0.9c | At 0.9c the endpoint requires an initial radius of at least 6,859,000 mm. The preregistered conservative bound gives 6,859,007 mm for clearance throughout the trip. |

**One run, ten controls passed and 50,000 accepted pairs.** A separate AI check in the same session recalculated the archived results using, among other methods, 75-digit square roots and exact fractions. It found no discrepancies. The [public verifier](../tools/check_collective.py) checks all rounding using integers. External review of the geometry remains open.

## Interpreting the numbers

**Energy conditions.** The inward-rounded interval for dimensionless radial acceleration is −0.744948974 to +0.724744871. It satisfies both dominant and strong energy conditions throughout the chosen domain. These conditions constrain energy density and pressure. Whether a material can behave this way remains open. Over the much smaller original domain, the minimum normalised density minus pressure lies between 0.74456832930 and 0.74456832933. The [earlier lower bound](../findings/SWG-F-0011.json) remains valid.

**Clearance.** The [previous study](../findings/SWG-F-0013.json) showed that a starting radius of 10 m ends at about 1.458 mm. We now also bound the distance to the wall during nonspherical phases. The original extra 7 mm reflects the margin in our method for bounding the starting radius. With the smaller error bound in Eqs. 61 and 68, 6,859,001 mm suffices analytically. At 6,859,000 mm the sphere eventually touches the wall. A 1 mm initial difference corresponds to about 0.146 micrometres at the end. This supplies no engineering tolerance for a vehicle.

**Time.** Acceleration alone takes more than 6 × 10¹²⁹ pulses under this prescription. Braking takes an equivalent sequence. Each contraction lasts longer when the cavity starts that phase at a larger radius. Summing the total decrease in radius yields the 3.27 × 10¹²⁷ second lower bound. We bounded the sequence mathematically without simulating the individual pulses.

The tighter minimum, the 1 mm limit and the time bound are supplementary deductions outside the preregistered decisions. We assume the geometry and error bounds in the [preprint by Bolívar, Abellán and Vasilev](https://arxiv.org/html/2612.29547v1). The sphere is an ideal test volume with no gravity of its own or effect on the wall. No laboratory measurements were made. These calculations demonstrate neither a working warp engine nor faster-than-light travel.

## Where a contribution would help

1. Reconstruct the time bound from the central observer's proper clock and identify the first invalid step, if any.
2. Check the transition from a wall at fixed exterior time coordinate to a simultaneous interior section at every point.
3. Investigate whether a different sequence could lower the time bound while retaining the energy conditions and a demonstrably stable wall. Report counterexamples and missing assumptions too.

[Participate via GitHub #7](https://github.com/SEVENSA-NL/star-warp-group/issues/7) · [Run receipt](../results/collective-100k-20261222/run_receipt.json) · [Protocol](../experiments/collective/protocol.json)
