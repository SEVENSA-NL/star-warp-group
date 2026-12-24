"""Audit saved endpoints and controls without invoking the integrator."""
from decimal import Decimal as D, localcontext
import unittest
from unittest.mock import patch

from scripts import validate_program as v

OUTPUT = 'results/material-20261223/material.json'


class MaterialTests(unittest.TestCase):
    def test_published(self):
        self.assertEqual(v.verify_material(),dict(starts=8,bounded_triple=5,returns=0))

    def test_reconstruct_endpoints(self):
        # Independent check using the angular junction and integrated pressure work
        # rather than the fluid formula to infer the final proper mass.
        data = v.load(OUTPUT)
        cases = data['controls'] + [case for m in data['models'] for case in m['cases']]
        self.assertEqual(len(cases),29)
        with localcontext() as ctx:
            ctx.prec = 48
            for case in cases:
                kick = D(str(case['kick']))
                mass = ((1+kick**2).sqrt()-D('0.25'))/2
                for grid in case['grids']:
                    r,vel,phi,u,work = map(lambda z:D(str(z)),grid['final_state'])
                    a = (1+vel**2).sqrt()
                    b = (1+vel**2-2*mass/r).sqrt()
                    self.assertLess(abs(r*(a-b)+work-D('0.5')),D('1e-7'))
                    self.assertLess(abs(mass-D(str(grid['mass']))),D('1e-15'))

    def test_recorded_frequency_contrast(self):
        rows = [m for m in v.load(OUTPUT)['models'] if m['eta']==0.8 and m['e']==0.001]
        self.assertEqual(len(rows),2)
        for case in rows[0]['cases']:
            self.assertLess(case['grids'][-1]['max_abs_displacement'],0.008)
        for case in rows[1]['cases']:
            self.assertEqual(case['status'],'radius_exit')
            self.assertTrue(54 < case['grids'][-1]['time'] < 55)

    def test_tamper(self):
        original = v.load
        for key in ('returns','starts','bounded_triple','missing','energy','scope'):
            def change(path):
                data = original(path)
                if path == OUTPUT:
                    row = data['models'][0]
                    if key == 'missing':
                        row['cases'].pop()
                    elif key == 'energy':
                        row['cases'][0]['grids'][-1]['mass_error'] = .01
                    elif key == 'scope':
                        data['physical_ftl_demonstrated'] = True
                    else:
                        row[key] = not row[key]
                return data
            with self.subTest(key=key), patch.object(v,'load',side_effect=change), self.assertRaises(ValueError):
                v.verify_material()

    def test_archived_runner_and_live_source(self):
        real = v.sha
        for path,fn in [('results/six-20261223/reproduce.py.txt',v.verify_six),
                        ('scripts/reproduce.py',v.verify_material),
                        ('experiments/material/run.py',v.verify_material),
                        ('results/six-20261223/attempts.json',v.verify_material)]:
            with patch.object(v,'sha',side_effect=lambda x:'bad' if x==path else real(x)), self.assertRaises(ValueError):
                fn()
