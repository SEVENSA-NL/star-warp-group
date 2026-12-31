"""Audit closed P1 stages. No numerical solver is invoked."""
import hashlib
import json
import math
from pathlib import Path
from unittest import TestCase

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/acoustic-20261231"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(key):
    return json.loads((OUT/(key+".json")).read_bytes())


class Torsion(TestCase):
    def test_receipt_chain(self):
        for stage in ["acoustic", "torsion"]:
            receipt, = read(stage+"-ledger")["attempts"]
            freeze = read(stage+"-registration")
            raw = json.dumps(freeze["files"], sort_keys=True, separators=(",", ":")).encode()
            self.assertEqual(hashlib.sha256(raw).hexdigest(), freeze["digest"])
            self.assertEqual(receipt["code_digest"], freeze["digest"])
            self.assertEqual(receipt["campaign"], freeze["campaign"])
            self.assertEqual((receipt["attempt"], receipt["exit_code"], receipt["status"]),
                             (1, 0, "succeeded"))
            for path, digest in freeze["files"].items():
                self.assertEqual(sha(ROOT/path), digest)
            suite, = receipt["suites"]
            self.assertEqual(suite["output_sha256"], sha(OUT/(stage+".json")))
            self.assertEqual(sha(ROOT/suite["script"]), read(stage)["source_sha256"])
        data = read("torsion")
        self.assertEqual(data["input_sha256"], sha(OUT/"acoustic.json"))
        self.assertFalse(data["physical_ftl_demonstrated"])
        self.assertEqual(data["excluded"], [])
        self.assertEqual([x["case"] for x in data["cases"]],
                         [x["case"] for x in read("acoustic")["cases"]
                          if x["screen"] == "local_screen_clear"])

    def test_spectrum_and_energy(self):
        for wall, old in zip(read("torsion")["cases"], read("acoustic")["cases"], strict=True):
            target = old["target"]
            self.assertEqual([r["order"] for r in wall["modes"]], [1, 2, 3, 12, 24])
            for item in wall["modes"]:
                l = item["order"]
                rows = item["grids"]
                self.assertEqual([g["nodes"] for g in rows], [65, 129, 257])
                for step, g in zip((4, 2, 1), rows):
                    self.assertGreater(min(g["min_mass"], g["min_spring"]), 0)
                    if l == 1:
                        self.assertEqual(item["status"], "rigid_control")
                        self.assertLess(abs(g["lowest_squared"]), 1e-7*g["next_squared"])
                        self.assertAlmostEqual(g["rigid_overlap"], 1., places=8)
                        continue
                    floor = min((l-1)*(l+2)*v*(n/r)**2 for v,n,r in zip(
                        target["hoop2"][::step], target["lapse"][::step], target["r"][::step]))
                    self.assertGreaterEqual(g["lowest_squared"], floor)
                    self.assertAlmostEqual(g["angular_frequency"], math.sqrt(g["lowest_squared"]))
                    self.assertAlmostEqual(g["redshift_scaled_frequency"],
                                           g["angular_frequency"]*target["r"][-1])
                if l == 1:
                    continue
                self.assertEqual(item["status"], "positive_axial")
                self.assertLess(abs(rows[1]["angular_frequency"]/rows[2]["angular_frequency"]-1), .002)
                evolution = rows[2]["evolution"]
                self.assertEqual(evolution["samples"], 1601)
                self.assertLess(evolution["energy_error"], 1e-7)
                samples = evolution["every_twentieth"]
                self.assertEqual(len(samples), 81)
                self.assertAlmostEqual(samples[-1][0]*evolution["omega"][0], 40*math.pi)
                for t, x, y, kinetic, radial, angular, total in samples:
                    self.assertTrue(all(map(math.isfinite, (t,x,y))))
                    self.assertAlmostEqual(total, kinetic+radial+angular)
                    self.assertAlmostEqual(total, 1.5, places=7)
                    self.assertAlmostEqual(kinetic, sum(math.sin(t*w)**2
                                                       for w in evolution["omega"])/2, places=7)

    def test_relaxation_controls(self):
        c = read("torsion")["controls"]
        self.assertTrue(c["ok"])
        self.assertEqual(c["stiffness_eigenvalues"], [-1.,1.])
        base, spin, heat, both, gain = c["thermal_pairs"]
        for row in [base, spin]:
            self.assertAlmostEqual(row["final_fraction"], 1)
        for row in [heat, both]:
            self.assertLess(row["largest_real_part"], 0)
            self.assertLess(row["final_fraction"], .26)
        self.assertGreater(gain["largest_real_part"], 0)
        self.assertGreater(gain["final_fraction"], 55)
