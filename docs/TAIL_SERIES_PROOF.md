# VP03 / I05 — exact-rational refinement of the high-frequency tail

## Status and scope

This document defines a new analytic calculation. No research runner was executed while preparing it. The parent campaign must freeze the implementation, protocol and input before its first bounded execution. The previous `response-source-20261213` campaign is closed and is not rerun here.

The new question is whether integrating an already justified pointwise reflection majorant more sharply narrows the retained-channel tail enough to satisfy a fixed design allocation. It does not solve a new Regge–Wheeler scattering equation or reintegrate sampled transmission data. It cannot certify the full response integral, its infinite angular sum, a material source or a propulsion effect.

The input is the byte-pinned prior `results/response-source-20261213/response_audit.json`, SHA256 `a30a9a481f46b9f7bd8d860c9aab8854c2d9b221a68d7d13e0160f4895630746`. Only its cutoff metadata, previous bounds, constant enclosure, diagnostic reference moments and unresolved error register are read. The new implementation contains no scattering solver and reads no sampled Gamma grid.

## 1. Physical theorem and its domain

Primary source: P. Boonserm and M. Visser, *Bounding the greybody factors for Schwarzschild black holes*, arXiv:0806.2209v2, 23 June 2008, [PDF](https://arxiv.org/pdf/0806.2209). Equation (15) gives the above-barrier transmission bound; equations (23) and (24) specialize a peak bound for higher-spin Schwarzschild modes. This source concerns passive one-dimensional scattering by a real Schwarzschild potential. It does not establish a Kerr/superradiant bound or a warp mechanism.

In units G=c=M=1, use the spin-two Regge–Wheeler potential

\[
V_\ell(r)=\left(1-\frac2r\right)
\left[\frac{L}{r^2}-\frac6{r^3}\right],
\qquad L=\ell(\ell+1),\quad \ell\ge2,\quad r>2.
\]

It is real, positive outside the horizon, and tends to zero at both scattering ends. Its derivative has the sign of

\[
r^5V'_\ell(r)=-2Lr^2+(6L+18)r-48.
\]

This concave quadratic is positive at r=2, with value 4L−12, and negative at sufficiently large r. Consequently exactly one of its roots lies outside r=2: the potential has one exterior maximum. Subtracting the positive spin-two term from the spin-one barrier gives

\[
V_\mathrm{peak}<\max_{r>2}\frac{L(r-2)}{r^3}
=\frac{L}{27}=:q.
\]

For x²>q the primary-source transmission bound therefore implies

\[
\Gamma_\ell(x)\ge
1-\frac{V_\mathrm{peak}^2}{(2x^2-V_\mathrm{peak})^2}
\ge1-\frac{q^2}{(2x^2-q)^2}.
\]

The second inequality follows because v/(2x²−v) is increasing in v on this domain. Flux conservation for this real passive scattering problem gives 0≤Gamma≤1. For a cutoff b satisfying **b²>q**, and p>1, the actual reflected tail E obeys

\[
0\le E_{\ell,p}(b):=
\int_b^\infty [1-\Gamma_\ell(x)]x^{-p}\,dx
\le J(q,b,p):=
\int_b^\infty\frac{q^2x^{-p}}{(2x^2-q)^2}\,dx.
\]

The code rejects equality b²=q as well as a below-barrier cutoff. The old result supplies exact rational representations of its stored cutoffs; the code verifies q=L/27 and the entire retained-channel list afresh.

## 2. Integrating the mathematical majorant

Define the exact rational quantities

\[
z=\frac{q}{2b^2}<\frac12,\qquad
A=\frac{q^2}{4}b^{-p-3},\qquad d=p+3.
\]

For every x≥b, 0≤q/(2x²)≤z<1/2. Expanding (1−u)⁻² into its positive power series and integrating term by term gives

\[
J=A\sum_{n=0}^\infty\frac{(n+1)z^n}{d+2n}.
\]

Termwise integration is justified by monotone convergence because all terms are nonnegative. Finiteness also follows directly by bounding the denominator d+2n below by d and summing the resulting geometric derivative series.

For K terms, with indices 0 through K−1, set

\[
S_K=A\sum_{n=0}^{K-1}\frac{(n+1)z^n}{d+2n}.
\]

### Remainder A: summed geometric weights

For n≥K, d+2n≥d+2K. The elementary identity

\[
\sum_{n=K}^\infty(n+1)z^n
=\frac{z^K[(K+1)-Kz]}{(1-z)^2}
\]

therefore yields

\[
J-S_K\le R_K^{(g)}
:=\frac{A z^K[(K+1)-Kz]}{(d+2K)(1-z)^2}.
\]

### Remainder B: decreasing consecutive-term ratio

Let c_n=A(n+1)z^n/(d+2n). Its consecutive ratio is

\[
r_n=z\frac{n+2}{n+1}\frac{d+2n}{d+2n+2}
=z\left[1+\frac{p+1}{(n+1)(p+5+2n)}\right].
\]

For p>1 this decreases with n. Moreover r_n<2z<1. Hence all terms from c_K onwards are bounded by a geometric series with ratio r_K:

\[
J-S_K\le R_K^{(r)}:=\frac{c_K}{1-r_K}.
\]

Both remainders are valid independently, so their smaller value is also a valid upper bound. Define

\[
\boxed{S_K\le J\le U_K:=S_K+
\min\{R_K^{(g)},R_K^{(r)}\}.}
\]

Every quantity on the right is rational for rational q and b and integer p and K. The implementation uses Python `Fraction` with exact integer arithmetic throughout these formulas.

**Interpretation constraint:** S_K is a lower bound on the integral J of a mathematical majorant. It is not a lower bound on the actual reflected tail E. The physical result remains 0≤E≤U_K.

## 3. Comparison with the previous bound and fixed controls

The previous calculation pulled a denominator factor out at b and obtained

\[
J\le J_\mathrm{old}:=\frac{A}{d(1-z)^2}.
\]

The geometric remainder construction replaces the denominators of omitted terms by d+2K, while retaining the correct larger-than-d denominator of every included term. Thus

\[
U_K\le S_K+R_K^{(g)}\le J_\mathrm{old}.
\]

Both upper constructions are nonincreasing with K. For the geometric construction, increasing K retains one more exact denominator and increases the common omitted-term denominator. For the ratio construction, r_(K+1)≤r_K ensures

\[
c_K+\frac{c_{K+1}}{1-r_{K+1}}
\le \frac{c_K}{1-r_K}.
\]

Consequently the 32-term enclosure must nest within the independently evaluated 16-term enclosure. The fixed primary K=32 and control K=16 are declared before any outcome is calculated. No outcome-dependent term count, cutoff or budget adjustment is permitted.

The implementation evaluates each coefficient directly and again by recurrence and requires exact equality. Its independent integration fixture uses q=2, b=2, p=4 and the transformation t=1/x:

\[
J=q^2\int_0^{1/b}\frac{t^{p+2}}{(2-qt^2)^2}\,dt.
\]

This integrand is nonnegative and increasing on the fixture domain. Eight exact left and right rectangles bracket the integral. The fixture requires the narrower series enclosure to lie inside that independent coarse enclosure. Zero potential, a finite geometric identity and rejection of the boundary b²=q are separate controls.

These are mathematical and implementation checks by this project, not external third-party certification or a formally machine-checked proof.

## 4. Conversion to the physical retained-channel tail

Because the integral of x⁻ᵖ is known exactly,

\[
\max\left(0,\frac{b^{1-p}}{p-1}-U_K\right)
\le\int_b^\infty\Gamma_\ell(x)x^{-p}\,dx
\le\frac{b^{1-p}}{p-1}.
\]

For the existing dimensionless response moments,

\[
M_k:=\frac{N_k}{Mc^2r_s^{2k}},\quad
C_k=\frac{k^2}{2\pi4^k},\quad p=2k+2,
\]

\[
w_{k\ell}=(2\ell+1)
\prod_{j=2}^{k}[\ell(\ell+1)-j(j+1)].
\]

The empty product for k=1 is one. All retained weights are positive: k=1 uses ell=2…50, k=2 uses ell=3…50 and k=3 uses ell=4…50. There are 144 moment-channel pairs. Multiplying channel enclosures by w, summing them and multiplying by an enclosure of C_k preserves the order.

The code constructs an independent pi enclosure from Machin's identity

\[
\pi=16\arctan(1/5)-4\arctan(1/239).
\]

Forty alternating terms for each arctangent provide a lower sum, and adding the next positive term provides an upper sum. Directed rounding to denominator 2¹⁶⁰ is outward. The resulting pi interval must contain the narrower exact pi enclosure recorded by the previous campaign. Reciprocation reverses the endpoints when forming C_k.

Channel sums are rounded outward to dyadic160 before accumulation to avoid unnecessarily large rational denominators. The physical interval, the mathematical majorant interval and the truncation enclosure are kept as distinct JSON fields. Approximate floating values are display fields only; all decisions use exact rational endpoints.

## 5. Cutoff forecasts and allocation

The only cutoff multipliers are the fixed list **[1,2,4]**. At multiplier one, the result sharpens the actual previously retained-channel high-frequency tail enclosure. At multipliers two and four, the formulas rigorously bound the respective later tails, but the intervening bands [b,2b] or [b,4b] have not been integrated. They therefore provide design forecasts only and cannot replace the original-cutoff tail in the current complete moment.

At b→2b, A scales by 2⁻⁽ᵖ⁺³⁾ and z by 1/4. The positive series and both remainder constructions increase with z. Thus the exact U_K before directed rounding decreases by at least 2⁻⁽ᵖ⁺³⁾. The code checks this channel by channel before rounding, avoiding a rounding-dependent equality test.

The fixed design allocation is one thousandth of the previous Simpson diagnostic estimate for each moment. Those reference values are estimates, not certified full moments. Passing this allocation therefore does not certify a 0.1% relative error with respect to the unknown true full moment.

The field `majorant_lower_exceeds_reference_budget` addresses a different question: if even the certified lower endpoint for J exceeds the allocation, additional series terms alone cannot make this particular pointwise-majorant method prove that allocation. That does not prove that the actual physical tail error is that large. A tighter pointwise theorem, a justified larger cutoff with newly certified intermediate bands, or some other new physical information would be required.

## 6. Frozen execution contract

After the parent publishes the frozen protocol and includes the pinned prior JSON in its input snapshot, run from the project root:

```bash
python3 experiments/vehicle_v2/run_tail_refinement.py --output results/vehicle-v2-execution-20261213/tail_refinement.json
```

The parent campaign imposes a 120-second cap and its fixed one-attempt ledger. The calculation itself checks `SWG_STOP=1` and the stop files `STOP`, `STOP_RESEARCH` and `STOP_SWG`, rejects an existing output, pins the input hash, verifies the fixed protocol constants and makes no network requests. The output must lie inside the working project root.

Expected successful output structure:

- 3 moment entries, each with 3 fixed cutoff cases.
- 432 complete channel/cutoff witnesses.
- 12 top-level exact control records, plus domain and coefficient assertions inside each witness construction.
- Source, protocol and implementation SHA256 values.
- Exact and display endpoints for physical retained-channel tails and the mathematical reflection-majorant integrals.
- An exact truncation-width bound separate from physical uncertainty.
- `old_campaign_replayed=false`, `scattering_runs=0`, `cached_gamma_reintegrations=0`.
- `complete_integral_certificate=false` and `physical_ftl_demonstrated=false`.

"Done" for this workpackage means the frozen calculation has completed once within the parent cap, every declared control passed, the actual outcome is retained, and the remaining uncertainties are reported. Meeting the diagnostic allocation is a numerical outcome of that fixed calculation, not a condition for suppressing a negative result.

## 7. What remains open

The full response-moment and R2 certificate still needs rigorous treatment of the Regge–Wheeler ODE error, horizon and far-boundary remainders, the true transmission response versus its interpolant, low-frequency asymptotic remainder, and the infinite partial-wave remainder. An analytic improvement to one retained-channel tail term does not settle those obligations.

This workpackage establishes no new material stress-energy tensor, no causal source/controller, no vehicle transport mechanism and no faster-than-light capability. Its useful result is a narrower auditable component bound and a quantitative way to decide whether this particular error-budget route deserves further work.
