"""Differentiate the switched exterior without assuming a radius law (D7)."""
import unittest
import sympy as sp


class Equator(unittest.TestCase):
    def test_metric_derivatives_and_cancellation(self):
        k, v, K, B, R, d, e, m, q = sp.symbols("k v K B R d e m q")
        z = 1 - k
        G = (1 - q**2) / (1 - k * (1 - q**2))
        shift = B - v*q
        S = R**2 * G

        def du(expr):
            # Only applied to S, F_q and W_u. No time derivatives of B or m occur.
            assert not ({B, m} & expr.free_symbols)
            return sum(expr.diff(x)*dx for x, dx in [(R, d), (d, e), (k, v), (v, K)])

        def check(actual, target):
            self.assertEqual(sp.cancel(actual - target), 0)

        Su, Sq = du(S), S.diff(q)
        A = G.diff(q, 2)/2 + 2*m/R + R*(shift*G).diff(q)
        E = A + shift**2*S - 2*d - Su**2/(4*S)
        F = shift*R**2 - Su*Sq/(4*S)
        W = R**2/G - Sq**2/(4*S)
        check(E.subs(q, 0), -1/z**2 + 2*m/R - 2*d - R*v/z + B**2*R**2/z
              - d**2/z - R*d*v/z**2 - R**2*v**2/(4*z**3))
        check(E.diff(q).subs(q, 0), B*(-2*R/z**2 - 2*R**2*v/z))
        check(F.subs(q, 0), R**2*B)
        check(W.subs(q, 0), R**2*z)
        check(W.diff(q).subs(q, 0), 0)
        W_u = du(W.subs(q, 0))
        F_q = F.diff(q).subs(q, 0)
        check(W_u, 2*R*d*z - R**2*v)
        check(F_q, R*d/z**2 + v*(-R**2 + R**2/(2*z**3)))
        C = 2*du(2*F_q - W_u) - 2*E.diff(q, 2).subs(q, 0)
        check(C, 4*B**2*R**2/z**2 + 2*K*R**2*(1/z**3-1) - 4*d**2*z
              + 4*R*e*(1/z**2-z) + R**2*v**2*(3/z**4-4/z)
              + v*(4*R*d/z**3-12*R/z**2) - 24*k/z**3)
        check(R**2*z*sp.cancel(C) + W_u**2,
              k*((1+z+z**2)*(2*K*R**4/z**2 + 4*R**3*e/z + 3*R**4*v**2/z**3
                 + 4*R**3*d*v/z**2) - 24*R**2/z**2) + 4*B**2*R**4/z - 12*v*R**3/z)

    def test_opening_controls(self):
        u, h, c = sp.symbols("u h c")
        p = 4*u*(1-u)
        k = h*p**4
        m = 1 - sp.integrate(p**3, (u, 0, u))
        v = k.diff(u)
        B = -p**3/(3*m) - v - c*k
        self.assertEqual(sp.limit(v/u**3, u, 0), 1024*h)
        self.assertEqual(sp.limit(k/u**3, u, 0), 0)
        self.assertEqual(sp.limit(B**2/u**3, u, 0), 0)
        R = 4/m
        s = 12*R**3*((1+R.diff(u))**2 - 2/R)
        self.assertEqual((1024*h*s).subs({u: 0, h: sp.Rational(1, 96)}), 4096)
        self.assertEqual((1024*h*s).subs({u: 0, h: 0}), 0)
