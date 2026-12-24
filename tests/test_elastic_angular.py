"""Check the MAT-04 equations. Modes are searched only in weak gravity or on unregistered walls."""
import importlib.util
import json
from pathlib import Path
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT/'experiments/elastic_angular'
spec = importlib.util.spec_from_file_location('elastic_angular_run', FOLDER/'run.py')
run = importlib.util.module_from_spec(spec)
spec.loader.exec_module(run)
modes, energy = run.modes, run.energy
PROTOCOL = json.loads((FOLDER/'protocol.json').read_text(encoding='utf-8'))


class Equations(unittest.TestCase):
    def test_unused_einstein_equation_holds_in_strong_gravity(self):
        # K comes from an algebraic constraint; its derivative must equal the independent K'.
        # Unregistered wall, consistency only: no outer condition and no mode search.
        e, B, _ = modes.path_to(np.array([0.3]), 0.7, 0.2)
        errors = []
        for steps in (100, 200):
            saved = modes.integrate(e, B, 0.7, 0.2, 3, steps=steps, path=True)
            r = np.array([base[0][0] for _, base, _ in saved])
            parts = [modes.constraints(modes.background(X, base, 0.2, 1.0), y, 12) for X, base, y in saved]
            K, K1 = (np.array([c[k][:, 0] for c in parts]) for k in ('K', 'K1'))
            slope = (K[2:]-K[:-2])/(r[2:]-r[:-2])[:, None]
            errors.append(np.max(np.abs(slope-K1[1:-1])/np.max(np.abs(K1), axis=0)))
        self.assertLess(errors[1], 1e-4)
        self.assertAlmostEqual(errors[0]/errors[1], 4, delta=0.3)

    def test_angular_metric_is_continuous_across_a_free_outer_face(self):
        e, B, _ = modes.path_to(np.array([0.3]), 0.7, 0.2)
        X, base, y = modes.integrate(e, B, 0.7, 0.2, 3, steps=50)
        b = modes.background(X, base, 0.2, 1.0)
        y[2], y[3] = -y[0]*b['pr1'], y[0]*b['pt']
        c = modes.constraints(b, y, 12)
        H0, r, nu1, el = y[4], b['r'], b['nu1'], b['el']
        beyond = y[5]-nu1*(H0+c['H2'])/2+8*np.pi*el*y[0]*(b['rho']+2*b['pt'])
        outer = (r*r*(-nu1*H0-beyond)*nu1-12*H0*el+2*H0)/(10*el)
        np.testing.assert_allclose(outer, c['K'], rtol=1e-10)

    def test_exterior_solution_solves_the_vacuum_equation(self):
        r, m, l, h = np.array([1.0]), np.array([0.3]), 3, 1e-4
        y = modes.outside(r, m, l)
        slope = (modes.outside(r+h, m, l)-modes.outside(r-h, m, l))/(2*h)
        f, nu1 = 1-2*m/r, 2*m/(r*r-2*m*r)
        np.testing.assert_allclose(slope+y*y+(2/r+nu1)*y-(12/(r*r*f)+nu1**2), 0, atol=1e-5)


class WeakGravity(unittest.TestCase):
    def test_threshold_matches_separate_energy_calculation(self):
        strains = np.linspace(-0.05, -0.2, 16)
        sizes = modes.sizes_for(strains, 0.85, 0.2, 1e-6, 40)
        ours = run.thresholds(strains, 0.85, 0.2, [4], 1e-6, 40)[4]
        E = np.array([energy.lowest(a, b, 0.85, 0.2, 4, 1e-6, cells=100) for a, b in zip(strains, sizes)])
        theirs = run.interpolate(strains, E, run.first_signs(E)[0])
        self.assertAlmostEqual(ours/theirs, 1, delta=2e-5)
        self.assertGreater(E[0], 0)
        self.assertNotIn(4, run.thresholds(strains, 0.85, 0.2, [4], 1e-6, 40, free=False))

    def test_translation_costs_no_energy(self):
        size = modes.sizes_for([-0.02], 0.85, 0.2, 1e-6)[0]
        self.assertLess(abs(energy.lowest(-0.02, size, 0.85, 0.2, 1, 1e-6, cells=100)), 1e-5)


class Decisions(unittest.TestCase):
    def test_registered_scope(self):
        p = PROTOCOL
        self.assertEqual((p['ratios'], p['poisson'], p['orders']), ([0.9, 0.8], [0.0, 0.3], list(range(2, 13))))
        self.assertEqual((p['start'], p['end'], p['points'] >= 40, len(p['steps'])), (0.01, 0.375, True, 3))
        for ratio, nu, _ in p['controls']['energy_walls']:
            self.assertFalse(ratio in p['ratios'] and nu in p['poisson'])

    def test_verdicts(self):
        def walls(*kinds):
            return [dict(relaxed_ratio=r, disposition=k) for r, k in zip((0.9, 0.9, 0.8, 0.8), kinds)]
        bad, none, open_ = 'rejected', 'no_mode_found', 'unresolved'
        self.assertEqual(run.verdicts(walls(bad, bad, none, none), True), dict(H1='supported', H2='supported'))
        self.assertEqual(run.verdicts(walls(bad, none, none, bad), True), dict(H1='rejected', H2='rejected'))
        self.assertEqual(run.verdicts(walls(bad, open_, none, open_), True),
                         dict(H1='inconclusive', H2='inconclusive'))
        self.assertEqual(run.verdicts(walls(bad, bad, none, none), False),
                         dict(H1='inconclusive', H2='inconclusive'))

    def test_sign_changes_and_touches(self):
        x = np.linspace(0, 1, 21)
        self.assertEqual(len(run.first_signs(x-0.52)), 1)
        self.assertAlmostEqual(run.interpolate(x, np.sin(x-0.52), 10), 0.52, delta=1e-6)
        self.assertEqual(run.touches((x-0.512)*(x-0.518)), [10])
        self.assertEqual(run.touches((x-0.5)**2+0.1), [])


if __name__ == '__main__':
    unittest.main()
