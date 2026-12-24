"""Audit the saved MAT-02 record without invoking the integrator."""
from decimal import Decimal as D, localcontext
import unittest
from unittest.mock import patch

from scripts import validate_program as v

OUTPUT = 'results/reservoir-20261224/reservoir.json'


class ReservoirResults(unittest.TestCase):
    def test_published(self):
        self.assertEqual(v.verify_reservoir(), dict(settled=32, returned=8, exits=8))

    def test_rest_states_balance_energy_and_force(self):
        # Independent of the runner: rebuild density and pressure from the saved endpoint in 48 digits.
        with localcontext() as ctx:
            ctx.prec = 48
            for row in v.load(OUTPUT)['models']:
                c = {k: D(str(x)) for k, x in row['parameters'].items()}
                r, vel, phi, u, X = (D(str(x)) for x in row['grids'][-1]['final_state'][:5])
                power = r**(-2*(1+c['eta']))
                excess = (D('0.625')-2*c['e'])*(power-1)/(1+c['eta'])
                kinetic, potential = u*u/2, (c['w']*phi)**2/2
                H = X*r**(-2*(1+c['chi']))
                S = D('0.5')-c['e']+excess+kinetic+potential+H
                P = D('0.125')-c['e']+c['eta']*excess+kinetic-potential+c['chi']*H-c['zeta']*2*vel/r
                m = r*r*S
                self.assertLess(abs(m*((1+vel**2).sqrt()-m/(2*r))-c['M']), D('1e-11'))
                if row['settled']:
                    root = (1-2*c['M']/r).sqrt()
                    self.assertLess(abs(2*r*P+m/r-c['M']/(r*root)), D('1e-8'))
                    self.assertGreater(X, 0)

    def test_tampering_is_rejected(self):
        original = v.load
        def change(key):
            def load(path):
                data = original(path)
                if path == OUTPUT:
                    row = data['models'][0]
                    if key == 'missing':
                        data['models'].pop()
                    elif key == 'energy':
                        row['grids'][-1]['errors']['ledger'] = .01
                    elif key == 'verdict':
                        data['decision']['H1'] = 'rejected'
                    elif key == 'control':
                        data['checks']['lost_heat'] = False
                    else:
                        row[key] = not row[key]
                return data
            return load
        for key in ('missing', 'energy', 'verdict', 'control', 'settled', 'returned', 'valid'):
            with self.subTest(key=key), patch.object(v, 'load', side_effect=change(key)), self.assertRaises(ValueError):
                v.verify_reservoir()
        real = v.sha
        for path in ('results/reservoir-20261224/reproduce.py.txt', 'experiments/reservoir/run.py', 'scripts/reproduce.py',
                     OUTPUT, 'docs/RESERVOIR_DYNAMICS.md', 'results/material-20261223/attempts.json'):
            with self.subTest(path=path), patch.object(v, 'sha', side_effect=lambda p: 'bad' if p == path else real(p)), \
                    self.assertRaises(ValueError):
                v.verify_reservoir()


if __name__ == '__main__':
    unittest.main()
