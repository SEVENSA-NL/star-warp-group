"""Check the MAT-02 equations. Evolution here uses unregistered parameters and at most five time units."""
import importlib.util
import json
import math
import tempfile
from pathlib import Path
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('reservoir_model', ROOT/'experiments/reservoir/run.py')
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)
PROTOCOL = json.loads((ROOT/'experiments/reservoir/protocol.json').read_text())
SHORT = dict(PROTOCOL, end=5, samples=[0, 1, 5])
OTHER = (0.7, 0.0005, 0.9, 0.25, 0.)


class ReservoirModel(unittest.TestCase):
    def test_registered_grid(self):
        p = PROTOCOL
        count = sum(len(p['seeds'][str(chi)]) for chi in p['chi'])*len(p['eta'])*len(p['e'])*len(p['frequencies'])
        self.assertEqual(count, 40)
        self.assertNotIn(OTHER[0], p['eta'])
        self.assertNotIn(OTHER[1], p['e'])

    def test_first_law_and_exterior_mass_at_one_state(self):
        # Central differences along the flow, so an algebra error in one equation is visible.
        c = dict(eta=0.7, e=0.0005, w=0.9, chi=0.25, gamma=0.3, zeta=0.2)
        r, v, phi, u, X = 0.98, 0.03, 0.02, 0.025, 0.0004
        def proper_mass(y):
            return y[0]**2*model.matter(*y[:5], c)[0]
        def exterior(y):
            m = proper_mass(y)
            return m*(math.sqrt(1+y[1]**2)-m/(2*y[0]))
        y = [r, v, phi, u, X, 0., 0., 0.]
        c['M'] = exterior(y)
        k = model.flow(y, c)
        h = 1e-5
        plus, minus = ([a+s*h*b for a, b in zip(y, k)] for s in (1, -1))
        self.assertAlmostEqual((proper_mass(plus)-proper_mass(minus))/(2*h), -k[5], delta=1e-9)
        self.assertAlmostEqual((exterior(plus)-exterior(minus))/(2*h), 0, delta=1e-9)
        self.assertGreater(k[4], 0)

    def test_initial_state_is_balanced_and_static_shift_has_known_sign(self):
        for eta in PROTOCOL['eta']:
            for e in PROTOCOL['e']:
                c = dict(eta=eta, e=e, w=1., chi=0.5, gamma=0.1, zeta=0.05, M=model.exterior_mass(0.))
                self.assertAlmostEqual(model.flow([1., 0., 0., math.sqrt(2*e), 0., 0., 0., 0.], c)[1], 0, delta=1e-14)
                self.assertAlmostEqual(model.static_radius(0.375, eta, e, 1.), 1, delta=1e-12)
        shift = model.static_radius(0.375, 0.8, 0.0001, 0.5)-1
        self.assertAlmostEqual(shift, -0.0001/0.625, delta=2e-7)
        self.assertIsNone(model.static_radius(0.375, 0.6, 0.001, 0.))

    def test_short_run_conserves_and_untracked_heat_is_rejected(self):
        good = model.trajectory(SHORT, *OTHER)
        self.assertTrue(good['valid'])
        self.assertGreater(good['grids'][-1]['final_state'][4], 0)
        bad = model.trajectory(SHORT, *OTHER, discard=True)
        self.assertFalse(bad['valid'])
        self.assertGreater(bad['grids'][-1]['errors']['work'], 1e-7)

    def test_grid_convergence_is_fourth_order(self):
        grids = model.trajectory(SHORT, *OTHER)['grids']
        a, b, c = (g['final_state'][0] for g in grids)
        self.assertTrue(12 < (a-b)/(b-c) < 20)

    def test_decision_rules(self):
        def row(chi, status='finished', settled=True, returned=False, valid=True):
            return dict(parameters=dict(chi=chi, eta=0.7, e=0.0005, w=1., kick=0.), status=status, settled=settled, returned=returned, valid=valid)
        good = [row(0.5), row(1., returned=True), row(0., 'radius_exit', False)]
        result = model.decide(good)
        self.assertEqual((result['H1'], result['H2']), ('supported', 'supported'))
        self.assertEqual((result['exits'], result['unresolved']), (1, 0))
        self.assertEqual(model.decide(good+[row(0.5, settled=False)])['H1'], 'rejected')
        self.assertEqual(model.decide(good+[row(0.5, returned=True)])['H2'], 'rejected')
        self.assertEqual(model.decide(good+[row(1.)])['H2'], 'rejected')
        lost = row(0.5, 'unresolved', False, False, False)
        gone = row(0.5, 'radius_exit', False)
        for rows in ([], [lost]*3, [gone]*3, good+[lost]):
            with self.subTest(rows=len(rows)):
                empty = model.decide(rows)
                self.assertEqual((empty['H1'], empty['H2']), ('inconclusive', 'inconclusive'))

    def test_failures_are_kept_and_wrong_viscosity_is_invalid(self):
        broken = model.trajectory(SHORT, *OTHER, M=0.6)
        self.assertEqual((broken['status'], broken['settled']), ('unresolved', False))
        self.assertEqual({g['status'] for g in broken['grids']}, {'numerical_failure'})
        offset = model.trajectory(SHORT, *OTHER, M=model.exterior_mass(0.)+0.001)
        self.assertFalse(offset['valid'])
        original = model.matter
        def without_viscous_pressure(*args):
            S, P, H = original(*args)
            return S, P+args[-1]['zeta']*2*args[1]/args[0], H
        with patch.object(model, 'matter', without_viscous_pressure):
            self.assertFalse(model.trajectory(dict(SHORT, end=5), 0.7, 0.02, 0.9, 0.25, 0.)['valid'])

    def test_record_is_written_even_when_controls_fail(self):
        sample = model.trajectory(SHORT, *OTHER)
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder)/'out.json'
            with patch.object(model, 'trajectory', return_value=sample), \
                    patch('sys.argv', ['run.py', '--output', str(target)]), self.assertRaises(ArithmeticError):
                model.main()
            data = json.loads(target.read_text())
        self.assertEqual(len(data['models']), 40)
        self.assertEqual(data['decision']['H1'], 'rejected')
        self.assertFalse(data['checks']['static'])


if __name__ == '__main__':
    unittest.main()
