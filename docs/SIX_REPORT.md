# What limits travel time and which tests are feasible now?

**23 December 2026 · Star Warp Group · six studies**

The acceleration pulses limit the remaining time savings. Even if another technique eliminated all intervening contractions, the prescribed pulses together would still take over **4.17 × 10¹²⁷ seconds** on the central clock. This applies at a peak exterior speed of 0.9c and a final radius of one metre. The pulse amplitude limit comes from the preprint under study. A different physical construction could have different limits.

[Derivations](SIX_METHODS.md) · [Preregistered questions](https://github.com/SEVENSA-NL/star-warp-group/issues/6#issuecomment-7982413189) · [Results](../results/six-20261223/six.json) · [Replication and laboratory protocol](SIX_REPLICATION.md)

## 1. Travel time

We shortened the contraction phases in two ways. Acceleration and braking retain the original pulses. Both variants remain within the original range for radial motion and the spherical shell energy conditions.

| Change | Factor by which total acceleration and braking time falls |
| --- | --- |
| Each contraction takes 1% of its original proper time | 2.8679 to 2.9801 |
| Duration depends on the fractional contraction per step | 2.9230 to 3.0409 |

These assumptions rule out a tenfold reduction. We compare central clocks with no cruise. The distance covered can change, so the calculation cannot establish earlier arrival at a fixed destination.

## 2. Geometry without local volume contraction

We compared a single-axis shift with a Natário variant preserving the local volume of comoving spatial elements. At an inner radius of 1 m and a shift parameter of 0.1, we studied six wall thicknesses from 0.25 to 8 m.

All six preserve local volume in the second variant. Energy on the chosen spatial slice remains negative. Its smallest absolute value on this grid is about **1.706 × 10⁴² joules** at 4 m thickness, roughly 4.47 times the magnitude of the corresponding single-axis profile. The geometry supplies no complete vehicle trajectory.

## 3. Energy source

A classical electromagnetic field has nonnegative local energy density and cannot supply the negative density required by this geometry on its own. A light beam can transfer momentum. An ideal directed 10 kW photon exhaust produces about **33.36 micronewtons**. For a separate mirror illuminated by an external source, the ideal reflection force is twice as large.

The massive spherical shell in section 1 is a different model. Its rest-state energy difference, measured through exterior gravitational mass, is about 3.11 × 10⁴⁷ joules. This cannot be offset against the negative slice energy in section 2. A complete buildable source including storage, control, losses and support structure remains unproven.

## 4. Stability

At compactness 0.75, a linear pressure law with a constant ratio of 0.25 satisfies static equilibrium. However, small radial perturbations grow. Linear radial stability requires a local slope of pressure against surface energy density greater than 0.55. A slope of 0.60 passes this single test. Shape stability and stability during acceleration remain open.

A separate derivation shows that a passive, sufficiently regular pressure law depending only on density cannot start the prescribed contraction from exact equilibrium on its own. The next model must specify how motion starts.

## 5. Replication

The earlier lower bound of 3.27 × 10¹²⁷ seconds for the original contractions holds. A calculation with 4,096 intervals now places their total duration between **8.5273 × 10¹²⁷ and 8.5383 × 10¹²⁷ seconds**. The relative interval width is 0.1273%. A separate method in the same session gave a value inside this interval.

This was internal verification. The [international call](https://github.com/SEVENSA-NL/star-warp-group/issues/7) lists specific challenges. Independent replication requires receipt and verification of separately traceable results.

## 6. Laboratory

We compared published strontium clock data at different heights. Over 1 cm the expected relative frequency shift is −10.907 × 10⁻¹⁹. The measured value is (−11.96 ± 2.93) × 10⁻¹⁹. All ten pairs and ten cross-checks satisfy the preset tolerances. The pairs share clocks and are statistically dependent. A second comparison with ytterbium clocks is consistent with zero.

The [measurement design](SIX_REPLICATION.md), [template](../templates/clock-control.csv) and [verification code](../tools/clock_control.py) support a future experiment with reversed height difference and a null measurement. This round reanalysed existing data. No new physical trial took place.

## Decision

Stop optimising contraction duration alone within this pulse sequence. Prioritise a physically specified drive model that determines pulse amplitude, starting from rest and stability together. Then require an equal-distance comparison using two clocks. None of the six tests demonstrates a working warp engine or faster-than-light transport.
