"""Check the MAT-03 algebra against published results and exact limits."""
import json
import math
from pathlib import Path
import unittest

from experiments.angular import newtonian as n

ROOT = Path(__file__).resolve().parents[1]


class Angular(unittest.TestCase):
    def test_published_determinant(self):
        # Pitre, Schneider and Poisson, arXiv:2604.05980, Eq. 221: product of eigenvalues.
        for l in range(1, 41):
            for gamma in (1.5, 2, 3, 5):
                low, high = n.eigenvalues(l, gamma)
                published = -(l-1)*l*(l+1)*((l+2)*(2*l-3)*gamma-4*(l-2))/(16*(2*l+1))
                self.assertAlmostEqual(low*high, published, delta=1e-10*max(1, abs(published)))
                if l > 1:
                    self.assertLess(low, 0)
                    self.assertGreater(high, 0)

    def test_translation_and_radial_threshold(self):
        # A rigid shift is W = V, hence v = sqrt(2) W, and feels no force.
        ww, wv, vv = n.stiffness(1, 2.7, 0.4, 0.3)
        self.assertAlmostEqual(ww+wv*math.sqrt(2), 0)
        self.assertAlmostEqual(wv+vv*math.sqrt(2), 0)
        self.assertAlmostEqual(n.stiffness(0, 1.5)[0], 0)
        self.assertGreater(n.stiffness(0, 1.6)[0], 0)

    def test_friction_leaves_a_growing_root(self):
        a, b, c = n.stiffness(3, 3)
        for p, q, r in [(0.1, 0, 0), (0.1, 0.05, 0.1), (50, 0, 50), (1e4, 10, 1e4)]:
            self.assertGreaterEqual(p*r-q*q, 0)
            def f(s):
                return (s*s+s*p+a)*(s*s+s*r+c)-(s*q+b)**2
            self.assertLess(f(0), 0)
            self.assertGreater(f(1e6), 0)
            low, high = 0.0, 1e6
            for _ in range(100):
                middle = (low+high)/2
                low, high = (middle, high) if f(middle) < 0 else (low, middle)
            self.assertGreater(high, 0)
            self.assertLess(high, n.growth_rate(3, 3))

    def test_solid_wall(self):
        thin = 1e-5
        self.assertAlmostEqual(n.required_stiffness(thin)/n.classical_buckling(thin), 1, delta=0.01)
        for h in (0.1, 0.01):
            e = n.required_stiffness(h)
            self.assertTrue(n.solid_is_stable(1.01*e, h))
            self.assertFalse(n.solid_is_stable(0.99*e, h))

    def test_saved_values(self):
        saved = json.loads((ROOT/'results/angular-20261224/newtonian.json').read_text())
        fresh = n.report()
        self.assertEqual(saved.keys(), fresh.keys())
        self.assertAlmostEqual(saved['thinnest_causal_solid_at_compactness_0.375'], 0.1476, places=4)
        for old, new in zip(saved['solid'], fresh['solid'], strict=True):
            for key in old:
                self.assertAlmostEqual(old[key], new[key], places=9)
        for gamma, row in saved['fluid_growth_rate'].items():
            for l, rate in row.items():
                self.assertAlmostEqual(rate, fresh['fluid_growth_rate'][gamma][l], places=9)


if __name__ == '__main__':
    unittest.main()
