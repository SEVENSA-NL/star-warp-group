"""One ordered exchange between two rule-based agents per design band."""
import argparse
from dataclasses import dataclass
import hashlib
import json
from math import isqrt
import os
from pathlib import Path
import platform

S = 10**9
C, D = 999998999999, 10**12
N = 25000
SIZE = 500
ROOT = Path(__file__).resolve().parents[2]


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def last_true(lo, hi, predicate):
    require(predicate(lo) and not predicate(hi), "invalid search bracket")
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if predicate(mid):
            lo = mid
        else:
            hi = mid
    return lo


@dataclass(frozen=True)
class Agent:
    identifier: int

    @property
    def first(self):
        return self.identifier % 2 == 1

    def propose(self, shell, a, b):
        if shell:  # x=a/b at the band's right edge
            if self.first:
                return (S + isqrt((b-a)*S*S // b)) // 2
            return last_true(0, 2*S, lambda u: (2*u+S)**2*b <= 25*S*S*(b-a))
        # beta=a/b. Sizes below and in the transcript are integer millimetres.
        if self.first:
            return 1000*D*(b+a)**3 // (C*(b-a)**3) + 1
        return 1 + last_true(0, 10**7, lambda n: n*(b-a)**3 < 1000*(b+a)**3)

    def accepts(self, shell, a, b, own, peer):
        if shell:
            # At h=1, U=5L-3. Check both the peer's rounding and joint consistency.
            l, u = (own, peer) if self.first else (peer, own)
            if not 0 <= u - (5*l - 3*S) <= 4:
                return False
            t = 2*peer + (S if self.first else -S)
            target = (25 if self.first else 1)*(b-a)*S*S
            return 0 <= t and t*t*b <= target < (t+2)**2*b
        if self.first:
            return (peer-1)*(b-a)**3 < 1000*(b+a)**3 <= peer*(b-a)**3 and own >= peer
        rhs = 1000*D*(b+a)**3
        return (peer-1)*C*(b-a)**3 <= rhs < peer*C*(b-a)**3 and peer >= own


def exchange(j, seen):
    shell = j < N
    i = j % N + 1
    a, b = (925000+i, 1250000) if shell else (9*i, 250000)
    first, second = Agent(2*j+1), Agent(2*j+2)
    left = first.propose(shell, a, b)
    right = second.propose(shell, a, b)
    require(first.accepts(shell, a, b, left, right), f"role {first.identifier} rejects {right}")
    require(second.accepts(shell, a, b, right, left), f"role {second.identifier} rejects {left}")
    seen.update((first.identifier, second.identifier))
    return [left, right]


def controls():
    # Test fixtures are outside the population and never counted as exchanges.
    p, q = Agent(1), Agent(2)

    def point(shell, a, b):
        return [r.propose(shell, a, b) for r in (p, q)]

    l, u = point(True, 3, 4)
    m, n = point(False, 1, 3)
    return {
        "static": l == u == 750000000,
        "outside": l < 760000000 and u < 760000000,
        "dec_boundary": point(True, 24, 25)[1] == 0,
        "reject_shell_error": not q.accepts(True, 3, 4, u, l+1) and not p.accepts(True, 3, 4, l, u+1),
        "rest": point(False, 0, 1) == [1001, 1000],
        "one_third": [m, n] == [8001, 8000],
        "contact": n*2**3 == 1000*4**3 and n*C*2**3 < 1000*D*4**3,
        "endpoint": point(False, 9, 10)[1] == 6859000,
        "reject_size_error": not q.accepts(False, 1, 3, n, m-1) and not p.accepts(False, 1, 3, m, n-1),
        "coefficient": C == D - 10**6 - 1 and (10**6-2)**2 - 1 > 500000**2
    }


def start():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    protocol = Path(__file__).with_name("protocol.json").read_bytes()
    checks = controls()
    require(all(checks.values()), "invalid control")
    blocks, seen = [], set()
    for start_id in range(0, 2*N, SIZE):
        if os.getenv("SWG_STOP") == "1" or any(
                (ROOT/f).exists() or (ROOT/f).is_symlink() for f in ("STOP", "STOP_RESEARCH", "STOP_SWG")):
            raise SystemExit(130)
        rows = [exchange(j, seen) for j in range(start_id, start_id+SIZE)]
        blocks.append({"block": len(blocks)+1, "pairs": rows})
    require(seen == set(range(1, 4*N+1)), "incomplete population")
    shell = [r for block in blocks[:50] for r in block["pairs"]]
    cavity = [r for block in blocks[50:] for r in block["pairs"]]
    require(len(shell) == len(cavity) == N, "missing band")
    for rows, direction in ((shell, -1), (cavity, 1)):
        require(all(direction*(b-a) >= 0 for row, nxt in zip(rows, rows[1:])
                    for a, b in zip(row, nxt)), "order")
    gap = cavity[-1][0] - cavity[-1][1]
    result = {
        "campaign": json.loads(protocol)["campaign"],
        "protocol_sha256": hashlib.sha256(protocol).hexdigest(),
        "python": platform.python_version(),
        "simulated_roles": len(seen), "accepted_pairs": len(shell)+len(cavity),
        "physical_measurements": 0, "physical_ftl_demonstrated": False,
        "controls": checks, "shell_min_L_U_scaled": shell[-1],
        "original_acceleration_inside": min(shell[-1]) >= S//10000,
        "beta_09_sufficient_necessary_mm": cavity[-1], "beta_09_gap_mm": gap,
        "seven_extra_mm_suffice": gap <= 7,
    }
    # One line per block. A row is retained only after both agents approve.
    with args.output.open("x", encoding="ascii", newline="\n") as out:
        out.write(json.dumps(result, indent=2, allow_nan=False)[:-2])
        out.write(',\n  "blocks": [\n')
        out.write(',\n'.join(json.dumps(b, separators=(',', ':')) for b in blocks))
        out.write('\n  ]\n}\n')


if __name__ == "__main__":
    start()
