# Formal research notes · thirty-six proof topics

**Rule since 25 December 2026:** [a result is successful only when its claim is proved in Lean and compiles](../AGENTS.md#lean-validation-is-required-for-a-successful-result). The [register](validation.json) lists the status of every finding. Recent checks cover the [central clock](#central-clock--27-december-2026), [Geometric Unity](../docs/GEOMETRIC_UNITY.md) and the [Einstein coefficient](../docs/EINSTEIN_COEFFICIENT.md).

[Finding SWG-F-0013](https://github.com/SEVENSA-NL/star-warp-group/blob/5d7cc309f6b33ed9738aeac83ce49aba594d25b8/findings/SWG-F-0013.json) · [Protocol](https://github.com/SEVENSA-NL/star-warp-group/blob/5d7cc309f6b33ed9738aeac83ce49aba594d25b8/experiments/shell_slice/protocol.json) · [Exact output](https://github.com/SEVENSA-NL/star-warp-group/blob/5d7cc309f6b33ed9738aeac83ce49aba594d25b8/results/shell-slice-20261222/cavity.json) · [Owner #6](https://github.com/SEVENSA-NL/star-warp-group/issues/6)

## 2 January 2027 · Two moving surfaces and two curvature tests

[Fourteen reconstructed obligations and trace tests](../docs/Boundary.md) · [Both wall interfaces](../docs/Polar.md) · [Which coefficients are identifiable?](../docs/Dual.md)

Both archived walls require pressure corrections at both faces. The two curvature responses constrain the ordinary bivector weight. A separate pairing is needed to constrain the dual weight. These are conditional model results. The coupled polar spectrum and the source-specific normalization remain open.

## Emergent gravity · 31 December 2026

[Physics.lean](Physics.lean) contains the `StarWarp.Verlinde` namespace for [SWG-F-0053](../docs/Verlinde.md). It checks the screen normalization, a counterexample to slope ordering, the conditional local estimator, a finite-wall obstruction and the signs of two inverse density tests. The analysis assumes the physical mapping and leaves the integral identification and dynamics open. See [validation.json](validation.json) for the exact statements and limits.

## Model boundary

Assume the specified rest-to-rest endpoint law R_final = R ((1−β)/(1+β))³ with 0 ≤ β < 1. R and floor F use the same length unit. β is dimensionless. The derivation from physical equations, clearance during the trip, feasibility and empirical validity remain outside these proofs.

| File | Checked statement |
| --- | --- |
| [Cavity.lean](Cavity.lean) | For β=n/d, 0 ≤ n < d, compare F(d+n)³ ≤ R(d−n)³ using natural numbers. The domain guard rules out a zero denominator and truncated subtraction. At fixed d every slower grid point preserves success. The 10 m to 1 m test succeeds exactly through n=103011952828674 at d=2⁴⁸. The next point fails. |
| [Endpoint.lean](Endpoint.lean) | For nonnegative real β the floor test is equivalent to clearing the positive denominator. At 9/10 the final radius is R/6859 and a 1 m floor requires R ≥ 6859 m. |

The grid lower endpoint equals the archived 51505976414337/140737488355328 after reduction. The cut is exact on this grid. Threshold.lean now proves existence and uniqueness over the continuum. A general casting lemma between encodings remains open. No campaign was rerun. This work used the published answers.

## Repeat the proof check

Read [security](../SECURITY.md) and review all files and pins first. Use Lean 4.24.0 in an isolated offline worker without secrets, private mounts or privileged services. [Shared compute](../SECURITY.md#shared-compute) is welcome. Mount a verified compiler and locked packages read-only, with a private writable build directory for each job. From this directory the core check needs only Lean.

```sh
lean -DwarningAsError=true Cavity.lean
```

For the extended check, provision only the reviewed [locked packages](lake-manifest.json) and matching compiled dependencies in a separate disposable acquisition environment. Lake configuration and caches are trusted build inputs. The following cache command assumes a standard full Lean toolchain and git tags, including ProofWidgets v0.0.74.

```sh
lake exe cache get Mathlib.Data.Real.Basic Mathlib.Tactic.NormNum Mathlib.Tactic.Ring Mathlib.Topology.Algebra.Ring.Real Mathlib.Topology.Order.IntermediateValue Mathlib.Analysis.Calculus.Deriv.Add Mathlib.Analysis.Calculus.Deriv.Mul Mathlib.Tactic.Linarith Mathlib.LinearAlgebra.Matrix.Trace Mathlib.Tactic
```

Disconnect networking before checking the local proofs. Keep the lock unchanged.

```sh
lake build
lake env lean -DwarningAsError=true Endpoint.lean
lake env lean -DwarningAsError=true Threshold.lean
lake env lean -DwarningAsError=true Physics.lean
```

Review each theorem statement against the source before reading its proof. Require clean exits, no placeholders, local axioms or native decision shortcuts. Inspect every public theorem's printed axioms and compare against the receipt. Standard Lean foundations may include propext, Quot.sound and Classical.choice. Record differences and stop on unexpected dependencies.

## Contribute

Check [#7](https://github.com/SEVENSA-NL/star-warp-group/issues/7) and the owner before claiming a lemma. Use your own fork. Propose a separate theorem with a documented domain and counterexample to a weakened hypothesis. Retain the previous proof for comparison. A second reviewer should check the translation independently and replay the proof in a fresh environment.

    Finding / owner / theorem / source revision / units
    Assumptions / boundary case / omitted physical effects
    Operator / AI system / exposure to existing work
    Toolchain / manifest digest / commands / exit and axiom output
    Independent reviewer / disagreement or acceptance / public evidence

Open extensions include the real-to-natural casting lemma, deriving the timed law from a parent chain, and the partial trace identity. Use Mathlib probability, matrix, analysis and algebra modules selectively. Add specialist packages only with an identified missing theorem, compatible toolchain, license review, locked revision and a compiling example. Keep the standalone core check intact.

## Verification receipt · 2026-12-23

AI-assisted maintainer check, Linux x86_64, Lean 4.24.0 (797c613). The official archive SHA-256 matched b14f5e5159219dd1a1956c3b806813319f5e94ccd5bdfd56f54520609a5bb5ec. Mathlib f897ebcf72cd16f89ab4577d0c826cd14afaafc7 and eight transitive packages were provisioned separately. Offline checks above exited 0 with warnings fatal. The original check had no independent reviewer. See the later scoped review below.

| Theorems | Printed dependencies |
| --- | --- |
| controls | none |
| minimumAtNineTenths, tenMetresFail | propext |
| slower, gridCutoff | propext, Quot.sound |
| floor_iff, nineTenths, minimumRadius | propext, Classical.choice, Quot.sound |

SHA-256 of checked files

```text
bd7eacdfc1e3d940885ba1cb0c6e04d9d6d8f742de7c40ce92c2f13018db581f  Cavity.lean
6b8f5247d56eecd6b1462ab7da30791b57c379c22476bdd74571605011ba561b  Endpoint.lean
4becd4108f8f00ce78a02f51665010d25fbf4afbee0e5933f10e244b1c192151  lake-manifest.json
```

## Seven topics · 12 additional theorems · 23 December 2026

[Threshold.lean](Threshold.lean) covers the continuous threshold and hidden holding times. [Physics.lean](Physics.lean) covers the other five topics. Compare [H07](../results/trace_results.json), [the relativity fixtures](../results/physics_baseline_results.json), [the quantum scope](../findings/SWG-F-0003.json) and the pinned CAVITY-01 protocol above.

- [#2](https://github.com/SEVENSA-NL/star-warp-group/issues/2) H07 · `Return.marginal`, `duration`, `hidden` prove identical visible two-state transition rows with strictly different mean parent step counts under deterministic waiting. The timed law is specified directly. Padding 1, 2, 4, 8 means k = 0, 1, 3, 7 hidden steps. A mapping to physical seconds remains open.
- [#3](https://github.com/SEVENSA-NL/star-warp-group/issues/3) `channelTrace` proves trace preservation of a finite matrix sum over a commutative ring given dual completeness. In a Kraus model choose adjoints as duals. This proves the trace identity only. Complete positivity, subsystem marginals and the proposed trace-to-quantum bridge remain open.
- [#4](https://github.com/SEVENSA-NL/star-warp-group/issues/4) `observerCounterexample` verifies a positive rest density alongside null contraction −1 and boosted density −7/9 for a normalized timelike observer. `traceReversal` proves a diagonal four-dimensional stress tensor and its trace reversal agree on null vectors in a rational orthonormal frame. No source admission, continuum energy certificate or Einstein solution follows.
- [#5](https://github.com/SEVENSA-NL/star-warp-group/issues/5) `causalBoundary` gives the exact sign threshold β > 2u/(1+u²) for the stipulated antitelephone return formula with u > 1, β < 1. `antiTelephone` verifies −50/121 at u=2, β=9/10. Unit initial separation, c=1 and immediate reply. The return formula is assumed, with no causal transport channel demonstrated. Use |β| < 1 for physical frame speeds.
- [#6](https://github.com/SEVENSA-NL/star-warp-group/issues/6) `Threshold.increasing` and `crossing` prove the unique continuous CAVITY-01 threshold strictly between 0.365971973 and 0.365971974 and classify the entire 10 m to 1 m endpoint test. β=1 is a limiting value only. `centreCurve` and `unitRate` verify the relative tangent and clock condition for a prescribed unit-lapse axial metric. No geodesic, source dynamics or intermediate clearance follows. Equal velocities at one time and profile value 1 are inputs. Positional coincidence is not inferred.

### Verification and independent agent review

Full offline Lake build passed on [c4f7ac18](https://github.com/SEVENSA-NL/star-warp-group/commit/c4f7ac18009a210272ce98a0af88bdcfa7c2462a). The author and a separate OpenAI coding agent checked the new files with warnings fatal. The reviewer fetched sources independently, rebuilt Endpoint in a fresh directory, checked Threshold at 8a4b9036 and the unchanged source at c4f7ac18, then checked Physics at c4f7ac18. Both offline checks exited 0. All 12 new public statements report only propext, Classical.choice and Quot.sound. No placeholders. The reviewer shared the operator, compiler and dependency cache. External academic review remains open.

```text
d436b887489a9add690180e550189b345c2a61023fe844b8c8e13beb31b40d03  Threshold.lean
d06fc6bc0514af351961e23d3441731b16404e2b92c6f2a461bbbe28e07973f7  Physics.lean
```

## Heat reservoir and thin shell · 25 December 2026

[Reservoir.lean](Reservoir.lean) covers MAT-02 and [Shell.lean](Shell.lean) covers the thin wall in weak gravity. No campaign was rerun.

| Finding | Status | Proved | Not proved |
| --- | --- | --- | --- |
| [F0025](../findings/SWG-F-0025.json) | Partial | Energy balance, constant exterior mass and growing heat. A shell that comes to rest inside the band for χ<1 ends below the starting radius. Seven rest radii of the table exist. | That trajectories come to rest, started with or without a kick. |
| [F0026](../findings/SWG-F-0026.json) | Partial | For η=0.6, e=0.001, χ=0 the band has no rest radius, for any damping and frequency. | That the shell leaves the band, and the exits at χ=1/2. |
| [F0027](../findings/SWG-F-0027.json) | Validated | At every order l≥2 a radially stable fluid shell has a growing mode under any constant friction. The required plate stiffness rises as the wall gets thinner and is bracketed for five thicknesses. | The gravity terms of the linear equations are input. The growth-rate table and strong gravity are outside the proof. |
| [F0028](../findings/SWG-F-0028.json), [F0029](../findings/SWG-F-0029.json) | Not validated | Nothing. | The elastic walls, including MAT-04. This work is postponed. |

`Solution` states the equations of [the reservoir study](../docs/RESERVOIR_DYNAMICS.md) on the regular branch for all wall times. Existence of a solution is assumed, except for the static example. `restIsStatic` takes coming to rest as a hypothesis: the radius converges and the velocity, field and field velocity tend to zero. `noStaticRadius` checks 69 intervals by exact integer arithmetic in the Lean kernel.

`fromEquations` links the stiffness matrix to the equations of [the angular study](../docs/ANGULAR_STABILITY.md). `Stable` means l≥2 and uniform compression at ν=0.3. The compactness limits remain formal outside weak gravity.

### Check all proofs

Fetch the complete Mathlib cache once with `lake exe cache get`, disconnect networking and run this from the repository root:

```sh
python3 scripts/check_lean.py --build
```

It compiles all targets with warnings fatal and rejects placeholders, unreported theorems and extra axioms. Without `--build` it checks only the register and needs no Lean.

AI-assisted check on 25 December 2026, Linux x86_64, Lean 4.24.0 (797c613), unchanged manifest: all 57 public theorems passed after a clean compile of this package. Mathlib came from its published cache. No separate reviewer has compared these new statements with the published claims.

```text
a9068e2016b89ea06794d371d821443e980cdd39ed6f1c687727a5b28609091e  Reservoir.lean
65f973bc86a0e3bbebc81419662d6319e2f7a6c1678550c3b2f591c7b184adbd  Shell.lean
```

## Central clock · 27 December 2026

[CenterTime.lean](CenterTime.lean) · [SWG-F-0016](../findings/SWG-F-0016.json) · [Derivation, §4](../docs/COLLECTIVE_PROOFS.md#the-specified-sequence-is-prohibitively-long) · [Test plan](https://github.com/SEVENSA-NL/star-warp-group/issues/6#issuecomment-8116390416)

In the prescribed model at peak exterior speed 0.9c and final radius at least 1 m, **the spherical contractions alone take more than 3.27 × 10¹²⁷ seconds** on the centre clock. This is the earlier negative result. No campaign was replayed.

1. `capValue` checks the constants of Eq. 61 in [Bolívar, Abellán and Vasilev, v1](https://arxiv.org/html/2612.29547v1). The assumed per-step cap is b = 1/(2³² · 10¹²⁰).
2. `clockStep` applies the mean value theorem to a continuous clock with derivative √(1+v²) on the interior of a wall proper-time interval. For a starting radius r the interval has length 1000 r. The central increment is at least that large in length units.
3. `lossStep` uses the tangent bound on the exponential to obtain r − r exp(−3κ) ≤ 3br. `controls` checks zero radial speed and zero boost.
4. `totalLoss` cancels intermediate radii in a single finite sequence spanning acceleration and braking. The cruise preserves radius. `endpointLoss` uses the prescribed endpoint law to bound total shrinkage below by 6858 m. There is no extra factor of two.
5. `secondsFloor` converts the length bound to seconds once, using 0 < c ≤ 300,000,000 m/s. `contractionBound` combines all steps.

The model identifies distinct, non-overlapping intervals of one clock and supplies the radius update, cap and endpoint law. The proof does not construct a global spacetime, establish existence of the model, measure travel time or constrain another schedule. A valuable independent check is to map each index to the joining cuts in §§3.2 and 4.1 and look for an omitted interval or overlap.

OpenAI Codex assisted Chris Klokkers with the proof and an internal agent reviewed the mathematics in the same session. No external replication is claimed. Lean 4.24.0 (797c613), unchanged Mathlib lock, offline `python3 scripts/check_lean.py --build`, exit 0. All 65 public theorems passed with warnings fatal. Each of the eight new theorems reported only propext, Classical.choice and Quot.sound. The SHA-256 of CenterTime.lean is `f11a989c064e3f882bb11a909f462d2716042d1d5e138efea83dfbb2f1b033c0`.

## Beyond Spacetime · BS-01

[GeometricUnity.lean](GeometricUnity.lean) · [Derivation and controls](../docs/GEOMETRIC_UNITY.md) · [SWG-F-0030](../findings/SWG-F-0030.json) · [Review question](https://github.com/SEVENSA-NL/star-warp-group/issues/29)

27 December 2026. Partial coverage. A pair-symmetric curvature array cancels in the ordinary inner commutator when both factors use the same generator map and signs. The control with distinct maps shows why an extra condition is needed. The identification with the fields of the 2021 draft and the full Einstein coefficient remain open.

The [proof revision](https://github.com/SEVENSA-NL/star-warp-group/commit/703660dfc86c20a1ccf56e13765fd6e5e7a9884c) passed the offline build with warnings fatal, exit 0, Lean 4.24.0 and Mathlib f897ebcf. [Build output](../results/bs-01-20261227/build.json) covers all 79 public theorems. [Axiom output](../results/bs-01-20261227/axioms.txt) comes from a separate warning-fatal compile of the byte-identical new module. The 14 new theorems report only propext, Classical.choice and Quot.sound. Both checks used the same installation. No external replication is claimed.

## The Einstein coefficient · BS-01

[Einstein.lean](Einstein.lean) · [Derivation, controls and source equation](../docs/EINSTEIN_COEFFICIENT.md) · [SWG-F-0031](../findings/SWG-F-0031.json) · [Open review](https://github.com/SEVENSA-NL/star-warp-group/issues/29)

27 December 2026. In the fixed four-dimensional model, `slot_iff` singles out the first commutator and two successive imaginary anticommutators with $x=1$. The proof derives the coefficients from ordered products and tests them on a single spatial curvature plane. `realized` gives complex matrices satisfying the algebraic assumptions. `source_iff` proves the trace-reversed equation for an externally supplied source. The translation from the full geometry of equation 9.3 is still partial.

The [proof revision](https://github.com/SEVENSA-NL/star-warp-group/commit/6a572b9b97eecef8af7db67069aa76b32615a643) passed [all 111 public theorems](../results/bs-01-einstein-20261227/build.json), exit 0, offline Lean 4.24.0 and Mathlib f897ebcf with warnings fatal. The [32 new axiom lists](../results/bs-01-einstein-20261227/axioms.txt) report only propext, Classical.choice and Quot.sound. Both checks shared one installation. Chris Klokkers / Sevensa with OpenAI Codex assistance. External replication remains open.

## Operator selection in fourteen dimensions · BS-01

[Selection.lean](Selection.lean) · [Derivation and assumption audit](../docs/OPERATOR_SELECTION.md) · [SWG-F-0032](../findings/SWG-F-0032.json) · [Open question](https://github.com/SEVENSA-NL/star-warp-group/issues/29)

27 December 2026. The theorem `instantiated` selects CAA with unit relative weight in a 128-component model when the Ricci coefficient is nonzero and the divergence vanishes for every admissible curvature derivative. The full geometric identification remains partial. See `zeroBranch` and `brokenControl` for two failures when premises are removed.

[Proof revision](https://github.com/SEVENSA-NL/star-warp-group/commit/8faf378e9cd4aa1206400270d36b5227d657610b) · [165 compiled theorems](../results/bs-01-selection-20261227/build.json) · [54 new axiom lists](../results/bs-01-selection-20261227/axioms.txt). Lean 4.24.0 and Mathlib f897ebcf, offline, exit 0. Both checks shared one installation. Chris Klokkers / Sevensa with OpenAI Codex assistance. External replication remains open.

## Dimensions and dynamics · BS-01

[Dynamics.lean](Dynamics.lean) · [Derivation and controls](../docs/DIMENSIONS_AND_DYNAMICS.md) · [SWG-F-0033](../findings/SWG-F-0033.json) · [Research question](https://github.com/SEVENSA-NL/star-warp-group/issues/29)

27 December 2026. The theorem `allSplits` classifies split signatures in the specified count. See `rayStationary` for the restricted action, `degeneracy` for indistinguishable coefficients and `evolvingDust` for a separate dynamical example. The interpretation in the full theory remains partial.

[Proof revision](https://github.com/SEVENSA-NL/star-warp-group/commit/90b5a5704592a20c1abec81bd421c6c7c9915959) · [186 compiled theorems](../results/bs-01-dynamics-20261227/build.json) · [21 new axiom lists](../results/bs-01-dynamics-20261227/axioms.txt). Lean 4.24.0 and Mathlib f897ebcf, offline, exit 0. Both checks shared one installation. Chris Klokkers / Sevensa with OpenAI Codex assistance. External replication remains open.

## Three tests of the one-clock hypothesis · BS-01

[Probes.lean](Probes.lean) · [Derivation, counterexamples and scope](../docs/THREE_PROBES.md) · [SWG-F-0034](../findings/SWG-F-0034.json)

27 December 2026. See `shortcut_iff` for the first variation at nonzero torsion, `identifiable` for a second measurement and `graphForm`, `isotropy` and `restrictedBlind` for the hidden-time model. The link to the full equations remains partial.

[Proof revision](https://github.com/SEVENSA-NL/star-warp-group/commit/e1b965f99905ed7842e07c1d27bd547ccb11adbb) · [212 compiled theorems](../results/bs-01-probes-20261227/build.json) · [26 new axiom lists](../results/bs-01-probes-20261227/axioms.txt). Lean 4.24.0 and Mathlib f897ebcf, offline, exit 0. Both checks shared one installation. Chris Klokkers / Sevensa with OpenAI Codex assistance. External replication remains open.

## Transverse cubic coupling · BS-01

[Cross.lean](Cross.lean) · [Derivation and controls](../docs/CROSS_CHANNEL.md) · [SWG-F-0035](../findings/SWG-F-0035.json)

27 December 2026. See `commonChannel` and `blind` for the nonzero and zero projections. The `forced` response assumes a separate wave equation. Physical mode selection remains open.

[Proof revision](https://github.com/SEVENSA-NL/star-warp-group/commit/a62830ee3f7153678ec234e0e18b21554169ae3b) · [220 compiled theorems](../results/bs-01-cross-20261227/build.json) · [8 new axiom lists](../results/bs-01-cross-20261227/axioms.txt). Lean 4.24.0 and Mathlib f897ebcf, offline, exit 0. Both checks shared one installation. Chris Klokkers / Sevensa with OpenAI Codex assistance. External replication remains open.

## Physical derivations · 28 December 2026

- [SWG-F-0038](../findings/SWG-F-0038.json) extends SWG-F-0036. [Grade.lean](Grade.lean) checks trace transposition, mixed blocks and frame covariance. [Derivation and degree assumption](../docs/Grade.md).
- [SWG-F-0039](../findings/SWG-F-0039.json) extends SWG-F-0037. [Exterior.lean](Exterior.lean) checks coordinate algebra. [FluxTrip.lean](FluxTrip.lean) connects the radiation integrals to continuous mass loss and a conditional journey bound. [Derivation and scope](../docs/Flux.md).

Both remain partial. Original findings and earlier failed checks are preserved. [Standalone axiom reports](../results/derivations-20261228/). Chris Klokkers / Sevensa with OpenAI Codex assistance.

## Field equations and angular radiation · 28 December 2026

All three findings are partial. The [register](validation.json) separates model inputs and open physical questions from the checked theorems.

| Finding | Checked scope | Derivation |
| --- | --- | --- |
| SWG-F-0040 | [Dressing](Dressing.lean) checks the pulled variation, weak equations, linear quotient and a discrepancy in both transverse tests. | [Moving dressing](../docs/Dressing.md) |
| SWG-F-0041 | [Modes](Modes.lean) characterizes the vector kernel under frame assumptions and checks the cancellations for three skew CAA slots. | [Vector polarizations](../docs/Modes.md) |
| SWG-F-0042 | [Bonnor](Bonnor.lean) checks coordinate contractions. [Quadrupole](Quadrupole.lean) and [Launch](Launch.lean) check profiles, bounds and angular integrals. | [Local curvature and evolution](../docs/Bonnor.md) · [Angular moment](../docs/Quadrupole.md) |

Use the full build command above. The [standalone reports](../results/fields-20261228) list the axioms for each new theorem. The reductions from physical fields to the stated algebra need separate scrutiny. No physical stability, recoil gain or transport capability follows from these checks.

## Metric, all-grade modes and two switched exteriors · 28 December 2026

This follow-up to #49 adds six modules. The [register](validation.json) lists the inputs and exclusions for all five partial findings.

| Finding | Checked scope | Derivation |
| --- | --- | --- |
| SWG-F-0043 | [Metric](Metric.lean) checks trace signs, metric jets, the restricted shear and the independent connection test. | [Lifted metric](../docs/Metric.md) |
| SWG-F-0044 | [Blades](Blades.lean) checks signed block equations and arithmetic for both adapted momentum types. | [All grades](../docs/Blades.md) |
| SWG-F-0045 | [Bondi](Bondi.lean) checks the weights and invariant mass comparisons. [Balance](Balance.lean) checks flux identities including gravitational radiation. | [Inertial momentum](../docs/Bondi.md) |
| SWG-F-0046 | [Switch](Switch.lean) checks the positive control pulse, joins, angular integral and drift. | [First pulse](../docs/Switch.md) |
| SWG-F-0047 | [Gain](Gain.lean) checks the alternative drift, nonnegativity and the endpoint ratio at equal rapidity. | [Second pulse](../docs/Gain.md) |

Use the full build command above. The [standalone reports](../results/exterior-20261228) cover all 96 additions. The comparison in SWG-F-0047 concerns the exterior four-momentum. A material interior, world tube and complete cost accounting remain open.

## Exterior limits and two Geometric Unity reductions · 28 December 2026

This follow-up to #50 adds five partial findings. The [register](validation.json) separates model inputs from Lean statements. The [individual axiom reports](../results/limits-20261228) cover all 97 additions.

| Finding | Checked scope | Derivation |
| --- | --- | --- |
| SWG-F-0048 | [Envelope](Envelope.lean) checks necessity, sufficiency and the maximum ratio to the matched round ceiling in a two-parameter family. | [P0-D4](../docs/Envelope.md) |
| SWG-F-0049 | [Junction](Junction.lean) checks a static shell, pole growth, a timelike tube, a flat matching obstruction and a cost threshold. | [P0-D5](../docs/Junction.md) |
| SWG-F-0050 | [Cycle](Cycle.lean) checks rescaling, braking, return to rest and a signed memory integral. | [P0-D6](../docs/Cycle.md) |
| SWG-F-0051 | [Constraints](Constraints.lean) checks massive block relations and an exact growing family in the flat reduction. | [P0-B3](../docs/Constraints.md) |
| SWG-F-0052 | [Fiber](Fiber.lean) checks the finite measure obstruction and a localized quadratic current. | [P0-A3](../docs/Fiber.md) |

The exterior still lacks an active material source. The two Geometric Unity tests use specified field and variation choices. The notes identify the hand derivations that remain outside the formal checks.

## Two extensions to existing findings · 31 December 2026

[Switch-on](../docs/SwitchFlatness.md) extends [Junction](Junction.lean) for SWG-F-0049. It tests a free radial history and finds an obstruction immediately after the switch. [Projection](../docs/Projection.md) extends [Fiber](Fiber.lean) for SWG-F-0052. It tests the whole reduced response on a restricted family and checks the independent connection equation separately.

Both entries remain partial. Their earlier standalone reports cover the versions at [63406cf3](https://github.com/SEVENSA-NL/star-warp-group/tree/63406cf3084398cf4adf03eaed6191854db6579a). Each amended finding retains the prior source digest and links its original record. Consult the review and full offline build on the current revision for compilation evidence.
