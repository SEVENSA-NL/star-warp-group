"""P1-3. Fourth-order matching, first-order pressure and null radiation."""
import unittest
import sympy as sp
from sympy.polys.ring_series import rs_trunc


class FourthOrder(unittest.TestCase):
    def test_pullback_and_profiles(self):
        # Extend test_angular_jet.py by one full order before differentiation.
        # i represents 1/r, j multiplies the mass loss for the inactive control.
        _, u, q, r, i, h, c, j, a, b, t, x, y, z, w, l = sp.ring(
            "u,q,r,i,h,c,j,a,b,t,x,y,z,w,l", sp.QQ)

        def keep(expr):
            return rs_trunc(expr, u, 7)

        f = t*q**2/2 + a*q + b
        g = x + y*q + z*q**2 + w*q**3 + l*q**4
        delta = u**3*f + u**4*g + j*(u**5*q**3 + u**6*q**2)
        R, inv_R = r+delta, i-i**2*delta+i**3*keep(delta**2)
        pulse = 4*u*(1-u)
        m = 1 - j*(16*u**4 - 192*u**5/5 + 32*u**6)
        k = keep(h*pulse**4)
        v = keep((h*pulse**4).diff(u))
        # The correction from 1/m in B starts at order seven.
        shift = keep(-j*pulse**3/3 - v*(1+q) - c*k)
        s = 1-q**2
        G = s*(1+k*s)
        Gq = G.diff(q)
        Rq, Ru = R.diff(q), R.diff(u)
        H = keep(2*Ru + R*keep(v*G))
        K = keep(2*Rq*G + R*Gq)
        R2 = keep(R**2)
        E = keep(Gq.diff(q)/2 + 2*m*inv_R + R*keep(shift*G).diff(q)
                 + keep(shift**2)*R2*G - 2*Ru - G*keep(H**2)/4)
        F = keep(shift*R2 - Rq - H*K/4)
        W = keep(R2*(1-4*k)*(1+3*k*s) - keep(R*Rq)*Gq - keep(Rq**2)*G)

        def cof(A, B):
            return keep(W*keep(A[0]*B[0]) - F*keep(A[0]*B[1]+A[1]*B[0])
                        + E*keep(A[1]*B[1]))

        X = E.diff(u), 2*F.diff(u)-E.diff(q)
        Y = E.diff(q), W.diff(u)
        Z = 2*F.diff(q)-W.diff(u), W.diff(q)
        C = 4*F.diff(u).diff(q)-2*E.diff(q).diff(q)-2*W.diff(u).diff(u)
        P = rs_trunc(keep(E*W-F**2)*C + cof(Y,Y) - cof(X,Z), u, 5)
        alpha = 1-2*i
        cubic = alpha*(12288*h*r**3 - 4*t)
        quartic = (-4*alpha*(g.diff(q).diff(q) + 1536*h*r**2*(10*r-1))
                   + 24*r*(3*f.diff(q)**2 - 2*f*t))
        residual = (P-cubic*u**3-quartic*u**4).as_expr()
        self.assertEqual(sp.cancel(residual.subs(i.as_expr(), 1/r.as_expr())), 0)

        jet = P.as_expr().subs(dict(r=4, i=sp.Rational(1, 4), h=sp.Rational(1, 96),
                                    c=2, j=1, a=0, b=0, x=0, y=0, w=0))
        spherical = jet.subs(dict(t=0, z=0, l=0)).expand()
        self.assertEqual(spherical.coeff(u.as_expr(), 3), 4096)
        self.assertEqual(P.as_expr().subs(dict(t=0, a=0, b=0, x=0, y=0, z=0,
                                               w=0, l=0, h=0, j=0)), 0)
        for latitude in (-1, 0, sp.Rational(2, 3), 1):
            value = jet.subs(q.as_expr(), latitude).subs(dict(t=2048, l=33554432))
            self.assertEqual(value.subs(z.as_expr(), -4992).expand(), 0)
            self.assertEqual(value.subs(z.as_expr(), -4991).expand(), -4*u.as_expr()**4)

    def test_normal_acceleration_and_barotrope(self):
        # At first order the metric and radius agree with their static values
        # and the angular slope vanishes. Use the radial acceleration formula
        # on each side as a check of the lapse powers in the jump.
        s, r = sp.symbols("s r", positive=True)
        u, q, e, a, b = sp.symbols("u q e a b")
        f = e*q**2/2 + a*q + b
        proper_acc = 6*f*u/s**2
        kp = (proper_acc + 1/r**2)/s
        km = proper_acc
        pressure = r*(kp-km) + s-1
        self.assertEqual(sp.cancel(pressure.diff(u)-6*r*(1-s)*f/s**3), 0)
        off_diagonal = -3*f.diff(q)*u**2*(1-s)/s**3
        self.assertEqual(sp.cancel(off_diagonal.diff(u)+pressure.diff(q)/r), 0)
        self.assertEqual(sp.expand(f.subs(q, -sp.S.Half)+f.subs(q, sp.S.Half)
                                   -2*f.subs(q, 0)), e/4)

    def test_polar_radiation(self):
        q, k, v, L, m, c = sp.symbols("q k v L m c")
        G = (1-q**2)/(1-k*(1-q**2))
        shift = -L/(3*m)-v*(1+q)-c*k
        N = -(G*G.diff(q, 3)).diff(q)/8 + 3*m*(shift*G).diff(q)/2 + L
        dark = sp.cancel(N.subs(q, -1))
        bright = sp.cancel(N.subs(q, 1))
        self.assertEqual(sp.expand(dark - 3*k*(2-4*k-m*c)), 0)
        self.assertEqual(sp.expand(bright - 3*k*(2-4*k+m*c)-2*L-6*m*v), 0)
        u, h = sp.symbols("u h")
        p = 4*u*(1-u)
        mass = 1-sp.integrate(p**3, (u, 0, u))
        at_limit = dark.subs({k:h*p**4, m:mass, c:2})
        self.assertEqual(sp.limit(at_limit/u**8, u, 0).expand(),
                         (6*256*h*(16-512*h)).expand())

    def test_leading_time_balance(self):
        r, s = sp.symbols("r s", positive=True)
        q, k, b, f, g, x = sp.symbols("q k b f g x")
        y, v = 1-3*q**2, 4*k
        # Coefficients of order four of the two spatial curvature traces.
        outside = (2*g/(s*r**3) + 32/(s*r**2) - 2*s*g/r**2 - x/(s*r**2)
                   + 2*y*k/(s*r) + 9*f**2/(s**3*r))
        inside = -(x+2*g)/r**2 + 2*y*k/r + 9*f**2/(s**2*r)
        density = r*(inside-outside)
        current = (4*(1/s-1)*x + sp.diff((1-q**2)*(3*b/s +
                    (2*r-(2*r+3)/s)*v*q), q))/r
        work = 8*g/r*(2*(1-s)+(1-s)**2/(2*s)) + 36*f**2*(1-s)/s**3
        source = 2*(64 - 3*q*b - 3*y*v/2)/(s*r)
        residual = (-4*density + current - work - source).subs(r, 2/(1-s**2))
        self.assertEqual(sp.cancel(residual), 0)
        self.assertNotEqual(sp.cancel(residual + source.subs(r, 2/(1-s**2))), 0)



if __name__ == "__main__":
    unittest.main()
