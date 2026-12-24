#!/usr/bin/env python3
"""Read-only evidence validation; imports only the publication validator.

No scientific runner is imported, invoked, or reimplemented. Mutation tests
replace validator reads in memory and leave all reviewed files unchanged.
"""
from __future__ import annotations

import argparse
from collections import Counter
from contextlib import redirect_stdout, redirect_stderr
import copy
from datetime import datetime
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import sys
from unittest.mock import patch

sys.dont_write_bytecode = True
CAMPAIGN = "vehicle-v2-execution-20261213"
DIRECTORY = "results/" + CAMPAIGN
SUITES = ["mission", "quantum_source", "trace_latency", "tail_refinement"]
OUTPUTS = ["mission_contract.json", "quantum_candidate.json", "trace_candidate.json", "tail_refinement.json"]
FALSE_FIELDS = {
    OUTPUTS[0]: {"physical_ftl_demonstrated"},
    OUTPUTS[1]: {"physical_FTL_demonstrated", "complete_apparatus_source", "new_anomaly_demonstrated",
                 "physical_measurements_performed", "independent_external_replication_performed",
                 "geometry_is_material_cavity"},
    OUTPUTS[2]: {"physical_ftl_demonstrated", "independent_physical_replication",
                 "laboratory_experiment", "physical_trace_clock_calibration"},
    OUTPUTS[3]: {"physical_ftl_demonstrated", "complete_integral_certificate", "old_campaign_replayed",
                 "additional_band_integrated", "full_current_moment_certified",
                 "relative_to_true_full_moment_certified", "physical_reflection_lower_bound_claimed"},
}


def sha_bytes(raw):
    return hashlib.sha256(raw).hexdigest()


def timestamp(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def walk_fields(value, prefix=""):
    if isinstance(value, dict):
        for key, child in value.items():
            path = prefix + "/" + key
            yield path, key, child
            yield from walk_fields(child, path)
    elif isinstance(value, list):
        for i, child in enumerate(value):
            yield from walk_fields(child, prefix + "/" + str(i))


def verify(root, external_path):
    checks, mutations = [], []
    def check(name, passed, **details):
        checks.append({"name": name, "passed": bool(passed), **details})
    def raw(relative):
        path = (root / relative).resolve(strict=True)
        path.relative_to(root)
        return path.read_bytes()
    def load(relative):
        return json.loads(raw(relative))
    receipt = load(DIRECTORY + "/run_receipt.json")
    prereg = load(DIRECTORY + "/PREREGISTRATION.json")
    outputs = {name: load(DIRECTORY + "/" + name) for name in OUTPUTS}
    current_files = {row["path"] for row in receipt["code_files"]}
    current_files.update(DIRECTORY + "/" + name for name in OUTPUTS)
    current_files.update({DIRECTORY + "/run_receipt.json", DIRECTORY + "/PREREGISTRATION.json",
                          DIRECTORY + "/attempts.json", "scripts/validate_program.py",
                          "run-output/attempts.json", "run-output/campaign-response-source-20261213/attempts.json",
                          "run-output/campaign-" + CAMPAIGN + "/attempts.json"})
    current_files.update(str(p.relative_to(root)) for p in (root / "findings").glob("SWG-F-*.json"))
    before = {name: sha_bytes(raw(name)) for name in sorted(current_files)}

    check("campaign_identity", receipt["campaign"] == prereg["campaign"] == CAMPAIGN)
    check("single_successful_first_attempt", receipt["attempt"] == 1 and receipt["repair_reason"] is None
          and receipt["status"] == "succeeded" and receipt["exit_code"] == 0)
    check("exact_four_suite_order", [s["name"] for s in receipt["suites"]] == SUITES)
    check("exact_preregistered_input_snapshot", receipt["code_files"] == prereg["code_and_input_files"]
          and len(receipt["code_files"]) == len({r["path"] for r in receipt["code_files"]}) == 10)
    canonical = json.dumps(receipt["code_files"], sort_keys=True, separators=(",", ":")).encode()
    check("canonical_snapshot_digest", sha_bytes(canonical) == receipt["code_digest"]
          == prereg["scientific_code_digest"])
    check("local_preregistration_precedes_execution", prereg["status_at_registration"] == "NOT_RUN"
          and timestamp(prereg["registered_at"]) < timestamp(receipt["started_at"]))
    for row in receipt["code_files"]:
        check("source_or_input_byte_hash:" + row["path"], sha_bytes(raw(row["path"])) == row["sha256"])
    for declared, actual, output in zip(prereg["suites"], receipt["suites"], OUTPUTS):
        check("suite_contract:" + actual["name"], declared["name"] == actual["name"]
              and declared["script"] == actual["script"]
              and declared["output"] == Path(actual["output"]).name == output
              and declared["maximum_seconds"] == actual["timeout_seconds"]
              and 0 <= actual["duration_seconds"] <= actual["timeout_seconds"]
              and actual["status"] == "succeeded" and actual["exit_code"] == 0)
        check("output_byte_hash:" + output,
              sha_bytes(raw(DIRECTORY + "/" + output)) == actual["output_sha256"]
              and raw(DIRECTORY + "/" + output) == raw(actual["output"]))
    check("published_receipt_equals_original", raw(DIRECTORY + "/run_receipt.json")
          == raw(receipt["output_dir"] + "/run_receipt.json"))
    new_live = "run-output/campaign-" + CAMPAIGN + "/attempts.json"
    ledger = load(new_live)
    check("one_closed_vehicle_attempt", ledger["attempts"] == [receipt]
          and raw(new_live) == raw(DIRECTORY + "/attempts.json"))
    historical = {
        "run-output/attempts.json": "results/response-source-20261213/initial_attempts_preserved.json",
        "run-output/campaign-response-source-20261213/attempts.json": "results/response-source-20261213/attempts.json",
    }
    for live, archived in historical.items():
        old = load(live)
        check("historical_ledger_unchanged_closed:" + live,
              sha_bytes(raw(live)) == prereg["historical_ledgers"][live]
              and raw(live) == raw(archived) and len(old["attempts"]) == 1
              and old["attempts"][0]["status"] == "succeeded" and old["attempts"][0]["exit_code"] == 0)
    for name, digest in prereg["review_files"].items():
        path = "reviews/" + CAMPAIGN + "/" + name
        check("preregistered_review_hash:" + name, sha_bytes(raw(path)) == digest)

    external_raw = external_path.read_bytes()
    external = json.loads(external_raw)
    comment = external["comment"]
    check("external_comment_created_before_local_execution", timestamp(comment["created_at"])
          == timestamp(comment["updated_at"]) < timestamp(receipt["started_at"])
          and receipt["code_digest"] in comment["body"]
          and external["commit"]["sha"] in comment["body"])
    check("preregistration_matches_pinned_public_commit_bytes",
          external["preregistration"]["content_utf8"].encode("utf-8") == raw(DIRECTORY + "/PREREGISTRATION.json"))

    claim_counts = {}
    for name, fields in FALSE_FIELDS.items():
        nodes = [(p, k, v) for p, k, v in walk_fields(outputs[name]) if k in fields]
        counts = Counter(k for _, k, _ in nodes)
        claim_counts[name] = dict(sorted(counts.items()))
        check("all_scoped_false_claim_fields:" + name,
              set(counts) == fields and all(value is False for _, _, value in nodes),
              field_count=len(nodes), counterexamples=[p for p, _, value in nodes if value is not False])
    check("all_tail_witness_claims_present", claim_counts[OUTPUTS[3]]["physical_reflection_lower_bound_claimed"] == 432
          and claim_counts[OUTPUTS[3]]["additional_band_integrated"] == 9
          and claim_counts[OUTPUTS[3]]["full_current_moment_certified"] == 9
          and claim_counts[OUTPUTS[3]]["relative_to_true_full_moment_certified"] == 9)
    check("all_mission_record_claims_present", claim_counts[OUTPUTS[0]]["physical_ftl_demonstrated"] == 16)
    check("no_extra_scattering_or_grid_integration", outputs[OUTPUTS[3]]["scattering_runs"] == 0
          and outputs[OUTPUTS[3]]["cached_gamma_reintegrations"] == 0)

    validator_path = root / "scripts/validate_program.py"
    spec = importlib.util.spec_from_file_location("publication_validator_only", validator_path)
    validator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(validator)
    real_sha, real_load = validator.sha, validator.load

    def invoke(sha_override=None, load_override=None):
        stdout, stderr = io.StringIO(), io.StringIO()
        def altered_sha(relative):
            if sha_override and relative == sha_override:
                return sha_bytes(raw(relative) + b"\n")
            return real_sha(relative)
        def altered_load(relative):
            if load_override and relative == load_override[0]:
                return copy.deepcopy(load_override[1])
            return real_load(relative)
        with patch.object(validator, "sha", side_effect=altered_sha), patch.object(validator, "load", side_effect=altered_load), redirect_stdout(stdout), redirect_stderr(stderr):
            try:
                code = validator.main()
            except Exception as error:
                return {"rejected": True, "error_type": type(error).__name__, "reason": str(error)}
        return {"rejected": False, "exit_code": code, "stdout": stdout.getvalue(), "stderr": stderr.getvalue()}

    baseline = invoke()
    check("actual_output_programme_validator", not baseline["rejected"] and baseline.get("exit_code") == 0)
    if not baseline["rejected"]:
        baseline["parsed_report"] = json.loads(baseline["stdout"])

    def negative(name, expected, **kwargs):
        result = invoke(**kwargs)
        good = result["rejected"] and result.get("error_type") == "ValueError" and expected in result.get("reason", "")
        mutations.append({"name": name, "passed": good, "method": "in_memory_read_override_only", "observed": result})

    if not baseline["rejected"] and baseline.get("exit_code") == 0:
        for name in OUTPUTS:
            negative("alter_output_bytes:" + name, "Published output differs from execution",
                     sha_override=DIRECTORY + "/" + name)
        for row in receipt["code_files"]:
            expected = "Published output differs from execution" if row["path"].startswith("results/") else "Receipt source hash mismatch"
            negative("alter_source_or_input_bytes:" + row["path"], expected, sha_override=row["path"])
        for i, suite in enumerate(SUITES):
            missing = copy.deepcopy(receipt)
            del missing["suites"][i]
            negative("missing_suite:" + suite, "Missing or reordered vehicle suite",
                     load_override=(DIRECTORY + "/run_receipt.json", missing))
            failed = copy.deepcopy(receipt)
            failed["suites"][i].update(status="failed", exit_code=7)
            negative("failed_suite:" + suite, "Suite did not succeed",
                     load_override=(DIRECTORY + "/run_receipt.json", failed))
        wrong = copy.deepcopy(receipt)
        wrong["campaign"] = "unregistered-campaign"
        negative("wrong_campaign_identity", "Wrong vehicle campaign identity", load_override=(DIRECTORY + "/run_receipt.json", wrong))
        reordered = copy.deepcopy(receipt)
        reordered["suites"][0], reordered["suites"][1] = reordered["suites"][1], reordered["suites"][0]
        negative("reordered_suites", "Missing or reordered vehicle suite", load_override=(DIRECTORY + "/run_receipt.json", reordered))
        semantic = [
            (OUTPUTS[0], "physical_ftl_demonstrated", "Invalid mission physical claim"),
            (OUTPUTS[1], "physical_FTL_demonstrated", "Quantum source screen overstates physical result"),
            (OUTPUTS[2], "physical_ftl_demonstrated", "Trace screen overstates physical result"),
            (OUTPUTS[3], "physical_ftl_demonstrated", "Tail refinement exceeds its proof scope"),
            (OUTPUTS[1], "complete_apparatus_source", "Quantum source screen overstates physical result"),
            (OUTPUTS[3], "complete_integral_certificate", "Tail refinement exceeds its proof scope"),
        ]
        for name, key, expected in semantic:
            altered = copy.deepcopy(outputs[name]); altered[key] = True
            negative("promote_false_claim:" + name + ":" + key, expected,
                     load_override=(DIRECTORY + "/" + name, altered))
        altered = copy.deepcopy(outputs[OUTPUTS[0]])
        altered["records"][0]["physical_ftl_demonstrated"] = True
        negative("promote_mission_record_to_physical", "Synthetic mission promoted to physical evidence",
                 load_override=(DIRECTORY + "/" + OUTPUTS[0], altered))
        altered = copy.deepcopy(outputs[OUTPUTS[3]])
        altered["moments"]["1"]["cases"][1]["additional_band_integrated"] = True
        negative("promote_forecast_band_to_completed_integral", "Forecast or partial tail promoted to full integral",
                 load_override=(DIRECTORY + "/" + OUTPUTS[3], altered))
    check("all_32_negative_mutations_rejected", len(mutations) == 32 and all(m["passed"] for m in mutations))
    after = {name: sha_bytes(raw(name)) for name in sorted(current_files)}
    check("all_reviewed_input_bytes_unchanged_by_validation", before == after)
    passed = all(c["passed"] for c in checks) and all(m["passed"] for m in mutations)
    return {
        "review_id": "VEHICLE-V2-POSTRUN-PROVENANCE-01", "status": "PASS" if passed else "FAIL",
        "campaign": CAMPAIGN, "research_runners_executed": 0, "research_modules_imported": 0,
        "scientific_calculations_repeated": 0, "external_physical_replication": False,
        "physical_ftl_demonstrated": False, "complete_integral_certificate": False,
        "checks": checks, "checks_passed": sum(c["passed"] for c in checks), "checks_total": len(checks),
        "negative_mutation_checks": mutations, "negative_mutations_passed": sum(m["passed"] for m in mutations),
        "negative_mutations_total": len(mutations), "claim_field_counts": claim_counts,
        "programme_validator_baseline": baseline, "validator_sha256": before["scripts/validate_program.py"],
        "review_implementation_sha256": sha_bytes(Path(__file__).read_bytes()),
        "external_preregistration_evidence_sha256": sha_bytes(external_raw),
        "external_comment_url": comment["html_url"], "public_comment_created_at": comment["created_at"],
        "public_comment_updated_at": comment["updated_at"], "recorded_run_started_at": receipt["started_at"],
        "preregistered_commit": external["commit"]["sha"], "scientific_code_digest": receipt["code_digest"],
        "reviewed_input_sha256": before,
        "limitations": [
            "Internal AI provenance and software review is not external scientific or laboratory certification.",
            "GitHub comment creation is server-recorded; the scientific receipt timestamp is recorded locally. Commit metadata timestamps alone do not prove publication time.",
            "Mutation tests simulate altered bytes via in-memory SHA and JSON reads, leaving original bytes untouched.",
            "This review checks existing results, provenance and claims. It does not recompute the research models or improve their physical validity."
        ]
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--external-evidence", required=True)
    args = parser.parse_args()
    target = Path(args.output)
    if target.exists() or target.is_symlink():
        raise ValueError("Preserve prior review: output already exists")
    report = verify(Path(args.root).resolve(strict=True), Path(args.external_evidence))
    with target.open("x", encoding="utf-8") as handle:
        json.dump(report, handle, indent=2, allow_nan=False)
        handle.write("\n")
    print(json.dumps({"status": report["status"], "checks_passed": report["checks_passed"],
                      "checks_total": report["checks_total"], "negative_mutations_passed": report["negative_mutations_passed"],
                      "negative_mutations_total": report["negative_mutations_total"], "output": str(target)}))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
