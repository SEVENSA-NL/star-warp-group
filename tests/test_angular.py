"""Check the MAT-03 algebra against published results and exact limits."""
import json
import math
from pathlib import Path
import unittest

from experiments.angular import newtonian as n

ROOT = Path(__file__).resolve().parents[1]


class Angular(unittest.TestCase):
    def test_published_determinant(self):
        # Pitre, Schneider and Poisson, arXiv:2604.05980, Eq. 221 in HTML, (10.62) in PDF; trace from (7.6).
        for l in range(1, 41):
            for gamma in (1.5, 2, 3, 5):
                low, high = n.eigenvalues(l, gamma)
                published = -(l-1)*l*(l+1)*((l+2)*(2*l-3)*gamma-4*(l-2))/(16*(2*l+1))
                self.assertAlmostEqual(low*high, published, delta=1e-10*max(1, abs(published)))
                self.assertAlmostEqual(low+high, ((l*(l+1)+4)*gamma-(l*(l+1)+6))/4, places=8)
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

    def test_bending_energy_by_integration(self):
        # Curvature change of r = 1 + P_l(cos t): principal parts P'' + P and cot(t) P' + P.
        nu, steps = 0.3, 4000
        for l in range(2, 6):
            energy = norm = 0.0
            for i in range(steps):
                t = math.pi*(i+0.5)/steps
                x, sine = math.cos(t), math.sin(t)
                before, p = 1.0, x
                for k in range(1, l):
                    before, p = p, ((2*k+1)*x*p-k*before)/(k+1)
                slope = -l*(before-x*p)/sine
                across = x/sine*slope+p
                along = -l*(l+1)*p-x/sine*slope+p
                energy += sine*((along+across)**2-2*(1-nu)*along*across)
                norm += sine*p*p
            coded = n.stiffness(l, 3, bending=1.0, poisson=nu)[0]-n.stiffness(l, 3)[0]
            self.assertAlmostEqual(energy/norm, coded, delta=1e-4*coded)

    def test_zoelly_without_gravity_perturbation(self):
        for h in (0.1, 0.01, 0.001):
            def stable(e):
                gamma, shear, bending = n.solid(e, h)
                return all(a*c > b*b for a, b, c in (
                    n.stiffness_without_gravity_perturbation(l, gamma, shear, bending) for l in range(2, 300)))
            classical = n.classical_buckling(h)
            self.assertTrue(stable(1.005*classical))
            self.assertFalse(stable(0.99*classical))
            self.assertLess(n.required_stiffness(h), classical)

    def test_causal_modulus(self):
        # Longitudinal speed squared is (lambda+2 mu)/rho, with Lame constants from E = 1.
        for nu in (0, 0.3, 0.45):
            lame, mu = nu/((1+nu)*(1-2*nu)), 1/(2*(1+nu))
            self.assertAlmostEqual(n.causal_modulus(nu)*(lame+2*mu), 1)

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
