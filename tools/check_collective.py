"""Audit the archived exchange. No simulator imports, services or writes."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FOLDER = "results/collective-100k-20261222"
OUTPUT = FOLDER + "/collective.json"
SHA = "079b1bf50bcab13731bc38859f1f33f9c9184992b4a24d3fb7331a319376b2ec"


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def read():
    path = ROOT / OUTPUT
    require(not path.is_symlink() and path.is_file() and path.stat().st_size == 901534, "unexpected artifact")
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == SHA, "different output from 970af3cd")
    return json.loads(raw)


def audit_row(pair, row):
    """Check integer witnesses directly. Pair and block numbers start at one."""
    require(type(pair) is int and 1 <= pair <= 50000, "invalid pair")
    require(type(row) is list and len(row) == 2 and
            all(type(n) is int and 0 < n <= 10**9 for n in row), f"bad message {pair}")
    l, u = row
    if pair <= 25000:
        # x = .74 + pair/1250000. Square at both ends of each rounding cell.
        s = 10**9
        rest = (325000-pair)*s*s
        ok = (2*l >= s and (2*l-s)**2*1250000 <= rest < (2*l+2-s)**2*1250000
              and (2*u+s)**2*1250000 <= 25*rest < (2*u+2+s)**2*1250000)
    else:
        # Q=keep/total. Adjacent integer sizes must straddle the target.
        a = 9*(pair-25000)
        keep, total = (250000-a)**3, (250000+a)**3
        safe = keep*(10**12-10**6-1)
        ok = ((l-1)*safe <= total*10**15 < l*safe
              and (u-1)*keep < total*1000 <= u*keep and l >= u)
    require(ok, f"certificate failed for pair {pair}")


def audit(record, block=None):
    require(block is None or (type(block) is int and 1 <= block <= 100), "block must be 1..100")
    blocks = record["blocks"]
    require(len(blocks) == 100 and record["simulated_roles"] == 100000
            and record["accepted_pairs"] == 50000, "incomplete population")
    require(record["physical_measurements"] == 0 and record["physical_ftl_demonstrated"] is False
            and len(record["controls"]) == 10 and all(v is True for v in record["controls"].values()),
            "claim or controls changed")
    for number, item in enumerate(blocks, 1):
        require(type(item["block"]) is int and item["block"] == number and len(item["pairs"]) == 500,
                "missing or reordered block")
        if block is None or block == number:
            for i, row in enumerate(item["pairs"], 1):
                audit_row((number-1)*500+i, row)
    require(record["shell_min_L_U_scaled"] == blocks[49]["pairs"][-1] == [744948974,724744871]
            and record["original_acceleration_inside"] is True, "shell summary")
    require(record["beta_09_sufficient_necessary_mm"] == blocks[-1]["pairs"][-1] == [6859007,6859000]
            and record["beta_09_gap_mm"] == 7 and record["seven_extra_mm_suffice"] is True,
            "clearance summary")
    return 500 if block else 50000


def describe(record, pair):
    n, offset = divmod(pair-1, 500)
    row = record["blocks"][n]["pairs"][offset]
    info = {"block": n+1, "roles": [2*pair-1, 2*pair]}
    if pair <= 25000:
        info.update(x_right=f"{925000+pair}/1250000", min_y_scaled=-row[0], max_y_scaled=row[1], scale=10**9)
    else:
        info.update(beta_right=f"{9*(pair-25000)}/250000", sufficient_mm=row[0], endpoint_floor_mm=row[1])
    return info


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--block", type=int, help="audit one block (1..100)")
    group.add_argument("--agent", type=int, help="audit the block containing ID 1..100000 and show its pair")
    args = parser.parse_args()
    block = args.block
    if args.agent is not None:
        if not 1 <= args.agent <= 100000:
            parser.error("agent must be 1..100000")
        block = 1 + (args.agent-1)//1000
    data = read()
    try:
        count = audit(data, block)
    except ValueError as exc:
        parser.error(str(exc))
    report = {"output_sha256": SHA, "pairs_checked": count, "block": block or "all"}
    if args.agent is not None:
        report["exchange"] = describe(data, (args.agent+1)//2)
    elif block:
        report["first"] = describe(data, (block-1)*500+1)
        report["last"] = describe(data, block*500)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
