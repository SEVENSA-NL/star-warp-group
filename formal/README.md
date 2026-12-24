# Formal research notes · seven proof topics

[Finding SWG-F-0013](https://github.com/SEVENSA-NL/star-warp-group/blob/5d7cc309f6b33ed9738aeac83ce49aba594d25b8/findings/SWG-F-0013.json) · [Protocol](https://github.com/SEVENSA-NL/star-warp-group/blob/5d7cc309f6b33ed9738aeac83ce49aba594d25b8/experiments/shell_slice/protocol.json) · [Exact output](https://github.com/SEVENSA-NL/star-warp-group/blob/5d7cc309f6b33ed9738aeac83ce49aba594d25b8/results/shell-slice-20261222/cavity.json) · [Owner #6](https://github.com/SEVENSA-NL/star-warp-group/issues/6)

## Model boundary

Assume the specified rest-to-rest endpoint law R_final = R ((1−β)/(1+β))³ with 0 ≤ β < 1. R and floor F use the same length unit. β is dimensionless. The derivation from physical equations, clearance during the trip, feasibility and empirical validity remain outside these proofs.

| File | Checked statement |
| --- | --- |
| [Cavity.lean](Cavity.lean) | For β=n/d, 0 ≤ n < d, compare F(d+n)³ ≤ R(d−n)³ using natural numbers. The domain guard rules out a zero denominator and truncated subtraction. At fixed d every slower grid point preserves success. The 10 m to 1 m test succeeds exactly through n=103011952828674 at d=2⁴⁸. The next point fails. |
| [Endpoint.lean](Endpoint.lean) | For nonnegative real β the floor test is equivalent to clearing the positive denominator. At 9/10 the final radius is R/6859 and a 1 m floor requires R ≥ 6859 m. |

The grid lower endpoint equals the archived 51505976414337/140737488355328 after reduction. The cut is exact on this grid. Threshold.lean now proves existence and uniqueness over the continuum. A general casting lemma between encodings remains open. No campaign was rerun. This work used the published answers.

## Repeat the proof check

Read [security](../SECURITY.md) and review all files and pins first. Use an isolated environment with Lean 4.24.0, no secrets, host mounts or privileged services. From this directory the core check needs only Lean.

```sh
lean -DwarningAsError=true Cavity.lean
```

For the extended check, provision only the reviewed [locked packages](lake-manifest.json) and matching compiled dependencies in a separate disposable acquisition environment. Lake configuration and caches are trusted build inputs. The following cache command assumes a standard full Lean toolchain and git tags, including ProofWidgets v0.0.74.

```sh
lake exe cache get Mathlib.Data.Real.Basic Mathlib.Tactic.NormNum Mathlib.Tactic.Ring Mathlib.Topology.Algebra.Ring.Real Mathlib.Topology.Order.IntermediateValue Mathlib.Analysis.Calculus.Deriv.Add Mathlib.Analysis.Calculus.Deriv.Mul Mathlib.Tactic.Linarith Mathlib.LinearAlgebra.Matrix.Trace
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
