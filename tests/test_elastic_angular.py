"""Check the MAT-04 equations. Modes are searched only in weak gravity or on unregistered walls."""
import importlib.util
import json
from pathlib import Path
import unittest
import unittest.mock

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
        beyond = y[5]+modes.edge_jump(b, y[0], -H0-c['H2'])
        outer = (r*r*(-nu1*H0-beyond)*nu1-12*H0*el+2*H0)/(10*el)
        np.testing.assert_allclose(outer, c['K'], rtol=1e-10)

    def test_stresses_match_the_nonlinear_material_law_in_strong_gravity(self):
        # Deform the wall and metric slightly and compare with central differences.
        nu, l, angle = 0.2, 3, 1.1
        L, cos, sin = l*(l+1), np.cos(angle), np.sin(angle)
        Y, Y1 = (5*cos**3-3*cos)/2, -sin*(15*cos**2-3)/2
        Y2 = -L*Y-Y1*cos/sin
        e, B, _ = modes.path_to(np.array([0.3]), 0.7, nu)
        for X, base, y in modes.integrate(e, B, 0.7, nu, l, steps=40, path=True)[5::10]:
            b = modes.background(X, base, nu, 1.0)
            c, dy = modes.constraints(b, y, L), modes.slopes(b, y, L)
            r, x1 = b['r'][0], b['x1'][0]
            x2 = x1*(b['lam1'][0]/2-b['er1'][0])
            for j in range(3):
                w, v, w1, v1 = y[0, j, 0], y[1, j, 0], dy[0, j, 0], dy[1, j, 0]

                def mixed(eps):
                    layer, stretch = X[0]-eps*w*Y*x1, x1-eps*w*Y*x2
                    # rows: gradients of the relaxed radius and of the relaxed angle in (r, theta)
                    grad = np.array([[stretch-x1*eps*w1*Y, -x1*eps*w*Y1],
                                     [-layer*eps*v1*Y1, layer*(1-eps*v*Y2)]])
                    metric = np.array([b['el'][0]*(1+eps*c['H2'][j, 0]*Y), r*r*(1+eps*c['K'][j, 0]*Y)])
                    grad = grad/np.sqrt(metric)
                    square, axes = np.linalg.eigh(grad.T @ grad)
                    ring = layer*np.sin(angle-eps*v*Y1)/(np.sqrt(metric[1])*sin)
                    strain = -np.log(np.append(square, ring**2))/2
                    s = strain.sum()
                    n, dev = np.exp(-s), strain-s/3
                    p = -n*(b['stiff']*s+2*b['mu']*dev)
                    T = axes @ np.diag(p[:2]) @ axes.T
                    density = n*(1+b['stiff']*s*s/2+b['mu']*np.sum(dev**2))
                    return np.array([density, T[0, 0], T[0, 1]*np.sqrt(metric[1]/metric[0]), (T[1, 1]+p[2])/2])

                h = 1e-5/max(1, np.max(np.abs(y[:, j])))
                change = (mixed(h)-mixed(-h))/(2*h)
                ours = np.array([c['drho'][j, 0]*Y, y[2, j, 0]*Y, y[3, j, 0]*Y1, c['dpt'][j, 0]*Y])
                np.testing.assert_allclose(ours, change, atol=1e-6*np.max(np.abs(change)))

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

    def test_numerical_failure_leaves_only_that_wall_unresolved(self):
        with unittest.mock.patch.object(modes, 'path_to', side_effect=ArithmeticError('lost')):
            self.assertEqual(run.wall(PROTOCOL, 0.85, 0.2)['disposition'], 'unresolved')

    def test_sign_changes_and_touches(self):
        x = np.linspace(0, 1, 21)
        self.assertEqual(len(run.first_signs(x-0.52)), 1)
        self.assertAlmostEqual(run.interpolate(x, np.sin(x-0.52), 10), 0.52, delta=1e-6)
        self.assertEqual(run.touches((x-0.512)*(x-0.518)), [10])
        self.assertEqual(run.touches((x-0.5)**2+0.1), [])


if __name__ == '__main__':
    unittest.main()
