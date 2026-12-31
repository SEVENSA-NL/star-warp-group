"""Audit the sealed transfer results without invoking either scientific campaign."""
from fractions import Fraction as Q
import hashlib
import json
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results" / "transfer-20261231"
SOURCE = ROOT / "experiments" / "transfer" / "wall_check.py"
BASE = "9e9379c214cb70c672d89eaa2bab5aef9f9a1225"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class TransferTests(unittest.TestCase):
    def test_free_faces_and_wrong_sign_control(self):
        # Nonzero jumps, shear and displacement. The incorrect stress sign
        # must spoil the identity or this example has no discriminatory power.
        f, a, u, q, w, h = map(Q, ("2/5", "3/4", "1/2", "1/7", "-2/3", "7/9"))
        z = (a+1)*h - 4*q*w/f
        j = a*h - 2*w*(u+2*q)/f
        lhs = 2*f*(a*(z-j)+z-(2*a+1)*h)
        self.assertEqual(lhs, 4*w*(a*u-2*q))
        self.assertNotEqual(lhs, 4*w*(a*u+2*q))

    def test_quadrature_on_cubic(self):
        # Two equal weights at 1/2 ± sqrt(3)/6. Average the powers
        # exactly, retaining the even terms. The fourth moment must differ.
        for n in range(5):
            average = sum(math.comb(n, k)*Q(1, 2)**(n-k)*Q(1, 12)**(k//2)
                          for k in range(0, n+1, 2))
            self.assertEqual(average == Q(1, n+1), n <= 3)

    def verify_case(self, data, expected):
        self.assertEqual(data["case"], expected)
        if "error" in data:
            self.assertFalse(data["consistent"])
            self.assertEqual(data["screen"], "unresolved")
            return False
        orders = list(range(2, 13))
        self.assertEqual(data["orders"], orders)
        bg = data["background"]
        C = bg["compactness"]
        self.assertEqual(len(C), 51)
        self.assertEqual(len(bg["length_squared_scale"]), 51)
        for i, x in enumerate(C):
            self.assertAlmostEqual(x, .01 + i*.365/50, places=14)
        grids = data["grids"]
        self.assertEqual([x["cells"] for x in grids], [16, 32, 64])
        branch = all(x < y for x, y in zip(bg["length_squared_scale"], bg["length_squared_scale"][1:]))
        self.assertEqual(branch, data["increasing_scale"])
        acceptable = (branch and 0 <= bg["max_bc"] < 1e-9 and 0 <= bg["max_rms"] < 1.1e-8
                      and 0 <= grids[-1]["K_defect"] < grids[0]["K_defect"])
        by_grid = []
        for grid in grids:
            table = grid["det_by_C_then_l"]
            self.assertEqual(len(table), len(C))
            self.assertTrue(all(len(row) == len(orders) and all(map(math.isfinite, row))
                                for row in table))
            hits, flags = [], []
            for order, col in zip(orders, zip(*table)):
                for i in range(len(C)-1):
                    if col[i] == 0 or col[i]*col[i+1] < 0 or (i == len(C)-2 and col[i+1] == 0):
                        hits.append((order, C[i], C[i+1]))
                for i in range(1, len(C)-1):
                    if (col[i]*col[i-1] > 0 and col[i]*col[i+1] > 0 and
                            abs(col[i]) < .02*min(abs(col[i-1]), abs(col[i+1]))):
                        flags.append([order, C[i]])
            self.assertEqual(flags, grid["near_zero_flags"])
            acceptable = acceptable and not flags
            roots = grid["crossings"]
            self.assertEqual(len(roots), len(hits))
            by_grid.append([hit[0] for hit in hits])
            for (order, lower, upper), r in zip(hits, roots):
                self.assertEqual(order, r["l"])
                self.assertTrue(lower <= r["lo"] <= r["C"] <= r["hi"] <= upper)
                self.assertLessEqual(r["hi"]-r["lo"], 2.00001e-6)
                acceptable = acceptable and (r["det_lo"]*r["det_hi"] <= 0 and
                                             0 <= r["traction_metric_residual"] < 1e-6)
        same = by_grid[0] == by_grid[1] == by_grid[2]
        self.assertEqual(data["matching_counts"], same)
        drift = max((abs(x["C"]-y["C"]) for x, y in zip(grids[1]["crossings"],
                                                           grids[2]["crossings"])), default=0.) if same else None
        self.assertEqual(drift, data["finest_drift"])
        acceptable = acceptable and same and drift < 1e-4
        self.assertEqual(data["consistent"], acceptable)
        first = min(grids[2]["crossings"], key=lambda x: x["C"], default=None)
        self.assertEqual(first, data["first"])
        self.assertEqual(data["screen"], "unresolved" if not acceptable else
                         "static_mode_detected" if first else "no_sign_change_sampled")
        return acceptable

    def read_phase(self, phase):
        packet = json.loads((OUT / (phase+".json")).read_text(encoding="utf-8"))
        self.assertEqual(packet["source_sha256"], digest(SOURCE))
        self.assertEqual(packet["phase"], phase)
        self.assertEqual(packet["provenance"], BASE)
        self.assertFalse(packet["physical_ftl_demonstrated"])
        return packet

    def test_baseline_against_prior_result(self):
        packet = self.read_phase("reproduce")
        self.assertEqual(len(packet["cases"]), 1)
        w = packet["cases"][0]
        ok = self.verify_case(w, [.8, 0., 1.])
        c = w.get("first")
        agreement = bool(ok and c and c["l"] == 3 and abs(c["C"]-.34076739) <= .0001)
        self.assertEqual(agreement, packet["baseline_agreement"])
        if not agreement:
            self.assertFalse((OUT / "thick.json").exists(), "Follow-up requires agreement")

    def test_follow_up_only_if_admitted(self):
        baseline = self.read_phase("reproduce")
        if not baseline["baseline_agreement"]:
            self.assertFalse((OUT / "thick.json").exists())
            return
        thick = self.read_phase("thick")
        self.assertEqual(thick["baseline_sha256"], digest(OUT / "reproduce.json"))
        cases = [[.60, .2, 1.], [.65, .2, 1.], [.75, .2, 1.], [.65, .2, .89]]
        self.assertEqual(len(thick["cases"]), len(cases))
        for w, expected in zip(thick["cases"], cases):
            self.verify_case(w, expected)

    def test_registration_receipts(self):
        for stage in ("reproduce", "thick"):
            freeze = json.loads((OUT / (stage+"-registration.json")).read_bytes())
            for path, expected in freeze["files"].items():
                self.assertEqual(digest(ROOT / path), expected)
            raw = json.dumps(freeze["files"], sort_keys=True, separators=(",", ":")).encode()
            self.assertEqual(hashlib.sha256(raw).hexdigest(), freeze["digest"])
            receipt, = json.loads((OUT / (stage+"-ledger.json")).read_bytes())["attempts"]
            self.assertEqual(receipt["campaign"], freeze["campaign"])
            self.assertEqual(receipt["code_digest"], freeze["digest"])
            self.assertEqual((receipt["attempt"], receipt["status"], receipt["exit_code"]),
                             (1, "succeeded", 0))
            suite, = receipt["suites"]
            self.assertEqual(suite["output_sha256"], digest(OUT / (stage+".json")))
            self.assertEqual((suite["name"], suite["exit_code"]), (stage, 0))
