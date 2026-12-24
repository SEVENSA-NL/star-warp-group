#!/usr/bin/env python3
"""Bounded reproduction entrypoint for explicitly registered research campaigns.

No network, package installation, model call, or submitted command is involved.
The attempt budget belongs to this checkout's run-output/attempts.json; it is not
a global limit across clones and is not tamper-proof against filesystem owners.
"""

from __future__ import annotations

import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import signal
import stat
import subprocess
import sys
import tempfile
import time

SUITES = (
    ("trace", "experiments/trace/run_trace_suite.py", "trace_results.json"),
    ("physics", "experiments/physics_baselines.py", "physics_baseline_results.json"),
    ("quantum", "experiments/quantum/run_quantum_baselines.py", "quantum_baselines.json"),
)
NEW_CAMPAIGN = "response-source-20261213"
RESPONSE_SOURCE_SUITES = (
    ("controls", "experiments/response/independent_controls.py", "independent_controls.json"),
    ("response", "experiments/response/run_response_audit.py", "response_audit.json"),
    ("source", "experiments/source/run_source_model.py", "source_model.json"),
)
VEHICLE_CAMPAIGN = "vehicle-v2-execution-20261213"
VEHICLE_SUITES = (
    ("mission", "experiments/vehicle_v2/run_mission_contract.py", "mission_contract.json"),
    ("quantum_source", "experiments/vehicle_v2/run_quantum_candidate.py", "quantum_candidate.json"),
    ("trace_latency", "experiments/vehicle_v2/run_trace_candidate.py", "trace_candidate.json"),
    ("tail_refinement", "experiments/vehicle_v2/run_tail_refinement.py", "tail_refinement.json"),
)
VEHICLE_INPUT = "results/response-source-20261213/response_audit.json"
SHELL_CAMPAIGN = "shell-slice-20261222"
SHELL_SUITES = (
    ("shell", "experiments/shell_slice/shell.py", "shell.json"),
    ("slice", "experiments/shell_slice/slice.py", "slice.json"),
    ("cavity", "experiments/shell_slice/cavity.py", "cavity.json"),
)
SHELL_REGISTRATION = "results/shell-slice-20261222/PREREGISTRATION.json"
COLLECTIVE_CAMPAIGN = "collective-100k-20261222"
COLLECTIVE_SUITES = (
    ("collective", "experiments/collective/run.py", "collective.json"),
)
COLLECTIVE_REGISTRATION = "results/collective-100k-20261222/PREREGISTRATION.json"
SIX_CAMPAIGN = "six-20261223"
SIX_SUITES = (("six", "experiments/six/run.py", "six.json"),)
SIX_REGISTRATION = "results/six-20261223/PREREGISTRATION.json"
MATTER_CAMPAIGN = "material-20261223"
MATTER_SUITES = (("material", "experiments/material/run.py", "material.json"),)
MATTER_REGISTRATION = "results/material-20261223/PREREGISTRATION.json"
RESERVOIR_CAMPAIGN = "reservoir-20261224"
RESERVOIR_SUITES = (("reservoir", "experiments/reservoir/run.py", "reservoir.json"),)
RESERVOIR_REGISTRATION = "results/reservoir-20261224/PREREGISTRATION.json"
ANGULAR_CAMPAIGN = "elastic-angular-20261224"
ANGULAR_SUITES = (("angular", "experiments/elastic_angular/run.py", "angular.json"),)
ANGULAR_REGISTRATION = "results/elastic-angular-20261224/PREREGISTRATION.json"
REGISTRATIONS = {SHELL_CAMPAIGN: SHELL_REGISTRATION, COLLECTIVE_CAMPAIGN: COLLECTIVE_REGISTRATION,
                 SIX_CAMPAIGN: SIX_REGISTRATION, MATTER_CAMPAIGN: MATTER_REGISTRATION,
                 RESERVOIR_CAMPAIGN: RESERVOIR_REGISTRATION, ANGULAR_CAMPAIGN: ANGULAR_REGISTRATION}
STOP_FILES = ("STOP", "STOP_RESEARCH", "STOP_SWG")
MAX_SUITE_SECONDS = 30
MAX_RESERVOIR_SECONDS = 60
MAX_ANGULAR_SECONDS = 60
MAX_RESPONSE_SOURCE_SECONDS = 120
MAX_LEDGER_BYTES = 64 * 1024
MAX_SOURCE_BYTES = 1024 * 1024
MAX_RESULT_BYTES = 16 * 1024 * 1024


class Rejected(ValueError):
    """A preflight guard or bounded local-file validation failed."""


class Stopped(RuntimeError):
    """An explicit stop signal was observed."""


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def check_stop(root):
    if os.environ.get("SWG_STOP") == "1" or any(
        (root / name).exists() or (root / name).is_symlink() for name in STOP_FILES
    ):
        raise Stopped("Stopped by SWG_STOP=1 or a repository-root stop file")


def output_path(root, output_dir):
    if not isinstance(output_dir, str) or not re.fullmatch(r"run-output/[A-Za-z0-9][A-Za-z0-9_-]{0,63}", output_dir):
        raise Rejected("--output-dir must be run-output/<new-simple-name>; use letters, digits, '-' or '_'")
    target = root / output_dir
    if target.exists() or target.is_symlink():
        raise Rejected("Output path already exists; existing outputs are never overwritten")
    return target


def read_bounded(path, limit):
    if path.is_symlink() or not stat.S_ISREG(path.stat().st_mode):
        raise Rejected("Expected a regular, non-symlink local file")
    with path.open("rb") as handle:
        raw = handle.read(limit + 1)
    if len(raw) > limit:
        raise Rejected("Local file exceeds the bounded-read limit")
    return raw


def campaign_suites(campaign):
    if campaign == "initial":
        return SUITES
    if campaign == NEW_CAMPAIGN:
        return RESPONSE_SOURCE_SUITES
    if campaign == VEHICLE_CAMPAIGN:
        return VEHICLE_SUITES
    if campaign == SHELL_CAMPAIGN:
        return SHELL_SUITES
    if campaign == COLLECTIVE_CAMPAIGN:
        return COLLECTIVE_SUITES
    if campaign == SIX_CAMPAIGN:
        return SIX_SUITES
    if campaign == MATTER_CAMPAIGN:
        return MATTER_SUITES
    if campaign == RESERVOIR_CAMPAIGN:
        return RESERVOIR_SUITES
    if campaign == ANGULAR_CAMPAIGN:
        return ANGULAR_SUITES
    raise Rejected("Unknown campaign; output names cannot create a new scientific budget")


def code_snapshot(root, campaign="initial"):
    """Hash the fixed entrypoints, their local Python helpers, and this wrapper."""
    suites = campaign_suites(campaign)
    paths = {root / "scripts/reproduce.py", *(root / item[1] for item in suites)}
    folders = {"initial": ("trace", "quantum"), NEW_CAMPAIGN: ("response", "source"),
               VEHICLE_CAMPAIGN: ("vehicle_v2",), SHELL_CAMPAIGN: ("shell_slice",),
               COLLECTIVE_CAMPAIGN: ("collective",), SIX_CAMPAIGN: ("six",),
               MATTER_CAMPAIGN: ("material",), RESERVOIR_CAMPAIGN: ("reservoir",),
               ANGULAR_CAMPAIGN: ("elastic_angular", "elastic", "angular")}[campaign]
    if campaign == VEHICLE_CAMPAIGN:
        paths.add(root / VEHICLE_INPUT)
    for folder in folders:
        directory = root / "experiments" / folder
        paths.update(directory.glob("*.py"))
        if campaign != "initial":
            paths.update(directory.glob("*.json"))
            paths.update((directory / "data").glob("*.npz"))
    entries = []
    try:
        for path in sorted(paths):
            path.resolve(strict=True).relative_to(root)
            raw = read_bounded(path, MAX_SOURCE_BYTES)
            entries.append({"path": path.relative_to(root).as_posix(), "sha256": hashlib.sha256(raw).hexdigest()})
    except (OSError, ValueError, RuntimeError) as error:
        raise Rejected("Required local baseline code is missing, oversized or outside the checkout") from error
    digest = hashlib.sha256(json.dumps(entries, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    return digest, entries


@contextmanager
def checkout_lock(run_root):
    """O_EXCL lock. Release only this exact inode; never clear another lock."""
    lock = run_root / ".reproduce.lock"
    try:
        descriptor = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as error:
        raise Rejected("Checkout lock already exists; inspect its owner or stale state manually. It was not removed") from error
    owned = os.fstat(descriptor)
    try:
        payload = json.dumps({"pid": os.getpid(), "created_at": now()}).encode() + b"\n"
        os.write(descriptor, payload)
        os.fsync(descriptor)
        yield
    finally:
        try:
            current = lock.lstat()
            if (current.st_dev, current.st_ino) == (owned.st_dev, owned.st_ino):
                lock.unlink()
        except FileNotFoundError:
            pass
        finally:
            os.close(descriptor)


def load_ledger(run_root):
    path = run_root / "attempts.json"
    if not path.exists() and not path.is_symlink():
        return {"schema_version": 1, "attempts": []}
    try:
        ledger = json.loads(read_bounded(path, MAX_LEDGER_BYTES).decode("utf-8"))
        if not isinstance(ledger, dict) or set(ledger) != {"schema_version", "attempts"} or type(ledger["schema_version"]) is not int or ledger["schema_version"] != 1:
            raise ValueError("bad header")
        attempts = ledger["attempts"]
        if not isinstance(attempts, list) or len(attempts) > 2:
            raise ValueError("bad attempt count")
        for index, attempt in enumerate(attempts, 1):
            if not isinstance(attempt, dict) or type(attempt.get("attempt")) is not int or attempt.get("attempt") != index:
                raise ValueError("bad sequence")
            if not re.fullmatch(r"[a-f0-9]{64}", attempt.get("code_digest", "")):
                raise ValueError("bad code digest")
            if attempt.get("status") not in {"running", "succeeded", "failed", "stopped", "interrupted"}:
                raise ValueError("bad state")
            code = attempt.get("exit_code")
            if attempt["status"] == "running":
                if code is not None:
                    raise ValueError("bad running outcome")
            elif type(code) is not int or (attempt["status"] == "succeeded") != (code == 0):
                raise ValueError("bad terminal outcome")
        return ledger
    except (OSError, UnicodeError, json.JSONDecodeError, TypeError, ValueError) as error:
        raise Rejected("Attempt ledger is malformed or unreadable; do not reset it to obtain a new budget") from error


def save_ledger(run_root, ledger):
    """Atomically replace only the known ledger while holding the checkout lock."""
    target = run_root / "attempts.json"
    if target.is_symlink():
        raise Rejected("Refusing a symlink attempt ledger")
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", prefix=".attempts-", suffix=".tmp", dir=run_root, delete=False) as handle:
            temporary = Path(handle.name)
            json.dump(ledger, handle, indent=2, allow_nan=False)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, target)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()


def admit_attempt(ledger, digest, repair_reason):
    attempts = ledger["attempts"]
    if any(attempt["status"] == "succeeded" for attempt in attempts):
        raise Rejected("A successful reproduction already closed this checkout's run budget")
    if len(attempts) >= 2:
        raise Rejected("Attempt budget exhausted: one initial attempt and one corrective attempt")
    if not attempts:
        if repair_reason is not None:
            raise Rejected("--repair-reason is only for the single corrective attempt")
        return
    previous = attempts[-1]
    if previous["status"] == "running" or type(previous["exit_code"]) is not int or previous["exit_code"] == 0:
        raise Rejected("Corrective attempt requires a recorded nonzero prior outcome; uncertain/running attempts block")
    if previous["code_digest"] == digest:
        raise Rejected("Corrective attempt requires changed baseline/wrapper code, not just a new output name")
    if not isinstance(repair_reason, str) or not repair_reason.strip() or len(repair_reason) > 500:
        raise Rejected("Corrective attempt requires --repair-reason with 1..500 nonblank characters")


def stop_process(process):
    if process.poll() is not None:
        return
    if os.name == "posix":
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    else:
        process.kill()
    process.wait()


def execute_suite(root, destination, suite, timeout_seconds):
    name, script, result_name = suite
    result = destination / result_name
    stdout_path = destination / f"{name}.stdout.log"
    stderr_path = destination / f"{name}.stderr.log"
    # Do not forward arbitrary operator environment variables to calculation children.
    # This is defense in depth; the checkout still requires runtime isolation.
    environment = {"PATH": os.defpath, "PYTHONDONTWRITEBYTECODE": "1",
                   "PYTHONNOUSERSITE": "1", "PYTHONHASHSEED": "0", "PYTHONUTF8": "1"}
    if os.name == "nt" and "SystemRoot" in os.environ:
        environment["SystemRoot"] = os.environ["SystemRoot"]
    command = [sys.executable, "-B", script, "--output", result.relative_to(root).as_posix()]
    started = time.monotonic()
    outcome = {"name": name, "script": script, "output": result.relative_to(root).as_posix(), "status": "failed", "exit_code": 1,
               "timeout_seconds": timeout_seconds}
    process = None
    with stdout_path.open("xb") as stdout, stderr_path.open("xb") as stderr:
        try:
            process = subprocess.Popen(command, cwd=root, env=environment, stdin=subprocess.DEVNULL,
                                       stdout=stdout, stderr=stderr, start_new_session=(os.name == "posix"))
            try:
                code = process.wait(timeout=timeout_seconds)
            except subprocess.TimeoutExpired:
                stop_process(process)
                outcome.update(status="timeout", exit_code=124)
            else:
                outcome["exit_code"] = code
                outcome["status"] = "succeeded" if code == 0 else "failed"
                if code == 0:
                    try:
                        raw = read_bounded(result, MAX_RESULT_BYTES)
                        if not raw:
                            raise Rejected("Empty output")
                        outcome["output_sha256"] = hashlib.sha256(raw).hexdigest()
                    except (OSError, Rejected):
                        outcome.update(status="missing_or_invalid_output", exit_code=1)
        except KeyboardInterrupt:
            if process is not None:
                stop_process(process)
            raise
        except OSError:
            if process is not None:
                stop_process(process)
            outcome.update(status="process_error", exit_code=1)
    outcome["duration_seconds"] = round(time.monotonic() - started, 6)
    return outcome


def reproduce(root, output_dir, repair_reason=None, timeout_seconds=None, campaign="initial"):
    """Run fixed suites once. timeout_seconds is injectable for fast fixture tests."""
    root = Path(root).resolve(strict=True)
    suites = campaign_suites(campaign)
    limit = MAX_SUITE_SECONDS if campaign in ("initial", *REGISTRATIONS) else MAX_RESPONSE_SOURCE_SECONDS
    if campaign == RESERVOIR_CAMPAIGN:
        limit = MAX_RESERVOIR_SECONDS
    if campaign == ANGULAR_CAMPAIGN:
        limit = MAX_ANGULAR_SECONDS
    if timeout_seconds is None:
        timeout_seconds = limit
    if not 0 < timeout_seconds <= limit:
        raise Rejected(f"Per-suite timeout must be greater than zero and at most {limit} seconds")
    check_stop(root)
    destination = output_path(root, output_dir)
    run_root = root / "run-output"
    if run_root.is_symlink():
        raise Rejected("run-output must be a real directory in this checkout")
    run_root.mkdir(mode=0o700, exist_ok=True)
    with checkout_lock(run_root):
        check_stop(root)
        destination = output_path(root, output_dir)
        ledger_root = run_root if campaign == "initial" else run_root / ("campaign-" + campaign)
        if ledger_root.is_symlink():
            raise Rejected("Campaign ledger directory must not be a symlink")
        ledger_root.mkdir(mode=0o700, exist_ok=True)
        digest, files = code_snapshot(root, campaign)
        if campaign in REGISTRATIONS:
            path = REGISTRATIONS[campaign]
            registration = json.loads(read_bounded(root / path, MAX_LEDGER_BYTES))
            if (not isinstance(registration, dict) or registration.get("campaign") != campaign
                    or registration.get("scientific_code_digest") != digest
                    or registration.get("code_and_input_files") != files):
                raise Rejected("Source or protocol differs from the registered campaign")
        ledger = load_ledger(ledger_root)
        admit_attempt(ledger, digest, repair_reason)
        destination.mkdir(mode=0o700)
        attempt = {"attempt": len(ledger["attempts"]) + 1, "output_dir": output_dir,
                   "started_at": now(), "finished_at": None, "status": "running", "exit_code": None,
                   "code_digest": digest, "code_files": files, "repair_reason": repair_reason,
                   "campaign": campaign, "per_suite_timeout_seconds": timeout_seconds, "suites": []}
        ledger["attempts"].append(attempt)
        save_ledger(ledger_root, ledger)
        try:
            for suite in suites:
                check_stop(root)
                if code_snapshot(root, campaign)[0] != digest:
                    raise Rejected("Baseline code changed during reproduction; mixed-version execution stopped")
                scoped_timeout = timeout_seconds
                if campaign == NEW_CAMPAIGN:
                    scoped_timeout = min(timeout_seconds, {"controls":30,"response":120,"source":60}[suite[0]])
                elif campaign == VEHICLE_CAMPAIGN:
                    scoped_timeout = min(timeout_seconds, {"mission":30,"quantum_source":30,
                        "trace_latency":30,"tail_refinement":120}[suite[0]])
                outcome = execute_suite(root, destination, suite, scoped_timeout)
                attempt["suites"].append(outcome)
                save_ledger(ledger_root, ledger)
                if outcome["exit_code"] != 0:
                    attempt.update(status="failed", exit_code=outcome["exit_code"])
                    attempt["failure_reason"] = f"{outcome['name']}: {outcome['status']}; inspect retained suite logs"
                    break
            else:
                check_stop(root)
                if code_snapshot(root, campaign)[0] != digest:
                    raise Rejected("Baseline code changed during reproduction")
                attempt.update(status="succeeded", exit_code=0)
        except Stopped as error:
            attempt.update(status="stopped", exit_code=130)
            attempt["failure_reason"] = str(error)
        except KeyboardInterrupt:
            attempt.update(status="interrupted", exit_code=130)
            attempt["failure_reason"] = "Interrupted; no automatic continuation"
        except (OSError, Rejected) as error:
            attempt.update(status="failed", exit_code=1)
            attempt["failure_reason"] = str(error)
        finally:
            attempt["finished_at"] = now()
            save_ledger(ledger_root, ledger)
            # New directory and exclusive creation preserve every prior run.
            with (destination / "run_receipt.json").open("x", encoding="utf-8") as handle:
                json.dump(attempt, handle, indent=2, allow_nan=False)
                handle.write("\n")
        return attempt


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", required=True, help="Required new path: run-output/<simple-name>")
    parser.add_argument("--repair-reason", help="Only for one corrective attempt after failed execution and changed code")
    parser.add_argument("--campaign", choices=("initial", NEW_CAMPAIGN, VEHICLE_CAMPAIGN, *REGISTRATIONS), default="initial",
                        help="Fixed separate scientific scope; never a way to restart a held historical run")
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parents[1]
    try:
        outcome = reproduce(root, args.output_dir, args.repair_reason, campaign=args.campaign)
    except Stopped as error:
        print(json.dumps({"started": False, "error": str(error)}), file=sys.stderr)
        return 130
    except (OSError, Rejected) as error:
        print(json.dumps({"status": "blocked_or_incomplete", "error": str(error),
                          "inspect_ledger": "run-output/attempts.json"}), file=sys.stderr)
        return 2
    print(json.dumps({"attempt": outcome["attempt"], "status": outcome["status"], "exit_code": outcome["exit_code"],
                      "output_dir": outcome["output_dir"], "receipt": outcome["output_dir"] + "/run_receipt.json"}, indent=2))
    return 0 if outcome["exit_code"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
