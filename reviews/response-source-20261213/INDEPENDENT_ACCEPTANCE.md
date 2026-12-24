# Independent acceptance specification — Schwarzschild response and causal sources

Date: 2026-12-13. Reviewer: separate AI agent in the same session, not external scientific certification.

## Scope

Current request follows SWG issue9 / finding0004. Its target is the three actual absorption moments needed for R2 in arXiv:2612.16383v1. W1 Bianchi integration and LOCAL-PUMP are distinct historical workstreams: their holds and counters remain unchanged, but they do not prohibit this separately specified response study. Reproducing a stored scattering grid is a dataset audit, not a fresh independent wave-equation solution. Material response models are reduced benchmarks until a complete physical apparatus and covariant conserved source are supplied.

## Concrete task contract

| ID | Task | Dependency | Acceptance and stop criterion |
|---|---|---|---|
| R01 | Pin paper, archived code/data and original run metadata | None | Exact version/DOI, file hash, unit conventions and finite run budget recorded; unknown archive version remains explicit. No arbitrary latest-branch substitution. |
| R02 | Derive the normalization and independent analytic controls | R01 | Symbolic unit cancellation, homogeneous sphere moments and exact R2=6/7; signed-table error-budget formula verified. This is a control, never a Schwarzschild integral result. |
| R03 | Reconstruct the archived frequency/channel sum | R01–R02 | All three moments computed from the actual stored grid, including printed prefactors; individual core/tail contributions and source hashes retained. State interpolation and cutoffs. No silently omitted channels or overwritten reference results. |
| R04 | Independently solve the scattering boundary-value problem | R01–R02 | Separate derivation/solver or validated ODE method; horizon/outer-boundary truncation, matching, flux/Wronskian conservation, parity agreement and absolute amplitude errors included. Tolerance requests or two matching runs alone are insufficient. |
| R05 | Bound finite-frequency quadrature and both frequency tails | R04 | Outward-rounded integral enclosures plus analytic remainder estimates, including the low-frequency singular-weight cancellation. A fixed finite-channel high-frequency bound is available below. Unbounded missing terms block certification. |
| R06 | Bound the infinite angular-momentum tail | R04–R05 | A uniform barrier/asymptotic bound with proven remainder covers all omitted channels and their frequency ranges; fit agreement is not a bound. Avoid double-counting tails. |
| R07 | Certify or reject R2>1 | R05–R06 | Positive N1,N3 intervals and R2_low=N2_low²/(N1_high*N3_high). Claim robust >1 only if the resulting full lower bound exceeds1. Store all three moment intervals and every error-budget term; disagreement or lower bound≤1 remains inconclusive. |
| M01 | Specify a causal material response with finite source/support | None | Dynamical coordinates/fields, positive energy/storage, physical dimensions and initial/boundary data. Every prescribed parameter's physical controller/source is named. Reduced point-junction scope explicit. |
| M02 | Close energy and momentum including reservoirs | M01 | Exact continuum balance and independently checked discretized budget. Incoming/outgoing radiation, moving supports and pump work included. One-port radiation damping cannot be double-counted as irreversible absorption of that same port. |
| M03 | Test physical response and finite front speed | M01–M02 | Response after an explicit control change, zero pre-front output from retarded dynamics, positive dissipation/passivity, high-frequency behavior, pump-off, delayed control and shutdown. Formal transfer-function controllability is distinct from a realizable actuator. |
| M04 | Couple the material to the gravitational perturbation and full stress | M01–M03 | Derive Tμν from a complete matter action/constitutive model including support/pump/reservoir; establish ∇μTμν=0 and characteristic speeds. Reproduce relevant sphere mode/channel sum under its assumptions. Scalar energy closure alone leaves this task OPEN. |
| X01 | Publish reproducible findings and independent review | All executed tasks | Original code/result hashes, status and limitations, official finding validation, no secrets/third-party full text, normal source-review/CI gate. Branch publication does not mean merge or external replication. |

## Exact controls and proof obligations

### Meaning of a successful response-moment certificate

For x=s^2 and a nonnegative measure dmu, N_j=integral x^j dmu. Cauchy–Schwarz applied to f=x^(1/2) and g=x^(3/2) gives N2^2<=N1*N3. A certified R2>1 therefore excludes such a nonnegative measure for those three effective response moments. It does not show that an actual black hole contains ordinary test material violating ANEC, nor that an imposed absorbing boundary is a realizable material. Conversely R2<=1 alone is not sufficient to construct matter: higher moment inequalities and dynamical source equations remain necessary.

### Uniform unstressed sphere

For density rho, radius R and mass M=4 pi rho R^3/3, integrate s^(2k) over the volume. A direct beta integral gives

    N_k / (M c^2 R^(2k)) = 3*2^k*k! / (2k+3)!!.

Thus (N0,N1,N2,N3), with each normalized by its own power of R, equals (1,2/5,8/35,16/105), and R2=6/7. This checks moment definitions and uniform-density normalization. It does not reproduce finite-element modes, retardation, Table1 or an actual material measurement.

### Error budget needed to establish the sign

Let three positive moment centers be n1,n2,n3 and suppose an ACTUALLY PROVEN relative enclosure of magnitude epsilon covers each. Then

    R2_low = R_center * [(1-epsilon)/(1+epsilon)]^2.

The sign margin remains positive if epsilon < (sqrt(R_center)-1)/(sqrt(R_center)+1). Taking the published table's rounding-only lower ratio as the center safety margin, an additional proven 1% relative error bound on each moment is sufficient. The accompanying script checks that algebra with exact rational arithmetic. It does not establish that the actual numerical integration error is 1% or smaller. A threshold of 1% is a useful proposed sufficient goal, not a measured error bar.

### Frequency-tail bound valid for a finite set of channels

Use x=omega*r_s/c and n_k=N_k/(M*c^2*r_s^(2k)). From dimensional substitution, n_k=(k^2/pi) integral x^(-2k-2) sum_l w_kl Gamma_l(x) dx. Here w_kl=(2l+1) product_{j=2..k}[l(l+1)-j(j+1)]. For Schwarzschild, assuming the scattering flux proof gives 0<=Gamma<=1, the omitted range x>=X for k+1<=l<=L obeys

    0 <= delta n_k <= [k^2/(pi*(2k+1)*X^(2k+1))] * sum_{l=k+1..L} w_kl.

The script uses a rational lower enclosure of pi from Machin's identity and alternating-series remainders. This is an upper bound on a specified finite-channel frequency tail only. The corresponding integral with all l cannot be bounded by summing Gamma<=1 independently: sum w diverges. A relation between frequency and barrier suppression at large l is indispensable. Likewise Gamma<=1 cannot control the low-frequency weighted integral by itself. A fitted tail is not a certified remainder.

The upstream r22 code instead uses y=omega*G*M/c^3=x/2, so its normalized prefactor is k^2/(2^(2k+1)*pi). Both forms are equivalent. Mixing the frequencies with the other prefactor creates a factor 2^(2k+1) error. Upstream channels l>6 omit their low-frequency interval altogether; that omission is part of the unbounded low-frequency remainder even when its numerical contribution is expected to be small.

### Stronger high-frequency remainder from a primary scattering bound

Before execution, a stronger published bound was identified and independently checked against Boonserm and Visser, arXiv:0806.2209v2, equations15 and24. In M=1 units let y=GM*omega/c^3 and Q=l(l+1)/27. The spin2 Regge–Wheeler potential is positive outside r=2, has one peak, and lies below the spin1 peak Q. For y^2>Q the theorem gives

    0 <= 1-Gamma_l(y) <= Q^2/(2*y^2-Q)^2.

For a cutoff b with b^2>Q, 2*y^2-Q >= (2-Q/b^2)*y^2 throughout y>=b. Consequently the error made by substituting Gamma=1 on that tail obeys

    0 <= integral_b^infinity (1-Gamma_l(y))*y^(-p) dy
       <= Q^2*b^(-p-3)/[(2-Q/b^2)^2*(p+3)].

Subtract this nonnegative error upper bound from the exact unity-tail integral b^(1-p)/(p-1) to obtain a rigorous lower bound. Multiply by each channel weight and the correct normalization with outward rounding. This result is independent of the cached transmission values. It relies on the exact passive Schwarzschild scattering problem and must not be extended to rotating/superradiant holes or arbitrary impedance boundaries. It still covers only the specified retained channels; it does not certify the full infinite sum.

### Matter-source completeness counterexample

For a local action with prescribed coupling L_int=-g(x)phi X, the on-shell canonical identity is

    partial_mu T^mu_nu = -(partial L / partial x^nu)_explicit
                        = (partial_nu g) phi X.

A time-independent but spatially varying g can leave the scalar energy balance closed while momentum leaks into an unmodelled support. A time-varying g similarly hides actuator work unless its controller is included. This is a direct analytic warning, not a new experimental finding. An effective dispersive action can require additional terms, so the elementary first-derivative formula must not be copied blindly to a nonlocal constitutive theory.

### Ports and causality

A lossless finite network attached to one propagating incident/outgoing line has unit steady-state reflection magnitude; radiation back into the same line is not a second absorption channel. To model positive stationary absorption, include a physically distinct reservoir port or specified dissipative degrees of freedom, with their energy/momentum in the total. Label finite-pulse energy stored temporarily separately from energy deposited irreversibly. A point-junction model has no internal spatial separation and therefore cannot establish a finite-sized actuator's response time. Retarded line fields can establish their own finite wavefront speed.

## Primary sources and reading scope

- https://arxiv.org/html/2612.16383v1 — Eq15, Eq24, Section3.5 and AppendixB read. The paper's response moment comparison is not a physical FTL result; its numerical convergence cross-checks do not alone supply validated enclosures.
- https://flintlib.org/doc/tutorials/numerics/integrals.html and https://flintlib.org/doc/acb_calc/index.html — official validated-integration interface. The integrand callback must enclose all values and correctly report non-holomorphic cases; valid wide enclosures must not be promoted to accurate ones.
- https://arxiv.org/abs/1008.3336 — Philbin, action-based energy-momentum accounting in a dispersive lossless medium. The source's scope is not a complete lossy moving apparatus; version including the erratum matters.
- https://arxiv.org/pdf/0806.2209 — Boonserm and Visser, Bounding the greybody factors for Schwarzschild black holes, v2; equations15 and24 read and their high-frequency domain independently checked.

## Review status before execution

This specification and independent-control source were written before the root's confirmatory invocation. No scattering, material simulation or confirmatory arithmetic invocation was executed by this reviewer. Scientific result and source review remain pending until the actual frozen inputs, source and raw outputs are supplied.
