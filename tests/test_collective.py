"""Audit published witnesses and supplementary proof constants without a rerun."""
from fractions import Fraction as F
import unittest
from unittest.mock import patch

from tools import check_collective as c
from scripts import validate_program as v


class TranscriptTests(unittest.TestCase):
    def test_published(self):
        self.assertEqual(v.verify_collective(), 50000)
        data = c.read()
        for block in (1, 50, 51, 100):
            self.assertEqual(c.audit(data, block), 500)
        self.assertEqual(c.describe(data, 50000)['roles'], [99999, 100000])

    def test_reject_broken_pair(self):
        data = c.read()
        for pair in (1, 12500, 25000, 25001, 50000):
            block, offset = divmod(pair-1, 500)
            for column in (0, 1):
                for delta in (-1, 1):
                    row = data['blocks'][block]['pairs'][offset].copy()
                    row[column] += delta
                    with self.subTest(pair=pair, column=column, delta=delta), self.assertRaises(ValueError):
                        c.audit_row(pair, row)

    def test_reject_bad_blocks_and_metadata(self):
        data = c.read()
        for block in (0, 101, True, 2.5):
            with self.assertRaises(ValueError):
                c.audit(data, block)
        with self.assertRaises(ValueError):
            c.audit(dict(data, blocks=data['blocks'][:-1]))
        with self.assertRaises(ValueError):
            c.audit(dict(data, physical_ftl_demonstrated=True))
        data["blocks"][1] = data["blocks"][0]
        with self.assertRaises(ValueError):
            c.audit(data)

    def test_source_and_metadata_drift(self):
        original = v.sha
        for path in ('scripts/reproduce.py', 'experiments/collective/run.py', c.OUTPUT,
                     c.FOLDER+'/PREREGISTRATION.json', c.FOLDER+'/run_receipt.json',
                     'results/shell-slice-20261222/attempts.json'):
            def changed(p):
                return '0'*64 if p == path else original(p)
            with self.subTest(path=path), patch.object(v, 'sha', side_effect=changed), self.assertRaises(ValueError):
                v.verify_collective()

    def test_corner_inequalities(self):
        a,b,c0,d = map(F, ('1.000000004999','1.000000005000','.509901961165','.509901961166'))
        self.assertTrue(a*a < F('1.00000001') < b*b and c0*c0 < F('.26000001') < d*d)
        p,q = map(F, ('3.00010003','1.15010003'))
        self.assertTrue(F('.74456832930') < p/b-q/c0 < p/a-q/d < F('.74456832933'))
        self.assertLess(F(3,2)-F('.4099')/(2*F('.51')**3), 0)

    def test_supplementary_bounds(self):
        root = F(1, 2**16*10**60)
        b0, e = root**2, F(1, 10**65)
        self.assertLess(32*b0 + root/2, e)
        self.assertGreater(6859001*(1-e-e*e), 6859000)
        rapidity_lower = sum(F(9,10)**i/i for i in range(1, 22, 2))
        self.assertGreater(rapidity_lower, F(7,5))
        self.assertGreater(F(7,5)/b0, 6*10**129)
        self.assertGreater(1000*6858/(3*b0*300000000), 327*10**125)
