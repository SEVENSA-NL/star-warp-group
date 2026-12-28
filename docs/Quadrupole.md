# A quadratic radiation target and a non-round exterior

28 December 2026 · [P0-D](https://github.com/SEVENSA-NL/star-warp-group/issues/4) · [Lean](../formal/Quadrupole.lean) · [Previous bound](Flux.md)

**Result.** A round angular metric can give the quadratic target at one instant if its time derivative is allowed to change. A second construction yields nonnegative radiation over an interval with positive mass. Its normalized angular profile approaches the quadratic target as its power approaches zero. The first coordinate moment is not yet a physical recoil efficiency.

## Metric and field equation

Use [Podolský, Photon rockets in (anti-)de Sitter universe, arXiv:0806.2966v1, equations (6), (7), (18), (20) and (21)](https://arxiv.org/pdf/0806.2966v1#page=3), with zero cosmological term. The Bonnor generalization and the reduced field equation are known results. Here we choose explicit functions and test the resulting profiles.

Take geometrized units, exterior retarded time u, r > 0, q = x in [−1,1] and azimuth φ with period 2π. Write W = 1−q², G = W(1+Wh), and let a subscript denote differentiation. The metric has independent nonzero components

    g_uu = G_qq/2 + 2m/r + r(bG)_q + b²Gr²
    g_ur = −1          g_uq = b r²
    g_qq = r²/G        g_φφ = r²G.

The compatibility condition is b_q = −h_u/(1+Wh)². The integration constant in b is −α in the paper. At h = h_u = 0, b matches the sign of a in [the earlier calculation](Flux.md). The outgoing null density is n²/r². Define J = 4πn². The reduced equation reads

    J = −(G G_qqq)_q/8 + 3m(bG)_q/2 − m_u.

Lean differentiates G in q for angularly constant h = c. In particular G_qqq = 24cq. For b = B−Dq the theorem `evaluate` gives the resulting J. Here c is a shape parameter, with the speed of light already set to one.

## Exact match on one time slice

With m > 0 and amplitude S > 0 we seek J = S(1+q)². Retaining h = h_u = 0 would leave only a constant and a linear term. The `rigidFails` test uses three directions to show that equality would force S = 0.

Instead choose h = 0 and h_u = D at the instant in question. Then b_q = −D. Take

    m_u = −4S/3,     B = −2S/(3m),     D = 2S/(9m).

The time derivative changes the source by 3mD(3q²−1)/2. Substitution gives the target exactly in `roundSlice`. This construction specifies instantaneous data. The [time-dependent continuation](Bonnor.md) solves compatibility and controls the sign even near q = −1 for m(0) = 1 and S = 3. It maintains positivity at later times while the profile changes. The family below explores a separate limit.

## A finite interval with a deformed metric

Set h = c constant with 0 < c < 1/4. The following choice uses m(u) > 0 on 0 ≤ u < M/L for M > 0.

    L = 12c/(1−4c),     T = 2c(3−4c)/(1−4c)
    m(u) = M−Lu,        b(u) = −T/m(u).

There is no angular derivative of b, in agreement with h_u = 0. The conditions G > 0 for |q| < 1, G(±1) = 0 and G_q(±1) = ∓2 give the standard pole slopes. The parameters enforce a double zero of J at q = −1. The source factorizes as

    J = L F_c(q)
    F_c(q) = (1+q)² [3+3c+4c²−(2c+24c²)q−5c(1−4c)q²]/4.

The bracket equals 3−4c plus the nonnegative terms (2c+24c²)(1−q) and 5c(1−4c)(1−q²). Thus J ≥ 0 throughout. The statements `massLaw`, `regular`, `finiteSource` and `positiveLaw` check these ingredients. Because G is deformed, finite c gives a quartic angular law. The normalized shape approaches 3(1+q)²/4 pointwise as c approaches zero, while L approaches zero (`shapeLimit`). The zero-flux endpoint itself has no defined normalized emission.

## A diagnostic with limits

The determinant of the angular metric is r⁴. Its area element weights q uniformly. Direct interval integration in `polynomial` and `moments` gives

    ∫ F_c dq = 2
    ∫ q F_c dq / 2 = (3−4c)(5+4c)/30.

Both integrals run from −1 to 1. The second quantity lies strictly between 2/5 and 1/2 by `window`. In a non-round section a uniform area element alone does not identify q with the cosine of an inertial direction at infinity. A recoil claim requires the physical momentum map and the complete radiative balance, including any gravitational contribution. No revision to the earlier mass bound follows from this coordinate moment.

The Lean module takes the reduced equation and coordinate conventions as inputs. Its direct checks do not prove the full Einstein reduction, regularity of an interior, shell matching, a stable launch or shutdown, or a mass limit as b diverges. A decisive next test is to transform the solution to an inertial asymptotic frame, compare the momentum flux with the Bondi mass loss and test a junction before assigning a performance gain.

Original application and calculations by Star Warp Group with OpenAI Codex assistance. No empirical measurement or external replication.
