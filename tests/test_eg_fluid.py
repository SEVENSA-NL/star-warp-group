"""SWG-EG-03 exact local controls, without field evolution or a data fit."""
import unittest
import sympy as sp

Q = sp.Rational


class EGFluid(unittest.TestCase):
    def test_local_balances_and_missing_work(self):
        # One spatial coordinate. Keep a general barotropic energy e(n).
        n, q, k, a, chi = sp.symbols("n q k a chi", positive=True)
        u, v, phi, nx, ux, qx, vx = sp.symbols("u v phi nx ux qx vx")
        e = sp.Function("e")(n)
        pressure = n*e.diff(n)-e
        j = n*u
        W = sp.Function("mu")(n)*q**3/(3*a*k)
        P, J = W.diff(q), W.diff(n)

        def chain(expr, rates):
            return sum(expr.diff(t)*rate
                       for t, rate in zip((n, u, phi, v, q), rates))

        def dx(expr):
            return chain(expr, (nx, ux, q, vx, qx))

        rates = (-dx(j), -u*ux-dx(pressure)/n-dx(phi+J), v,
                 k*(dx(P)-n)/chi, vx)
        kinetic = chi*v**2/(2*k)
        fluid = n*u**2/2+e
        energy = fluid+kinetic+W+n*phi
        flux = (fluid+pressure)*u+j*(phi+J)-v*P
        momentum = j-chi*v*q/k
        stress = j*u+pressure+P*q+n*J-W+kinetic
        self.assertEqual(sp.expand(chain(energy, rates)+dx(flux)), 0)
        self.assertEqual(sp.expand(chain(momentum, rates)+dx(stress)), 0)
        self.assertNotEqual(sp.expand(chain(energy, rates)+dx(flux-j*J)), 0)

    def test_core_and_dilute_probe(self):
        n, scale, r, k, a, c = sp.symbols("n scale r k a c", positive=True)
        y = n/scale
        for f, target, slope in ((1+y, Q(5, 3), 1), (1+4*y**2/3, Q(13, 9), 0)):
            mu = f**-2
            g = sp.sqrt(a*k*n*r/3)
            q = f*g
            h = q+(mu.diff(n)*q**3/(3*a*k)).diff(r)
            self.assertEqual(sp.simplify(mu*q**2/a-k*n*r/3), 0)
            self.assertEqual(sp.simplify((h/g).subs(n, scale)-target), 0)
            self.assertEqual(sp.simplify((h/g).subs(n, 3*scale/2)-2), 0)
            qvac = c/r
            correction = (mu.diff(n).subs(n, 0)*qvac**3/(3*a*k)).diff(r)
            self.assertEqual(sp.cancel(correction-2*slope*qvac**3/(scale*a*k*r)), 0)

    def test_directional_hessian(self):
        n, scale, q, a, k, chi = sp.symbols("n scale q a k chi", positive=True)
        h, t, l = sp.symbols("h t l", real=True)
        y = n/scale
        for f in (1+y, 1+4*y**2/3):
            W = (q**2+2*q*l*h+h**2)**Q(3, 2)/(3*a*k*f**2)
            A = 2*q/(a*chi*f**2)
            T = 2*n*f.diff(n)**2*q**3/(a*k*f**4)
            K = 2*n*f.diff(n, 2)*q**3/(3*a*k*f**3)
            self.assertEqual(sp.cancel(W.diff(h, 2).subs(h, 0)*k/chi-A*(1+l**2)/2), 0)
            self.assertEqual(sp.cancel(n*W.diff(n, 2).subs(h, 0)-T+K), 0)
            mix = W.diff(n, h).subs(h, 0)
            self.assertEqual(sp.cancel(n*k*mix**2/chi-A*T*l**2), 0)
            radial = sp.Matrix([[A, -sp.sqrt(A*T)], [-sp.sqrt(A*T), t+T-K]])
            self.assertEqual(sp.simplify(radial.det()-A*(t-K)), 0)
            self.assertEqual(sp.simplify((sp.eye(2)-radial).det()-(1-A)*(1-t+K)+T), 0)
            if f == 1+y:
                self.assertEqual(K, 0)
            else:
                self.assertTrue(K.is_positive)

    def test_light_cone_and_cold_controls(self):
        A, s = Q(1, 2), Q(1, 4)
        for T, flag in ((Q(1, 4), -1), (Q(3, 8), 0), (Q(1, 2), 1)):
            mat = sp.Matrix([[A, -sp.sqrt(A*T)], [-sp.sqrt(A*T), s+T]])
            speeds = list(mat.eigenvals())
            self.assertLess(s+T, 1)
            self.assertGreater(min(speeds), 0)
            self.assertEqual(sp.sign(max(speeds)-1), flag)
        # Affine cold pressure law and quadratic modifier at y=3/2.
        T = Q(1, 2)
        for curvature, flag in ((0, 0), (Q(2, 9), -1)):
            mat = sp.Matrix([[A, -sp.sqrt(A*T)], [-sp.sqrt(A*T), T*(1-curvature)]])
            self.assertEqual(sp.sign(min(mat.eigenvals())), flag)

    def test_mixed_work(self):
        m, R, d, eps = sp.symbols("m R d eps", positive=True)
        force = sp.sqrt(7*eps**2/3*(m/R**2+1/(R*d)))
        radius = m**Q(3, 4)
        base = {R: radius, d: radius.diff(m)}
        a, b = [sp.simplify(force.diff(x).subs(base)) for x in (R, d)]
        self.assertEqual(sp.simplify(b+8*eps/9), 0)
        p = (m-1)**3*(2-m)**3
        w = (m-1)*p

        def variation(y):
            return a*y+b*y.diff(m)

        for v in (p, w):
            for i in range(3):
                self.assertEqual([v.diff(m, i).subs(m, j) for j in (1, 2)], [0, 0])
        skew = sp.expand(p*variation(w)-w*variation(p))
        self.assertEqual(sp.integrate(skew, (m, 1, 2)), -2*eps/27027)
        self.assertEqual(sp.expand(p*(a*w)-w*(a*p)), 0)


if __name__ == "__main__":
    unittest.main()
