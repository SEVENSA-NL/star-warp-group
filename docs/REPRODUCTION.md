# Bounded reproduction entrypoint

Recommended command from the repository root:

```bash
python scripts/reproduce.py --output-dir run-output/reproduce-001
```

The output directory must be new and match `run-output/<simple-name>`. Every run gets separate result files, stdout/stderr logs and `run_receipt.json`. Existing source files and baseline results are not selected as output destinations. The wrapper invokes only these fixed trusted primitives, with explicit fresh output paths:

1. `experiments/trace/run_trace_suite.py --output .../trace_results.json`
2. `experiments/physics_baselines.py --output .../physics_baseline_results.json`
3. `experiments/quantum/run_quantum_baselines.py --output .../quantum_baselines.json`

The quantum primitive requires NumPy to be installed already. The wrapper installs nothing, makes no network or model calls, and does not execute submitted finding commands. Raw suite scripts are trusted development primitives: calling them directly bypasses this wrapper's overwrite and run-budget guards. The documented reproduction entrypoint is the wrapper.

## Stop and retry behavior

Before starting and between suites, the wrapper checks `SWG_STOP=1` and repository-root `STOP`, `STOP_RESEARCH` and `STOP_SWG`. Each suite has a maximum timeout of 30 seconds. A stop request during a child is observed at the next boundary; the current trusted child remains bounded by its timeout. On POSIX, a timed-out child process group is killed. Fixed children do not spawn their own workers.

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

## Security boundary

Run in the isolated environment described by [SECURITY.md](../SECURITY.md). The main wrapper supplies a minimal child environment instead of forwarding arbitrary operator variables. This does not isolate a malicious process from the filesystem or network, prevent parent interpreter startup from accessing resources, or substitute for an unprivileged disposable runtime.
