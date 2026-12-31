"""Recompute the A4 mixed coefficient from four by four matrices."""
import unittest
from sympy import Matrix, Rational, diag, sqrt, zeros


class ProfileShear(unittest.TestCase):
    def test_shear_and_transported_centers(self):
        p = diag(1, -1, -1, -1)
        axis = zeros(4)
        axis[0, 1] = axis[1, 0] = 1

        def coefficient(y):
            z = y.inv()

            def pairing(a, b):
                return (z*a*z*b).trace() - (z*a).trace()*(z*b).trace()/2

            generator = axis / sqrt(-pairing(axis, axis))
            self.assertEqual(pairing(generator, generator), -1)
            connection = -axis/2
            shear = -(connection.T*y + y*connection)
            return -z[0, 0]*pairing(shear, generator)/2

        self.assertEqual(coefficient(p), 0)
        self.assertEqual(coefficient(diag(1, -Rational(9, 8), -1, -1)), -Rational(1, 24))
        squares = []
        for t, u in [(1, 0), (Rational(5, 4), Rational(3, 4))]:
            vector = Matrix([t, 0, u, 0])
            self.assertEqual((vector.T*p*vector)[0], 1)
            center = p + (p*vector)*(p*vector).T/8
            q = 1 - Rational(1, 9)*t**2
            squares.append(coefficient(center)**2)
            self.assertEqual(squares[-1], q*(1-q)**2/8)
        self.assertNotEqual(*squares)
