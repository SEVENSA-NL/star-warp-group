# Schwarzschild response: what is being certified

Status before the registered run: source recovered; independent integration
code and protocol prepared; the complete Schwarzschild moment certificate is
not established. This note distinguishes the mathematical objects so that a
successful calculation cannot silently become a stronger physical claim.

## Source identity and scope

The requested continuation concerns the response moments in
[arXiv:2612.16383v1](https://arxiv.org/html/2612.16383v1), Eq.24 and Table2.
The [source archive](https://doi.org/10.5281/zenodo.24733200) contains the
frequency grids and the generating programs. Its pinned source commit is
`93d4ad9a071281025037f6645ed99f527086312b`. The relevant grid and r21/r22 programs
also match the later live commit `c89bcaec5df147a4a7a7d8a6098509847743295c`.
This is the input lineage, not scientific endorsement of the paper.

The raw NPZ is 184290bytes and has SHA256
`cbe9e298e95742d0b2f847a6295c42c726cfe705c7896f5a070980bd87d94af8`.
The archive's numerical approach uses frequency quadrature, asymptotic boundary
series and a fitted remainder in angular degree. Reported agreement of
refinements is useful diagnostic evidence. It does not supply a bound on every
omitted contribution. Those facts come from the inspected source programs and
the paper's AppendixB.

The historical W1 Bianchi problem and LOCAL-PUMP runs are separate experiments.
This audit neither reruns them nor releases their dependent gates.

## The exact target and the normalization

Let `x=GM omega/c^3`, `r_s=2GM/c^2`, and
`M_k=N_k/(M c^2 r_s^(2k))`. Direct substitution into the response integral gives

\[
 M_k=C_k\sum_{\ell=k+1}^{\infty}w_{k\ell}
       \int_0^\infty \Gamma_\ell(x)x^{-p_k}\,dx,
\quad C_k={k^2\over 2\pi 4^k},\quad p_k=2k+2,
\]

\[
 w_{k\ell}=(2\ell+1)\prod_{j=2}^{k}[\ell(\ell+1)-j(j+1)].
\]

All weights in this domain are positive. The ratio of interest is
`R2=M_2^2/(M_1 M_3)`. Using `omega*r_s/c` as frequency instead changes the
coefficient to `k^2/pi`; the integrands and limits must change with it. Mixing
the two conventions produces a normalization error.

For three positive certified intervals `M_k in [L_k,U_k]`, interval monotonicity
alone proves

\[
 {L_2^2\over U_1U_3}\leq R_2\leq {U_2^2\over L_1L_3}.
\]

There is no need to certify ten significant figures to answer the sign
question. A sufficient design target is a one-percent total relative enclosure
for each moment, followed by this ratio test. This target is a requirement;
the present code does not assert that it has been met.

## Two limited certificates that can be obtained now

### A. Integral of the specified finite-grid surrogate

Each stored binary64 number is treated as its exact rational value. Between
adjacent nodes `a,b`, the surrogate for the stored response is the straight line
`g(x)=m*x+d`. Its weighted integral is exactly

\[
 \int_a^b (mx+d)x^{-p}\,dx=
 {m\over 2-p}(b^{2-p}-a^{2-p})+
 {d\over 1-p}(b^{1-p}-a^{1-p}),\qquad p=4,6,8.
\]

The implementation evaluates this expression with integer fractions. It rounds
each result outward to a dyadic interval of resolution `2^-128` before adding
segments. Thus the rational denominators stay bounded without losing enclosure.
It computes a rational enclosure of pi from Machin's identity and alternating
arctangent-series remainders. Multiplication by the positive weight and `C_k`
preserves the enclosure.

This certifies the integral of the stated piecewise-linear surrogate on each
stored frequency range, summed over retained angular channels. It does not
bound the difference between the true scattering function and this surrogate.
The choice of straight lines is part of the mathematical object being
integrated, not an assumption that the actual wave equation has straight-line
solutions between sample frequencies.

### B. Upper bound on retained-channel high-frequency tails

For the exact passive, nonrotating Schwarzschild scattering problem the real
Regge-Wheeler potential conserves flux. With unit ingoing horizon amplitude,
the Wronskian identity is `|A_in|^2-|A_out|^2=1`, hence
`Gamma=1/|A_in|^2` lies between zero and one. For `p>1` and a positive cutoff `b`,

\[
 0\leq\int_b^\infty\Gamma_\ell(x)x^{-p}\,dx
 \leq {b^{1-p}\over p-1}.
\]

The upper bound is evaluated using the exact rational cutoff and the same
outward arithmetic. It is valid without trusting sampled transmission values.
It concerns only the retained channels, not the omitted infinite sum. It also
does not say that the unity-tail approximation has zero error. The registered v2 protocol also implements a narrower two-sided bound on
the reflected fraction from Boonserm-Visser Eq15/24. Its complete derivation,
unique-peak condition and exact formula are in `ANALYTIC_TAIL_REFINEMENT.md`.

This Schwarzschild argument cannot be transplanted unchanged into a Kerr
superradiant frequency band. The protocol is restricted to the nonrotating
case.

## Diagnostics that are deliberately not certificates

Three independently assembled numerical estimators operate on the same cached
response samples: Simpson integration, piecewise-cubic interpolation of the
weighted integrand, and half-density Simpson sensitivity. Their agreement
checks the processing of those data; it is not an independent solution of the
scattering equation.

For the omitted angular channels, the diagnostic fits a polynomial in
`(ell+1/2)^-2` after removing the leading power. The independent reassembly sums
that fitted expression to infinity using Hurwitz zeta values. This removes an
arbitrary numerical tail cutoff from the fitted expression. It leaves the
physical asymptotic-fit remainder unbounded.

Small cached values above one are reported without clipping. A sampled flux
residual or the final term of an asymptotic series is not used as a certified
error. The passive high-tail theorem concerns the exact mathematical
scattering solution, whereas those excesses concern its numerical samples.

## Concrete work packages and acceptance

| Work | Required output | Acceptance |
|---|---|---|
| C1 Source pin | DOI archive, exact commit and hashes of grids/programs | Archive and live-grid identity verified; no unpinned cache substitution |
| C2 Unit audit | Independent change of variables and channel weights | Both frequency conventions give the same physical moment |
| C3 Surrogate integration | Rational finite-frequency intervals for k1,2,3 | Every retained segment integrated, outward arithmetic checked; scope explicitly surrogate |
| C4 High-frequency bound | Per-channel witnesses and summed upper bounds | Flux assumptions stated; exact cutoffs; no missing-channel inference |
| C5 Validated scattering | Interval solutions of Regge-Wheeler ODE at intervals of frequency | Horizon and infinity series, numerical propagation, conditioning and roundoff all enclosed |
| C6 Low-frequency region | Uniform remainder below each channel's first node | Includes channels above ell6 whose low-frequency parts are omitted in the diagnostic formula |
| C7 Infinite angular sum | Proved uniform large-ell bound with computable tail | Fitting-window agreement alone is rejected |
| C8 Actual frequency integral | Interval quadrature using validated scattering or a proved interpolation remainder | Quadrature enclosure covers the true function, including near-barrier structure |
| C9 Independent route | Zerilli or a separately derived scattering method with its own valid error bounds | No shared uncontrolled boundary or truncation approximation |
| C10 Combine | Three complete positive moment intervals and ratio interval | Every error contribution covered; robust-above-one only if ratio lower bound exceeds1 |

The proposed per-moment relative budget totals0.01: ODE propagation0.002,
boundary series0.001, frequency integration plus roundoff0.002, low-frequency
tail0.001, high-frequency error0.001, and angular-sum remainder0.003. These are
allocations to be demonstrated, not error measurements. If any allocation is
not met, retain the result and change the mathematical method or precision
under a new reviewed protocol; do not silently widen the success threshold.

For C5 a validated ODE solver needs interval initial data from a proved
convergent horizon expansion and a controlled infinity matching construction.
A standard DOP853 tolerance, series-last-term heuristic or tiny Wronskian
residual does not meet that requirement. The regime of very small transmission
also needs conditioning analysis because subtracting large incoming and
outgoing fluxes can conceal error.

For C7 the key missing mathematical object is a *uniform inequality*, valid
for every omitted ell, rather than a fitted power series whose first terms
agree. Large-ell asymptotics may guide such a proof but do not replace it.

## Decision and physical meaning

The response program is useful as a test of whether a proposed exterior
response can be produced by a specified class of localized test matter. An
above-one response ratio for a black hole does not manufacture ordinary matter
with the same response, establish a realizable negative-energy apparatus, or
show controllable transport outside spacetime. The separate material model
must supply its full stress tensor, conservation, causal initial-value problem
and actual control inputs. No result here releases a warp vehicle for design.

Publication should include negative and incomplete outcomes. For this registered
audit the expected complete-certificate status is `INCOMPLETE`; the useful
completed outputs are exactly the limited certificates and data diagnostics
identified above.
