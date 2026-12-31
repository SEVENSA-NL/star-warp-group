"""P1-5 exact controls on the two vertical directions of the lifted metric."""
from unittest import TestCase
from sympy import Matrix, Rational, diag, eye, symbols, zeros


class ParallelRows(TestCase):
    def test_curvature_trace(self):
        y = diag(1, -1, -1, -1)
        for A, expected, product in [(eye(4), Rational(1, 4), 0),
                                     (diag(1, -1, 0, 0), Rational(-5, 4), -1)]:
            fiber = 0
            for i in range(4):
                for j in range(i+1, 4):
                    v = zeros(4)
                    v[i, j], v[j, i] = 1, y[i, i]*y[j, j]
                    self.assertEqual(y*v, v.T*y)
                    comm = v*A - A*v
                    action = -(comm*A-A*comm)/4
                    self.assertEqual(action, action[i, j]*v)
                    fiber += action[i, j]
            g = (A*A).trace() - A.trace()**2/2
            self.assertEqual(fiber/g, product)
            self.assertEqual((fiber-(A*A).trace()/4)/g, expected)

    def test_isotropic_control(self):
        a, b = symbols("a b")
        lorentz = Matrix([[Rational(5, 3), Rational(4, 3)],
                          [Rational(4, 3), Rational(5, 3)]])
        self.assertEqual(lorentz.T*diag(1, -1)*lorentz, diag(1, -1))
        self.assertEqual((lorentz.T*diag(a, b)*lorentz)[0, 1], 20*(a+b)/9)
        self.assertEqual((-4*a)/(-4)-(2*a)/2, 0)
        self.assertEqual(((-1-4*a)/(-4)-(-Rational(5, 2)+2*a)/2), Rational(3, 2))
