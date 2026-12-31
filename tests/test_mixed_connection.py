"""Exact controls for vertical scale curvature and independent connection tests."""
import unittest
from sympy import Matrix, Rational, diag, exp, eye, simplify, symbols, zeros


class MixedConnection(unittest.TestCase):
    def test_scale_and_shape(self):
        q, t = symbols("q t", real=True)
        z = diag(Matrix([[1, q], [q, q**2 - 1]]), -1, -1)
        self.assertEqual(z.det(), -1)
        y = exp(t)*z
        u = (y.inv()*y.diff(t)).applyfunc(simplify)
        v = (y.inv()*y.diff(q)).applyfunc(simplify)

        def pairing(a, b):
            return simplify((a*b).trace() - a.trace()*b.trace()/2)

        self.assertEqual(u, eye(4))
        self.assertEqual(pairing(u, u), -4)
        self.assertEqual(pairing(u, v), 0)
        self.assertEqual(pairing(v, v).diff(t), 0)

    def test_scale_ricci(self):
        t = symbols("t", real=True)
        z = diag(Matrix([[1, 2], [2, 3]]), -1, -1)
        # Nine shape slots have no scale dependence. Only their signature
        # matters for this contraction. t is a separate negative slot.
        for scale, expected in ((exp(t), -1), (1, 0), (exp(2*t), -4)):
            g = diag(-4, eye(6), -eye(3), scale*z)
            rate = (g.inv()*g.diff(t)/2).applyfunc(simplify)
            self.assertEqual(rate[:10, :], zeros(10, 14))
            ric = -rate.trace().diff(t) - (rate*rate).trace()
            self.assertEqual(simplify(ric), expected)

    def test_trace_test_and_wrong_weight(self):
        scalar = symbols("scalar")
        for b in (0, 1):
            dtt = -1 + 2*b*scalar
            trace = (1-7*b)*scalar
            self.assertEqual(simplify(dtt + Rational(b, 3)*trace), -1)
        self.assertNotEqual(simplify(dtt + Rational(1, 4)*trace), -1)
