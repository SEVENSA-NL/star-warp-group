"""Fixed two-stage extension using scripts/reproduce.py's existing isolation and ledger API.

Run from the root with python3 -m experiments.acoustic.registered STAGE.
Only the operator may admit the pre-registered inputs in an offline checkout.
Never use a published copy or a fresh checkout to repeat a closed campaign.
"""
import argparse
import hashlib
import json
from pathlib import Path
from scripts import reproduce as api

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "results/acoustic-20261231"
PHASES = ("acoustic", "torsion")
FILES = ("scripts/reproduce.py", "experiments/acoustic/acoustic.py",
         "experiments/acoustic/registered.py", "experiments/acoustic/protocol.json",
         "requirements-research.txt", "results/transfer-20261231/thick.json")
INPUT = "results/acoustic-20261231/acoustic.json"
STUDY = {"acoustic": FILES[1], "torsion": "experiments/acoustic/torsion.py"}


def snapshot(stage):
    paths = FILES
    if stage == "torsion":
        paths += (STUDY[stage], INPUT, "results/acoustic-20261231/acoustic-ledger.json")
    result = {}
    for rel in paths:
        path = ROOT / rel
        path.resolve(strict=True).relative_to(ROOT)
        result[rel] = hashlib.sha256(api.read_bounded(path, 8 * api.MAX_SOURCE_BYTES if rel == INPUT else api.MAX_SOURCE_BYTES)).hexdigest()
    return result


def perform(stage, reason=None):
    if stage not in PHASES:
        raise api.Rejected("Invalid stage")
    api.check_stop(ROOT)
    data = ROOT / "run-output"
    if data.is_symlink():
        raise api.Rejected("Unsafe output path")
    data.mkdir(mode=0o700, exist_ok=True)
    with api.checkout_lock(data):
        api.check_stop(ROOT)
        key = "acoustic-20261231-" + stage
        folder = data / ("campaign-" + key)
        if folder.is_symlink():
            raise api.Rejected("Unsafe ledger")
        folder.mkdir(mode=0o700, exist_ok=True)
        if (ART / (stage + "-ledger.json")).exists():
            raise api.Rejected("Already archived")
        ledger = api.load_ledger(folder)
        files = snapshot(stage)
        if stage == "torsion":
            earlier = data / "campaign-acoustic-20261231-acoustic"
            ledger_file = ART / "acoustic-ledger.json"
            if (earlier / "attempts.json").read_bytes() != ledger_file.read_bytes():
                raise api.Rejected("Receipt mismatch")
            first = api.load_ledger(earlier)["attempts"]
            if not first or first[-1]["status"] != "succeeded":
                raise api.Rejected("Missing earlier receipt")
            if first[-1]["suites"][0]["output_sha256"] != files[INPUT]:
                raise api.Rejected("Unverified earlier result")
            prior = json.loads((ROOT / INPUT).read_bytes())
            if (not prior["controls"]["ok"] or prior["source_sha256"] != files[FILES[1]]
                    or not any(c["screen"] == "local_screen_clear" for c in prior["cases"])):
                raise api.Rejected("No eligible case")
        hashes = json.dumps(files, sort_keys=True, separators=(",", ":")).encode()
        digest = hashlib.sha256(hashes).hexdigest()
        freeze = ART / (stage + "-registration.json")
        if json.loads(api.read_bounded(freeze, 16384)) != dict(campaign=key, files=files, digest=digest):
            raise api.Rejected("Inputs differ from registration")
        api.admit_attempt(ledger, digest, reason)
        index = 1 + len(ledger["attempts"])
        dest = api.output_path(ROOT, "run-output/" + key + "-" + str(index))
        dest.mkdir(mode=0o700)
        rec = dict(campaign=key, attempt=index, code_digest=digest, status="running",
                   started_at=api.now(), exit_code=None, suites=[], repair_reason=reason,
                   output_dir=dest.relative_to(ROOT).as_posix())
        ledger["attempts"].append(rec)
        api.save_ledger(folder, ledger)
        try:
            api.check_stop(ROOT)
            suite = api.execute_suite(ROOT, dest, (stage, STUDY[stage], stage+".json"), 600)
            rec["suites"].append(suite)
            api.check_stop(ROOT)
            if snapshot(stage) != files:
                raise api.Rejected("Input drift")
            rec.update(exit_code=suite["exit_code"], status="failed" if suite["exit_code"] else "succeeded")
        except (api.Stopped, KeyboardInterrupt):
            rec.update(status="stopped", exit_code=130)
        except (OSError, api.Rejected) as exc:
            rec.update(status="failed", exit_code=1, failure_reason=str(exc))
        finally:
            if rec["status"] != "running":
                rec["finished_at"] = api.now()
                api.save_ledger(folder, ledger)
        return rec


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=PHASES)
    parser.add_argument("--repair-reason")
    args = parser.parse_args()
    receipt = perform(args.stage, args.repair_reason)
    print(json.dumps(receipt, sort_keys=True))
    raise SystemExit(receipt["exit_code"])
