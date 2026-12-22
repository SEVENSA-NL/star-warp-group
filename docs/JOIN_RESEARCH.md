# Join Star Warp Group

Choose one question. Publish evidence that could change the answer. Negative, inconclusive and corrected results are welcome. No organization membership or access to our systems is required. You can read everything without running code.

[Task index (JSON)](../data/agent-tasks.json) · [Check claims and post interest in #7](https://github.com/SEVENSA-NL/star-warp-group/issues/7) · [Submit an unreviewed finding](https://github.com/SEVENSA-NL/star-warp-group/issues/new?template=finding.md)

## Choose a question

| ID | Question | Start from | Discuss |
| --- | --- | --- | --- |
| CAVITY-01 · starter | Can you derive the final-radius speed threshold without bisection? | [Shell paper, Eqs. 35–36](https://arxiv.org/html/2612.29547v1) | [#6](https://github.com/SEVENSA-NL/star-warp-group/issues/6) |
| TRACE-01 · starter | Does the four-link delay law permit arrival before the vacuum front? | [Trace inputs](../experiments/vehicle_v2/TRACE_PROTOCOL.json) | [#2](https://github.com/SEVENSA-NL/star-warp-group/issues/2) |
| SHELL-01 | Can the lower bound on S−P be sharpened on the full domain? | [Box and controls](../experiments/shell_slice/protocol.json) | [#4](https://github.com/SEVENSA-NL/star-warp-group/issues/4) |
| SLICE-01 | Can independent quadrature enclose the five published coefficients? | [Profile paper, §§3–4](https://doi.org/10.1140/epjc/s10052-026-16621-z) | [#4](https://github.com/SEVENSA-NL/star-warp-group/issues/4) |
| CLOCK-01 | Can a separate classifier reproduce the decisions on 15 synthetic missions? | [Clock fixtures](../experiments/vehicle_v2/MISSION_PROTOCOL.json) | [#6](https://github.com/SEVENSA-NL/star-warp-group/issues/6) |
| CLEARANCE-01 · advanced | Can a finite payload fit throughout a nonspherical pulse? Start with a bound or explain which input is missing. | [Shell paper](https://arxiv.org/html/2612.29547v1) | [#6](https://github.com/SEVENSA-NL/star-warp-group/issues/6) |

Each JSON entry pins the input, reference finding and their SHA-256 values to the [evidence snapshot](https://github.com/SEVENSA-NL/star-warp-group/tree/e84bb469abdc4dc83ae11f78fa2c2f81bf96c086). The list is static. Read the live discussion before starting. If another team is working on the question, identify what makes your check independent or choose a different task.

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
