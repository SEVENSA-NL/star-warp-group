# Bounded reproduction entrypoint

Recommended command from the repository root:

```bash
python scripts/reproduce.py --output-dir run-output/reproduce-001
```

The output directory must be new and match `run-output/<simple-name>`. Every run gets separate result files, stdout/stderr logs and `run_receipt.json`. Existing source files and baseline results are not selected as output destinations. For the default `initial` campaign, the wrapper invokes these fixed trusted primitives, with explicit fresh output paths:

1. `experiments/trace/run_trace_suite.py --output .../trace_results.json`
2. `experiments/physics_baselines.py --output .../physics_baseline_results.json`
3. `experiments/quantum/run_quantum_baselines.py --output .../quantum_baselines.json`

The quantum primitive requires NumPy to be installed already. The wrapper installs nothing, makes no network or model calls, and does not execute submitted finding commands. Raw suite scripts are trusted development primitives: calling them directly bypasses this wrapper's overwrite and run-budget guards. The documented reproduction entrypoint is the wrapper.

## Stop and retry behavior

Before starting and between suites, the wrapper checks `SWG_STOP=1` and repository-root `STOP`, `STOP_RESEARCH` and `STOP_SWG`. Each initial-campaign suite has a maximum timeout of 30 seconds; later fixed scopes have the explicit limits below. A stop request during a child is observed at the next boundary; the current trusted child remains bounded by its timeout. On POSIX, a timed-out child process group is killed. Fixed children do not spawn their own workers.

`run-output/attempts.json` persists across output-name changes. It permits one initial attempt and at most one corrective attempt. The correction requires all three conditions:

- The preceding attempt has a recorded nonzero outcome.
- The baseline/wrapper Python code digest has changed.
- A nonempty repair reason is supplied.

```bash
python scripts/reproduce.py \
  --output-dir run-output/reproduce-corrected \
  --repair-reason "Describe the concrete code defect and correction"
```

A successful run closes this checkout's run budget. A second failed run exhausts it. A stopped or interrupted run has a nonzero outcome and consumes its attempt; it does not authorize an unchanged automatic retry. An uncertain `running` record blocks continuation until an explicit reviewed recovery decision is made. Do not delete the ledger or change run names to evade the guard.

An exclusive lock protects concurrent wrapper use in this checkout. Foreign or stale locks are never automatically cleared. Inspect ownership and process state before any manual recovery; the wrapper does not supply an override.

The limits are **per checkout**. They are not global across clones or a security barrier against a filesystem owner deliberately editing the ledger. Code hashes establish which local code was selected, not that a proposed repair is scientifically correct. A passing run demonstrates the stated baseline checks only.

## Guard tests

```bash
python -m unittest discover -s tests -p 'test_reproduce.py' -v
```

These tests use temporary fake child programs. They do not rerun the physics or quantum research suites.

## Explicit subsequent scopes and completed execution

Seven subsequent campaign identities are allowlisted. They are new substantive studies, not arbitrary names that reopen an earlier attempt budget.

| Campaign | Fixed suites and caps | Recorded state |
|---|---|---|
| `response-source-20261213` | controls 30s; response 120s; source 60s | One successful attempt, closed |
| `vehicle-v2-execution-20261213` | mission 30s; quantum_source 30s; trace_latency 30s; tail_refinement 120s | One successful attempt, closed |
| `shell-slice-20261222` | shell, slice, cavity 30s each | One successful attempt, closed. The 1 m criterion failed. |
| `collective-100k-20261222` | collective 30s | One successful attempt, closed |
| `six-20261223` | six 30s | One successful attempt, closed |
| `material-20261223` | material 30s | One successful attempt, closed. No parameter set passed the return test. |
| `reservoir-20261224` | reservoir 60s | One successful attempt, closed. Eight of 40 trajectories left the band. |
| `elastic-angular-20261224` | angular 60s | One successful attempt, closed. All four walls were rejected. |

Each uses `run-output/campaign-<identity>/attempts.json` under the same checkout lock and stop rules. The vehicle source snapshot includes its four Python entrypoints, four protocols, its archived wrapper and the pinned prior response result. It does not rerun the prior source, scattering or baseline studies. The pre-run source and protocol are public at commit `3095dd5a254dfd4053855a18a63a243d767e1211`; actual outputs and the closed attempt record are retained in `results/vehicle-v2-execution-20261213`.

To inspect published evidence without rerunning science:

```bash
python -B scripts/validate_program.py
```

The validator verifies historical wrapper bytes against explicitly pinned archives and pins the active wrapper separately. The active wrapper adds the minimal child environment from #15 and the reservoir and angular campaigns. Its digest differs from the shell, collective, six, material and reservoir registrations, so it refuses to start those five closed campaigns. The commands in their findings are records of the original runs. Every campaign result retains its exact original source identity. The separate post-run review includes in-memory corruptions of outputs, code and overclaimed scientific fields. Its stored receipt is evidence of the original review; it is not an external laboratory replication.

Do not delete successful ledgers, change output names, launch child scripts directly or clone again to evade a closed autonomous attempt budget. A separate contributor's scientific replication is separately attributed evidence. Any genuinely new study must state its new question, inputs, controls and admission before execution.

## Inspect the 22 December studies

The [registration](../results/shell-slice-20261222/PREREGISTRATION.json) is bound to the four study files, the protocol and the wrapper. The [public preregistration](https://github.com/SEVENSA-NL/star-warp-group/issues/4#issuecomment-7961382706) precedes the [receipt](../results/shell-slice-20261222/run_receipt.json). SHA-256 equality relates published copies to recorded inputs. It cannot establish the state of a different machine. The vehicle reviewer script in the historical reviews directory describes its original environment with live ledgers. For portable checks use the programme validator above, which reads the archived vehicle wrapper. [New contributors](JOIN_RESEARCH.md) can inspect these results without rerunning the campaigns.

## Security boundary

[Shared hardware](../SECURITY.md#shared-compute) may host separate offline proof jobs. A fresh worker never grants a new scientific attempt. Preserve the campaign lock, ledger and stop signals across all workers. Run in the isolated environment described by [SECURITY.md](../SECURITY.md). The main wrapper supplies a minimal child environment instead of forwarding arbitrary operator variables. This does not isolate a malicious process from the filesystem or network, prevent parent interpreter startup from accessing resources, or substitute for an unprivileged disposable runtime.
