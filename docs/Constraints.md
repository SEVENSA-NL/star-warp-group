# Constrained evolution of the massive first-order equation

28 December 2026 · [P0-B3](https://github.com/SEVENSA-NL/star-warp-group/issues/43) · [Lean](../formal/Constraints.lean) · [Principal blocks](Blades.md) · [Metric test](Metric.md)

**Both bracket rules admit exact solutions with arbitrarily fast exponential growth along one negative axis when dependence on a second negative axis is allowed.** In this flat model a nonzero mass removes the null plane waves and fixes all algebraic components at each fixed spatial frequency. It leaves the growing solutions intact. One family uses only internal grades seven and eight and also passes the linearized metric test described below.

## Equation and assumptions

Take [Weinstein, working draft v1.0, pp. 43–45, (9.2–15)](https://geometricunity.nyc3.digitaloceanspaces.com/Geometric_Unity-Draft-April-1st-2021.pdf#page=43) with the [degree-consistent kinetic reading](Grade.md), [relative dressing and quadratic term](Dressing.md) and [full signed Clifford space](Blades.md). Use one real copy of all blades in signature (7,7), independent connection tests and a nondegenerate cyclic trace pairing. Linearize at zero shifted torsion, flat reference connection in a constant frame and zero curvature. Hold the metric perturbation at zero. The connection equation for the shifted perturbation W is

    κW + D(∂)W = 0,       D(K) = H(K)/4.

Here H is the two-insertion numerator from the kinetic note, with the output identified via the one-form pairing. Choose its common sign as there. Take the algebraic density κ⟨W,W⟩/2, with a real nonzero constant κ in the same units as a derivative. The cubic term gives no linear response at zero. Dressing adds no independent equation under the simultaneous covariance and test assumptions of the dressing note. A zero or non-scalar mass, varying coefficients, a nonzero background, a restricted gauge algebra or the second-order action would each require a new analysis. A flat tangent model need not realize the geometry on the actual bundle of metrics.

## Pairing the blades

For real non-null Fourier momentum use a signed orthonormal frame in which the momentum is wK with K² = s = ±1. For each blade T pair it with T′ = KT, so KT′ = sT. Pick one representative per pair. On form axis U use the internal input sᵤ yᵤ UT of the principal calculation, with sᵤ = U². Testing the mass at V contributes κ yᵥ VT since the two metric signs cancel. The derivative was expressed in KVT. To read its output in the partner coordinates VKT multiply the axial row by +1 and each transverse row by −1.

Let B be the resulting 14 by 14 block from T to T′. The sign a in TK = aKT stays fixed, while each of the 13 transverse commutation signs flips. In the table of [principal entries](Blades.md), switching signs and interchanging row and column leaves the transformed entries unchanged. The theorem `partner` checks the off-diagonal and axial entries. The transverse diagonal correction is −(1+a) in either block. Consequently

    D(K) (X,Y) = (s BᵀY, BX).

For X sin θ in T and Y cos θ in T′, with phase gradient wK, the two real equations are

    κX = s w BᵀY,         κY = −w BX.

A phase shift supplies the other pair of quadratures. The second equation fixes Y. Substitution gives (κ²I + s w² BᵀB)X = 0. A nonzero amplitude requires X ≠ 0 and s = −1 since κ²‖X‖² + s w²‖BX‖² = 0. These Euclidean coefficient norms make no assumption about physical energy. Every eigenvector of BᵀB with positive eigenvalue μ gives solutions exactly on

    g(momentum, momentum) = −κ²/μ.

Theorems `eliminate`, `adjoint`, `quadratic`, `timelike` and `shell` check these relations for arbitrary real blocks. A pure internal vector cannot solve the massive equation by itself since D changes parity. A vector paired with a bivector can.

At zero momentum κI is invertible. For a nonzero null covector, a boost rescales it by any positive factor t, using opposite scalings on a null pair. The simultaneous change of form and Clifford frame conjugates the operator because its contractions use the metric and Clifford products throughout. The real sine-cosine determinant d(t) is thus constant on t > 0. It is polynomial in t and d(0) = κ^(2N) for N = 229,376. The continuity step `nullRay` rules out a zero determinant at t = 1. This explains why the excess null kernel of the principal symbol alone gives no massless plane wave here.

## Spectrum including axial slots

Write p,q for the sizes of the positive and negative commutation classes with p+q = 13, P,Q for their sums, and z for the axial amplitude. The class signs refer to commutation with T, independently of the metric signs. For a = +1 each zero-sum contrast within one class has μ = 4, with combined multiplicity max(p−1,0) + max(q−1,0). For a = −1 these contrasts are in the kernel. The remaining positive eigenvalues, counted with repetitions, are as follows.

| Rule and a | Positive μ in the class-constant and axial subspace |
| --- | --- |
| CCC + | (j+2)² + j for each nonempty class of size j |
| CAA + | (j−2)² for each nonempty class of size j other than 2 |
| CCC − | Both roots of μ² − 4(p+q+pq)μ + 16pq when pq > 0, otherwise 52 |
| CAA − | Positive entries of the list p, q, 4pq |

To reproduce the table, `gram` applies B, swaps classes and applies the partner. Sum the individual coordinate identities `cccPlus`, `cccMinus`, `caaPlus`, `caaMinus` over the appropriate classes. For CCC +, (z,P) maps to (1,p+2) times pz+(p+2)P, a rank-one map for p > 0. For p = 0 this part vanishes. Q maps to (4+q(q+5))Q. For CAA + the axial row vanishes and each sum scales by (j−2)². For CCC − the positive-class rows vanish and the matrix on (z,Q) has rows (4p,4p) and (4pq,4q(p+1)). Theorems `twoRoots` and `splitRoots` check its polynomial and strict discriminant for pq > 0. Sum and product then give two positive roots. With an empty class retain only the available coordinates. For CAA −, z,P,Q scale by p,4pq,q respectively.

## Time constraints at any fixed spatial frequency

Choose a negative unit time axis. At zero spatial frequency the equations are κX − BᵀY′ = 0 and κY + BX′ = 0. They kill the components in ker B and ker Bᵀ. Each positive μ gives one oscillator with X″ = −κ²X/μ on its eigendirection. Each pair contributes twice the rank of B to the time derivative rank R. The [previous kernel count](Blades.md) and `frequencies` give R/2 = 61,439 for CCC and 65,456 for CAA. These are oscillator multiplicities before physical restrictions.

Now Fourier transform the other coordinates, with signed quadratic form σ = |k|² − |η|² for seven positive axes and six remaining negative axes. Write D₀ for the time coefficient, M = κI + iD(k,η) for the other terms. For large real |ω| the total momentum is timelike. Passing to the adapted frame above and taking the block determinant gives

    det(M + iωD₀) = κ^(N−R) ∏_{μ>0} [κ² + (σ−ω²)μ].

The product counts multiplicities across blade pairs. Both sides are polynomials in ω, so the identity extends to all complex ω. The timelike frame change is used only on the real open range. Frequencies satisfy ω² = σ + κ²/μ. The determinant alone gives no diagonalizability claim at a threshold.

In time-adapted coordinates D₀ is skew-symmetric, hence splits into zero on its kernel and an invertible block E on its range. In this order write M in rows (A,B₁) and (C,D₁). The coefficient of ω^R in the determinant is det A times det(iE). The product formula makes it independent of the spatial frequency. At zero spatial frequency A = κI, so det A = κ^(N−R) everywhere. Thus for kernel component x and range component y the exact evolution is

    x = −A⁻¹ B₁ y,        y′ = −E⁻¹(Cx + D₁y).

The theorem `constrainedFlow` proves the substitution assuming invertibility. The constant-coefficient ordinary differential equation allows arbitrary initial y at each fixed frequency. Differentiating the first equation determines x′ and adds no constraint on y. The determinant argument and passage to this decomposition are hand derivations. This frequency-by-frequency result gives no uniform bound as |η| grows.

## A growing solution for either rule

Take two orthogonal negative generators K,L and two orthogonal positive spectator axes U,V, all distinct. Use signed coordinates t,u with derivative coefficients D(K),D(L). For a blade T commuting with all four, let X(T) have amplitudes +1 at U, −1 at V and zero elsewhere in the signed slot convention. Both class sums vanish. By `contrast` and K² = −1,

    D(K) X(T)  = −2 X(KT)
    D(K) X(KT) =  2 X(T)
    D(K) X(LT) =  0.

The last line uses a = −1. Exchange K,L for the other derivative. All rows, including both axial rows, are accounted for. The field f X(T) + g X(KT) + h X(LT) therefore satisfies precisely

    κf + 2∂ₜg + 2∂ᵤh = 0,       κg = 2∂ₜf,       κh = 2∂ᵤf.

Elimination gives κ²f + 4(∂ₜ²f + ∂ᵤ²f) = 0. For any growth rate r > 0 set n² = r² + κ²/4 and use

    f = exp(rt) cos(nu),    g = 2rf/κ,    h = −(2n/κ) exp(rt) sin(nu).

Theorems `exactWave`, `arbitraryGrowth` and `threshold` check the derivatives in all three first-order equations, the value exp(rt) at u = 0 and the threshold 4n² > κ² for nonzero real r. This uses complex time frequency, consistent with the real-frequency result above.

For T = 1 the field has vector and bivector parts. To also pass the [linearized metric test](Metric.md), take T to be the product of six distinct generators outside K,L,U,V. The field then has internal grades seven and eight. At zero background and with the metric perturbation zero the only mixed response at fixed shifted field is R(W,dβ), where β is the spin connection variation of grade two. The direct contraction produces words of length at most three, the nested contraction at most five. In a trace against W some axis of the long blade survives and some axis is absent from both factors (`unusedAxis`). After cancelling repeated generators, a blade of even length anticommutes with a surviving generator and one of odd length with an absent generator. Conjugation by this invertible generator changes the sign, forcing zero cyclic trace (`traceZero`). Thus the response vanishes pointwise under these spin and trace assumptions. At fixed total connection the extra connection test vanishes on the equation when admissible.

The frame reductions, spectrum counting, Clifford word arguments and identification of the action remain explicit hand steps. Lean checks the stated reduced identities. The growing fields are local smooth solutions with unrestricted second negative coordinate. No global finite-energy condition, physical choice of time, spectral restriction, nonlinear excitation mechanism or instability of the physical theory follows. A next test is whether the allowed fields and boundary data on the actual bundle contain this family or exclude it by a derived constraint.

Chris Klokkers / Sevensa with OpenAI Codex assistance. Internal analysis. External replication remains open.
