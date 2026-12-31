"""Read the P1-1 archive. These checks do not integrate a single profile."""
import hashlib
import json
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/acoustic-20261231"
OLD = ROOT / "results/transfer-20261231/thick.json"
STUDY = json.loads((OUT / "acoustic.json").read_bytes())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def permits(a0, a1, b0, b1, coupling, s, shift, sign):
    # Reconstruct the determinant from its endpoints and curvature, then
    # evaluate it at its constrained minimum without calling the study code.
    ends = [sign*(v-shift) for v in (a0, a1, b0, b1, s)]
    if min(ends) < 0:
        return False
    left, right = ends[0]*ends[2], ends[1]*ends[3]
    curve = (a1-a0)*(b1-b0)+coupling**2
    if curve <= 0:
        return True
    z = min(1., max(0., .5+(left-right)/(2*curve)))
    return (1-z)*left+z*right-curve*z*(1-z) >= 0


class AcousticArchive(unittest.TestCase):
    def test_receipt_and_source(self):
        freeze = json.loads((OUT / "acoustic-registration.json").read_bytes())
        attempt, = json.loads((OUT / "acoustic-ledger.json").read_bytes())["attempts"]
        for path, digest in freeze["files"].items():
            self.assertEqual(sha(ROOT / path), digest)
        data = json.dumps(freeze["files"], sort_keys=True, separators=(",", ":")).encode()
        self.assertEqual(freeze["digest"], hashlib.sha256(data).hexdigest())
        self.assertEqual(attempt["campaign"], freeze["campaign"])
        self.assertEqual(attempt["code_digest"], freeze["digest"])
        self.assertEqual((attempt["attempt"], attempt["status"], attempt["exit_code"]),
                         (1, "succeeded", 0))
        suite, = attempt["suites"]
        self.assertEqual(suite["output_sha256"], sha(OUT / "acoustic.json"))
        self.assertEqual(STUDY["source_sha256"], sha(ROOT / "experiments/acoustic/acoustic.py"))
        self.assertEqual(STUDY["archive_sha256"], sha(OLD))
        self.assertFalse(STUDY["physical_ftl_demonstrated"])

    def test_controls_and_path_gates(self):
        ctrl = STUDY["controls"]
        self.assertTrue(ctrl["ok"])
        for x, y in zip(ctrl["relaxed"]+ctrl["indefinite"], [.30375, .81, -.1, 1.1],
                        strict=True):
            self.assertAlmostEqual(x, y, delta=1e-10)
        self.assertLess(ctrl["oblique_error"], 2e-6)
        self.assertFalse(permits(.5, .5, .5, .5, 1.2, .5, 0., 1))
        self.assertFalse(permits(.5, .5, .5, .5, 1.2, .5, 1., -1))
        self.assertEqual(len(STUDY["cases"]), 4)
        limits = (1e-8, 1e-5, 1e-5, 1e-5, 1e-4)
        for case, old in zip(STUDY["cases"], json.loads(OLD.read_bytes())["cases"], strict=True):
            self.assertEqual(case["case"], old["case"])
            self.assertEqual(case["screen"], "local_screen_clear")
            self.assertLess(case["target_hessian_error"], 2e-6)
            bg = old["background"]
            self.assertEqual(len(case["records"]), 51)
            for row, c, scale in zip(case["records"], bg["compactness"],
                                     bg["length_squared_scale"], strict=True):
                self.assertEqual(row["C"], c)
                self.assertTrue(row["consistent"])
                for diff, limit in zip(row["drift"], limits, strict=True):
                    self.assertTrue(0 <= diff < limit)
                self.assertEqual(max(abs(pair[1]-scale) for pair in row["shooting"]),
                                 row["drift"][1])
                a, b, d = row["margins"]
                for x, y, z in zip(a, b, d, strict=True):
                    self.assertTrue(1e-7 < z <= y <= x)
                self.assertEqual(max(abs(y-z) for y, z in zip(b, d)), row["drift"][-1])

    def test_target_states_and_all_angle_bounds(self):
        for case in STUDY["cases"]:
            ratio, nu, speed = case["case"]
            alpha = speed**2
            beta = alpha*nu/(1-nu)
            row, f = case["records"][-1], case["target"]
            self.assertEqual(f["C"], .375)
            self.assertAlmostEqual(4*math.pi*f["B"]**2, row["shooting"][-1][1], places=12)
            self.assertEqual(f["u"][0], 0.)
            self.assertLess(max(abs(f["pr"][0]), abs(f["pr"][-1])), 1e-8)
            self.assertAlmostEqual(2*f["u"][-1]*f["r"][-1]/(f["r"][0]+f["r"][-1]),
                                   .375, delta=1e-8)
            self.assertAlmostEqual(f["lapse"][-1]**2, 1-2*f["u"][-1], places=12)
            low, high = row["margins"][-1][2], 1-row["margins"][-1][3]
            for i in range(257):
                x, r, g, t, n, rho, p, q = (f[k][i] for k in
                                            ("x", "r", "g", "t", "n", "rho", "pr", "pt"))
                self.assertAlmostEqual(x, ratio+(1-ratio)*i/256, places=14)
                self.assertAlmostEqual(t, math.log(r/(x*f["B"])), places=12)
                self.assertAlmostEqual(n, math.exp(-g-2*t), places=12)
                self.assertAlmostEqual(rho/n, 1+beta*(g+2*t)**2/2
                                       +(alpha-beta)*(g*g+2*t*t)/2, places=12)
                self.assertAlmostEqual(p/n, -alpha*g-2*beta*t, places=12)
                self.assertAlmostEqual(q/n, -beta*g-(alpha+beta)*t, places=12)
                self.assertGreater(rho, max(abs(p), abs(q)))
                rr, tt = math.exp(-2*g), math.exp(-2*t)
                radial, hoop = tt*(q-p)/(tt-rr), rr*(q-p)/(tt-rr)
                self.assertAlmostEqual(f["radial2"][i], radial/(rho+q), places=11)
                self.assertAlmostEqual(f["hoop2"][i], n*(alpha-beta)/2/(rho+q), places=11)
                data = (hoop/(rho+p), (n*alpha+p)/(rho+p), (n*alpha+q)/(rho+q),
                        radial/(rho+q), (n*beta+q+hoop)/math.sqrt((rho+p)*(rho+q)),
                        f["hoop2"][i])
                self.assertTrue(permits(*data, low-1e-9, 1))
                self.assertTrue(permits(*data, high+1e-9, -1))
                if i == row["index"][2]:
                    self.assertFalse(permits(*data, low+1e-8, 1))
                if i == row["index"][3]:
                    self.assertFalse(permits(*data, high-1e-8, -1))
