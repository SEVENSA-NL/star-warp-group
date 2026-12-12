# Initial release review and execution receipt

Date: 12 December 2026. **Same-session AI review; no journal peer review or independent laboratory replication.** Reviewers shared the workspace and context. They are separate reviewers of code and claims, not independent scientific institutions. Component authorship is disclosed in the JSON reviews.

## Scope and outcomes

| Review or execution | Observed outcome | Limit |
| --- | --- | --- |
| Trace mathematics and source examples | Twelve finite investigations reproduce their declared assertions; the displayed arithmetic discrepancies are narrowly scoped | Not a general proof of the consciousness programme |
| Quantum controls | Five standard-model investigations plus three input guards pass | Standard quantum rules are assumed; no physical bridge derived |
| Relativity and observer-energy controls | Four model investigations, eight assertions pass | Prescribed geometries and algebraic comparison cases only |
| Exchange contract | Thirteen regression/negative tests pass | Structure, local hashes and limited redaction heuristics; no scientific certification |
| Reproduction wrapper | Twelve guard tests pass using fake child scripts | Trusted local code; no arbitrary public code execution |
| Combined supported integration | First attempt succeeds for all three suites | Records exactly 21 catalogue experiments, not 21 physical demonstrations |
| Programme validation | IDs, dependency DAG, results, input/code/output hashes and three finding records checked | This verifies provenance consistency, not truth of a physical theory |

The integration command was:

```bash
python3 scripts/reproduce.py --output-dir run-output/integration-20261212
```

Its unmodified receipt is [integration_run_receipt.json](../results/integration_run_receipt.json). Published reference outputs are byte-identical to that successful run. Preliminary component runs and a separate-agent trace replication preceded this integration; they are not counted as additional experiments. Integration did not resume or reset any historical W1 or LOCAL-PUMP research task.

## Review findings resolved before publication

- Added the bounded wrapper, new-output-only behavior, persistent local attempt ledger, timeout and STOP checks; clarified trusted primitive scope.
- Fixed a contract inconsistency: every record labelled a replication now requires an executed method.
- Clarified E018: arbitrary hidden-memory observations are not automatically semi-Markov.
- Clarified E044: causal filtering, finite rise time and filter latency replace an inconsistent strict-bandlimit/sharp-front assumption.
- Corrected source links for the fast-light and bulk-shortcut proposals.
- Clarified defective discounted return laws versus ordinary almost-sure-return traces.
- Narrowed E026 acceptance to the executed reduced-system energy calculation; total environment energy accounting remains OPEN. This metadata correction does not change the calculation.
- Completed source URL aliases, added the verified 1988 Morris–Thorne–Yurtsever bibliographic record and normalized source metadata. This source-only amendment increased the register from the catalogue review's 47 entries to 48. It did not change model calculations.

Original review records and their assessed hashes are retained under [reviews](../reviews/). Earlier reviews refer to earlier hashes where a fix was requested; the final code review and integration receipt bind the executed code. A review of a prior version is not silently relabelled as a review of a later version.

## Material limits

STOP is checked before work and between suites. A running trusted child may continue until completion or the 30-second timeout. The wrapper's code digest covers Python sources; each result separately records frozen-input hashes, and the programme validator compares those with the distributed fixtures. The per-checkout attempt budget is not global or tamper-proof against its filesystem owner. Submitted text is inert, and no scientific free-text claim is automatically approved by the schema.

The first release is a new public source/data bootstrap. It creates no live research service or scheduler and consumes no GitHub Actions minutes. This receipt is local validation and review evidence, not a signed organization CI receipt. Normal review and CI rules continue to apply to later changes that require merge admission.
