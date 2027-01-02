"""Static archive readback and analytic controls. No mode or profile integration."""
from cmath import cos, sin
from fractions import Fraction as Q
import hashlib
import json
import math
from pathlib import Path
import unittest


ARCHIVE = Path(__file__).resolve().parents[1] / 'results/acoustic-20261231/acoustic.json'


def geometry(A, dA, q1, q2, h, dh, hrr, shift, u, hess):
    """Unscaled induced metric and extrinsic curvature for one component."""
    return (h + u*q1,
            (dh - shift - hrr*q1/(2*A*A))/(2*A)
            + u*(q2/(2*A) - dA*q1/(2*A*A)) - A*hess)


class PolarBoundary(unittest.TestCase):
    def test_both_faces_of_both_archived_walls(self):
        raw = ARCHIVE.read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), '40b86e0aa922fb76a99c9af986c36f24e55618f4ae93555e8401fa1cf2ecf5a9')
        expected = {1.: (.3634458957, -.4512934158), .89: (.3729386517, -.4577739108)}
        seen = []
        for record in json.loads(raw)['cases']:
            ratio, nu, speed = record['case']
            if ratio != .65:
                continue
            t = record['target']
            self.assertEqual((nu, t['C']), (.20, .375))
            self.assertGreater(t['r'][-1], t['r'][0])
            for i, check in zip((0, -1), expected[speed], strict=True):
                seen.append((speed, i))
                r, u, p, q, rho, n, g, hoop = (t[k][i] for k in
                                               ('r','u','pr','pt','rho','n','g','t'))
                self.assertLess(abs(p), 1e-12)
                self.assertGreater(r, 0)
                self.assertGreater(q, 0)
                self.assertGreater(rho, 0)
                self.assertGreater(n, 0)
                self.assertTrue(0 <= 2*u < 1)
                F = math.sqrt(1 - 2*u)
                if i == 0:
                    self.assertEqual(F, 1)
                else:
                    self.assertAlmostEqual(F, t['lapse'][i], delta=1e-12)
                scaled = 2*q/rho - u/F**2
                self.assertAlmostEqual(scaled, check, delta=1e-9)
                self.assertGreater(abs(scaled), .35)
                alpha = speed**2
                beta = alpha*nu/(1-nu)
                d = 2*(g-hoop)
                shear = (alpha-beta)/2*d/(-math.expm1(-d))
                self.assertGreater(shear, 0)
                self.assertAlmostEqual(n*shear/(rho+q), t['radial2'][i], delta=1e-10)
                # Synthetic displacements. The signs in the traction must agree
                # with the tilted normal and the one-sided pressure gradient.
                W, V, H2, K = .75, -.25, -.3, .2
                U = r*F*W
                dp = -U*scaled*rho/r
                stress = U*q
                self.assertGreater(abs(dp), .01)
                self.assertGreater(abs(stress), .001)
                X, T2 = -dp/r**2, stress/(r*F**2)
                self.assertAlmostEqual(X - F/r*(scaled*rho/r)*W, 0., delta=1e-12)
                self.assertAlmostEqual(T2 - q/F*W, 0., delta=1e-12)
                dV = W/(r*F)
                dW = (r**2*H2/2-F*W - beta/alpha*(2*F*W+6*V-r**2*K))/(r*F)
                normal = alpha*(F*(W+r*dW)-r**2*H2/2)+beta*(2*U/r+6*V-r**2*K)
                self.assertAlmostEqual(n*normal, 0., delta=1e-12)
                self.assertAlmostEqual(n*shear*(U-F**2*r**2*dV), 0., delta=1e-12)
        self.assertCountEqual(seen, [(s, i) for s in expected for i in (0,-1)])

    def test_cavity_static_and_dynamic(self):
        r, a = Q(5, 3), Q(2, 7)
        for b in (0, Q(3, 5)):
            z, dz, ddz = a*r**3+b/r**2, 3*a*r**2-2*b/r**3, 6*a*r+6*b/r**4
            self.assertEqual(r**2*ddz, 6*z)
            self.assertEqual(r*dz-3*z, -5*b/r**2)
            self.assertEqual(r*dz == 3*z, b == 0)
        for x in (1., 1.25+.75j):
            s, c = sin(x), cos(x)
            v, w = (3-x*x)*s-3*x*c, (3-x*x)*c+3*x*s
            dv, dw = x*s-x*x*c, x*c+x*x*s
            self.assertLess(abs(v*dw-w*dv+x**4), 1e-12)
            self.assertGreater(abs(v*(dv+dw)-(v+w)*dv), .5)

    def test_junction_under_radial_gauge_change(self):
        A, dA, q1, q2, h, dh, hrr, shift, u, hess = map(Q, (2,1,2,-3,7,5,-4,1,3,-2))
        z, dz, hz = Q(-2), Q(3), Q(7)
        original = geometry(A,dA,q1,q2,h,dh,hrr,shift,u,hess)
        changed = (A,dA,q1,q2,h-z*q1,dh-dz*q1-z*q2,hrr-2*A*dA*z-2*A*A*dz,
                   shift-2*A*A*hz,u+z)
        self.assertEqual(original, geometry(*changed,hess+hz))
        self.assertNotEqual(original, geometry(*changed,hess))

    def test_exterior_and_incoming_control(self):
        r, m = Q(5), Q(1)
        g = (6*r*r+6*m*r+6*m*m)/(r*r*(2*r+3*m))
        h = (-2*r*r+6*m*r+3*m*m)/((r-2*m)*(2*r+3*m))
        k = -r*r/(r-2*m)
        det = g*k-h
        self.assertEqual(det, -(2*r+3*m)/(r-2*m))
        Z, dZ = Q(-1,4), Q(3,7)
        K, B = g*Z+dZ, h*Z+k*dZ
        self.assertEqual(((k*K-B)/det, (g*B-h*K)/det), (Z, dZ))
        # Local wave basis at zero phase, time convention exp(+i omega t).
        for incoming in (0, 1):
            z, dz = 1+incoming, -1j+incoming*1j
            self.assertEqual(dz+1j*z, 2j*incoming)
