"""Manufactured mathematical controls, distinct from the scientific data run."""
import importlib.util
from fractions import Fraction as F
from pathlib import Path
import unittest
import numpy as np

PATH=Path(__file__).resolve().parents[1]/'experiments/response/run_response_audit.py'
spec=importlib.util.spec_from_file_location('response_certificates',PATH)
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)

class CertificateTests(unittest.TestCase):
    def test_constant_and_linear_functions_have_known_exact_integrals(self):
        x=np.array([1.,2.])
        for g,answers in ((np.array([1.,1.]),{4:F(7,24),6:F(31,160)}),
                          (np.array([1.,2.]),{4:F(3,8),6:F(15,64)})):
            result=module.exact_linear_integrals(x,g,[4,6])
            for power,expected in answers.items():
                lo,hi=result[power]
                self.assertLessEqual(lo,expected);self.assertGreaterEqual(hi,expected)
                self.assertLessEqual(hi-lo,F(1,1<<module.DYADIC_BITS))

    def test_outward_rounding_includes_negative_values(self):
        for x in (F(1,3),F(-1,3),F(1,7),F(-1,7),F(0)):
            self.assertLessEqual(module.down(x),x)
            self.assertGreaterEqual(module.up(x),x)
            self.assertLessEqual(module.up(x)-module.down(x),F(1,1<<module.DYADIC_BITS))

    def test_ratio_bound_uses_denominator_upper_for_lower_bound(self):
        lo,hi=module.ratio_bounds([(F(1),F(2)),(F(3),F(4)),(F(5),F(6))])
        self.assertEqual(lo,F(3,4));self.assertEqual(hi,F(16,5))
        with self.assertRaises(ValueError):module.ratio_bounds([(F(0),F(1))]*3)

    def test_invalid_machin_series_arguments_rejected(self):
        for inv,n in ((1,4),(5,3),(5,0)):
            with self.assertRaises(ValueError):module.atan_bounds(inv,n)

if __name__=='__main__':unittest.main()
