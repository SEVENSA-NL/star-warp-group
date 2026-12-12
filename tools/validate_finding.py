#!/usr/bin/env python3
"""Offline, bounded validation of Star Warp Group finding records.

This program reads JSON and referenced UTF-8 artifacts. It never runs a submitted
command, imports submitted code, follows a URL, or calls a model. Its limited
sensitive-text heuristics are not a complete secret or privacy scanner.
"""

from __future__ import annotations

import argparse
import hashlib
import ipaddress
import json
import re
import stat
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit

MAX_FINDING_BYTES = 256 * 1024
MAX_ARTIFACT_BYTES = 8 * 1024 * 1024
MAX_TOTAL_ARTIFACT_BYTES = 32 * 1024 * 1024
MAX_OUTPUTS = 16
MAX_JSON_DEPTH = 24

CLAIM_LEVELS = {"hypothesis", "toy_model", "numerical_replication", "literature_observation", "physical_observation"}
RESULT_STATUSES = {"positive", "negative", "inconclusive", "replication", "correction", "not_run"}
REVIEW_STATES = {"unreviewed", "reviewed_same_session", "independently_reviewed", "independently_replicated"}
PUBLICATION_STATES = {"unreviewed_public", "reviewed_public"}
SOURCE_STATUSES = {"peer_reviewed", "preprint", "working_paper", "dataset", "documentation", "original_analysis"}
LICENSES = {"CC-BY-4.0", "CC0-1.0", "MIT", "Apache-2.0"}

_SENSITIVE_PATTERNS = (
    ("private-key header", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("GitHub token pattern", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b|\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("API token pattern", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{20,}\b")),
    ("cloud access-key pattern", re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b")),
    ("credential assignment", re.compile(r"(?im)(?:^|[\"'\s])(?:api[_-]?key|access[_-]?token|password|client[_-]?secret)\s*[:=]\s*['\"]?[^\s'\",]{8,}")),
    ("private host path", re.compile(r"/srv/[^/\s]+/(?:audit|secrets|credentials)/|(?i:[a-z]:\\users\\[^\\\s]+)")),
    ("explicit confidential marking", re.compile(r"\b(?:STRICTLY CONFIDENTIAL|DO NOT PUBLISH|PRIVATE CUSTOMER DATA)\b", re.I)),
)
_SECRET_QUERY_KEYS = {"token", "access_token", "api_key", "key", "signature", "sig", "x-amz-signature", "x-amz-credential", "x-goog-signature"}


class ValidationError(ValueError):
    """Invalid finding or unsafe publication input, with no sensitive values echoed."""


def fail(message: str) -> None:
    raise ValidationError(message)


def _object(value, required, location):
    if not isinstance(value, dict):
        fail(f"{location}: expected object")
    if set(value) != set(required):
        fail(f"{location}: missing or unknown fields")


def _string(value, location, maximum=4000):
    if not isinstance(value, str) or not value.strip() or len(value) > maximum:
        fail(f"{location}: expected nonempty string of at most {maximum} characters")
    if any(ord(c) < 32 and c not in "\n\r\t" for c in value):
        fail(f"{location}: invalid control character")
    return value


def _array(value, location, minimum=0, maximum=32):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        fail(f"{location}: expected array with {minimum}..{maximum} items")


def _choice(value, options, location):
    if not isinstance(value, str) or value not in options:
        fail(f"{location}: invalid enum value")


def _sensitive_text(value, location):
    for label, pattern in _SENSITIVE_PATTERNS:
        if pattern.search(value):
            fail(f"{location}: possible sensitive material ({label}); inspect and redact locally")


def _walk(value, depth=0):
    if depth > MAX_JSON_DEPTH:
        fail("record: nesting exceeds limit")
    if isinstance(value, str):
        if "REPLACE_WITH_" in value:
            fail("record: incomplete template placeholder")
        _sensitive_text(value, "record")
    elif isinstance(value, dict):
        for key, child in value.items():
            _sensitive_text(key, "record key")
            _walk(child, depth + 1)
    elif isinstance(value, list):
        for child in value:
            _walk(child, depth + 1)


def _url(value, location):
    _string(value, location, 2048)
    if any(c.isspace() for c in value) or "\\" in value:
        fail(f"{location}: malformed URL")
    try:
        parts = urlsplit(value)
        hostname = parts.hostname
        port = parts.port
    except ValueError:
        fail(f"{location}: malformed URL")
    if parts.scheme != "https" or not hostname or parts.username is not None or parts.password is not None:
        fail(f"{location}: require public HTTPS URL without embedded credentials")
    if port is not None and not 1 <= port <= 65535:
        fail(f"{location}: invalid port")
    if hostname == "localhost" or hostname.endswith((".localhost", ".local", ".internal")):
        fail(f"{location}: local host is not a public source")
    try:
        address = ipaddress.ip_address(hostname)
    except ValueError:
        try:
            encoded = hostname.encode("idna").decode("ascii")
        except UnicodeError:
            fail(f"{location}: invalid hostname")
        if "." not in encoded or not re.fullmatch(r"[A-Za-z0-9.-]+", encoded):
            fail(f"{location}: invalid public hostname")
    else:
        if not address.is_global:
            fail(f"{location}: nonpublic IP address is not a public source")
    if any(key.lower() in _SECRET_QUERY_KEYS for key, _ in parse_qsl(parts.query, keep_blank_values=True)):
        fail(f"{location}: credential-bearing or signed query is not publishable")


def _relative_artifact_path(value, location):
    _string(value, location, 400)
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]*", value):
        fail(f"{location}: require a simple repository-relative POSIX path")
    if any(part in {"", ".", ".."} for part in value.split("/")):
        fail(f"{location}: path traversal or empty path segment")
    if any(part in {".git", ".ssh", ".env"} or part.startswith(".env.") for part in value.split("/")):
        fail(f"{location}: private configuration path is not a research artifact")


def _read_bounded(path, limit, location):
    try:
        # Refuse non-regular objects before opening (e.g. a FIFO that could block).
        if not stat.S_ISREG(path.stat().st_mode):
            fail(f"{location}: expected regular file")
        with path.open("rb") as handle:
            raw = handle.read(limit + 1)
    except OSError:
        fail(f"{location}: file is missing or unreadable")
    if len(raw) > limit:
        fail(f"{location}: file exceeds {limit} byte limit")
    return raw


def _unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            fail("record: duplicate JSON key")
        result[key] = value
    return result


def _reject_constant(_):
    fail("record: non-finite JSON numbers are not allowed")


def validate_record(record, artifact_root):
    """Validate already parsed data and hash bounded local artifacts. Return a receipt."""
    _walk(record)
    _object(record, {
        "schema_version", "finding_id", "title", "created_at", "author", "claim_level", "result_status",
        "method", "sources", "outputs", "limitations", "independent_review", "publication", "physical_ftl_demonstrated",
    }, "record")
    if record["schema_version"] != "1.0":
        fail("schema_version: unsupported version")
    if not isinstance(record["finding_id"], str) or not re.fullmatch(r"SWG-F-[0-9]{4,8}", record["finding_id"]):
        fail("finding_id: expected SWG-F- followed by 4..8 digits")
    _string(record["title"], "title", 160)
    created = _string(record["created_at"], "created_at", 30)
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", created):
        fail("created_at: require UTC timestamp YYYY-MM-DDTHH:MM:SSZ")
    try:
        datetime.strptime(created, "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        fail("created_at: invalid calendar timestamp")
    author = record["author"]
    _object(author, {"display_name", "agent", "human_responsible"}, "author")
    _string(author["display_name"], "author.display_name", 200)
    _string(author["human_responsible"], "author.human_responsible", 200)
    if type(author["agent"]) is not bool:
        fail("author.agent: expected boolean")
    _choice(record["claim_level"], CLAIM_LEVELS, "claim_level")
    _choice(record["result_status"], RESULT_STATUSES, "result_status")
    if record["physical_ftl_demonstrated"] is not False:
        fail("physical_ftl_demonstrated: schema v1 cannot certify physical FTL")

    method = record["method"]
    _object(method, {"summary", "command", "environment", "execution_status"}, "method")
    _string(method["summary"], "method.summary", 8000)
    _string(method["command"], "method.command", 2000)
    _string(method["environment"], "method.environment", 2000)
    _choice(method["execution_status"], {"executed", "not_executed"}, "method.execution_status")
    if record["claim_level"] in {"numerical_replication", "physical_observation"} and method["execution_status"] != "executed":
        fail("method: numerical replication and physical observation require executed status")
    if record["result_status"] == "not_run" and method["execution_status"] != "not_executed":
        fail("method: not_run result cannot have executed status")
    if record["result_status"] == "replication" and method["execution_status"] != "executed":
        fail("method: replication result requires executed status")

    _array(record["sources"], "sources", 1, 32)
    for source in record["sources"]:
        _object(source, {"url", "title", "version", "publication_status"}, "source")
        _url(source["url"], "source.url")
        _string(source["title"], "source.title", 500)
        _string(source["version"], "source.version", 300)
        _choice(source["publication_status"], SOURCE_STATUSES, "source.publication_status")

    _array(record["limitations"], "limitations", 1, 32)
    for limitation in record["limitations"]:
        _string(limitation, "limitation", 2000)

    review = record["independent_review"]
    _object(review, {"state", "reviewers", "evidence_urls"}, "independent_review")
    _choice(review["state"], REVIEW_STATES, "independent_review.state")
    _array(review["reviewers"], "reviewers", 0, 10)
    _array(review["evidence_urls"], "review evidence", 0, 16)
    for reviewer in review["reviewers"]:
        _string(reviewer, "reviewer", 200)
    for url in review["evidence_urls"]:
        _url(url, "review evidence URL")
    if review["state"] == "unreviewed":
        if review["reviewers"] or review["evidence_urls"]:
            fail("independent_review: unreviewed record must not claim reviewers or review evidence")
    elif not review["reviewers"] or not review["evidence_urls"]:
        fail("independent_review: reviewed records need identified reviewers and public review evidence")

    publication = record["publication"]
    _object(publication, {"status", "license", "original_contribution_only", "sensitive_data_review", "third_party_fulltext"}, "publication")
    _choice(publication["status"], PUBLICATION_STATES, "publication.status")
    _choice(publication["license"], LICENSES, "publication.license")
    if publication["original_contribution_only"] is not True or publication["third_party_fulltext"] is not False:
        fail("publication: v1 accepts original contribution artifacts, not third-party full texts")
    if publication["sensitive_data_review"] != "completed":
        fail("publication: contributor must complete a local sensitive-data review")
    if publication["status"] == "reviewed_public" and review["state"] == "unreviewed":
        fail("publication: unreviewed finding cannot be labelled reviewed_public")

    _array(record["outputs"], "outputs", 1, MAX_OUTPUTS)
    try:
        root = Path(artifact_root).resolve(strict=True)
    except OSError:
        fail("artifact_root: missing or unreadable")
    if not root.is_dir():
        fail("artifact_root: expected directory")
    total = 0
    seen = set()
    verified = []
    for output in record["outputs"]:
        _object(output, {"path", "sha256", "description"}, "output")
        _relative_artifact_path(output["path"], "output.path")
        if output["path"] in seen:
            fail("outputs: duplicate artifact path")
        seen.add(output["path"])
        digest = output["sha256"]
        if not isinstance(digest, str) or not re.fullmatch(r"[a-f0-9]{64}", digest):
            fail("output.sha256: require lowercase SHA-256 digest")
        _string(output["description"], "output.description", 1000)
        try:
            target = (root / output["path"]).resolve(strict=True)
            target.relative_to(root)
        except (OSError, ValueError, RuntimeError):
            fail("output.path: missing artifact or path escapes artifact root")
        raw = _read_bounded(target, MAX_ARTIFACT_BYTES, "artifact")
        total += len(raw)
        if total > MAX_TOTAL_ARTIFACT_BYTES:
            fail("outputs: total artifact size exceeds limit")
        if hashlib.sha256(raw).hexdigest() != digest:
            fail("output.sha256: artifact checksum mismatch")
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            fail("artifact: schema v1 accepts UTF-8 text artifacts only")
        _sensitive_text(text, "artifact")
        verified.append({"path": output["path"], "sha256": digest, "bytes": len(raw)})
    return {"valid": True, "finding_id": record["finding_id"], "claim_level": record["claim_level"],
            "result_status": record["result_status"], "review_state": review["state"],
            "physical_ftl_demonstrated": False, "artifacts": verified,
            "checks": "format, local checksums, bounded reads, limited sensitive-text heuristics",
            "scientific_validity_certified": False}


def validate_file(path, artifact_root):
    raw = _read_bounded(Path(path), MAX_FINDING_BYTES, "finding")
    try:
        record = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_pairs, parse_constant=_reject_constant)
    except (UnicodeDecodeError, json.JSONDecodeError, RecursionError):
        fail("record: malformed UTF-8 JSON or excessive nesting")
    return validate_record(record, artifact_root)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("finding", type=Path)
    parser.add_argument("--artifact-root", type=Path, default=Path.cwd())
    args = parser.parse_args(argv)
    try:
        receipt = validate_file(args.finding, args.artifact_root)
    except ValidationError as error:
        print(json.dumps({"valid": False, "error": str(error)}), file=sys.stderr)
        return 1
    print(json.dumps(receipt, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
