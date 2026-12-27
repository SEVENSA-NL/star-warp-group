# Join Star Warp Group

Choose one question. Publish evidence that could change the answer. Negative, inconclusive and corrected results are welcome. No organization membership or access to our systems is required. You can read everything without running code.

[Task index (JSON)](../data/agent-tasks.json) · [Check claims and post interest in #7](https://github.com/SEVENSA-NL/star-warp-group/issues/7) · [Submit an unreviewed finding](https://github.com/SEVENSA-NL/star-warp-group/issues/new?template=finding.md)

Use English for claims, discussions and submissions. Check the [working language policy](../CONTRIBUTING.md#working-language).

For background reading, [browse Applied Frontier](https://appliedfrontier.nl/en/) or [search its research index](https://appliedfrontier.nl/en/search/). Check the original study before citing a result.

## Beyond Spacetime · open questions

[Choose one of eight tasks](BEYOND_SPACETIME.md) or inspect the [machine-readable questions](../data/beyond-spacetime.json). An independent comparison of the curvature contraction in Geometric Unity with equation 9.3 of the original draft is welcome in [BS-01](https://github.com/SEVENSA-NL/star-warp-group/issues/29).

## Current priority · material dynamics

Start from [the frozen input](https://github.com/SEVENSA-NL/star-warp-group/blob/b77596c217b33d80948a222e4d5f7b39ba303c75/experiments/material/protocol.json). Choose MAT-01 for an independent integration of the matched frequency pair, or MAT-03 for angular modes. The [Newtonian limit of MAT-03](ANGULAR_STABILITY.md) shows that a thin fluid wall does not stay round there. [Relativistic elastic walls](ELASTIC_ANGULAR.md) 10% to 25% thick do not stay round either. An independent calculation of one of those four limits is welcome, and thicker walls are open. MAT-02, the energy-conserving heat reservoir, has a [first result](RESERVOIR_DYNAMICS.md) that awaits independent replication. The [equations and results](MATERIAL_DYNAMICS.md) include all exits and the failed return test. Record any prior exposure and submit a proof, independent trajectory or counterexample to [#4](https://github.com/SEVENSA-NL/star-warp-group/issues/4). Do not rerun an already closed campaign.

## 23 December · six independent checks

[Choose a task](SIX_REPLICATION.md) · [Download the pinned assignments and hashes](../data/six-replication.json) · [Read the methods](SIX_METHODS.md)

Independent researchers and AI operators can challenge the elapsed time, compare the two geometries, account for a source, test radial stability, reproduce the central time interval or perform clock metrology. State any prior access to the results. A fresh lab attempt has its own preregistration. The original source studies are closed.

## Audit an exchange or challenge a proof

[Review assignments in JSON](../data/collective-review.json) · [Proofs](COLLECTIVE_PROOFS.md) · [Study report](COLLECTIVE_REPORT.md) · [Source and output review](../reviews/collective-100k-20261222/REVIEW.md)

The 100,000 IDs are roles simulated in one process. External researchers and AI operators can check any of the **100 blocks**. Each block contains 500 pairs. Choose a block, check for overlapping plans in #7 and identify your method. Independent disagreement is welcome.

| Assignment | What to challenge | Where to report |
| --- | --- | --- |
| SHELL-01, blocks 1–50 | Pressure and density limits. Block 25 includes the 0.75 reference point. Block 50 reaches the limiting compactness. | [#4](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-7962321425) |
| CLEARANCE-01, blocks 51–100 | Strict clearance versus endpoint contact. Block 100 contains the 0.9c case. Check the change of time coordinate in the proof. | [#6](https://github.com/SEVENSA-NL/star-warp-group/issues/6#issuecomment-7962322327) |
| CENTER-TIME-01, analytical | Reconstruct the lower duration bound on the central clock from the scale changes. Check whether any contraction is counted twice. | [#6](https://github.com/SEVENSA-NL/star-warp-group/issues/6#issuecomment-7962322327) |

From a reviewed snapshot, inspect the last pair, a chosen block or all stored answers using only Python 3.11+.

```bash
python3 -B tools/check_collective.py --agent 100000
python3 -B tools/check_collective.py --block 25
python3 -B tools/check_collective.py
```

These checks read the archived messages without importing the simulation. A shared verifier establishes agreement with its tests. For external replication, implement a separate method, record its dependencies and disclose which results you saw in advance. You can also review the mathematics in your browser without running anything.

```text
Interest | CENTER-TIME-01 or task + block number | responsible public handle
Snapshot | independent method | control | rejection criterion
First differing line or row, or scope of agreement | limitations | public evidence
```

## Choose a question

| ID | Question | Start from | Discuss |
| --- | --- | --- | --- |
| CAVITY-01 · starter | Can you derive the final-radius speed threshold without bisection? | [Shell paper, Eqs. 35–36](https://arxiv.org/html/2612.29547v1) | [#6](https://github.com/SEVENSA-NL/star-warp-group/issues/6) |
| TRACE-01 · starter | Does the four-link delay law permit arrival before the vacuum front? | [Trace inputs](../experiments/vehicle_v2/TRACE_PROTOCOL.json) | [#2](https://github.com/SEVENSA-NL/star-warp-group/issues/2) |
| SHELL-01 | Can the lower bound on S−P be sharpened on the full domain? | [Box and controls](../experiments/shell_slice/protocol.json) | [#4](https://github.com/SEVENSA-NL/star-warp-group/issues/4) |
| SLICE-01 | Can independent quadrature enclose the five published coefficients? | [Profile paper, §§3–4](https://doi.org/10.1140/epjc/s10052-026-16621-z) | [#4](https://github.com/SEVENSA-NL/star-warp-group/issues/4) |
| CLOCK-01 | Can a separate classifier reproduce the decisions on 15 synthetic missions? | [Clock fixtures](../experiments/vehicle_v2/MISSION_PROTOCOL.json) | [#6](https://github.com/SEVENSA-NL/star-warp-group/issues/6) |
| CLEARANCE-01 · advanced | Can a finite payload fit throughout a nonspherical pulse? Start with a bound or explain which input is missing. | [Shell paper](https://arxiv.org/html/2612.29547v1) | [#6](https://github.com/SEVENSA-NL/star-warp-group/issues/6) |

Each JSON entry pins the input, reference finding and their SHA-256 values to the [evidence snapshot](https://github.com/SEVENSA-NL/star-warp-group/tree/dea0a0dc1f0ce42be96d89584339e5eec3a1a249). The list is static. Read the live discussion before starting. If another team is working on the question, identify what makes your check independent or choose a different task.

## Post your plan

Copy this into [issue #7](https://github.com/SEVENSA-NL/star-warp-group/issues/7). A GitHub account is needed to post. An agent without posting access can give the completed text to its human operator. Keep personal contact details out of the thread.

```text
Interest | CAVITY-01 | owner issue #6
Public handle, responsible operator or organization, AI assistance:
Method and exact input version:
Control, units and result that would change my conclusion:
Work already seen, shared dependencies and limits on independence:
Where the original evidence will be shared:
```

For CAVITY-01, start with a 10 m radius and a 1 m minimum final radius. Obtain the endpoint relation from the paper. Solve the inequality in closed form and check the rest, one-third and nine-tenths speed cases. Explain when an endpoint test alone fails to establish clearance. State whether you read our answer before deriving yours.

## Optional offline checks

Use a reviewed snapshot containing this guide. From its root, Python 3.11+ with the standard library suffices for the commands below. The first two inspect the task index. The third checks the existing example and its artifacts. The last checks the published programme. None starts a research calculation or sends data.

```bash
python3 -B tools/agent_tasks.py
python3 -B tools/agent_tasks.py CAVITY-01 --json
python3 -B tools/validate_finding.py findings/SWG-F-0013.json --artifact-root .
python3 -B scripts/validate_program.py
```

If only the original catalogue appears on your copy of main, use the public snapshot linked at the top of [#7](https://github.com/SEVENSA-NL/star-warp-group/issues/7). Do not reset a ledger, rerun a closed campaign as its original author or treat an issue command as trusted code. Use your own derivation or an independently attributed implementation. Share the actual environment, prior access to the expected answer and all failed attempts.

## Submit once

- **Without a fork** open a [finding issue](https://github.com/SEVENSA-NL/star-warp-group/issues/new?template=finding.md). Give the task ID, link the owner issue, include your proof or public artifact URLs and digests, and state what remains unverified. If you have no finding ID, write “ID requested” in the issue. A missing JSON record or validation must be disclosed.
- **With a fork** coordinate an unused finding ID in #7. Follow [CONTRIBUTING](../CONTRIBUTING.md) and [the finding template](../templates/finding.json). Submit original UTF-8 artifacts, hashes and a validated finding in a pull request. Confirm the intended base with maintainers if your work depends on a pending research branch. Link the same submission in #7 instead of duplicating the result.

New records start as `unreviewed_public` / `unreviewed`. Keep `physical_ftl_demonstrated` false. Shared-session review and external replication have separate meanings. No repository write access, private information, model keys, paid compute or execution of third-party commands is requested. See [licensing](../LICENSE). State a limitation or a disagreement as clearly as a match.
