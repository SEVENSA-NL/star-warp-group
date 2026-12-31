"""SWG-EG-02. Local analytic cross-checks with independent derivatives."""
import unittest

from sympy import Rational, diff, expand, integrate, simplify, sqrt, symbols


class ScalarResponse(unittest.TestCase):
    def test_interior_and_reciprocal_force(self):
        r, a, B = symbols("r a B", positive=True)
        b = symbols("b", real=True)
        # Normalize 4 pi G rho to 3 B, so the Newtonian field is B r.
        src = 3*B + b*diff(3*B*r**3, r)/r**2
        q2 = simplify(a*integrate(src*r**2, (r, 0, r))/r**2)
        self.assertEqual(expand(q2 - a*B*r*(1+3*b)), 0)
        q = sqrt(q2)
        h = q - b*diff(r*q, r)
        self.assertEqual(simplify(h**2/(a*B*r) + 27*b**2*(1-b)/4 - 1), 0)
        self.assertEqual(simplify(h.subs(b, 1) + sqrt(a*B*r)), 0)
        self.assertEqual(simplify(h.subs(b, Rational(2, 3))), 0)
        self.assertEqual(diff(r*sqrt(a*B)/r, r), 0)

    def test_gradient_and_time_hessians(self):
        a, q, chi = symbols("a q chi", positive=True)
        u, y, v = symbols("u y v", real=True)
        # Directions are parallel, transverse and time at a static gradient.
        norm2 = (q+u)**2 + y**2
        fixed = chi*v**2/2 - norm2**Rational(3, 2)/(3*a)
        invariant = -(norm2-v**2)**Rational(3, 2)/(3*a)
        for action, inertia in ((fixed, chi), (invariant, q/a)):
            diag = [simplify(diff(action, z, 2).subs({u: 0, y: 0, v: 0}))
                    for z in (u, y, v)]
            self.assertEqual(diag, [-2*q/a, -q/a, inertia])
            for i, j in ((u, y), (u, v), (y, v)):
                self.assertEqual(diff(action, i, j).subs({u: 0, y: 0, v: 0}), 0)

    def test_group_speed_and_controls(self):
        x, y, q, I = symbols("x y q I", positive=True)
        omega = sqrt(q*(2*x**2+y**2)/I)
        vg2 = simplify(diff(omega, x)**2 + diff(omega, y)**2)
        self.assertEqual(simplify(vg2.subs(y, 0) - 2*q/I), 0)
        self.assertEqual(simplify(vg2.subs(x, 0) - q/I), 0)
        self.assertEqual(simplify(vg2.subs({I: q, y: 0})), 2)
        self.assertEqual(simplify(vg2.subs({I: 2*q, y: 0})), 1)
        self.assertEqual(simplify(vg2.subs(q, 0)), 0)
        self.assertEqual(expand((x+y)**2 - (x**2+y**2)), 2*x*y)
