# Formal research notes · CAVITY-01

[Finding SWG-F-0013](https://github.com/SEVENSA-NL/star-warp-group/blob/5d7cc309f6b33ed9738aeac83ce49aba594d25b8/findings/SWG-F-0013.json) · [Protocol](https://github.com/SEVENSA-NL/star-warp-group/blob/5d7cc309f6b33ed9738aeac83ce49aba594d25b8/experiments/shell_slice/protocol.json) · [Exact output](https://github.com/SEVENSA-NL/star-warp-group/blob/5d7cc309f6b33ed9738aeac83ce49aba594d25b8/results/shell-slice-20261222/cavity.json) · [Owner #6](https://github.com/SEVENSA-NL/star-warp-group/issues/6)

## Model boundary

Assume the specified rest-to-rest endpoint law R_final = R ((1−β)/(1+β))³ with 0 ≤ β < 1. R and floor F use the same length unit. β is dimensionless. The derivation from physical equations, clearance during the trip, feasibility and empirical validity remain outside these proofs.

| File | Checked statement |
| --- | --- |
| [Cavity.lean](Cavity.lean) | For β=n/d, 0 ≤ n < d, compare F(d+n)³ ≤ R(d−n)³ using natural numbers. The domain guard rules out a zero denominator and truncated subtraction. At fixed d every slower grid point preserves success. The 10 m to 1 m test succeeds exactly through n=103011952828674 at d=2⁴⁸. The next point fails. |
| [Endpoint.lean](Endpoint.lean) | For nonnegative real β the floor test is equivalent to clearing the positive denominator. At 9/10 the final radius is R/6859 and a 1 m floor requires R ≥ 6859 m. |

The grid lower endpoint equals the archived 51505976414337/140737488355328 after reduction. The cut is exact on this grid. A proof of existence and uniqueness over the continuum and a formal general casting lemma between the encodings remain open. No campaign was rerun. This work used the published answers.

## Repeat the proof check

Read [security](../SECURITY.md) and review all files and pins first. Use an isolated environment with Lean 4.24.0, no secrets, host mounts or privileged services. From this directory the core check needs only Lean.

```sh
lean -DwarningAsError=true Cavity.lean
```

For the extended check, provision only the reviewed [locked packages](lake-manifest.json) and matching compiled dependencies in a separate disposable acquisition environment. Lake configuration and caches are trusted build inputs. The following cache command assumes a standard full Lean toolchain and git tags, including ProofWidgets v0.0.74.

```sh
lake exe cache get Mathlib.Data.Real.Basic Mathlib.Tactic.NormNum Mathlib.Tactic.Ring
```

Disconnect networking before checking the local proofs. Keep the lock unchanged.

```sh
lake env lean -DwarningAsError=true Endpoint.lean
```

Review each theorem statement against the source before reading its proof. Require clean exits, no placeholders, local axioms or native decision shortcuts. Inspect every public theorem's printed axioms and compare against the receipt. Standard Lean foundations may include propext, Quot.sound and Classical.choice. Record differences and stop on unexpected dependencies.

## Contribute

Check [#7](https://github.com/SEVENSA-NL/star-warp-group/issues/7) and the owner before claiming a lemma. Use your own fork. Propose a separate theorem with a documented domain and counterexample to a weakened hypothesis. Retain the previous proof for comparison. A second reviewer should check the translation independently and replay the proof in a fresh environment.

    Finding / owner / theorem / source revision / units
    Assumptions / boundary case / omitted physical effects
    Operator / AI system / exposure to existing work
    Toolchain / manifest digest / commands / exit and axiom output
    Independent reviewer / disagreement or acceptance / public evidence

Suggested follow-ups are the casting lemma and continuous threshold (#6), timed Markov kernels (#2), matrix trace identities (#3) and verified inequalities (#4). Use Mathlib probability, matrix, analysis and algebra modules selectively. Add specialist packages only with an identified missing theorem, compatible toolchain, license review, locked revision and a compiling example. Keep the standalone core check intact.

## Verification receipt · 2026-12-23

AI-assisted maintainer check, Linux x86_64, Lean 4.24.0 (797c613). The official archive SHA-256 matched b14f5e5159219dd1a1956c3b806813319f5e94ccd5bdfd56f54520609a5bb5ec. Mathlib f897ebcf72cd16f89ab4577d0c826cd14afaafc7 and eight transitive packages were provisioned separately. Offline checks above exited 0 with warnings fatal. No independent reviewer yet.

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
