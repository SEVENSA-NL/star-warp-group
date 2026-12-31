"""SWG-F-0053. Independent symbolic controls for static spherical inputs."""
import unittest

from sympy import Rational as Q, diff, expand, integrate, limit, log, pi, simplify, symbols


class EmergentGravity(unittest.TestCase):
    def test_entropy_and_area_normalizations(self):
        a, b, m, M, r, c, k, h, G = symbols("a b m M r c k h G", positive=True)
        gradient = a*2*pi*k*m*c/h
        bits = b*4*pi*r**2*c**3/(G*h)
        temperature = 2*M*c**2/(bits*k)
        self.assertEqual(simplify(temperature*gradient/(G*M*m/r**2)), a/b)
        self.assertEqual(simplify(temperature*gradient).subs(b, a), G*M*m/r**2)

    def test_bound_and_slope(self):
        x = symbols("x", positive=True)
        self.assertEqual(expand(x-x**2 - x*(1-x)), 0)
        self.assertEqual(diff(x**2-x, x).subs(x, Q(3, 4)), Q(1, 2))

    def test_point_and_core_with_the_same_enclosed_mass(self):
        M, R, r, a, G = symbols("M R r a G", positive=True)
        for mass, ratio in [(M, 1), (M*(r/R)**3, 4)]:
            self.assertEqual(mass.subs(r, R), M)
            squared = G*a*diff(r*mass, r)/r**2
            self.assertEqual(simplify(squared.subs(r, R)/(a*G*M/R**2)), ratio)
        self.assertEqual(simplify((G*a*M/r**2)*r**2), G*a*M)

    def test_smooth_mass_ramp(self):
        x, w = symbols("x w", positive=True)
        t = (x-1)/w
        mass = 1+3*t**2-2*t**3
        edge, mid = 1+w, 1+w/2
        for radius, value in [(1, 1), (mid, Q(3, 2)), (edge, 2)]:
            self.assertEqual(mass.subs(x, radius), value)
        slope = diff(mass, x)
        self.assertEqual(simplify(slope-6*t*(1-t)/w), 0)
        self.assertEqual([slope.subs(x, y) for y in (1, edge)], [0, 0])
        squared = x**2*diff(x*mass, x)
        gap = squared.subs(x, mid)-squared.subs(x, edge)
        self.assertEqual(expand(16*w*gap-7-(1-w)*(23*w**2+45*w+17)), 0)
        self.assertEqual(gap.subs(w, 1), Q(7, 16))
        self.assertEqual(expand(2*edge**2-2*mid**2), 2*w+3*w**2/2)

    def test_apparent_nfw_inverse(self):
        x, u = symbols("x u", positive=True)
        L = log(1+x)
        f = L-x/(1+x)
        primitive = x/(1+x)-L**2/x
        self.assertEqual(limit(primitive, x, 0, dir="+"), 0)
        self.assertEqual(simplify(diff(primitive, x)-f**2/x**2), 0)
        sign = x**2*diff(primitive/x, x)
        self.assertEqual(simplify(sign-2*L**2/x+2*L/(1+x)+(x/(1+x))**2), 0)
        # Integrate a lower bound and a remainder majorant for log 2.
        lower = integrate(2*(1+x**2), (x, 0, Q(1, 3)))
        upper = lower+integrate(2*x**4/(1-Q(1, 9)), (x, 0, Q(1, 3)))
        self.assertTrue(Q(69, 100) < lower < upper < Q(7, 10))
        for radius, power, endpoint, margin in [
                (3, 2, Q(69, 100), Q(171, 10000)),
                (7, 3, Q(7, 10), -Q(49, 1600))]:
            self.assertEqual(1+radius, 2**power)
            poly = expand(sign.subs(L, power*u).subs(x, radius))
            self.assertTrue(diff(poly, u, 2) > 0)
            self.assertTrue(diff(poly, u).subs(u, Q(69, 100)) > 0)
            self.assertEqual(poly.subs(u, endpoint), margin)
